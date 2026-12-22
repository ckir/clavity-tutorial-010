# Panel review, round 2: the fold of round 1 into the design spec

REVIEW-ONLY. Do not edit, create, move, or delete any file, except the one reply file
`.clavity/scratch/stage3-spec-panel/analysis-r2.md`. Do not run mutating commands. Do not start Word.
You may decline or say you need more. Review ONLY the artifact and the diff named here; assume the
rest of the repository is correct; no global discovery.

## Artifact
`docs/superpowers/specs/2026-12-21-word-translator-design.md`. Under review: the text changed since
round 1. Run `git diff b0fcb7a HEAD -- docs/superpowers/specs/2026-12-21-word-translator-design.md`
(read-only), and read the sections it touches in full (6.1, 6.3a, section 7 step 3 and the Replace
paragraph, 7.2, the stage 4 row of section 11, section 13, Stand-downs).
Evidence: `docs/superpowers/build-tests/2026-12-22-stage3-findings.md` and the JSON files it names;
`docs/superpowers/build-tests/2026-12-21-stage3-ranges.json`.

## Already folded - do NOT re-raise
1. Stage 4 row no longer asks which language property to write for East Asian and right-to-left text.
2. The check after each write is limited to tracking off until the stage 4 probe.
3. The script test for the source default is "Chinese characters, kana or Hangul".
4. Halving covers every character of the passage, so no separator falls between halves.
5. East Asian writes: a value written to LanguageID or LanguageIDFarEast arrived in LanguageIDFarEast; LanguageIDOther was refused.
6. Unmarked East Asian text read English and gives a wrong default.
7. The edit count is 50.
8. A comment list that became shorter during the sliced read must not stop the read with an error.
Rejected in round 1, with the raw row as evidence: "writing LanguageIDOther to East Asian text had no
effect and no error" - the rows show `refusedWith: 0x800A16D3`.
Added after round 1 by the driver: the stage 4 row asks that halving be shown to land on the right
segment; 6.1 states the cost of reading kept ranges at Replace; section 13 states the 1,241 ms read.

## Panel protocol (complete; do not rely on any earlier round)
Persona: relentless adversarial auditor. Seats, each under its own heading, in its own voice, each
hunting a different defect class: Axiom Breaker (contradictions the fold introduced, inside the
edited sections or against the rest of the spec); Protocol Pedant (every number and claim in the
changed text against the findings file and JSON; quote the supporting or contradicting line);
Blindspot Auditor (new this round: what the user sees and can do while Replace blocks Word for
seconds, misleading or missing messages, anything irreversible); Mechanism Gamer (new this round: a
rule or test in the changed text that can be satisfied without the intended effect). A seat with
nothing new writes "no new findings"; no padding, no style remarks.
Severity: only findings that touch correctness, safety, contract or completeness.
For each finding: section, a verbatim quoted line of the spec, what is wrong, the evidence line.
Tag claims about Word's behaviour MEASURED-IN-FILE (cite) or UNVERIFIED.

## Open questions (answer in your own words)
1. Did the fold of any of the eight findings introduce a new error or leave the finding half-fixed? Which?
2. What in the changed text would a user of the product be surprised by, that the spec does not say they are told?
3. Is there a sentence added in the fold that should be removed rather than kept?
4. If nothing material is left, say so plainly; do not manufacture findings.

## Reply format
Keep your chat reply to at most 6000 characters. Write the complete analysis to
`.clavity/scratch/stage3-spec-panel/analysis-r2.md` - writing that one file is the only exception to
"do not create any file" - and let the chat reply carry one line per seat, then a numbered list of
findings (section, one line each), then the echo, then the closing line.
Immediately before your closing line, quote verbatim the last line of the spec file
(`docs/superpowers/specs/2026-12-21-word-translator-design.md`) that carries at least 8 letters or
digits. Quote it exactly.
End the round with one closing line that starts with `PANEL VERDICT:` followed by the round's outcome,
for example `PANEL VERDICT: FINDINGS-3` or `PANEL VERDICT: CLEAN`. That line is the terminal token:
nothing comes after it.
