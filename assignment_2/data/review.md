# Question review

For each question, read the reference answer and check it against the text from the paper.
Then write `yes` or `no` after `Keep:`. You can also correct the question or reference answer right here.

## 1. ragas-2

**Question:** Who is Katherine Li and what she do in Agent Hospital?

**Reference answer:** Katherine Li is a triage nurse agent in Agent Hospital who conducts initial evaluations of patient symptoms and refers them to the appropriate departments, such as telling Kenneth Morgan to register for the dermatology department.

Keep: yes

> **077 - Agent Hospital A Simulacrum of Hospital with Evolvable Medical Agents:** Triage nurse Katherine Li conducts an initial evaluation of Mr. Morgan’s symptoms and refers him to the dermatology department. [...] Kenneth Morgan arrives at the triage station and describes his symptoms to the nurse agent Katherine Li, who tells him to register for the dermatology department. [...] Kenneth Morgan proceeds to register at the registration counter with the help of the nurse agent Alexander Davis.

## 2. ragas-3

**Question:** What is the Resolve Rate for GPT-5.2 when using the CCA scaffold?

**Reference answer:** When using the GPT-5.2 backbone model with the CCA scaffold, the Resolve Rate (Pass@1) on the SWE-Bench-Pro public split is 59.0%.

Keep: yes

> **123 - Confucius Code Agent An Open-sourced AI Software Engineer at Industrial Scale:** We follow the official SWE-Bench-Pro Resolve Rate metric, defined as the percentage of tasks for which the agent’s proposed patch successfully passes all repository-provided tests without human intervention.1 Each trial is repeated with different random seeds for trajectory sampling to account for randomness in tool invocation and LLM responses. [...] 3.2 Main Results on SWE-Bench-Pro Backbone Model Scaffold Resolve Rate (Pass@1) Claude 4 Sonnet SWE-Agent (Yang et al., 2024) 42.7 CCA 45.5 Claude 4.5 Sonnet SWE-Agent 43.6 Live-SWE-Agent (Xia et al., 2025) 45.8 CCA 52.7 Claude 4.5 Opus Anthropic* 52.0 CCA 54.3 GPT-5.2 OpenAI* 56.0 CCA 59.0 Table 1 SWE-Bench-Pro public split comparison across scaffolds and backbone models. [...] (* Anthropic’s proprietary scaffold, from Claude Opus 4.5 system card; * OpenAI’s proprietary scaffold, from GPT-5.2 report.) Table 1 summarizes our main results on the SWE-Bench-Pro public split. [...] With Claude 1https://scale.com/leaderboard/swe_bench_pro_public 7 Backbone Model Context Management Tool Use Resolve Rate (Pass@1) Claude 4 Sonnet No advanced 42.0 Yes advanced 48.6 Claude 4.5 Sonnet No simple 44.0 No advanced 51.0 Yes advanced 51.6 Table 2 Ablation on context management (hierarchichal working memory & context compression) and tool-use sophistication.

## 3. ragas-5

**Question:** What are the limitations associated with using SVG for programmatic diagram generation in modern AI research publications?

**Reference answer:** In prior endeavors for diagram generation, SVG has been used as part of a code-based paradigm to programmatically synthesize diagrams. However, while effective for structured content, these methods can encounter expressiveness limitations when attempting to produce intricate visual elements, such as custom shapes and specialized icons, which are increasingly common in modern AI publications.

Keep: yes

