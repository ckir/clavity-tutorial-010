# Panel review, round 6: amended specification (repository E:\C#\word-plugin, branch build-tests)

REVIEW-ONLY. Do not edit, create, move, or delete any file. Do not run mutating commands. Respond
with analysis only. The one exception: write your full analysis to
`.clavity/scratch/word-translator-spec-panel/analysis-r6.md`. You may decline or say you need more.

## Artifact and scope

Artifact: `docs/superpowers/specs/2026-12-21-word-translator-design.md`.

The owner approved this specification before two build tests ran. Afterwards it was amended from
the build-test results, and those amendments have not had a panel review. Review ONLY the amended
text and what it touches in the rest of the specification:

    git diff 8b77e74..HEAD -- docs/superpowers/specs/2026-12-21-word-translator-design.md

Rounds 1 to 5 raised 18, 6, 7, 4 and 2 findings; all are folded (e368346, 4502744, 3fd9523,
42fb95f, abeb666; `git diff 42fb95f..abeb666 -- docs/superpowers/specs/`). This round reviews the amended
text as it now stands, with most attention on what abeb666 changed: 6.1 (a separator under a comment or
tracked change is left as it is) and 7.2 (if writing beside a tracked deletion moves other ranges,
reverse-order writing is tried, then the owner decides; no fallback is fixed in advance).

Floor for this round. This document is a specification. The design of a probe (its fixtures beyond
those named, its edit list, its pass thresholds), and plan-level detail of how a stated behaviour is
coded, are below its floor: section 11 says each probe's result is written back into the document
before the stage that depends on it is planned. A finding must show that an amended statement is
wrong, contradicts another, claims more than the evidence, or leaves a plan author unable to tell
WHAT is required or WHO decides. "The probe should also test X" is not a finding unless without X
the stated requirement could be declared met while false.

The evidence the amendments cite is in `docs/superpowers/build-tests/2026-12-21-results.md`; read it
to check that each amended statement says no more than the evidence shows. Assume the rest of the
repository is correct. No global discovery. The build tests' code and results have already been
through a code review; do not re-review them.

## Panel protocol (complete; do not rely on any earlier round)

Stance: relentless adversarial auditor of a specification that a plan will be written from next.
Each seat writes under its own heading, in its own voice, and hunts a defect-class distinct from the
other seats'. A seat that finds nothing new writes exactly "no new findings"; it does not pad.
A finding must touch correctness, safety, contract behaviour or completeness and must cite the
section and line of the specification (and the results file where evidence is concerned). Style and
wording taste do not count.

Seats for this round:

- Axiom Breaker: contradictions the round 5 fold introduced or left.
- Cascade Analyst: failure paths of the behaviour as now stated.
- Activation Auditor (new this round): conditions in the amended text that decide whether
  something happens at all (a refusal, a skip, a disabled control, "while the fallback stands",
  "before stage N is planned"): can any of them never fire, or fire always?
- Boundary Smuggler: only if the round 5 fold of its finding is wrong.

Seats consciously dropped: all others; their findings are folded and listed below.

## Open questions (answer each in your own words)

1. Which amended statement, in your judgement, claims the most beyond its evidence, and which
   amended statement is the weakest foundation for the plan that comes next?
2. Is there a way of resolving any of the items the amendments leave open that the specification
   does not name?
3. Are the amendments asking the right questions of the next probes, or is one of the open items
   framed wrongly?
4. If something cannot be judged from the specification and the results file, say so plainly
   rather than constructing an answer.

## Already folded (do not re-raise; plain facts)

- Section 8 states "nothing may be silently cut" as a requirement not yet met; the early-end check,
  its failure reason, the pane behaviour and Retry are open and owner-decided on measurements.
- 6.2 says every setting except subscript had a value in the probe.
- 7.2: the tracked-deletion checks look at tracked changes, not text; the check before Start obeys
  the 1 s rule; the override refers to step 2 of section 7 and the section 10 row; the 7.3 row
  carries both clauses; tracked insertions and listing cost are listed as not probed.
- 6.1: comment overlap is checked again at Replace; Replace is disabled when nothing can be replaced.
- 6.3a: no fallback is assumed if no language property works; the result goes to the owner.
- Section 11 lists the probes owed before each stage; 7.2 gives the rule that decides between
  per-segment tracking and the stricter rule, and treats ranges moving during Replace separately.
