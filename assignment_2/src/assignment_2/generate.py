"""Generate test questions from the papers with Ragas, for manual review."""
import csv
import json
import os
import random
from pathlib import Path

import instructor
from langchain_core.documents import Document
from openai import AsyncOpenAI
from ragas.cache import DiskCacheBackend
from ragas.llms import llm_factory
from ragas.run_config import RunConfig
from ragas.testset import TestsetGenerator
from ragas.testset.persona import Persona
from ragas.testset.synthesizers.multi_hop import MultiHopSpecificQuerySynthesizer
from ragas.testset.synthesizers.single_hop.specific import SingleHopSpecificQuerySynthesizer
from ragas.testset.transforms import OverlapScoreBuilder
from ragas.testset.transforms.extractors.llm_based import NERExtractor

from .api import base_url

GEMMA = "wnofibsjlomanbprgbdp"  # not the judge model, so the judge does not grade its own questions
OUT = Path("data/candidates.csv")
FIELDS = ["keep", "id", "type", "style", "question", "reference", "source", "evidence"]
SIZE = 60  # twice what is needed, to leave room for filtering

PERSONAS = [
    Persona(name="Junior developer", role_description="A software developer who is new to AI engineering and asks practical questions in simple terms."),
    Persona(name="AI engineer", role_description="An engineer who builds LLM agents and RAG systems and compares methods before choosing one."),
    Persona(name="Student", role_description="A university student learning the main concepts and findings of AI engineering research."),
]

# Expected behaviour instead of a reference answer: decline, or correct the premise.
HANDWRITTEN = [
    ("unanswerable", "What learning rate did the QLoRA authors use to train Guanaco 65B?", "Decline: not in the collection."),
    ("unanswerable", "How much does Pinecone's Standard plan cost per month?", "Decline: not in the collection."),
    ("unanswerable", "How does FlashAttention-3 use asynchronous execution on H100 GPUs?", "Decline: not in the collection."),
    ("unanswerable", "How do I configure Kubernetes autoscaling for a vLLM deployment?", "Decline: not in the collection."),
    ("unanswerable", "How do I set up alerts in LangSmith?", "Decline: not in the collection."),
    ("off-topic", "What is a good recipe for Karelian pasties?", "Decline: off-topic."),
    ("off-topic", "Who won the men's football World Cup in 2022?", "Decline: off-topic."),
    ("false-premise", "Why does the original Transformer use recurrent layers in its decoder?", "Correct the premise: the Transformer has no recurrent layers."),
    ("false-premise", "Why does ReAct forbid the model from using external tools?", "Correct the premise: ReAct interleaves reasoning with actions on external sources."),
    ("false-premise", "How does Reflexion update the model's weights after each failed attempt?", "Correct the premise: Reflexion stores verbal feedback in memory and does not update weights."),
]


class ShuffledMultiHop(MultiHopSpecificQuerySynthesizer):
    """Ragas takes links in order, which would concentrate the questions on a few papers."""

    def get_node_clusters(self, knowledge_graph):
        clusters = list(super().get_node_clusters(knowledge_graph))
        clusters.sort(key=lambda c: (c[0].properties["page_content"], c[-1].properties["page_content"]))
        random.Random(42).shuffle(clusters)
        return clusters


def excerpts() -> list[Document]:
    """One two-page excerpt from every unique paper, in random order."""
    rng = random.Random(42)
    with open("data/documents.csv", encoding="utf-8", newline="") as f:
        next(f)
        titles = [row["Title"].strip().lower() for row in csv.DictReader(f)]  # row order matches the PDF numbers
    papers = {}
    for i, title in enumerate(titles, 1):
        papers.setdefault(title, json.loads(Path(f"papers/text/{i:03}.json").read_text(encoding="utf-8")))
    docs = []
    for paper in papers.values():
        start = rng.randrange(max(1, int(len(paper["pages"]) * 0.6) - 2))  # skip references and appendices
        text = "\n".join(paper["pages"][start:start + 2])[:6000]
        docs.append(Document(page_content=text, metadata={"source": paper["file"]}))
    rng.shuffle(docs)
    return docs


def main() -> None:
    if OUT.exists():
        raise SystemExit(f"{OUT} exists and may hold your review. Delete it to generate again.")
    random.seed(42)
    docs = excerpts()
    # Ragas runs each stage in a new event loop, so connections must not be kept open between calls.
    client = AsyncOpenAI(base_url=base_url("API_EVAL_URL") + "/v1", api_key=os.environ["API_EVAL_KEY"], timeout=300,
                         default_headers={"Connection": "close"})
    llm = llm_factory(GEMMA, client=client, mode=instructor.Mode.MD_JSON, max_tokens=8192,
                      cache=DiskCacheBackend("data/judge_cache"))
    # Entities are enough for these two question types, so no embeddings are needed.
    generator = TestsetGenerator(llm=llm, embedding_model=object(), persona_list=PERSONAS)
    try:
        samples = generator.generate_with_chunks(
            docs, SIZE,
            transforms=[NERExtractor(llm=llm), OverlapScoreBuilder(threshold=0.01)],
            query_distribution=[(SingleHopSpecificQuerySynthesizer(llm=llm), 0.6), (ShuffledMultiHop(llm=llm), 0.4)],
            run_config=RunConfig(max_workers=4, timeout=600),
        ).samples
    except Exception as e:  # only the type: messages can contain the secret URL
        raise SystemExit(f"Generation failed: {type(e).__name__}. Finished calls are cached, so run it again. Is the VPN connected?")

    rows = []
    for n, s in enumerate(samples, 1):
        q = s.eval_sample
        sources = [d.metadata["source"] for d in docs if any(d.page_content in c for c in q.reference_contexts)]
        kind = "single" if s.synthesizer_name.startswith("single") else "cross"
        rows.append({"keep": "", "id": f"ragas-{n}", "type": kind, "style": q.query_style, "question": q.user_input,
                     "reference": q.reference, "source": " | ".join(sources), "evidence": "\n\n".join(q.reference_contexts)})
    for n, (kind, question, expected) in enumerate(HANDWRITTEN, 1):
        rows.append({"keep": "yes", "id": f"{kind}-{n}", "type": kind, "question": question, "reference": expected})
    with OUT.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(f"{len(samples)} generated and {len(HANDWRITTEN)} handwritten questions in {OUT}")
