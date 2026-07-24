# Local LLM Learning Lab

A hands-on journey building a local LLM from scratch — from tokenizer to served API — to develop deep technical intuition for AI product and strategy decisions.

## What This Is

This project documents a 5-phase curriculum for senior AI product leaders who need genuine technical depth, not surface-level familiarity. Every phase produces a working artifact and a transferable strategic insight.

---

## Phases

### Phase 1 — Tokenization
**What:** Implemented BPE tokenization using tiktoken on financial text.

**Key insight:** Vocabulary size (65 chars vs GPT-4's 100K tokens) directly drives model cost, multilingual capability, and prompt pricing. Token count is not word count.

---

### Phase 2 — Build a Baby GPT (nanoGPT)
**What:** Trained a 10.65M parameter character-level transformer on Shakespeare.

**Architecture:**
- 6 layers, 6 attention heads, 384 embedding dimensions
- 256 character context window
- Trained to loss 1.39 on CPU (MacBook Air M-series)

**Key insight:** Loss of ~1.4 = generalizing. Loss of ~0.4 = memorizing. GPT-4 has 120 layers, 96 heads, 12,288 embedding dims — every multiplier compounds cost.

**Sample output:**

