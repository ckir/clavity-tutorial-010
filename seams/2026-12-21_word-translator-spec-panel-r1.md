# Panel review, round 1: amended specification (repository E:\C#\word-plugin, branch build-tests)

REVIEW-ONLY. Do not edit, create, move, or delete any file. Do not run mutating commands. Respond
with analysis only. The one exception: write your full analysis to
`.clavity/scratch/word-translator-spec-panel/analysis-r1.md`. You may decline or say you need more.

## Artifact and scope

Artifact: `docs/superpowers/specs/2026-12-21-word-translator-design.md`.

The owner approved this specification before two build tests ran. Afterwards it was amended from
the build-test results, and those amendments have not had a panel review. Review ONLY the amended
text and what it touches in the rest of the specification:

    git diff 8b77e74..HEAD -- docs/superpowers/specs/2026-12-21-word-translator-design.md

Amended places: 5.4 (opening paragraph), 6.1 (comments), 6.2 (font and formatting settings),
6.3a (proofing language), 7.2 (edits during translation; tracked changes), 7.3 (two table rows),
8 (segment length), 10 (two table rows), 12 (speed figures), 13 (open items).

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

- Axiom Breaker: contradictions between an amended passage and any other passage of the
  specification; unstated assumptions the amendments introduce.
- Cascade Analyst: failure paths the amended behaviour opens (skipped segments, disabled Start,
  cut translations, language marking) that no section handles.
- Literal Implementer: places where a plan author would have to guess: a rule said to "stay
  available", an item "to be settled" with no owner or point in the build order, a behaviour with
  two alternatives and no statement of which one is built.
- State Corruptor: Word document state (tracked changes, revision view, tracked ranges, comments,
  Undo) under the amended rules, including what the document looks like after one Replace when
  the user continues.
- Mechanism Gamer: acceptance criteria and test-table rows in 10 and 12 that could be met without
  the behaviour they name, or that are stated on a different basis from the way they were measured.
- Protocol Pedant: 5.4 as amended against the rest of 5.4 and against the results file.

Seats consciously dropped: Boundary Smuggler and Resource Vampire (the trust boundary and size
limits of 5.4 were not amended), Dependency Cynic and Activation Auditor (packaging and
registration are not in the amended text), Blindspot Auditor (no operating procedure amended).

## Open questions (answer each in your own words)

1. Which amended statement, in your judgement, claims the most beyond its evidence, and which
   amended statement is the weakest foundation for the plan that comes next?
2. Is there a way of resolving any of the items the amendments leave open that the specification
   does not name?
3. Are the amendments asking the right questions of the next probes, or is one of the open items
   framed wrongly?
4. If something cannot be judged from the specification and the results file, say so plainly
   rather than constructing an answer.

## Already folded (do not re-raise)

Nothing yet in this panel run. The specification's own section "Stand-downs" lists earlier
dispositions from before the build tests; do not re-raise those.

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