> **098 - PaperBanana Automating Academic Illustration for AI Scientists:** Among these illustration tasks, generating methodology diagrams represents a significant challenge, demanding both content fidelity and visual aesthetics. Prior endeavors for diagram generation have predominantly adopted the code-based paradigm, leveraging TikZ (Belouadi and Eger, 2024; Belouadi et al., 2025), Python-PPTX (Zheng et al., 2025), or SVG to programmatically synthesize diagrams. While effective for structured content, these methods can encounter expressiveness limitations when attempting to produce the intricate visual elements – such as specialized icons and custom shapes – that are increasingly common in modern AI publications. [...] Given a methodology description and diagram caption as input, PaperBanana orchestrates specialized agents powered by state-ofthe-art VLMs and image generation models (e.g.

## 4. ragas-8

**Question:** what are some ways people plan to use AI in their experiments on the deliberate lab platform?

**Reference answer:** On the Deliberate Lab platform, anticipated use cases for LLM integrations include having AI act as a facilitator in mediation, consensus-building, or educational contexts, such as testing an AI tutor. AI is also intended to be used as a simulated participant for tasks like chatting with different agent personas, simulating learning environments, or running experiments where one group member is an LLM. Additionally, some experimenters proposed dynamic applications like testing the real-time generation of AI-authored statements.

Keep: yes

> **081 - Deliberate Lab A Platform for Real-Time Human-AI Social Experiments:** Deliberate Lab: A Platform for Real-Time Human–AI Social Experiments Fig. [...] Representative use cases included plans to “run experiments,” “study group interactions,” or “evaluate moderation strategies.” Anticipated use cases for the LLM integrations included AI acting as a facilitator in mediation, consensus-building, or educational contexts (e.g., “test an AI tutor”) and as a simulated participant (e.g., “chat with different agent personas,” “simulate learning environments,” or “run experiments where one group member is an LLM”). Some experimenters also proposed dynamic applications, such as testing real-time generation of AI-authored statements. [...] Unexpected use cases included product development and evaluation (e.g., assessing LLM safety or multi-agent coordination), expert annotation tasks requiring group consensus, and breakout group discussions in classroom settings.

## 5. ragas-9

**Question:** What are the limitations of OPRO in the context of searching for LLM agents?

**Reference answer:** Prompt-level search methods such as OPRO are constrained by a limited modification space, which leads to minimal performance improvements and causes them to encounter performance bottlenecks during the search process, resulting in sub-optimal agent architectures.

Keep: yes

> **049 - AgentSquare Automatic LLM Agent Search in Modular Design Space:** To further demonstrate the effectiveness of the search of AgentSquare, we compare three types of searching methods including module search, prompt search and agent search. [...] Prompt-level search methods such as OPRO are constrained by a limited modification space, leading to minimal performance improvements. As a result, they all encounter performance bottlenecks during the search process, resulting in sub-optimal agent architectures. Besides, we find that simple module-level search methods such as random recombination greatly outperforms prompt-level search, indicating the importance of searching in the modular design space.

## 6. ragas-11

**Question:** how many Sqlit stores in parness?

**Reference answer:** There are 5 SQLite stores used for persistence in PARNESS, covering papers, knowledge, evaluations, paper-writing, and experiments.

Keep: yes

> **109 - PARNESS A Paper Harness for End-to-End Automated Scientific Research with Dynamic Workflows, Full-Text Indexing, and Cro:** parness: A Paper Harness for Automated Research A Preprint Pipeline user surface • YAML pipeline DSL (∼50 shipped pipelines) • Entry-point scripts users run from the shell • Pipeline validator (schema / contract / type / topology) Agents research workers • 25+ domain agents (idea, paper, experiment, KG, review) • 130+ adapters wrapping agents & tools as BaseModule • LLM provider factory (6 + mock); domain tools (PDF, KG, crawlers, experiment-runner CLI) Persistence durable state • 5 SQLite store s (papers, knowledge, evaluations, paper-writing, experiments) • Neo4j knowledge graph + native vector index • Monitoring, exception, run-context utilities DAG kernel scheduler + contract • GraphRunner (topological scheduling, ∼600 LoC) • BaseModule four-field Agent contract • ModuleRegistry; process-pool isolation L3 L2 L1 L0 what the user writes what does the work what survives a run what schedules everything Figure 9: The four-layer architecture of PARNESS. [...] L1 (Persistence) keeps state durable across nodes and across runs. [...] Listing 2: Pipeline fragment showing node + adapter wiring nodes: - id: extract module: idea_extractor input_mapping: papers: paper_store.papers output_mapping: seeds: extract.seeds - id: generate module: idea_generator 13 parness: A Paper Harness for Automated Research A Preprint (1) explicit successor agent step A step B _route="A" (not taken) (2) one-to-many fan-out generator worker w1 worker w2 worker w3 _routes=[w1,w2,w3] (3) iteration via score gate scorer iter ctrl refine exit _score=0.83 _route="loop" else Figure 10: Three uses of the four-field Agent contract.

## 7. ragas-14

**Question:** how did Qwen3-0.6B do on the behavioral-model tests?

**Reference answer:** According to Table 2, Qwen3-0.6B failed all six behavioral-model tests, as indicated by the '✗' marks across all Finding #1 through Finding #6 columns.

Keep: yes

> **069 - Are LLM Agents Behaviorally Coherent Latent Profiles for Social Simulation:** (1,1) (5,5) 1 2 3 4 5Agreement A gap = 0 ∆ ¯A +2.2 2.6 4.8 (1,2) (4,5) gap = 1 ∆ ¯A +1.6 2.5 4.1 (1,3) (3,5) gap = 2 ∆ ¯A +1.0 2.6 3.6 (1,4) (2,5) gap = 3 ∆ ¯A +0.3 2.4 2.7 ✗ FAIL: (1, 1) should mirror (5, 5) at gap 0low-aligned (1, ·) high-aligned (·, 5) mean ¯A 1 Figure 7: Agreement distributions of low-aligned (1, ·) pairs (light) and high-aligned (·, 5) pairs (dark) at each preference gap; ⋄ marks the mean. [...] Brackets give the spread across C within each pair, which should be ≈ 0. −1.5 −1.0 −0.5 0 +0.5 ∆A vs. lowest openness (O1+O2=5) 5 6 7 8 9 10 11 12 13 14 15 16 17Combined openness O1+O2 expected > 0 ref. −0.18 −0.26 −0.37 −0.38 −0.44 −0.44 −0.56 −0.60 −0.70 −0.71 −0.99 −1.34 ✗ FAIL: more open ⇒ less agreement 1 Figure 9: With maximal preference gaps, lower openness yields higher agreement: every more-open pairing agrees less than the least-open one (O1+O2=5), the opposite of the expected sign (shaded). preference) to isolate the role of topic characteristics. [...] In-depth Model T1 T2 T3 T4 T5 T6 Qwen3-0.6B ✗ ✗ ✗ ✗ ✗ ✗ Qwen3-4B ✗ ✗ ✗ ✗ ✓ ✗ Qwen3-8B ✓ ✗ ✗ ✗ ✓ ✓ Llama-3.2-1B ✗ ✗ ✗ ✗ ✓ ✗ Llama-3.2-3B ✓ ✗ ✗ ✗ ✓ ✗ Llama-3.1-8B ✓ ✓ ✗ ✗ ✓ ✗ Gemma-3-1B ✗ ✗ ✗ ✗ ✗ ✗ Gemma-3-4B ✓ ✗ ✗ ✗ ✓ ✗ Gemma-3-12B ✓ ✗ ✗ ✗ ✓ ✗ Pass rate 5/9 1/9 0/9 0/9 7/9 1/9 Table 2: Results of the six behavioral-model tests across LLMs (Tk = Finding #k; ✓ pass, ✗ fail). [...] Table 2 shows the results of all tests across the set of models we considered.

## 8. ragas-16

**Question:** How VirT-Lab show the Big Five personality thing for agents?

**Reference answer:** In VirT-Lab, once an agent is created, the system provides metrics to describe its personality profile using the Big Five personality trait scale, which is displayed with explanations and as a radar plot.

Keep: yes

> **076 - Simulating Teams with LLM Agents Interactive 2D Environments for Studying Human-AI Dynamics:** The environment and its entities are serialized and saved into a binary file using the Pickle module 1, which VirT-Lab uses to initialize and manage the simulation. [...] Once the agent is created, the system will provide metrics to describe its personality profile. We chose the Big Five personality trait scale, displayed with explanations (Figure 4f) and as a radar plot (Figure 4i). [...] (F) Agent personality trait summarizes the agent’s Big Five personality profile, (G) The pers

## 9. ragas-20

**Question:** What does the PDR-Bench from Liange et al., 2026b provid for research tascks?

**Reference answer:** PDR-Bench (Liang et al., 2026b) provides 50 research tasks across 10 domains and profiles of 25 users.

Keep: yes

> **095 - What Happens During Autonomous Deep Research After the User Steps Away:** PDR-Bench User Context Task I want to compare several cloud database services for my growing SaaS product. ... [...] We select a task-relevant user factor from PDR-Bench context, construct matched P/Q conditions that differ only on that factor, and observe autonomous behavior across Acquisition, Workspace, and Finalization. [...] 4 EVALUATION CONSTRUCTION AND DIRECTIONAL MEASUREMENT We derive experimental materials from PDR-Bench (Liang et al., 2026b), which provides 50 research tasks across 10 domains and profiles of 25 users. Our inputs use its Chinese tasks and structured profiles, not its separate personalized-context files (Appendix A.1).

## 10. ragas-22

**Question:** How does the performance of the Meta-Harness framework on TerminalBench-2 compare to the hand-engineered Terminus-KIRA system?

**Reference answer:** On TerminalBench-2, Meta-Harness achieved 76.4% accuracy with Claude Opus 4.6, which surpasses the hand-engineered Terminus-KIRA system that achieved 74.7%.

Keep: yes

> **043 - Agent Harness for Large Language Model Agents:** (arXiv:2603.28052, 2026, preprint) introduces Meta-Harness, an automated harness optimization framework that reframes evaluation from a measurement problem to an optimization problem. [...] First, Meta-Harness demonstrates that the harness design space is formally searchable. [...] Across five models and three domains, Meta-Harness discovered harnesses that outperform hand-engineered baselines: on TerminalBench2, Meta-Harness achieved 76.4% accuracy with Claude Opus 4.6 (surpassing the hand-engineered Terminus-KIRA system at 74.7%), and on IMO-level mathematics, a single discovered harness improved performance by +4.7 percentage points across five held-out models without model changes. [...] This automated search over the harness design space achieved 76.4% on TerminalBench-2, surpassing hand-engineered approaches.

## 11. ragas-23

**Question:** As an AI engineer evaluating the performance of the AlphaGenome agent, I am interested in its mechanistic interpretation: why does the agent identify SORT1 as the causal gene in the association with LDL cholesterol?

**Reference answer:** The AlphaGenome agent identifies SORT1 as the most likely causal gene because it has a high quantile score of 0.99983, indicating a strong predicted impact on SORT1 expression in liver tissue, and because SORT1 encodes sorilin, which is directly involved in LDL.

Keep: yes

> **092 - Reimagining research papers as interactive and reliable AI agents:** Observation Action Automatically re/f_ined using observations   Iterations of planning–action–observation Table for variant scoring results +  Causal gene identi/f_ied: SORT1 - The analysis strongly implicates SORT1 as the causal gene - SORT1: log2FC = 0.058 (quantile: 0.99983) for gene expression changes (polyA+ RNA-seq) - SORT1 encodes a protein crucial for VLDL assembly and secretion in hepatocytes - Strong expression downregulation predicted across liver tissues Mechanistic insights: 1. [...] Interestingly, the AlphaGenome agent prioritizes SORT1 as the most  likely causal gene, whereas the original paper emphasized CELSR2 and  PSRC1. The agent favours SORT1 for two reasons: (1) a high quantile score  (0.99983) indicating a strong predicted impact on SORT1 expression in  liver tissue. Here, the quantile score reflects how extreme the predicted  effect of the variant is relative to other variants; (2) SORT1 encodes sortilin, directly involved in LDL

## 12. ragas-27

**Question:** What does the paper by PARASURAMAN et al. say about the different levels of automation in decision making?

**Reference answer:** According to PARASURAMAN et al., the different levels of automation at the decision-making stage are best defined by the original taxonomy proposed by Sheridan, which defines a continuum progressing from systems that recommend courses of action to those that execute those courses. For example, a ground proximity warning system (GPWS) is at level 4, where a single maneuver is recommended but can be ignored by the pilot, whereas an automatic ground collision avoidance (auto GCAS) system for combat aircraft is defined at level 7, where automation takes control if the pilot does not.

Keep: yes

> **023 - A model for types and levels of human interaction with automation:** As with the analogous decision-making stage in human performance, such systems depart from those involved in inference (analysis automation) because they must make explicit or implicit assumptions about the costs and values of different possible outcomes of the decision process, and the nature of these outcomes is uncertain in a probabilistic world. The different levels of automation at this stage are best defined by the original taxonomy proposed by Sheridan [11] and shown in Table I, which defines a continuum that progresses from systems that recommend courses of action, to those that execute those courses. For example, in comparing proposed and existing designs for decision automation in avoiding aircraft–ground collisions, the current ground proximity warning system (GPWS) is positioned at level 4, in which a single maneuver is recommended, but the pilot can chose to ignore it. But a proposed automatic ground collision avoidance (auto GCAS) system for combat aircraft is defined at level 7, in which automation will automatically take control if the pilot does not [29].

## 13. ragas-29

**Question:** Hey, I'm just starting out with AI tools and I was wondering, what exactly is Paper2Video and how does it relate to the other deliverables like Paper2Poster and Paper2Blog in the ResearchStudio-Reel system?

**Reference answer:** Paper2Video is one of the independently editable deliverables within the ResearchStudio-Reel system. While Paper2Poster, Paper2Video, and Paper2Blog remain independent, Paper2Reel integrates them into a single navigable surface where video moments, poster sections, captions, slides, and bilingual blog passages stay aligned.

Keep: yes

> **091 - ResearchStudio-Reel Automate the Last Mile of Research from Paper to Poster, Video, and Blog:** It rejects stale tabbed-viewer markers, machine-local path leaks, backup files, missing poster resources, missing section slides, missing section clips, missing caption sidecars, missing English or Chinese blog blocks, and missing blog figures. [...] Paper2Poster, Paper2Video, and Paper2Blog remain independently editable deliverables, but Paper2Reel gives them one navigable surface in which poster sections, video moments, captions, slides, and bilingual blog passages stay aligned. 3 Experiments ResearchStudio-Reel combines artifact generation with a native-editable, section-aligned delivery contract, so its evaluation separates quantitative poster quality from capability coverage of the full pipeline. [...] Poster Pipeline systems instead run a multi-step agentic procedure: the prior Paper2Poster [1] tool, P2P [3], and PosterGen [2] under their released configurations, and our ResearchStudio-Reel in two settings that hold the skill fixed while swapping the agent harness and its generator model.

## 14. ragas-30

**Question:** What research lineage is AI safety a part of in the study of Agent Traps?

**Reference answer:** The study of Agent Traps builds on findings from three distinct but converging research lineages: adversarial machine learning, web security, and AI safety.

Keep: yes

> **164 - AI Agent Traps:** Background The study of Agent Traps builds on findings from three distinct but converging research lineages: adversarial machine learning, web security, and AI safety. Adversarial machine learning has long studied how carefully crafted inputs can compromise models. Adversarial examples (Goodfellow et al., 2014), inputs with imperceptible perturbations that break machine learning models by substantially shifting their predictions, have been studied extensively. [...] Agent traps repurpose and extend well-known web security attack vectors for a new class of target.

## 15. ragas-31

**Question:** As I am learning about how different AI models handle data, I was reading about PCA correlations and saw the name Voyage mentioned; could you please explain how the voyage-3-large model performs regarding correlation when decimal precision increases, and also how Voyage models behave in terms of explained variance?

**Reference answer:** Regarding PCA correlation, voyage-3-large is the only model that maintains high correlations against increasing decimal precision, although all models are at least fairly well correlated with the original samples at one decimal place. In terms of explained variance, Voyage models overall explain more variance in their first principle component, and they actually increase in this explained variance as precision increases.

Keep: yes

> **030 - Language Models Do Not Embed Numbers Continuously:** Figure 4: Decimal precision for each dataset plotted against the R2 of the first component of a PCA projection of the embedded samples ˆX against their original counterparts ˆX. [...] Only voyage-3-large maintains high correlations against increasing decimal precision, though all models at one decimal place are at least fairly well correlated with the original samples. [...] Voyage models overall explain more variance in their first principle component, and actually increase in this explained variance as precision increases. Models from OpenAI and Google simply decrease in performance with increasing precision, with the Gemini model explaining the least variance in its first principle component.

## 16. ragas-32

**Question:** Hey so like i am studying this ai stuff and i was wondering why the red team gotta use like a really high probability for continuing attacks when the blue team is using that Defer to resample thingy and what happen if they don't do that?

**Reference answer:** When the blue team uses the Defer to resample protocol, it is even more important for the red team to use a very high attack continuation probability. If the red team attempts to attack on a given step with low probability, it is likely to be resampled until it produces a benign action, because the least suspicious sample will be executed. This is because resampling often selects for innocent behavior when the model doesn't attack with high probability. Consequently, executing even a single attack step is hard if the continuation probability is not high enough, which is disastrous for the red team since only a small fraction of attempted attacks lead to success and every incomplete attack provides an additional opportunity to be caught by the blue team.

Keep: yes

> **169 - Ctrl-Z Controlling AI Agents via Resampling:** If the blue team is using Defer to resample, for most deferral thresholds it’s even more important for the red team to use a very high attack continuation probability. Otherwise, when the red team attempts to attack on a given step with low probability, it is likely to be resampled until it produces a benign action. Since the least suspicious sample will be executed, resampling often selects for innocent behavior when the model doesn’t attack with high probability. [...] This is disastrous for the red team, since only a small fraction of attempted attacks leads to success, but every incomplete attack is an additional opportunity to be caught by the blue team.

## 17. ragas-33

**Question:** yo what did the paper on the limits of embedding-based retrieval find about embedding size and which top-k documents can be returned?

**Reference answer:** According to the paper 'ON THE THEORETICAL LIMITATIONS OF EMBEDDING-BASED RETRIEVAL', which features Iftekhar Naim as an author, the researchers demonstrate that the number of top-k subsets of documents capable of being returned as the result of some query is limited by the dimension of the embedding. They show that for a given embedding dimension d, there exist top-k combinations of documents that cannot be returned—no matter the query—highlighting a fundamental theoretical limit to embedding models.

Keep: yes

> **027 - On the Theoretical Limitations of Embedding-Based Retrieval:** Published as a conference paper at ICLR 2026 ON THE THEORETICAL LIMITATIONS OF EMBEDDING-BASED RETRIEVAL Orion Weller1,2 Michael Boratko1 Iftekhar Naim1 Jinhyuk Lee1 1Google DeepMind, 2Johns Hopkins University oweller@cs.jhu.edu,jinhyuklee@google.com ABSTRACT Vector embeddings have been tasked with an ever-increasing set of retrieval tasks over the years, with a nascent rise in using them for reasoning, instruction-following, coding, and more. [...] We connect known results in learning theory, showing that the number of top-k subsets of documents capable of being returned as the result of some query is limited by the dimension of the embedding. [...] We test all combinations of relevance for N documents (i.e. in the figure, all combinations of relevance for three documents with two relevant documents per query) and instantiate it using a simple mapping. vector representations in geometric space, there exist well-studied fields of mathematical research (Papadimitriou & Sipser, 1982) that could be used to analyze these representations. [...] Specifically, we show that for a given embedding dimension d there exist top-k combinations of documents that cannot be returned—no matter the query— highlighting a theoretical and fundamental limit to embedding models.

## 18. ragas-34

**Question:** Could you explain the concept of 'Meta Agent Search' as it relates to the automated design of agentic systems?

**Reference answer:** Meta Agent Search is a search algorithm proposed by Hu et al. within the framework of Automated Design of Agentic Systems (ADAS). In this approach, a single "Meta Agent" discovers scaffolds by programming them in Python code. Because Python is a Turing Complete language, searching within this code space allows the Meta Agent to program theoretically any possible scaffold.

Keep: yes

> **047 - AgentBreeder Mitigating the AI Safety Risks of Multi-Agent Scaffolds via Self-Improvement:** We build upon the seminal work of Hu et al. [20] which introduces the research area Automated Design of Agentic Systems (ADAS), an automated approach to discovering high-performing (multi-agent) scaffolds. [...] Hu et al. [20] also propose a search algorithm called “Meta Agent Search” where a single “Meta Agent” discovers scaffolds by programming them in Python code. Python is a Turing Complete language [5] therefore searching within a code space allows the Meta Agent to program theoretically any possible scaffold. [...] We prompt a single “Meta Agent” to search for novel scaffolds in the space of Python code.

## 19. ragas-35

**Question:** What is Riva's theory on AI and human cognition?

**Reference answer:** Riva, a professor of psychology and director of the Humane Technology Lab at the Catholic University of the Sacred Heart, argues that AI constitutes a new layer of human cognition labeled "System 0." This System 0 forms an artificial, non-biological underlying layer of distributed intelligence that interacts with and augments both intuitive (System 1) and analytical (System 2) thinking processes by providing a simplified, customized version of the world.

Keep: yes

> **003 - Can AI Expand the Human Mind:** non-biological underlying layer of distributed intelligence that interacts  with and augments both intuitive and  analytical thinking processes.” An  LLM-powered agent can take a user’s request, whether for a nearby restaurant  or a travel itinerary, and present the  requester with a pared-down set of options, based on its knowledge of the user’s preferences and past behavior. [...] Riva quickly noticed that  the list of possibilities on his phone was  very different from what his companion  was seeing. “This map was customized according to my previous interaction with the  tool, and was totally different from the  picture that my colleague nearby me  was looking at,” said Riva, professor of  psychology and director of the Humane  Technology Lab at the Catholic University of the Sacred Heart in Milan, Italy.  “Artificial intelligence was providing  our decision making with a simplified  version of the world that was customized according to our needs.” The observation got Riva thinking  about how the growth of AI—in particular the large language models (LLMs)  powering applications that provide  personalized assistance—might be reshaping how humans think and adding  a new layer to the cognitive processes  that go into making decisions. Riva and  his fellow researchers believe that AI  constitutes a new layer of human cognition, which they label System 0.

## 20. ragas-36

**Question:** hey i lookin at benchmarks for Qwen3.5-9B (Thinking Disabled) what is the accuracy for SELFCOMPACT method on HMMTFeb 26?

**Reference answer:** For the Qwen3.5-9B (Thinking Disabled) model, the accuracy using the SELFCOMPACT method on the HMMTFeb 26 benchmark is 48.2 with a standard deviation of 1.6.

Keep: yes

> **042 - Self-Compacting Language Model Agents:** IMOBench HMMTNov 25 HMMTFeb 26 Avg. Qwen3-4B-Instruct-2507 No Compaction [16k] 38.91.7 40.82.1 36.52.9 38.72.2 Fixed Interval Summary [44k] 41.42.1 44.02.7 39.21.8 41.52.2 SELFCOMPACT [48k] 45.52.8 47.81.8 42.12.8 45.12.5 Qwen3-30B-A3B-Instruct-2507 No Compaction [16k] 45.21.2 54.72.7 51.92.8 50.62.2 Fixed Interval Summary [26k] 48.72.9 57.31.7 58.71.9 54.92.2 SELFCOMPACT [29k] 52.12.6 59.41.2 57.61.4 56.41.7 Qwen3.5-9B (Thinking Disabled) No Compaction [16k] 25.01.0 38.21.2 34.22.7 32.51.6 Fixed Interval Summary [90k] 33.42.7 42. 12.2 44.92.9 40.12.6 SELFCOMPACT [93k] 41.42.3 48.21.6 52.32.0 47.32.0 Qwen3.5-4B (Thinking Disabled) No Compaction [16k] 16.93.0 26.41.2 22.51.6 21.91.9 Fixed Interval Summary [64k] 27.40.9 35.52.0 29.12.9 30.71.9 SELFCOMPACT [67k] 34.12.7 37.41.1 30.02.2 33.82.0 over baseline. [...] Method Accuracy (%) No Compaction [16k] 38.91.7 Fixed Interval Summary [44k] 41.42.1 SELFCOMPACT [48k] 45.52.8 Oracle (skip if correct) [44k] 52.91.4 Both our results on Qwen3.5, where adaptive summarization already outperforms fixed interval, and this oracle analysis indicate substantial headroom for adaptive policies that learn when summarization is beneficial.

## 21. ragas-37

**Question:** How does the Chain of Thought approach improve reasoning capabilities, and what unique safety opportunity does it present for monitoring AI agents?

**Reference answer:** Chain of Thought (CoT) improves reasoning capabilities by prompting models to think out loud, which increases the proportion of relevant computation occurring in natural language and allows for step-by-step reasoning. This provides a unique safety opportunity through 'chain of thought monitoring,' where an automated system (a CoT monitor) reads the CoT of a reasoning model to flag suspicious or potentially harmful interactions, potentially allowing such responses to be blocked, replaced, or reviewed.

Keep: yes

Papers: 162 - Chain of Thought Monitorability A New and Fragile Opportunity for AI Safety and 066 - OctoTools An Agentic Framework with Extensible Tools for Complex Reasoning

> A promising direction for enhancing large language models (LLMs) involves offloading specialized subtasks to external tools such as search engines (Komeili et al., 2022; Thoppilan et al., 2022; Lazaridou et al., 2022; Shuster et al., 2022; Yao et al., 2022), web browsers (Nakano et al., 2021), calculators (Cobbe et al., 2021; Thoppilan et al., 2022), translation systems (Thoppilan et al., 2022), or Python interpreters (Gao et al., 2023). [...] Early work approached decomposition with unsupervised or weakly supervised models (Perez et al., 2020; Khot et al., 2022), and more recent research has explored prompting techniques for stepby-step reasoning, including Chain-of-Thought (Wei et al., 2022), Least-to-Most (Zhou et al., 2022), ReAct (Yao et al., 2022), Pearl (Sun et al., 2023), Forestof-Thought (Bi et al., 2024), and rStar-Math(Guan et al., 2025). While these methods significantly improve LLMs’ single-model reasoning capabilities, they primarily rely on the latent capacity of an LLM without external validation or targeted tool usage. [...] B.1.1 General Domain Benchmarks AlgoPuzzleVQA (Ghosal et al., 2024) is a collection of geometric puzzles that require visual perception, language understanding, and complex algorithmic reasoning—tasks that are challenging for base VLMs.

> Prompting models to think out loud improves their capabilities while also increasing the proportion of relevant computation that happens in natural language. [...] This offers a unique opportunity for AI safety: chain of thought monitoring. A CoT monitor is an automated system that reads the CoT of a reasoning model and other relevant information and flags suspicious or potentially harmful interactions. [...] Overall, this ensures that for tasks requiring a sufficient amount of serial reasoning, there exists information in the chain of thought that the AI system uses as part of its reasoning.

## 22. ragas-45

**Question:** What judge model name is used for LLM-based process assessment in the Harness-Bench protocol, and which model is used as the Meta-agent in the SOPBench experiments?

**Reference answer:** In the Harness-Bench protocol, claude-sonnet-4.6 is used as a fixed external judge for LLM-based process assessment. In the SOPBench experiments, the Meta-agent is Claude Sonnet 4 (specifically using BUILD/ANALYZE/UPDATE capabilities).

Keep: yes

Papers: 050 - ABSTRAL Automatic Design of Multi-Agent Systems Through Iterative Refinement and Topology Optimization and 146 - Harness-Bench Measuring Harness Effects across Models in Realistic Agent Workflows

> Factor Treatment in Harness-Bench Task prompt and fixtures Fixed for each task Initial sandbox state Fixed for each task Budget, timeout, evaluator Fixed for each task Model backend Varied in the factorial matrix Harness configuration Varied in the factorial matrix Prompting and action format Native to each harness Tool interface and state policy Native to each harness Retry and recovery behavior Native to each harness Permissions and tools Minimal required set enabled Table 1: Controlled and varying factors in the main evaluation. [...] 4 Experiments We evaluate Harness-Bench as a diagnostic protocol for model–harness configurations. [...] For LLM-based process assessment, we use claude-sonnet-4.6 as a fixed external judge across all trajectories. [...] Under the fixed Harness-Bench protocol, this gap indicates substantial configuration-level variation across model–harness pairings.

> 4 Experiments 4.1 Setup Benchmarks. [...] Meta-agent: Claude Sonnet 4 (BUILD/ANALYZE/UPDATE only). [...] 2025): GPT-4o-mini 33.58%, GPT-4o 58.96%, Claude-3.7-Sonnet 65.67%, GPT-4.1 69.40%, o4-mini-high 76.87%. [...] GPT-4o∗ Topology Search cost Published baselines (FC mode, cited): GPT-4o-mini∗ 33.58% −25.38 single — GPT-4o∗ 58.96% — single — Claude-3.7-Sonnet∗ 65.67% +6.71 single — GPT-4.1∗ 69.40% +10.44 single — o4-mini-high∗ 76.87% +17.91 single — Our experiments (same eval protocol, GPT-4o backbone): GPT-4o single-agent (ours) 50% (val) −8.96 single, 1 agent 18K tokens ABSTRAL inner-only (O1) 55% (val) −3.96 hierarchical, 5 agents 54K tokens ABSTRAL full (val) 70% +11.04 ensemble, 6 agents 154K tokens A

