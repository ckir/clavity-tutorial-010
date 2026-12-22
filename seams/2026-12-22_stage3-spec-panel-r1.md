# Panel review, round 1: the stage 3 edit of the design spec

REVIEW-ONLY. Do not edit, create, move, or delete any file, except the one reply file
`.clavity/scratch/stage3-spec-panel/analysis.md`. Do not run mutating commands. Do not start Word.
You may decline or say you need more. Review ONLY the artifact and the edit named here; assume the
rest of the repository is correct; no global discovery.

## Artifact
`docs/superpowers/specs/2026-12-21-word-translator-design.md`. The edit under review is the last
two commits that touched it: run `git diff d049946 HEAD -- docs/superpowers/specs/2026-12-21-word-translator-design.md`
(read-only). It changes 6.1, 6.3a, section 7 step 3 and the Replace paragraph, 7.2, three rows of 7.3's
table area and section 10, the stage 3 and 4 rows of section 11, and section 13.
Evidence it claims to rest on: `docs/superpowers/build-tests/2026-12-22-stage3-findings.md` and the
JSON files it names; `docs/superpowers/build-tests/2026-12-21-stage3-ranges.json`.

## Panel protocol (complete; do not rely on any earlier round)
Persona: relentless adversarial auditor. Seats, each under its own heading, in its own voice, each
hunting a different defect class: Axiom Breaker (contradictions between the edited sections and the
rest of the spec, unstated assumptions); Cascade Analyst (failure paths the new rules leave open);
Literal Implementer (what a planner would have to guess); Protocol Pedant (every number and claim in
the edit against the findings file and the JSON: quote the line that supports or contradicts it);
State Corruptor (edits by the user between slices, during Replace, stale positions). A seat with
nothing new writes "no new findings"; no padding, no style remarks.
Dropped and why: Boundary Smuggler, Resource Vampire, Dependency Cynic, Activation Auditor,
Blindspot Auditor, Mechanism Gamer (no trust boundary, resource pool, dependency, trigger, operator
surface or gate is changed by this edit).
Severity: report only findings that touch correctness, safety, contract or completeness.
For each finding give: section and a verbatim quoted line of the spec, what is wrong, and the
evidence line. Tag claims about Word's behaviour MEASURED-IN-FILE (cite) or UNVERIFIED.

## Open questions (answer in your own words)
1. Which sentence of the edit claims more than the findings file measured? Quote both.
2. Where does the edit contradict an unedited part of the spec? I have not checked sections 5.4, 7.0, 7.3 and 12 against it.
3. The owner decided: any tracked change refuses Start; comments from the document's list, a few at a
   time at Start; halving at Replace; the comment list re-read in one go at Replace. Is any of the four
   written into the spec differently from that, or in a way that cannot be built as written?
4. Is there a rule in the edit that should have been deleted or narrowed instead of added?
5. If something in the edit cannot be judged from the files, say so plainly.

## Reply format
Keep your chat reply to at most 6000 characters. Write the complete analysis to
`.clavity/scratch/stage3-spec-panel/analysis.md` - writing that one file is the only exception to "do
not create any file" - and let the chat reply carry one line per seat, then a numbered list of
findings (section, one line each), then the echo, then the closing line.
Immediately before your closing line, quote verbatim the last line of the spec file
(`docs/superpowers/specs/2026-12-21-word-translator-design.md`) that carries at least 8 letters or
digits. Quote it exactly.
End the round with one closing line that starts with `PANEL VERDICT:` followed by the round's outcome,
for example `PANEL VERDICT: FINDINGS-3` or `PANEL VERDICT: CLEAN`. That line is the terminal token:
nothing comes after it.
