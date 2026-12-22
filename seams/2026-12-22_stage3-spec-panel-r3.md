# Panel review, round 3: a small factual edit of the design spec after two more measurements

REVIEW-ONLY. Do not edit, create, move, or delete any file, except the one reply file
`.clavity/scratch/stage3-spec-panel/analysis-r3.md`. Do not run mutating commands. Do not start Word.
You may decline or say you need more. Review ONLY the diff named here; assume the rest of the
repository is correct; no global discovery.

## Artifact
`docs/superpowers/specs/2026-12-21-word-translator-design.md`. Under review: run
`git diff 36f39f5 0e6c9b0 -- docs/superpowers/specs/2026-12-21-word-translator-design.md` (read-only).
It changes four places: 6.1 (comment-list timing), the stage 3 row of section 11, and two bullets of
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

## Panel protocol (complete; do not rely on any earlier round)
Persona: relentless adversarial auditor. Seats, each under its own heading, in its own voice:
Protocol Pedant (every number in the four changed places against the JSON files: recompute the ranges
and the "three of sixteen runs" yourself and quote the rows); Axiom Breaker (does the new stage 3 row
conclude more than the stories probe shows? does any changed sentence contradict section 7 step 3 or
section 10?); Dependency Cynic (new this round: what the conclusion "body comments only" assumes about
the Word build, the hidden window, documents made elsewhere). A seat with nothing new writes "no new
findings"; no padding, no style remarks.
Dropped and why: the other seats (no state, trust boundary, resource, operator surface or gate is
changed by these four sentences).
Severity: only findings that touch correctness, safety, contract or completeness.
For each finding: section, a verbatim quoted line of the spec, what is wrong, the evidence line.

## Open questions (answer in your own words)
1. I think the weakest sentence is the stage 3 row's "takes the document's list as holding body comments
   only". Where do you think the weakest sentence is, and am I wrong about this one?
2. Is checking the ribbon command's availability the right test for "can a user make a comment there",
   or is there a route to a comment outside the body that this test cannot see?
3. Given single reads above 1 s recur, is there a disposition for the 1 s rule that the spec has not named?
4. If you cannot tell from the files why some single reads take over a second, say so rather than guess.

## Reply format
Keep your chat reply to at most 6000 characters. Write the complete analysis to
`.clavity/scratch/stage3-spec-panel/analysis-r3.md` - writing that one file is the only exception to
"do not create any file" - and let the chat reply carry one line per seat, then a numbered list of
findings (section, one line each), then the echo, then the closing line.
Immediately before your closing line, quote verbatim the last line of the spec file
(`docs/superpowers/specs/2026-12-21-word-translator-design.md`) that carries at least 8 letters or
digits. Quote it exactly.
End the round with one closing line that starts with `PANEL VERDICT:` followed by the round's outcome,
for example `PANEL VERDICT: FINDINGS-3` or `PANEL VERDICT: CLEAN`. That line is the terminal token:
nothing comes after it.