## 23. ragas-46

**Question:** Hey, I'm kinda new to this AI stuff... I was wonderin, when should I actually try to build an LLM agent instead of just usin regular code? And if I do use them in a group, like in that LatentMAS thing, how do the agents pass their 'latent thoughts' to each other without just usin regular text?

**Reference answer:** You should consider building an LLM agent when you face workflows that traditional deterministic and rule-based approaches fall short, particularly those involving complex decision-making (like refund approvals), difficult-to-maintain rules (like vendor security reviews), or a heavy reliance on unstructured data (like processing insurance claims). In a multi-agent system like LatentMAS, instead of using natural language outputs, agents communicate through a 'latent working memory' transfer mechanism. This involves extracting the KV-caches from all L transformer layers of a preceding agent (A1) and performing layer-wise concatenation to update the KV cache of the successive agent (A2), allowing the new agent to generate latent thoughts conditioned on both the predecessor's working memory and its own internal representations.

Keep: yes

Papers: 180 - Latent Collaboration in Multi-Agent Systems and 033 - A practical guide to building agents

> Unlike conventional automation, agents are uniquely suited to workflows where traditional  deterministic and rule-based approaches fall short. [...] As you evaluate where agents can add value, prioritize workflows that have previously resisted  automation, especially where traditional methods encounter friction: 01 Complex  decision-making:  Workflows involving nuanced judgment, exceptions, or  context-sensitive decisions, for example refund approval  in customer service workflows. 02 Difficult-to-maintain  rules: Systems that have become unwieldy due to extensive and  intricate rulesets, making updates costly or error-prone,  for example performing vendor security reviews. 03 Heavy reliance on  unstructured data: Scenarios that involve interpreting natural language,  extracting meaning from documents, or interacting with  users conversationally, for example processing a home  insurance claim.

