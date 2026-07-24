# Local LLM Learning Lab

A hands-on journey building a local LLM from scratch — from tokenizer to served API — to develop deep technical intuition for AI product and strategy decisions.

## What This Is

This project documents a 5-phase curriculum for senior AI product leaders who need genuine technical depth, not surface-level familiarity. Every phase produces a working artifact and a transferable strategic insight.

---

## Phases

### Phase 1 — Tokenization
**What:** Implemented BPE tokenization using tiktoken on financial text.

**Key insight:** Vocabulary size (65 chars vs GPT-4s 100K tokens) directly drives model cost, multilingual capability, and prompt pricing. Token count is not word count.

---

### Phase 2 — Build a Baby GPT (nanoGPT)
**What:** Trained a 10.65M parameter character-level transformer on Shakespeare.

**Architecture:**
- 6 layers, 6 attention heads, 384 embedding dimensions
- 256 character context window
- Trained to loss 1.39 on CPU (MacBook Air M-series)

**Key insight:** Loss of ~1.4 = generalizing. Loss of ~0.4 = memorizing. GPT-4 has 120 layers, 96 heads, 12,288 embedding dims — every multiplier compounds cost.

**Sample output:**
YORK: Look another, my lord.
WARWICK: Name, as should not I roubt, I will not live I
This, and she friendyst in all a degreat;

---

### Phase 3 — Domain Corpus Training
**What:** Extracted 29,572 chunks from CRIAs ChromaDB vector store, cleaned to 14,014 high-quality credit rating chunks (1.38M words), and trained nanoGPT on financial text.

**Pipeline:** ChromaDB → extract_chroma.py → clean_corpus_v4.py → prepare.py → train.py

**Key insight:** Data quality beats data quantity. Legal boilerplate dominated the raw corpus and produced hallucinated output. Filtering to rating action language fixed generation quality.

---

### Phase 4 — LoRA Fine-Tuning
**What:** Fine-tuned GPT-2 (124M parameters) on the DBRS corpus using Low-Rank Adaptation (LoRA).

**Config:**
- Base model: gpt2
- LoRA rank: r=8, alpha: 16
- Target modules: c_attn (attention layers)
- Trainable parameters: ~300K (0.3% of total)
- Training time: 27 minutes on CPU

**Key insight:** LoRA adds tiny adapter matrices on top of frozen pretrained weights. Starting loss was 1.93 vs nanoGPTs 4.5 — because GPT-2 already knows English. Fine-tuning beats retraining in 99% of production use cases.

---

### Phase 5 — Local Serving via Ollama + FastAPI
**What:** Served Phi-3 (2.2B parameters) locally via Ollama and wrapped it in a FastAPI endpoint for credit rating rationale generation.

**Sample API call:**
curl -X POST http://localhost:8000/generate-rationale -H "Content-Type: application/json" -d '{"issuer": "CoreWeave", "rating": "BBB", "trend": "Stable"}'

**Sample output:**
issuer: CoreWeave, rating: BBB, trend: Stable
rationale: CoreWeave is considered having good credit quality with only a marginal risk of defaulting on its obligations. Stable outlook, able to meet debt service requirements.

**Key insight:** Quantization reduces a 5.5GB model to 2.2GB with minimal quality loss. Latency, throughput, and quantization are the three levers that determine your inference cost model.

---

## Frontier Model Comparison

| Model | Parameters | Context Window | Output Price/1M |
|---|---|---|---|
| This project (nanoGPT) | 10.65M | 256 chars | $0 (local) |
| GPT-4o | ~1.7T est. | 128K tokens | $10 |
| GPT-5.5 | undisclosed | 1M tokens | $30 |
| Claude Sonnet 4.6 | undisclosed | 1M tokens | $15 |
| Claude Opus 4.6 | undisclosed | 1M tokens | $25 |
| Gemini 2.5 Pro | undisclosed | 1M tokens | $10 |
| Gemini 3.1 Pro | undisclosed | 2M tokens | $12 |

---

## Strategic Takeaways

| Concept | PM/Strategy Decision |
|---|---|
| Tokenization | Challenge vendor pricing; design cost-efficient prompts |
| Architecture | Evaluate context window, parameter, capability tradeoffs |
| Training dynamics | Own the build vs fine-tune vs RAG decision |
| LoRA fine-tuning | Understand when domain adaptation justifies cost |
| Inference serving | Own the TCO conversation with engineering and finance |

---

## Stack

- Python 3.9, PyTorch, nanoGPT
- HuggingFace Transformers, PEFT
- ChromaDB, BeautifulSoup4
- Ollama (Phi-3), FastAPI, Uvicorn
- MacBook Air (Apple Silicon, M-series), CPU training

---

## Related Projects

- [CRIA — Credit Rating Intelligence Agent](https://github.com/sandeepskumar/credit-rating-intelligence-agent) — Multi-agent LangGraph system monitoring Moody's, S&P, and Fitch
