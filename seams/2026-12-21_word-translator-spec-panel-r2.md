# Panel review, round 2: amended specification (repository E:\C#\word-plugin, branch build-tests)

REVIEW-ONLY. Do not edit, create, move, or delete any file. Do not run mutating commands. Respond
with analysis only. The one exception: write your full analysis to
`.clavity/scratch/word-translator-spec-panel/analysis-r2.md`. You may decline or say you need more.

## Artifact and scope

Artifact: `docs/superpowers/specs/2026-12-21-word-translator-design.md`.

The owner approved this specification before two build tests ran. Afterwards it was amended from
the build-test results, and those amendments have not had a panel review. Review ONLY the amended
text and what it touches in the rest of the specification:

    git diff 8b77e74..HEAD -- docs/superpowers/specs/2026-12-21-word-translator-design.md

Round 1 raised 18 findings; commit e368346 folds them (`git diff dbc373f..e368346 -- docs/`). This round
reviews the amended text as it now stands, with most attention on what that commit changed: 5.4
(opening paragraph, failure reasons), 6.1, 6.2, 6.3a, 7.2, one row of 7.3, 8, three rows of 10, the
new table in 11, 12 and 13.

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

- Axiom Breaker: contradictions the fold introduced, between the changed passages and any other
  passage of the specification.
- Cascade Analyst: failure paths of the newly stated behaviour (comment overlap re-checked at
  Replace; Replace disabled when nothing can be replaced; the decision rules in 7.2 and 8).
- Literal Implementer: the new table in section 11 and the decision rules. Could a plan author
  tell, for each stage, what must be known first, who decides, and what happens on each outcome?
- Blindspot Auditor (new this round): what the user sees and can do under the amended rules: are
  there states where the pane refuses or skips with no usable explanation or way forward?
- Mechanism Gamer: sections 10 and 12 as they now stand. Can a row or criterion be met without
  the behaviour it names?

Seats consciously dropped: Protocol Pedant and State Corruptor (their round 1 findings are folded
and listed below; raise a point of theirs only if the fold itself is wrong), Boundary Smuggler,
Resource Vampire, Dependency Cynic, Activation Auditor (not in the amended text).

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