> Latent Collaboration in Multi-Agent Systems … … Latent Working Memory of 𝑨𝑨𝟏𝟏…Layer 1 Layer N … … Token Embedding Layer 𝑥𝑥1 𝑥𝑥2 𝑥𝑥𝑡𝑡 Input Sequence Latent Thoughts of 𝑨𝑨𝟏𝟏 (Last-Layer Hidden States) Compute 𝑄𝑄, 𝐾𝐾, 𝑉𝑉 via 𝑊𝑊𝑄𝑄, 𝑊𝑊𝐾𝐾, 𝑊𝑊𝑉𝑉 𝒎𝒎 latent steps 𝑒𝑒1 𝑒𝑒2 𝑒𝑒𝑡𝑡 𝑒𝑒𝑡𝑡+1 𝑒𝑒𝑡𝑡+2 𝑒𝑒𝑡𝑡+𝑚𝑚 ℎt 𝑁𝑁x ℎ𝑡𝑡+1 ℎ𝑡𝑡+2 ℎ𝑡𝑡+𝑚𝑚Agent 𝑨𝑨𝟏𝟏 ℎ𝑡𝑡 ℎ𝑡𝑡+1 ℎ𝑡𝑡+𝑚𝑚−1 Input-Output Alignment Agent 𝑨𝑨𝟐𝟐 … Compute 𝑄𝑄, 𝐾𝐾, 𝑉𝑉 KV of 𝐴𝐴2 … … KV of 𝐴𝐴1 (input + latent)  𝑁𝑁x … … … … …… Condition Generated on  Both 𝐴𝐴1 and 𝐴𝐴2  C [...] To enable end-to-end system-wide latent collaboration, each LLM agent in LatentMAS first performs reasoning in latent space by generating latent thoughts from last-layer hidden states (Section 3.1), and then communicates its internal reasoning to subsequent agents via layer-wise transfer through shared latent working memory (Section 3.2). alignment process, followed by a formal derivation of Wa). [...] After completing these steps, we extract the KV-caches from all L transformer layers of A1 once and collect the latent working memory of A1 as: MA1 = {( K (l) A1 ,cache, V (l) A1 ,cache ) ⏐⏐⏐ l = 1, 2, . . . , L } , with K (l) A1 ,cache = [K (l) A1 ,1, . . . , K (l) A1 ,t+m], and V (l) A1 ,cache = [V (l) A1 ,1, . . . , V (l) A1 ,t+m]. [...] In both latent and text-based reasoning, the outputs of an agent when receiving latent working memory from preceding agents are equivalent to those obtained when directly inputting the preceding agents’ outputs.

