# Panel review, round 3: amended specification (repository E:\C#\word-plugin, branch build-tests)

REVIEW-ONLY. Do not edit, create, move, or delete any file. Do not run mutating commands. Respond
with analysis only. The one exception: write your full analysis to
`.clavity/scratch/word-translator-spec-panel/analysis-r3.md`. You may decline or say you need more.

## Artifact and scope

Artifact: `docs/superpowers/specs/2026-12-21-word-translator-design.md`.

The owner approved this specification before two build tests ran. Afterwards it was amended from
the build-test results, and those amendments have not had a panel review. Review ONLY the amended
text and what it touches in the rest of the specification:

    git diff 8b77e74..HEAD -- docs/superpowers/specs/2026-12-21-word-translator-design.md

Round 1 raised 18 findings (folded in e368346) and round 2 six (folded in 4502744;
`git diff e368346..4502744 -- docs/`). This round reviews the amended text as it now stands, with most
attention on what 4502744 changed: 6.1 (last sentences), 7.2 (the range probe's pass bar; the
tracked-deletion check at the Start click), one row of 7.3, two rows of 10.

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

- Axiom Breaker: contradictions the round 2 fold introduced.
- Cascade Analyst: failure paths of the behaviour stated in the round 2 fold.
- Resource Vampire (new this round): costs the amended rules add inside Word: checks repeated at
  Replace for up to 1,000 segments, listing tracked changes and comments on a selection of up to
  200,000 characters, against the 1 s rule of step 3 and the statement that Replace is not sliced.
- Literal Implementer: is the range probe's pass bar in 7.2 something a person could run and
  decide from? Is anything in the fold still left to guess?

Seats consciously dropped: Blindspot Auditor and Mechanism Gamer (their round 2 findings are
folded; raise one of their points only if the fold itself is wrong), Protocol Pedant, State
Corruptor, Boundary Smuggler, Dependency Cynic, Activation Auditor.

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
