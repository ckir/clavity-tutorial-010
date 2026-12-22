# Capstone round 1: unknown-word option turned on (delta review)

REVIEW-ONLY. Do not edit, create, move, or delete any file. Do not run mutating commands. Respond
with analysis only. The single exception: write your complete analysis to
`.clavity/scratch/unk-option-capstone/analysis-r1.md`. Any build or throwaway program goes to a
directory outside the repository (`${TMPDIR:-/tmp}/agy-unk-option/`). You may decline or say you
need more.

## Range
`git diff 59b04d3..97067ba` in this repository. Review ONLY that diff and what it intersects.
No global discovery; assume surrounding code is correct unless obviously flawed.

Files in the diff:
- `spikes/bt1/ct2w/ct2w.cpp` (one line: `options.disable_unk = true;`)
- `spikes/bt1/ref_ct2.py` (`disable_unk=True` passed to `translate_batch`)
- `docs/superpowers/build-tests/2026-12-21-stage2-length-probe.md` (paragraphs recording two checks)
- `docs/superpowers/build-tests/2026-12-21-stage2-unk-check.json` (raw outputs of the second check)
- `docs/superpowers/specs/2026-12-21-word-translator-design.md` (section 8 rule 4; section 11 stage 2 row)

Related, unchanged: `spikes/bt1/run_all.sh`, `spikes/bt1/compare.py`, `spikes/bt1/Ct2Probe/`.
CTranslate2 source is outside the repository at `E:/C#/word-plugin-spike/src/CTranslate2`
(v4.9.4; `include/ctranslate2/translation.h` declares `disable_unk`).

## What was run (driver's account; treat as claims to check against the files)
1. All 36 directions, 5 sentences each, Python reference and native runtime, option on in both:
   compare.py reported 36 of 36 identical. 0 of 180 sentences differ from the earlier reference.
2. FLORES-200 devtest lines 341-345 into English from Greek, German, Japanese, native runtime with
   the wrapper built before and after the change, and Python after: before has the mark in line 1
   in all three; after has none and equals Python.

## Seats
Axiom Breaker, Cascade Analyst, Mechanism Gamer, Protocol Pedant. Each under its own heading; a
seat with nothing writes "no new findings". Each finding must be reachable and cite file:line.
Dropped: State Corruptor, Boundary Smuggler, Resource Vampire (no state, input or resource change
in this diff).

Severity vocabulary: `blocking` (an executable statement or a false claim that a check exists),
`debt` (prose only), `none`.

## Do-not-re-raise ledger
- The wrapper, pipe and stub shortcomings listed under "Limits of the build test code" in
  `docs/superpowers/build-tests/2026-12-21-results.md` are disposed by owner ruling.
- That a clause missing from a normally-ending translation is not detected is stated in the spec.

## Open questions (answer in your own words)
1. I think the weakest point is that one sentence in three directions is the whole evidence the
   native runtime honours the option. Where do you think the weakest point is? Say plainly if I am
   wrong.
2. With `disable_unk` on, what does CTranslate2 actually do at the step where the unknown token
   would have won (read the source)? Is there an outcome other than "another word is chosen" that
   the product must handle, for example an empty or shortened output?
3. Is `disable_unk` even the right signal, or does the mark reach the output by another path (the
   SentencePiece decode step, a source token that is unknown) that this option does not close?
4. Do the sentences added to the findings file and the spec claim more than the two checks show?
   If you cannot tell from the files, say so rather than constructing a story.

## Reply contract
Keep your chat reply to at most 6000 characters. Write the complete analysis to
`.clavity/scratch/unk-option-capstone/analysis-r1.md`; the chat reply carries one line per seat,
then the answers to the four questions in brief, then the json block, then the echo, then the
terminal token.

Emit one fenced `json` block: an ARRAY of row objects, one per finding (empty array if none).
Keys allowed, no others: `seat`, `id`, `file`, `line`, `quoted_line`, `claim-type`, `evidence`,
`trigger`, `severity`, `detail`. `file` and `quoted_line` are required; `quoted_line` is a verbatim
line from `file`. `claim-type` is one of defect, by-design, out-of-scope, true-unsupported,
already-known. `evidence` is `measured` or `reasoned`. Phrase `trigger` as a falsifiable prediction.

Immediately before your terminal verdict, quote verbatim the last line of
`spikes/bt1/ct2w/ct2w.cpp` that carries at least 8 letters or digits. Quote it exactly.

End with exactly one line: `[VERDICT: ALIGNED]` if you found no reachable defect, otherwise
`[VERDICT: NEGOTIATE - <count> findings]`. Put nothing after the terminal token. It must be the
LAST thing in your reply - no summary, no offer of next steps.