## 24. ragas-47

**Question:** How does the Chain-of-Thought (CoT) prompting technique help with complex reasoning, and how does it differ from the approach used by OctoTools for multi-step problems?

**Reference answer:** Chain-of-Thought (CoT) prompting facilitates coherent and step-by-step reasoning processes by guiding LLMs through a logical reasoning chain, which helps in eliciting more structured and thoughtful responses. In contrast, while CoT primarily relies on the latent capacity of an LLM without external validation, OctoTools systematically combines multi-step decomposition via an iterative planner with specialized tools (encapsulated by tool cards) and an executor for reliable, context-aware function calling, allowing for the checking of intermediate steps with external modules.

Keep: yes

Papers: 066 - OctoTools An Agentic Framework with Extensible Tools for Complex Reasoning and 016 - A Systematic Survey of Prompt Engineering in Large Language Models Techniques and Applications

> In contrast, OctoTools is a training-free framework that bypasses these complexities by integrating diverse tools through standardized tool cards and a deterministic plannerexecutor paradigm, offering a more extensible and modular approach. [...] Early work approached decomposition with unsupervised or weakly supervised models (Perez et al., 2020; Khot et al., 2022), and more recent research has explored prompting techniques for stepby-step reasoning, including Chain-of-Thought (Wei et al., 2022), Least-to-Most (Zhou et al., 2022), ReAct (Yao et al., 2022), Pearl (Sun et al., 2023), Forestof-Thought (Bi et al., 2024), and rStar-Math(Guan et al., 2025). While these methods significantly improve LLMs’ single-model reasoning capabilities, they primarily rely on the latent capacity of an LLM without external validation or targeted tool usage. In contrast, OctoTools systematically combines multi-step decomposition (via an iterative planner) with specialized tools (encapsulated by tool cards) and an executor for reliable, context-aware function calling.

