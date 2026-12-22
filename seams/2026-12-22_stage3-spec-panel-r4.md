# Panel review, round 4: the fold of round 3 and one owner decision

REVIEW-ONLY. Do not edit, create, move, or delete any file, except the one reply file
`.clavity/scratch/stage3-spec-panel/analysis-r4.md`. Do not run mutating commands. Do not start Word.
You may decline or say you need more. Review ONLY the diff named here; assume the rest of the
repository is correct; no global discovery.

## Artifact
`docs/superpowers/specs/2026-12-21-word-translator-design.md`. Under review: run
`git diff 0e6c9b0 HEAD -- docs/superpowers/specs/2026-12-21-word-translator-design.md` (read-only).
It changes: section 7 step 3 and the Long selection row of section 10 (the 1 s rule is now a slice budget, decided by the owner on 2026-12-22: do not re-argue the choice, check that it is written consistently and can be tested), the stage 3 row of section 11, and one bullet of
section 13.
Evidence: section 5 and the added paragraph under "Comments outside the body" of
`docs/superpowers/build-tests/2026-12-22-stage3-findings.md`; the eight files
`docs/superpowers/build-tests/2026-12-22-stage3-timing-r6-*.json`; the six `...-timing-r4-*.json`;
`docs/superpowers/build-tests/2026-12-22-stage3-stories.json`; the probe `spikes/stage3/stories.ps1`.

## Already folded in rounds 1 and 2 - do NOT re-raise
East Asian language writes; the 50 edits; the check after each write limited to tracking off; halving
covers every character; a shortened comment list must not stop the read; the script test "Chinese
characters, kana or Hangul"; the stage 4 row asks that halving be shown to land on the right segment;
6.1 states the cost of reading kept ranges at Replace.

Also folded in round 3 - do NOT re-raise: the count is twelve runs, not sixteen; stage 3 no longer
assumes comments are in the body (same-story comparison); the 1 s rule is a slice budget.
Your round 3 reply quoted a last line of the spec that was no longer its last line. Read the end of
the file again before you quote it.

## Panel protocol (complete; do not rely on any earlier round)
Persona: relentless adversarial auditor. Seats, each under its own heading, in its own voice:
Protocol Pedant (every number in the four changed places against the JSON files: recompute the ranges
and the "three of sixteen runs" yourself and quote the rows); Axiom Breaker (does the new stage 3 row
conclude more than the stories probe shows? does any changed sentence contradict section 7 step 3 or
section 10?); Literal Implementer (new this round: what a planner or tester must guess in the changed sentences); Dependency Cynic ( what the conclusion "body comments only" assumes about
the Word build, the hidden window, documents made elsewhere). A seat with nothing new writes "no new
findings"; no padding, no style remarks.
Dropped and why: the other seats (no state, trust boundary, resource, operator surface or gate is
changed by these four sentences).
Severity: only findings that touch correctness, safety, contract or completeness.
For each finding: section, a verbatim quoted line of the spec, what is wrong, the evidence line.

## Open questions (answer in your own words)
1. Is the slice rule written the same way in section 7 step 3, section 10 and section 13, and could a
   tester decide pass or fail from the section 10 wording alone? If not, what would they have to guess?
2. Does the same-story comparison in the stage 3 row leave a case where a comment is wrongly ignored or
   wrongly counted? I have not checked a selection that itself lies outside the body.
3. Is there a sentence left anywhere in the spec that still states the old "never more than 1 s" rule
   for reading? Search the whole file, not only the diff.
4. If nothing material is left, say so plainly; do not manufacture findings.

## Reply format
Keep your chat reply to at most 6000 characters. Write the complete analysis to
`.clavity/scratch/stage3-spec-panel/analysis-r4.md` - writing that one file is the only exception to
"do not create any file" - and let the chat reply carry one line per seat, then a numbered list of
findings (section, one line each), then the echo, then the closing line.
Immediately before your closing line, quote verbatim the last line of the spec file
(`docs/superpowers/specs/2026-12-21-word-translator-design.md`) that carries at least 8 letters or
digits. Quote it exactly.
End the round with one closing line that starts with `PANEL VERDICT:` followed by the round's outcome,
for example `PANEL VERDICT: FINDINGS-3` or `PANEL VERDICT: CLEAN`. That line is the terminal token:
nothing comes after it.
