# Test audit: branch stage2-length-probe, the range the capstone reviewed

REVIEW-ONLY. Do not edit, create, move, or delete any file, except the one reply file
`.clavity/scratch/stage2-test-audit/analysis.md`. Do not run mutating commands. Do not start Word.
Do not run the tests, the model or any build; reason from the files. If you must build or run a
throwaway program to measure something, do it in a directory OUTSIDE the repository
(`${TMPDIR:-/tmp}/agy-stage2-test-audit/`) and say that you did. You may decline or say you need more.

## What is audited
The question is not "is the code right" but "would the tests catch the next regression".
Range: `5886752..97067ba`, the whole branch up to the capstone (run `git diff --stat 5886752 97067ba`,
read-only). The capstone itself reviewed `59b04d3..97067ba` (the unknown-word option) and ended GREEN,
confirmed by the owner (`docs/agy-capstone-ledger.md`, last row). The stage 2 measurement scripts
landed before `59b04d3` and were not in a capstone: do not read "the capstone passed" as covering them.
Code changed in the range:
- `spikes/bt1/ct2w/ct2w.cpp` (one line: `options.disable_unk = true`)
- `spikes/bt1/ref_ct2.py` (`disable_unk=True`)
- `spikes/stage2/probe.py`, `spikes/stage2/len_dist.py`, `spikes/stage2/long_single_pilot.py` (measurement scripts)
Test suites that exist: `spikes/bt1/test_compare.py` (13 tests of `spikes/bt1/compare.py`),
`spikes/bt2/EngineStub.Tests/StubTests.cs` (5 tests of the pipe stub).
Recorded evidence, not a test: `docs/superpowers/build-tests/2026-12-21-stage2-unk-check.json` (outputs
before and after the option, three directions, native and Python).
Audit ONLY these files and their direct counterparts. Assume the surrounding code is correct. No
global discovery. Commits after `97067ba` add Word measurement scripts under `spikes/stage3/` with no
tests; they are outside this audit's range, but question 3 asks about them.

## Accepted boundaries - do NOT re-raise (from the audit of 2026-12-21, `docs/agy-test-audit-ledger.md`)
Deferred by the owner and logged as tracked debt: wire bytes of the pipe; the add-in side of the pipe;
early engine exit; stub startup paths; wrapper error returns (`ct2w.cpp:87`); message order; malformed
lines; text needing JSON escaping; a newline inside an output. Not covered by design: everything
checked by hand in Word. Re-raise one of these only if its stated compensation no longer exists.

## Seats (each under its own heading, in its own voice; "no new findings" if nothing; no padding)
- Mechanism Gamer: which existing test would still pass if `disable_unk` were removed from the native
  wrapper, from the Python reference, or from both? Is there any assertion in the repository that turns
  red in each of those three cases?
- Protocol Pedant: the result-file contract that `compare.py` checks against what `ref_ct2.py` and the
  native probe write; anything the range changed in that contract that no test pins.
- Boundary Smuggler: inputs the unknown-word option changes behaviour on (symbols, other scripts,
  characters outside the vocabulary): empty or shortened output, other special tokens in the output.
- Axiom Breaker: do the stage 2 measurement scripts make a claim in
  `docs/superpowers/build-tests/2026-12-21-stage2-length-probe.md` that depends on code with no check
  (a threshold, a token count, a tokenizer choice) such that a silent change would falsify the document?
Dropped and why: State Corruptor, Cascade Analyst, Resource Vampire (the range adds no state, failure
path or resource use); Blindspot Auditor, Dependency Cynic, Activation Auditor, Literal Implementer
(no operator surface, dependency, trigger or instruction text in the range).
Severity floor: skip trivial or contrived nits, but LIST the top one or two you discarded below it.
For each gap: the untested behaviour, its source `file:line`, the concrete regression that would slip
through, and the test that should exist (name + what it asserts; a specification, never code).

## Open questions (answer in your own words)
1. I think the weakest point is that nothing automated fails if `disable_unk` is dropped from one side
   only when the sentences in the benchmark happen not to produce the mark. Where do you think the
   weakest point is, and am I wrong?
2. Is a unit test even the right instrument for the unknown-word option at this stage (spike code, a
   model of 2 GB outside the repository), or is there a cheaper check I have not named?
3. The `spikes/stage3/` measurement scripts have no tests and one of them had a real off-by-one found
   only by review. Should measurement scripts carry tests, a control row in their output, or neither?
4. If you cannot tell from the files whether a behaviour is covered, say so plainly.

## Reply format
Keep your chat reply to at most 6000 characters. Write the complete analysis (every seat's prose, every
gap in full) to `.clavity/scratch/stage2-test-audit/analysis.md` - writing that one file is the only
exception to "do not create any file" - and let the chat reply carry only a one-line summary per seat,
then the blocks below, then the echo, then the terminal token.
Emit a `[VERIFIED: <file>, ...]` block naming every file you actually read.
Emit one fenced `json` block: an ARRAY of row objects, one per gap. These keys are DECLARED by this
discipline and no others are accepted - `seat`, `id`, `file`, `line`, `quoted_line`, `claim-type`,
`evidence`, `missing_test`, `severity`, `detail`. `file` and `quoted_line` are REQUIRED in every row.
`quoted_line` must be a VERBATIM line from `file`. `evidence` is `measured` or `reasoned`.
`missing_test` is the test's NAME and what it ASSERTS - a specification, never code. `severity` is one
of `high`, `medium`, `low`.
Immediately before your terminal verdict, quote verbatim the last line of
`spikes/bt1/test_compare.py` that carries at least 8 letters or digits. Quote it exactly.
Put nothing after the terminal token. It must be the LAST thing in your reply - no summary, no
"standing by", no offer of next steps. Order: your report, then the `[VERIFIED: ...]` block, then the
json block, then the echo, then the token: `[VERDICT: EXHAUSTIVE]` or `[VERDICT: GAPS FOUND]`.