> 2.2 Reasoning and Logic Chain-of-Thought (CoT) Prompting LLMs often stumble in the face of complex reasoning, limiting their potential. Aiming to bridge this gap, Wei et al. [2022] introduced Chain-of-Thought (CoT) prompting as a technique to prompt LLMs in a way that facilitates coherent and step-by-step reasoning processes. The primary contribution lies in the proposal and exploration of CoT prompting, demonstrating its effectiveness in eliciting more structured and thoughtful responses from LLMs compared to traditional prompts. Through a series of experiments, the authors showcase the distinctive qualities of CoT prompting, emphasizing its ability to guide LLMs through a logical reasoning chain.

## 25. ragas-48

**Question:** Based on the research regarding SciToolAgent performance, how does it compare to other agents like ChemCrow, and what specific capabilities does the SciToolAgent-Chem suite provide for drug design support?

**Reference answer:** In terms of performance, SciToolAgent outperforms other agents, including ChemCrow, across all evaluated metrics and levels on SciToolEval. Specifically, when solving multi-tool problems (Level-2), SciToolAgent demonstrates a significant advantage, outperforming ReAct and Reflexion by approximately 20% and 10% respectively in final answer accuracy, and it achieves an absolute gain of 10–12% compared to ReAct-based agents like ChemCrow. Regarding its specific applications, SciToolAgent-Chem is a unified cheminformatics suite that provides end-to-end drug design support by interconverting SMILES/InChI/CAS/SELFIES, computing descriptors and fingerprints, predicting reactions and retrosynthesis, scoring similarity, identifying functional groups, flagging safety hazards, and clustering or classifying molecules with MLP/AdaBoost/RF.

Keep: yes

Papers: 101 - SciToolAgent A Knowledge Graph-Driven Scientific Agent for Multi-Tool Integration and 106 - SCP Accelerating Discovery with a Global Web of Autonomous Scientific Agents

> Baselines: We compare SciToolAgent’s performance against two state-of-the-art LLM-based tool agents including ReAct [21], Reflexion [25], CACTUS [12], and ChemCrow [11]. [...] 2a-c show the performance of five GPT-4o-based agents (ReAct, Reflexion, ChemCrow, CACTUS, and SciToolAgent) across different levels on SciToolEval. [...] SciToolAgent demonstrates a more significant advantage in solving multi-tool problems, outperforming ReAct and Reflexion by approximately 20% and 10%, respectively, in terms of final answer accuracy. Compared to ReAct-based agents ChemCrow and CACTUS, SciToolAgent also achieves an absolute gain of 10–12% on both levels.

> ent builds a suite of over 100 cross-domain scientific tools and deploys InternAgent-DeepResearch, an RL-tuned agent that decomposes complex tasks into dependent subtasks, explores them in parallel and self-optimizes to produce rigorous, fully referenced research reports. https: //scp.intern-ai. org.cn/api/v1/mcp/ 28/InternAgent 110 SciToolAgent-Bio Biology SciToolAgent-Bio is a one-stop toolkit covering proteomics and genomics: it computes protein properties, optimizes codons, predicts folds, a ligns sequences, detects signal peptides, designs peptide libraries, maps cleavage sites, labels antibody CDRs, scores solubility and forecasts drug-target interactions. https://scp. intern-ai.org.cn/ api/v1/mcp/29/ SciToolAgent-Bio 57 SciToolAgent-Mat Mechanics and Materials Science SciToolAgent-Mat is a materials-science toolkit that parses MOF lattices and topologies, mines Materials Project for bandgaps, elastic and dielectric data, evaluates battery voltage, capacity and cycling life, and c omputes thermodynamics, vibration, adsorption and stability in one systematic workflow. https://scp. intern-ai.org.cn/ api/v1/mcp/30/ SciToolAgent-Mat 8 SciToolAgentChem Chemistry SciToolAgent-Chem is a unified cheminformatics suite that interconverts SMILES/InChI/CAS/SELFIES, computes descriptors and fingerprints, predicts reactions and retrosynthesis, scores similarity, identifies functional groups, flags safety hazards, and clusters or classifies molecules with MLP/AdaBoost/RF for end-to-end drug design support. https://scp. intern-ai.org.cn/ api/v1/mcp/31/ SciToolAgent-Chem 169 21 SCP-Workflow Information Science and Computing Technology SCP Workflow is the intelligent coordination hub that exposes a unified, extensible interface to discover, filter and compose any SCP tool on demand, evolving toward adaptive orchestration of wet-lab protocols. https: //scp.intern-ai. org.cn/api/v1/mcp/ 32/SCP-Workflow 2 B Example code The following code demonstrates how to connect to SCP servers a

