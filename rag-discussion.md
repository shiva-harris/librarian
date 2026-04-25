# RAG Discussion — Building the Librarian

A focused extract of the conversation about building a RAG system over Patina's documentation corpus. The "librarian" was named by a Cowork-Claude instance during prior conversations about the documentation problem.

---

## The Problem

Shiva's Patina project has ~30 documentation files (plus subdirectories of feature-specific docs, tickets, flowcharts, references). The corpus is high-quality but extensive. The four bullets that defined the problem:

- the library was growing
- the documentation was extensive and of very high quality
- some documents are short and digestible but some are serious reads
- if you want to know a specific thing, you have to know what document to look in

This is the canonical failure mode of documentation at scale. Good docs that nobody reads is arguably worse than bad docs, because bad docs at least get replaced, while good-but-unread docs become a kind of monument — everyone points at them, nobody uses them, and the effort that went into them gets quietly wasted.

The specific shape of the failure: it's not a quantity problem, it's an indexing problem. The information is *there*. The barrier is the traversal cost. A reader has to first figure out where the answer lives before they can start reading toward it, and that first step is where most people bail out.

The librarian, well-built, inverts this. Instead of "know the document, find the answer," it becomes "ask the question, get pointed at the answer." The user doesn't need to know the structure of the corpus to get value from it.

## Architecture: RAG

Retrieval-Augmented Generation. The pattern: instead of relying on what the LLM knows from training, you give it access to a specific corpus (the docs) and it retrieves relevant chunks at query time and generates answers grounded in what it found.

Basic shape:
1. Chunk the documents
2. Embed the chunks (vector representations)
3. Store in a vector database
4. At query time, embed the user's question
5. Find nearest chunks by similarity
6. Stuff those into the model's context along with the question
7. Let it generate an answer

Simple in concept, fiddly in execution. The interesting engineering problems are mostly in the details.

## Chunking Strategy

**Decision: chunk by markdown header.**

Markdown gives natural section boundaries for free. Since Patina's docs have clear hierarchical structure, the headers aren't decorative — they're genuinely semantic. H1 is the doc's topic, H2 is a major section, H3 is a specific rule or component. Chunking on those boundaries means each chunk is a semantically coherent unit rather than an arbitrary 512-token window that might cut a rule in half.

### Considerations with header-based chunking:

**Chunk size variance is going to be wild.** Some H3 sections will be two sentences, some will be a page. Pure header-chunking gives retrieval chunks of dramatically different sizes, which affects embedding quality:
- Very short chunks tend to embed poorly because there's not enough signal
- Very long chunks dilute the specificity

Common mitigation: merge tiny sections up into their parent, split giant sections down by sub-headers or paragraphs. End up with a hybrid rather than pure header-based.

**Context leakage is the other thing.** An H3 chunk in isolation often references terms or concepts defined in its parent H2 or in the doc's intro. "BOPIS items must..." doesn't retrieve well if "BOPIS" was defined three sections up.

Common patterns to address this:
- Prepend the breadcrumb (Doc Title > H2 > H3) to each chunk before embedding
- Include a short summary of the parent context
- Retrieve the chunk but display the broader section to the user (the display unit and the retrieval unit can be different)

**Cross-references are a Patina-specific gotcha.** Patina's docs link heavily to each other — BUSINESS-RULES references GLOSSARY, DEV-GUIDE references ARCHITECTURE. A user asking a question might need answers that span docs. Pure semantic similarity might retrieve the best chunk from one doc and miss a better supporting chunk from another. Worth thinking about whether to do graph-style expansion of retrieval based on the cross-references, or just let the model ask follow-ups.

## Metadata Layer

Every chunk should carry:
- Source doc
- Section path (breadcrumb)
- Doc category (engineering / reference / strategy / UX / why-patina)
- Last-updated date

This lets you:
- Filter retrieval by category if needed ("just answer from reference docs, not strategy")
- Surface provenance in the UI
- Handle staleness (more on this below)

## Failure Modes to Handle

### "I don't know" gracefully

A librarian that hallucinates a confident-sounding answer when the docs don't actually cover something is **worse than no librarian**, because it erodes trust in the whole system. Making it say "the docs don't address this, here's what's adjacent" is harder than it sounds but probably the highest-leverage feature.

### Staleness

Product docs age. A librarian that confidently quotes last year's spec is a landmine. Some kind of recency awareness or source-date surfacing matters. The metadata layer (last-updated date per chunk) supports this.

### Citations

For a corpus you wrote yourself with authority, citations matter more than usual because users will want to verify against the canonical doc. Surface citations back to the source doc, not just generate answers.

## Query Interface

Tradeoff: natural language vs structured.
- Natural is nicer for humans, worse for precision
- Structured is the opposite
- Hybrid usually wins but has its own complexity

## Audience Question (the hidden PM question)

Different users want different answers to the same query:
- Internal team looking up their own stuff
- External users looking up your stuff
- New hires trying to onboard

Each is a different product. Worth being explicit about who the primary user is for the first version.

## Open Questions for Implementation

- Embedding model and storage plan: OpenAI embeddings + a vector DB, or something local? (This is where the conversation paused — Shiva indicated he was getting his Claudes mixed up and would continue this thread with Cowork-Claude who has the project context.)

## Why This Project, Specifically

Two things going on:

1. **Solves a real problem.** The corpus volume has reached the point where docs are write-only without an index layer. The librarian is the natural next step after "make the thing" — it's "make the thing usable."

2. **Sponge-driven learning.** RAG as a body of knowledge — chunking, embeddings, vector storage, retrieval strategy, evaluation — is something Shiva hasn't worked with yet. Practical problems with real engineering depth and immediate utility. Building it for the sponge reason, not just the Patina reason.

The librarian gives Shiva a fresh making phase after the after-completion gap that followed the five-week Patina sprint. New problem, new architecture, new design decisions. The feedback loop is fast again.

---

*Continue this thread with the Claude instance that has Patina project context (Cowork-Claude), since the actual implementation decisions need to be informed by the corpus structure and prior architectural choices.*