- 6.2 lists the font-name setting per language and cross-script font names as not shown.
- Section 12: 110 s and 25 s from clicking Start (owner decision); 96 s and 8 s for the engine
  alone; section 10 re-measures both; section 13 says the end-to-end figures are unmeasured.
- Section 10 has a clean-machine row and names the five formatting cases.
- 5.4 states line-feed framing and the hello reply's version field, and that the lifetime rule is
  fixed but not the stub's way of meeting it.

Round 2 (plain facts):
- 7.2: the range probe now has a pass bar (range still on its own characters, or its text differs; no overlap) and a fail condition; false invalidation is recorded, not a failure.
- 7.2 / 7.3 / 10: the tracked-deletion check runs at each Start click and refuses the click; Start stays clickable; stages 3 and 4 build the fallback, stage 5 may replace it.
- 6.1: Copy is offered only if a translation finished; zero replaceable segments found after clicking Replace writes nothing and creates no Undo step.
- 10: the Comments row covers a comment added after a segment's translation finished.

Round 3 (plain facts):
- 7.2: the range probe states a requirement (no range on characters other than its own without detection), compares positions, and names two fixtures (repeated sentence; neighbouring segments with nothing between them); the edit list is left to the probe's plan; ranges still moving at Replace after reverse-order writing goes to the owner.
- 7.2 / 9: the tracked-deletion refusal is part of the read after every Start click, at the same point and in the same way as the size refusal of 5.4, under the same slicing rule; Start is not disabled (owner decision); section 9's fallback wording matches.
- 11: the cost of listing tracked changes and comments is probed before stage 3.
- 10: the Long selection row is repeated with comments and tracked changes and holds the read after Start to 1 s.

Round 4 (plain facts):
- 10: the Long selection row is repeated with comments (completes, commented segments skipped) and with tracked deletions (Start refused); the read after Start never blocks Word for more than 1 s.
- 7.2: the passage read is the one selected when Translate was clicked; a refused Start again keeps the translations already in the pane.
- 7.2 / 11: writing a segment beside a tracked deletion with tracking on (including the one the previous write made) is probed before stage 4; if it moves other ranges, nothing is replaced once any tracked deletion has appeared since Start, and the result goes to the owner.
- 6.3a / 11: which language property to read for text in each script is probed before stage 3; a wrong source default is corrected by the user.

Round 5 (plain facts):
- 7.2: the rule "nothing is replaced when any tracked deletion has appeared since Start" was removed; if the stage 4 probe fails, reverse-order writing is tried, then the owner decides.
- 6.1: a separator that section 7 would remove or set to a space is left as it is when a comment or a tracked change overlaps it.

## Reply contract

Keep your chat reply to at most 6000 characters. Write the complete analysis (every seat's prose, every
finding in full) to the reply file named in this brief - writing that one file is the only exception to
"do not create any file" - and let the chat reply carry only a one-line summary per seat, then the report
blocks this contract requires, then the echo, then the terminal token. In the ordering above, "your report"
means that compact chat summary, not the full analysis. If the required blocks cannot fit in 6000 characters,
shorten each `detail` and drop the seat lines first: the cap never displaces a required block, the echo or the
terminal token. If the driver also asks you to copy your reply verbatim into its own reply file, that file holds
this compact chat reply; the analysis file is a separate one.

In the chat reply, after the seat lines, list each finding on one line as:
`<id> | <section and line of the specification> | <severity: high, medium or low> | <the defect in one sentence>`.
`high` = an amended statement is wrong, contradicts another, or claims more than the evidence;
`medium` = a plan author would have to guess, or a failure path is unhandled; `low` = real but minor.

Immediately before your terminal verdict, quote verbatim the last line of
`docs/superpowers/specs/2026-12-21-word-translator-design.md` that carries at least 8 letters or
digits. Quote it exactly.

End the round with one closing line that starts with `PANEL VERDICT:` followed by the round's outcome, for example
`PANEL VERDICT: FINDINGS-3` or `PANEL VERDICT: CLEAN`. That line is the terminal token: nothing comes after it.

Put nothing after the terminal token. It must be the LAST thing in your reply - no summary, no
"standing by for your feedback", no offer of next steps. Every REQUIRED block comes immediately
BEFORE it, in this order: your report, then any `[VERIFIED: ...]` block, then any closing
disclosures, then the token.