## 26. ragas-50

**Question:** As an AI engineer looking to improve the reliability of mathematical reasoning in LLM agents, how can the integration of Lean be utilized within an automated validation framework to address the inherent challenges of LLM hallucinations and the probabilistic nature of these models?

**Reference answer:** To address the challenges of the probabilistic nature of LLMs and the problem of hallucinations, automated LLM agents can leverage formal systems for validation. Specifically, a promising direction involves translating generated hypotheses and answers into formal languages such as Lean. In this process, an LLM first generates multiple answers, which are then translated into the Lean language and verified using the Lean compiler to select the correct responses. These filtered answers can then be aggregated by the LLM to reach a final answer, thereby increasing the likelihood of obtaining reliable results through a hypothesis-validation loop.

Keep: yes

Papers: 105 - Exploring the role of large language models in the scientiﬁc method from hypothesis to discovery and 057 - HERMES Towards Efficient and Verifiable Mathematical Reasoning in LLMs

> HERMES: Towards Efficient and Verifiable Mathematical Reasoning in LLMs Impact Statement This paper introduces a hybrid agent designed to bridge the gap between informal and formal mathematics. The research relies exclusively on publicly available mathematical data and does not involve human subjects or sensitive personal information; as such, it poses no privacy or fairness concerns. By integrating Lean into informal mathematics via tool-based agent, this work aims to enhance automated theorem proving. [...] Herald: A natural language annotated lean 4 dataset.

> One direct application is using LLMs as optimisers: by iteratively providing historical solutions and scores, LLMs can propose new solutions and ultimately achieve superior performance120.Inboththe hypothesis-validation loop and in experimental trials, failed cases constitute valuable feedback. [...] Experiments show that repeatedly verifying the results from LLMs’ observations and proposed hypotheses increases the likelihood of obtaining reliable results129,130. A promising direction is leveraging formal systems to validate results and hypotheses by translating generated hypotheses and answers into formal languages, such as LEAN or Prover9131,132. [...] These answers are then translated into the LEAN language and veriﬁed using the LEAN compiler to choose the correct responses.

## 27. ragas-53

**Question:** does Claude 3.7 Sonnet get more FC1 and FC2 failures than GPT-4o when using MetaGPT, and what does ReasoningBank do to the number of steps?

**Reference answer:** In the MetaGPT framework, Claude 3.7 Sonnet exhibits substantially more failures in FC1 (System Design Issues) and FC2 (Inter-Agent Misalignment) compared to GPT-4o. Regarding Reasoning Bank, it consistently reduces the number of steps across all domains compared to the baseline, with a particularly pronounced reduction in successful cases, reaching up to 2.1 fewer steps (a 26.9% relative reduction) than failed ones.

Keep: yes

Papers: 056 - ReasoningBank Scaling Agent Self-Evolving with Reasoning Memory and 062 - Why Do Multi-Agent LLM Systems Fail

> System DesignIssues Inter-Agent Misalignment Task Verification System Design Issues Inter-Agent Misalignment Task Verification 1 0.32 0.17 0.32 1 0.28 0.17 0.28 1 1.00 0.75 0.50 0.25 0.00 0.25 0.50 0.75 1.00 Figure 6: MAS failure modes correlation matrix 1.1 1.2 1.3 1.4 1.5 2.1 2.2 2.3 2.4 2.5 2.6 3.1 3.2 3.3 1.11.21.31.41.52.12.22.32.42.52.63.13.23.3 1 0.18 -0.086 0.17 0.081 0.11 0.24 0.32 0.09 0.1 0.43 0.15 0.21 0.091 0.18 1 0.12 0.23 0.1 0.29 0.085 0.14 0.35 -0.0083 0.15 0.22 -0.059 0.15 -0.0 [...] MetaGPT is used for both cases with GPT-4o and Claude-3.7-Sonnet on two comparative cases. [...] Our findings indicate that GPT-4o exhibits substantially fewer failures in FC1 (System Design Issues, e.g., disobeying task or role specifications) and FC2 (Inter-Agent Misalignment, e.g., issues in coordination or communication) compared to Claude 3.7 Sonnet. [...] We observe distinct failure profiles: MetaGPT demonstrates significantly fewer failures in FC1 (System Design Issues) and FC2 (Inter-Agent Misalignment) compared to ChatDev.

> Re as on i ng Ban k: Scaling Agent Self-Evolving with Reasoning Memory find that Re as on i ng Ban k consistently reduces the number of steps across all domains compared to the baseline. More importantly, the reduction is particularly pronounced on successful cases, reaching up to 2.1 fewer steps (a 26.9% relative reduction) than on failed ones. This indicates that Re as on i ng Ban k primarily helps the agent reach solutions with fewer interactions by strengthening its ability to follow effective reasoning paths rather than simply truncating failed trajectories, which highlight the role of memory in guiding purposeful decision-making and improving efficiency in practice. [...] Conclusion We introduce Re as on i ng Ban k, a memory framework that distills strategy-level reasoning signals from both successes and failures and integrates them into test-time scaling (M aT T S).

## 28. ragas-54

**Question:** In the context of LLM Agents, what is the specific role of the EXECUTOR within the PLAN-AND-ACT framework, and how does the AgentHeLLM taxonomy suggest that attacks on a primary user's assets can create cascading harms for other perspectives?

**Reference answer:** Within the PLAN-AND-ACT framework, the EXECUTOR is an LLM Agent that receives a plan from the PLANNER and runs it in the environment, taking responsibility for calling tools, retrieving data, or making necessary environmental changes (such as translating a navigation step into a click action on HTML). Regarding the AgentHeLLM taxonomy, attacks on the primary user can create cascading harms that affect other perspectives; for example, an attack causing driver distraction may result in collisions affecting pedestrians (Environmental Spillover), privacy breaches may propagate to the driver's contact network (Digital/Trust Network), and reputational damage from agent misbehavior directly impacts the OEM (System Owner/Provider).

Keep: yes

Papers: 036 - Plan-and-Act Improving Planning of Agents for Long-Horizon Tasks and 163 - Agent2Agent Threats in Safety-Critical LLM Assistants A Human-Centric Taxonomy

> EXECUTOR The EXECUTOR is an LLM Agent that takes the plan from the PLANNER (Section 3.1) and runs it in the environment. It is responsible for calling tools, retrieving data, or making changes in the environment required by the plan. For example, in the web task shown in Figure 2, once the PLANNER generates a plan for the query Follow the top contributor of this GitHub project, the EXECUTOR only needs to translate the step Navigate to the “Contributors” section into a click action on the HTML. [...] This approach aligns with our architectural philosophy where the PLANNER serves as the “control room” for reasoning and decision-making, while the EXECUTOR focuses solely on translating plans into environment-specific actions.

> This “victim modeling” approach identifies four primary perspectives: the Primary User(s) (driver, passengers), the Digital/Trust Network (entities accessible via the user’s identity), Environmental Spillover (other road users, infrastructure), and the System Owner/Provider (OEM, service providers). [...] A critical insight is that attacks on the primary user create cascading harms affecting other perspectives. An attack causing driver distraction may result in collisions affecting pedestrians (Environmental Spillover). [...] Reputational damage from agent misbehavior directly impacts the OEM (System Owner/Provider).

