# Design consult: how to settle the segment length limit (repository E:\C#\word-plugin, branch stage2-length-probe)

REVIEW-ONLY. Do not edit, create, move, or delete any file. Do not run mutating commands. Respond
with analysis only. The one exception: write your full analysis to
`.clavity/scratch/segment-length-first/analysis.md`. You may decline or say you need more. Do not
download anything and do not run the translation model; this is a design question.

## Goal and success criterion

Goal: before the engine stage is planned, settle (a) the longest segment the splitter may send to
the model as one piece, and (b) what the product does about a translation that ends early.
Success criterion: a measurement plan that can be run on the machine described below in one
working day or less, whose result lets the owner fix a number for (a) and choose a behaviour for
(b), and which could come out against any option below. You have full latitude on method.

## Facts (each is in the repository; open the files rather than trusting this summary)

- Specification: `docs/superpowers/specs/2026-12-21-word-translator-design.md`, section 8 (the
  open item), section 11 (stage 2 row), sections 5.4 and 7.3 (failure reasons, error rows).
- Evidence so far: `docs/superpowers/build-tests/2026-12-21-results.md`, the long-input part of
  build test 1. English to Greek, inputs made by JOINING several sentences: 189, 201 and 230 source
  tokens came back cut off at 215 to 228 output tokens without reaching the decoding limit; 119
  tokens was complete; 113 tokens lost its last two sentences. Single sentences were not tried at
  those lengths.
- Model and runtime: M2M-100 418M, CTranslate2 int8, beam 4, 2 threads. The machine is the floor
  machine: Intel Core i3-2310M, 2 cores, 16 GB. A sentence of about 60 tokens takes about 30 s.
- 36 directions (English to and from 18 languages) translated five benchmark sentences each,
  identically in the Python and native runtimes. Those sentences are short.
- New measurement (2026-12-21, script outside the repository): token length of every single
  sentence of FLORES-200 devtest (1012 per language), in model tokens including the two markers:

      lang   p50  p90  p99  max   >=80 >=100 >=120 >=150
      en      33   48   67   94     3     0     0     0
      ar      42   62   94  109    20     8     0     0
      zh      33   53   76   90     7     0     0     0
      cs      40   58   84  116    15     4     0     0
      nl      38   57   82  109    13     3     0     0
      fr      43   63   89  126    22     6     1     0
      de      41   59   88  115    15     4     0     0
      id      32   48   68   86     4     0     0     0
      it      41   59   87  122    13     5     1     0
      ja      38   57   82  105    12     3     0     0
      ko      39   58   84  119    16     4     0     0
      pl      41   60   84  115    18     4     0     0
      pt      37   54   78  108     8     1     0     0
      ru      39   58   88  107    21     3     0     0
      es      39   58   83  108    13     2     0     0
      sv      36   53   78  105     9     1     0     0
      tr      37   55   81  115    14     1     0     0
      uk      41   61   94  118    18     4     0     0
      el      51   75  110  164    76    16     8     1

  FLORES has a human reference translation for every sentence in every language.
- The product is offline: no external service at run time. Test data may be fetched once for
  measurement if the owner agrees.

## The fork (options stated evenly; none is preferred here)

A. Measure only what the benchmark holds: the longest single FLORES sentences per source language
   (roughly 80 to 125 tokens), in a sample of language pairs, judged against the reference
   (length relative to the reference, final punctuation, chrF). Set the limit at the greatest
   length shown to be complete; longer sentences are split at clause boundaries (section 8).
B. Also obtain longer single sentences (150 to 250 tokens) from another parallel source with
   references, to find where single sentences actually start to fail, and set the limit from that.
C. Do not look for the edge: set a low fixed limit inside the range the 36-direction run already
   covered, and split everything longer at clause boundaries.
D. Something else.

Separately, for a translation that ends early: an exact detector may not exist. Candidates named so
far: output length relative to source length; missing final punctuation; the model's own score;
decoding options of the runtime (minimum length, length or coverage penalties).

## Seats (answer under each heading, in its own voice; "no new findings" if nothing)

- Axiom Breaker: unstated assumptions in the options and in the facts as framed.
- Cascade Analyst: what goes wrong downstream of each option (splitter, preview, speed limits).
- Mechanism Gamer: how each candidate early-end signal could report "complete" on a cut
  translation, or "cut" on a complete one, and how a measurement could look conclusive while
  not being so.
- Dependency Cynic: what each option assumes about the model, the runtime's options and data
  availability that should be checked before relying on it.

Seats consciously dropped: State Corruptor, Boundary Smuggler, Protocol Pedant, Blindspot Auditor,
Literal Implementer, Resource Vampire, Activation Auditor (no document state, trust boundary, wire
contract, operator procedure or trigger is in question here).

## Open questions (answer each in your own words)

1. Which option would you choose, and what result would make you change your mind?
2. Is there an option that neither A, B, C nor the list of early-end candidates names?
3. Is "a maximum token count" even the right kind of limit for this model, or is the thing that
   makes translations end early something else?
4. Which of your statements here are from knowledge of this model family rather than from the
   files? Mark each such claim UNVERIFIED unless you can quote a sentence from a page you opened;
   if you cannot explain the early endings, say so plainly.

## Reply contract

Keep your chat reply to at most 6000 characters. Write the complete analysis (every seat's prose, every
finding in full) to the reply file named in this brief - writing that one file is the only exception to
"do not create any file" - and let the chat reply carry only a one-line summary per seat, then the report
blocks this contract requires, then the echo, then the terminal token. In the ordering above, "your report"
means that compact chat summary, not the full analysis. If the required blocks cannot fit in 6000 characters,
shorten each `detail` and drop the seat lines first: the cap never displaces a required block, the echo or the
terminal token. If the driver also asks you to copy your reply verbatim into its own reply file, that file holds
this compact chat reply; the analysis file is a separate one.

In the chat reply give: your recommended option with its measurement plan in at most ten lines
(pairs, how many sentences, what is recorded, what decides), your recommended handling of
early-ending translations, and the answers to the four questions.

Immediately before your terminal verdict, quote verbatim the last line of
`.clavity/seams/segment-length-first.md` that carries at least 8 letters or digits. Quote it exactly.

End with exactly one of `[VERDICT: ALIGNED]`, `[VERDICT: REJECTED - <reason>]` or
`[VERDICT: NEGOTIATE - <one line>]`; since no position of mine is stated here, use ALIGNED if you
could answer and NEGOTIATE if you think the question itself is wrong.

Put nothing after the terminal token. It must be the LAST thing in your reply - no summary, no
"standing by for your feedback", no offer of next steps. Every REQUIRED block comes immediately
BEFORE it, in this order: your report, then any `[VERIFIED: ...]` block, then any closing
disclosures, then the token.
