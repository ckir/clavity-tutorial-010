# Design consult: what replaces the withdrawn length values (repository E:\C#\word-plugin, branch stage2-length-probe)

REVIEW-ONLY. Do not edit, create, move, or delete any file. Do not run mutating commands. Respond
with analysis only. The one exception: write your full analysis to
`.clavity/scratch/length-limit-first/analysis.md`. You may decline or say you need more. Do not run
the translation model and do not download anything.

## Goal and success criterion

Goal: choose the rule the engine follows so that a translation that is cut short never reaches the
user as if it were complete, using only what has been measured.
Success criterion: a rule that a plan author can implement and test with the data already on disk,
stated with the cases it does not cover. You have full latitude on the rule.

## Facts (open the files; do not rely on this summary)

- Measurement and findings: `docs/superpowers/build-tests/2026-12-21-stage2-length-probe.md`.
- Raw rows (source, output, reference, token counts, score):
  `docs/superpowers/build-tests/2026-12-21-stage2-probe.jsonl`.
- Specification section 8 as it now stands (starting values withdrawn, decision open), and sections
  5.4, 7.3, 10 and 12 for failure reasons, what the pane shows, tests and time limits:
  `docs/superpowers/specs/2026-12-21-word-translator-design.md`.
- Time: about 30 s for a 60-token sentence on the floor machine; the limits of section 12 are 110 s
  for 5 paragraphs and 25 s for one sentence from clicking Start.
- The user already sees every translation beside its source before anything is replaced.

## The fork (options stated evenly; none is preferred here)

A. Limit on the output: a translation whose output reaches N tokens is not shown as complete.
   What then happens to that segment is part of the option: reported as failed, or the source is
   split at clause punctuation and the pieces translated, or shown with a warning.
B. Limit on the source, one number for all pairs, low enough for the pair that grows most.
C. Limit on the source per target language (or per pair), from measured growth.
D. A and a source limit together.
E. Something else.

Separately: what to do about the unknown-word mark in an output, and what, if anything, the
specification should say about a clause missing from a normal-looking output, which nothing
measured detects.

## Seats (answer under each heading, in its own voice; "no new findings" if nothing)

- Axiom Breaker: what each option assumes that the rows do not show.
- Mechanism Gamer: for each option, a translation in the raw rows (name its id) that the rule would
  pass although it is cut, or fail although it is complete.
- Cascade Analyst: what each option does to the pane, the time limits and the splitter.
- Literal Implementer: what a plan author would still have to guess under each option.

Seats consciously dropped: State Corruptor, Boundary Smuggler, Protocol Pedant, Resource Vampire,
Blindspot Auditor, Dependency Cynic, Activation Auditor.

## Open questions (answer each in your own words)

1. Which rule would you choose, with which numbers, and which rows of the raw file decide the
   numbers? What result would change your mind?
2. Is there a rule none of A to E names?
3. Is the token count of the output the right signal at all, given the Japanese output cut at 178
   tokens after a full stop (`ladder/B/9/en-ja`)?
4. What in the findings file do you read differently from the way it is written? If you cannot
   explain why the output stops near 200 tokens, say so plainly.

## Reply contract

Keep your chat reply to at most 6000 characters. Write the complete analysis (every seat's prose, every
finding in full) to the reply file named in this brief - writing that one file is the only exception to
"do not create any file" - and let the chat reply carry only a one-line summary per seat, then the report
blocks this contract requires, then the echo, then the terminal token. In the ordering above, "your report"
means that compact chat summary, not the full analysis. If the required blocks cannot fit in 6000 characters,
shorten each `detail` and drop the seat lines first: the cap never displaces a required block, the echo or the
terminal token. If the driver also asks you to copy your reply verbatim into its own reply file, that file holds
this compact chat reply; the analysis file is a separate one.

In the chat reply give your rule in at most eight lines, the rows that decide its numbers, what it
does not cover, and the answers to the four questions. Mark any statement that comes from knowledge
of this model family rather than from the files as UNVERIFIED.

Immediately before your terminal verdict, quote verbatim the last line of
`.clavity/seams/length-limit-first.md` that carries at least 8 letters or digits. Quote it exactly.

End with exactly one of `[VERDICT: ALIGNED]`, `[VERDICT: REJECTED - <reason>]` or
`[VERDICT: NEGOTIATE - <one line>]`; no position of mine is stated here, so use ALIGNED if you
could answer and NEGOTIATE if you think the question itself is wrong.

Put nothing after the terminal token. It must be the LAST thing in your reply - no summary, no
"standing by for your feedback", no offer of next steps. Every REQUIRED block comes immediately
BEFORE it, in this order: your report, then any `[VERIFIED: ...]` block, then any closing
disclosures, then the token.