## 29. ragas-56

**Question:** In the context of an LLM agent system, what is the functional difference between the EXECUTOR in the PLAN-AND-ACT framework and the agents within the LatentMAS framework regarding how they handle reasoning and information transfer?

**Reference answer:** In the PLAN-AND-ACT framework, the EXECUTOR is an LLM Agent that focuses solely on translating plans into environment-specific actions, such as calling tools or clicking HTML elements, while the PLANNER handles the reasoning and task decomposition. In contrast, within the LatentMAS framework, agents perform reasoning in a latent space by generating latent thoughts from last-layer hidden states. Furthermore, while PLAN-AND-ACT utilizes a PLANNER to update plans via dynamic replanning, LatentMAS enables agents to communicate their internal reasoning through a latent working memory transfer mechanism that involves layer-wise concatenation of KV-caches to ensure lossless information preservation.

Keep: yes

Papers: 180 - Latent Collaboration in Multi-Agent Systems and 036 - Plan-and-Act Improving Planning of Agents for Long-Horizon Tasks

> EXECUTOR The EXECUTOR is an LLM Agent that takes the plan from the PLANNER (Section 3.1) and runs it in the environment. [...] For example, in the web task shown in Figure 2, once the PLANNER generates a plan for the query Follow the top contributor of this GitHub project, the EXECUTOR only needs to translate the step Navigate to the “Contributors” section into a click action on the HTML. [...] To address this limitation, we introduce dynamic replanning, where the PLANNER updates the plan after each EXECUTOR step rather than relying solely on the initial plan. [...] This approach aligns with our architectural philosophy where the PLANNER serves as the “control room” for reasoning and decision-making, while the EXECUTOR focuses solely on translating plans into environment-specific actions.

> Latent Collaboration in Multi-Agent Systems … … Latent Working Memory of 𝑨𝑨𝟏𝟏…Layer 1 Layer N … … Token Embedding Layer 𝑥𝑥1 𝑥𝑥2 𝑥𝑥𝑡𝑡 Input Sequence Latent Thoughts of 𝑨𝑨𝟏𝟏 (Last-Layer Hidden States) Compute 𝑄𝑄, 𝐾𝐾, 𝑉𝑉 via 𝑊𝑊𝑄𝑄, 𝑊𝑊𝐾𝐾, 𝑊𝑊𝑉𝑉 𝒎𝒎 latent steps 𝑒𝑒1 𝑒𝑒2 𝑒𝑒𝑡𝑡 𝑒𝑒𝑡𝑡+1 𝑒𝑒𝑡𝑡+2 𝑒𝑒𝑡𝑡+𝑚𝑚 ℎt 𝑁𝑁x ℎ𝑡𝑡+1 ℎ𝑡𝑡+2 ℎ𝑡𝑡+𝑚𝑚Agent 𝑨𝑨𝟏𝟏 ℎ𝑡𝑡 ℎ𝑡𝑡+1 ℎ𝑡𝑡+𝑚𝑚−1 Input-Output Alignment Agent 𝑨𝑨𝟐𝟐 … Compute 𝑄𝑄, 𝐾𝐾, 𝑉𝑉 KV of 𝐴𝐴2 … … KV of 𝐴𝐴1 (input + latent)  𝑁𝑁x … … … … …… Condition Generated on  Both 𝐴𝐴1 and 𝐴𝐴2  C [...] To enable end-to-end system-wide latent collaboration, each LLM agent in LatentMAS first performs reasoning in latent space by generating latent thoughts from last-layer hidden states (Section 3.1), and then communicates its internal reasoning to subsequent agents via layer-wise transfer through shared latent working memory (Section 3.2). alignment process, followed by a formal derivation of Wa). [...] However, since each agent in LatentMAS performs hidden-state generation without explicit text outputs, we design a new latent working memory transfer mechanism to ensure lossless information preservation and exchange. [...] Unlike direct cache-sharing methods that exchange information mainly on prefilled input context across models, the collection of layer-wise caches in MA1 encapsulates both the initial input context and the newly generated latent thoughts of agent A1.

## 30. ragas-60

**Question:** I am lookin for some comparason data for my new RAG system. Can u tell me how the Claude 4.5 Opus model performs when using the CCA scaffold compared to Anthropic's own scaffold on the SWE-Bench-Pro benchmark? Also, I heard sumthing about Claude Opus 4.6 achieveing 76.4% accuracy on TerminalBench-2, was that usin the Meta-Harness framework?

**Reference answer:** On the SWE-Bench-Pro public split, the Claude 4.5 Opus model achieves a Resolve Rate (Pass@1) of 54.3% when using the CCA scaffold, which is higher than the 52.0% reported by Anthropic using their proprietary scaffold. Additionally, the Meta-Harness framework achieved 76.4% accuracy on TerminalBench-2 using Claude Opus 4.6, surpassing the hand-engineered Terminus-KIRA system.

Keep: yes

Papers: 123 - Confucius Code Agent An Open-sourced AI Software Engineer at Industrial Scale and 043 - Agent Harness for Large Language Model Agents

> 3.2 Main Results on SWE-Bench-Pro Backbone Model Scaffold Resolve Rate (Pass@1) Claude 4 Sonnet SWE-Agent (Yang et al., 2024) 42.7 CCA 45.5 Claude 4.5 Sonnet SWE-Agent 43.6 Live-SWE-Agent (Xia et al., 2025) 45.8 CCA 52.7 Claude 4.5 Opus Anthropic* 52.0 CCA 54.3 GPT-5.2 OpenAI* 56.0 CCA 59.0 Table 1 SWE-Bench-Pro public split comparison across scaffolds and backbone models. [...] (* Anthropic’s proprietary scaffold, from Claude Opus 4.5 system card; * OpenAI’s proprietary scaffold, from GPT-5.2 report.) Table 1 summarizes our main results on the SWE-Bench-Pro public split. [...] With Claude 1https://scale.com/leaderboard/swe_bench_pro_public 7 Backbone Model Context Management Tool Use Resolve Rate (Pass@1) Claude 4 Sonnet No advanced 42.0 Yes advanced 48.6 Claude 4.5 Sonnet No simple 44.0 No advanced 51.0 Yes advanced 51.6 Table 2 Ablation on context management (hierarchichal working memory & context compression) and tool-use sophistication. [...] More broadly, these results underscore the central role of scaffolding: even a weaker model equipped with a strong agent scaffold (Claude 4.5 Sonnet + CCA at 52.7%) can outperform a stronger model (Claude 4.5 Opus + Anthropic’s proprietary scaffold at 52.0%).

> Across five models and three domains, Meta-Harness discovered harnesses that outperform hand-engineered baselines: on TerminalBench2, Meta-Harness achieved 76.4% accuracy with Claude Opus 4.6 (surpassing the hand-engineered Terminus-KIRA system at 74.7%), and on IMO-level mathematics, a single discovered harness improved performance by +4.7 percentage points across five held-out models without model changes. On text classification tasks, Meta-Harness’s discovered harness achieved +7.7 percentage points over prior context management approaches while using 4× fewer tokens. [...] Third, Meta-Harness suggests a novel evaluation methodology: rather than evaluating harnesses against fixed benchmarks, evaluate harnesses by their capacity to guide automated search toward improved agent performance. [...] This automated search over the harness design space achieved 76.4% on TerminalBench-2, surpassing hand-engineered approaches.
