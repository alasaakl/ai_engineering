# Results

120 valid Ragas scores; 0 invalid or outdated.

| Metric | Threshold | All | single | cross |
|---|---|---|---|---|
| faithfulness | 0.85 | 0.85 (n=30) | 0.87 (n=20) | 0.82 (n=10) |
| context_recall | 0.8 | 0.73 (n=30) | 0.72 (n=20) | 0.73 (n=10) |
| context_precision | 0.7 | 0.74 (n=30) | 0.79 (n=20) | 0.63 (n=10) |
| factual_correctness | 0.6 | 0.40 (n=30) | 0.43 (n=20) | 0.35 (n=10) |

## Per question

| Question | All source papers retrieved | faithfulness | context_recall | context_precision | factual_correctness |
|---|---|---|---|---|---|
| ragas-2: Who is Katherine Li and what she do in Agent Hospital? | yes | 1.00 | 1.00 | 1.00 | 0.80 |
| ragas-3: What is the Resolve Rate for GPT-5.2 when using the CCA scaffold? | yes | 1.00 | 1.00 | 1.00 | 0.67 |
| ragas-5: What are the limitations associated with using SVG for programmatic diagram generation in modern AI research publications? | yes | 0.75 | 1.00 | 0.50 | 0.80 |
| ragas-8: what are some ways people plan to use AI in their experiments on the deliberate lab platform? | yes | 0.96 | 0.33 | 0.48 | 0.00 |
| ragas-9: What are the limitations of OPRO in the context of searching for LLM agents? | yes | 0.00 | 0.00 | 1.00 | 0.00 |
| ragas-11: how many Sqlit stores in parness? | yes | 1.00 | 0.00 | 0.75 | 0.67 |
| ragas-14: how did Qwen3-0.6B do on the behavioral-model tests? | yes | 1.00 | 1.00 | 0.50 | 1.00 |
| ragas-16: How VirT-Lab show the Big Five personality thing for agents? | yes | 1.00 | 1.00 | 0.75 | 1.00 |
| ragas-20: What does the PDR-Bench from Liange et al., 2026b provid for research tascks? | yes | 0.93 | 0.00 | 0.00 | 0.00 |
| ragas-22: How does the performance of the Meta-Harness framework on TerminalBench-2 compare to the hand-engineered Terminus-KIRA system? | NO | 1.00 | 1.00 | 0.95 | 0.50 |
| ragas-23: As an AI engineer evaluating the performance of the AlphaGenome agent, I am interested in its mechanistic interpretation: why does the agent identify SORT1 as the causal gene in the association with LDL cholesterol? | yes | 1.00 | 1.00 | 1.00 | 0.29 |
| ragas-27: What does the paper by PARASURAMAN et al. say about the different levels of automation in decision making? | yes | 1.00 | 0.50 | 0.87 | 0.17 |
| ragas-29: Hey, I'm just starting out with AI tools and I was wondering, what exactly is Paper2Video and how does it relate to the other deliverables like Paper2Poster and Paper2Blog in the ResearchStudio-Reel system? | yes | 0.87 | 1.00 | 1.00 | 0.00 |
| ragas-30: What research lineage is AI safety a part of in the study of Agent Traps? | yes | 1.00 | 1.00 | 1.00 | 1.00 |
| ragas-31: As I am learning about how different AI models handle data, I was reading about PCA correlations and saw the name Voyage mentioned; could you please explain how the voyage-3-large model performs regarding correlation when decimal precision increases, and also how Voyage models behave in terms of explained variance? | yes | 0.83 | 1.00 | 0.70 | 0.29 |
| ragas-32: Hey so like i am studying this ai stuff and i was wondering why the red team gotta use like a really high probability for continuing attacks when the blue team is using that Defer to resample thingy and what happen if they don't do that? | yes | 0.62 | 1.00 | 1.00 | 0.44 |
| ragas-33: yo what did the paper on the limits of embedding-based retrieval find about embedding size and which top-k documents can be returned? | yes | 1.00 | 1.00 | 0.89 | 0.67 |
| ragas-34: Could you explain the concept of 'Meta Agent Search' as it relates to the automated design of agentic systems? | NO | 0.92 | 0.67 | 1.00 | 0.13 |
| ragas-35: What is Riva's theory on AI and human cognition? | yes | 1.00 | 1.00 | 1.00 | 0.18 |
| ragas-36: hey i lookin at benchmarks for Qwen3.5-9B (Thinking Disabled) what is the accuracy for SELFCOMPACT method on HMMTFeb 26? | yes | 0.50 | 0.00 | 0.50 | 0.00 |
| ragas-37: How does the Chain of Thought approach improve reasoning capabilities, and what unique safety opportunity does it present for monitoring AI agents? | NO | 0.83 | 1.00 | 1.00 | 0.67 |
| ragas-45: What judge model name is used for LLM-based process assessment in the Harness-Bench protocol, and which model is used as the Meta-agent in the SOPBench experiments? | yes | 1.00 | 0.50 | 1.00 | 0.50 |
| ragas-46: Hey, I'm kinda new to this AI stuff... I was wonderin, when should I actually try to build an LLM agent instead of just usin regular code? And if I do use them in a group, like in that LatentMAS thing, how do the agents pass their 'latent thoughts' to each other without just usin regular text? | NO | 0.86 | 0.33 | 0.83 | 0.20 |
| ragas-47: How does the Chain-of-Thought (CoT) prompting technique help with complex reasoning, and how does it differ from the approach used by OctoTools for multi-step problems? | yes | 0.88 | 1.00 | 1.00 | 0.44 |
| ragas-48: Based on the research regarding SciToolAgent performance, how does it compare to other agents like ChemCrow, and what specific capabilities does the SciToolAgent-Chem suite provide for drug design support? | NO | 0.75 | 0.33 | 0.50 | 0.25 |
| ragas-50: As an AI engineer looking to improve the reliability of mathematical reasoning in LLM agents, how can the integration of Lean be utilized within an automated validation framework to address the inherent challenges of LLM hallucinations and the probabilistic nature of these models? | yes | 0.42 | 1.00 | 0.64 | 0.33 |
| ragas-53: does Claude 3.7 Sonnet get more FC1 and FC2 failures than GPT-4o when using MetaGPT, and what does ReasoningBank do to the number of steps? | yes | 1.00 | 0.50 | 0.00 | 0.00 |
| ragas-54: In the context of LLM Agents, what is the specific role of the EXECUTOR within the PLAN-AND-ACT framework, and how does the AgentHeLLM taxonomy suggest that attacks on a primary user's assets can create cascading harms for other perspectives? | yes | 0.50 | 1.00 | 1.00 | 0.42 |
| ragas-56: In the context of an LLM agent system, what is the functional difference between the EXECUTOR in the PLAN-AND-ACT framework and the agents within the LatentMAS framework regarding how they handle reasoning and information transfer? | yes | 1.00 | 0.67 | 0.32 | 0.25 |
| ragas-60: I am lookin for some comparason data for my new RAG system. Can u tell me how the Claude 4.5 Opus model performs when using the CCA scaffold compared to Anthropic's own scaffold on the SWE-Bench-Pro benchmark? Also, I heard sumthing about Claude Opus 4.6 achieveing 76.4% accuracy on TerminalBench-2, was that usin the Meta-Harness framework? | NO | 1.00 | 1.00 | 0.00 | 0.40 |

## System

- Answer time: median 1.2 s, slowest 4.3 s (n=70)
- Endpoint requests used: 322

## Judge compared with manual check

- Supported vs faithfulness >= 0.8: agreed on 7 of 8. Disagreed: ragas-5 (manual yes, judge 0.75)
- Correct vs factual_correctness >= 0.5: agreed on 4 of 10. Disagreed: ragas-23 (manual yes, judge 0.29), ragas-29 (manual yes, judge 0.00), ragas-34 (manual yes, judge 0.13), ragas-8 (manual yes, judge 0.00), ragas-27 (manual yes, judge 0.17), ragas-35 (manual yes, judge 0.18)
