# Capstone review, round 6: build tests for the Word translator add-in

REVIEW-ONLY. Do not edit, create, move, or delete any file. Do not run mutating commands. Respond
with analysis only. The single exception: write your complete analysis to
`.clavity/scratch/build-tests-capstone/analysis-r6.md`. You may decline or say you need more; you must
not act. Do not run the test suite, do not build anything, do not start Word.

## What to review

Repository `E:\C#\word-plugin`, branch `build-tests`. Commit range `8b77e74..af067b1`. Review ONLY the
files this range added or changed; assume everything else is correct. No global discovery.

Read the committed diff yourself (`git diff 8b77e74..af067b1`, `git show`). Files:

- `spikes/bt1/ct2w/ct2w.h`, `ct2w.cpp`, `CMakeLists.txt` - C wrapper over CTranslate2 + SentencePiece
- `spikes/bt1/Ct2Probe/Program.cs`, `Native.cs`, `Ct2Probe.csproj` - .NET 11 caller of the wrapper
- `spikes/bt1/ref_ct2.py`, `compare.py`, `run_all.sh` - Python reference, output comparer, runner
- `spikes/bt2/EngineStub/Program.cs` and `spikes/bt2/EngineStub.Tests/StubTests.cs` - engine stub + tests
- `spikes/bt2/AddinShell/Connect.cs`, `EngineLink.cs`, `PaneControl.cs`, `Ribbon.xml`, `AddinShell.csproj`
- `spikes/bt2/register.ps1`, `unregister.ps1`, `probes.ps1`
- `docs/superpowers/build-tests/2026-12-21-results.md` - the recorded results
- `docs/superpowers/specs/2026-12-21-word-translator-design.md` - only the lines this range changed

Context: these are two throwaway build tests (spikes) whose purpose is to answer questions before the
product is built. Their code is not the product, but the product will be built on the patterns they
establish (the C wrapper's interface, the pipe handshake, the engine lifetime rule, the registration
keys), and the spec was amended from their results. So a defect matters when it (a) makes a recorded
result wrong or unsupported, (b) would be carried into the product through one of those patterns, or
(c) makes a spec amendment claim more than the test showed.

## What changed since round 5 (this round reviews ONLY the delta a314998..af067b1)

Round 5 raised five points on commit ae172d9; commit af067b1 folds them
(`git diff ae172d9..af067b1`, and `git diff a314998..af067b1` for the whole delta since the clean round 4):

- `spikes/bt1/compare.py`: a pair fails (`NORT`) unless both files name a non-empty runtime string;
  `outputs` must be a list; the summary line adds ", N extra" when candidate-only files exist.
- `spikes/bt1/test_compare.py`: 13 cases (4 new; each failed before the fix).
- `spikes/bt2/EngineStub.Tests/StubTests.cs`: the parent-exit test sends hello and checks the reply
  before its ping.
- Results file: stub test count reconciled (3 of 3 at the time, 5 of 5 now); comparer bullet
  rewritten and states that the runtime name is only a label.

Review this delta and what it touches. Do not re-review the rest of the range.

## Seats (answer under each heading, in its own voice; "no new findings" if nothing)

- Mechanism Gamer: can any new or changed test pass on a wrong implementation, or any new
  compare.py check be satisfied wrongly (for example files with no `runtime` field)?
- State Corruptor: races or ordering problems in the changed tests (reads before the kill, exit
  code read after WaitForExit, parallel test classes, temp folders).
- Literal Implementer (new this round): could a reader run `test_compare.py` and the stub tests from what the files say, and is any statement about them in the results file not actionable or not true?
- Blindspot Auditor: does a new failure message mislead, and does the changed
  compare.py make any statement in the results file or the plan false (for example a recorded
  self-check that the script would now reject)?
- Axiom Breaker: contradictions between the delta and the rest of the range.

Each finding must be a REACHABLE defect and cite file and line. No style points, no contrived edges.

Severity vocabulary (use exactly these): `high` = a recorded result or a spec claim is wrong or
unsupported, or a check can pass on a wrong result; `medium` = a real defect in the changed code or
tests; `low` = real but confined to throwaway code. Nothing below `low`.

## Open questions (answer each in your own words)

1. My guess is the riskiest part of this delta is the same-runtime rule in compare.py, because the
   earlier recorded comparer runs predate it. Where do YOU think the weakness is? Say plainly if I
   am wrong.
2. Is there a disposition for the comparer's blind spots that neither the audit nor I named, better
   than adding checks to the script?
3. Is a runtime label the right signal for "these two folders came from different runtimes", or is
   it only a label a wrong run could copy? What would you check instead?
4. If you cannot tell from the files, say so plainly.

## Reply contract

Keep your chat reply to at most 6000 characters. Write the complete analysis (every seat's prose, every
finding in full) to `.clavity/scratch/build-tests-capstone/analysis-r6.md` - writing that one file is
the only exception to "do not create any file" - and let the chat reply carry only a one-line summary
per seat, then the report blocks this contract requires, then the echo, then the terminal token. If the
required blocks cannot fit in 6000 characters, shorten each `detail` and drop the seat lines first.

After the prose summary, emit one fenced `json` block: an ARRAY of row objects, one per finding. These
keys are DECLARED and no others are accepted - `seat`, `id`, `file`, `line`, `quoted_line`,
`claim-type`, `evidence`, `trigger`, `severity`, `detail`. `file` and `quoted_line` are REQUIRED in
every row. `quoted_line` must be a VERBATIM line from `file`. `claim-type` is one of `defect`,
`by-design`, `out-of-scope`, `true-unsupported`, `already-known`. `evidence` is `measured` or
`reasoned`. Phrase `trigger` as a FALSIFIABLE PREDICTION ("calling X with Y returns Z").

Immediately before your terminal verdict, quote verbatim the last line of
`docs/superpowers/build-tests/2026-12-21-results.md` that carries at least 8 letters or digits. Quote
it exactly.

Put nothing after the terminal token. It must be the LAST thing in your reply - no summary, no
"standing by for your feedback", no offer of next steps. Every REQUIRED block comes immediately BEFORE
it, in this order: your report, then any `[VERIFIED: ...]` block, then any closing disclosures, then
the token. The terminal token is one of `[VERDICT: ALIGNED]` (you found no reachable defect) or
`[VERDICT: NEGOTIATE - <one line>]` (you found at least one).

Do-not-re-raise ledger (round 1, all verified by the driver; plain facts):
- Probe 4 first version had a damaged fixture and misread Name/LanguageID; probe re-written and re-run; results and spec 6.2/6.3a rewritten.
- Spec 8 and results no longer claim a 119-token lower bound; the 113-token failure and the joined-sentence confound are stated.
- Visual C++ runtime on a clean machine: recorded as open in results Outcome and spec 13.
- Probe 3: view dependence and the 7-character offset shift are stated; fallback restored in spec 7.2 and 10.
- Probe 1: scope of what was probed is stated; stricter rule kept available in spec 7.2.
- Section 12 timings: recorded in spec 13 as engine-only, to be re-measured end to end.
- Wrapper: newline framing, -2 without size, no token counts or limit flag, no argument checks, unchecked SentencePiece status, no catch-all: listed under "Limits of the build test code".
- Pipe/stub: hand-built JSON escaping (the only caller passes a constant at Connect.cs:61), ping without hello, unknown type unanswered, malformed JSON exits, hello reply unchecked, no read time limits, 60 s wait on early exit, narrow catch, parent identified by pid only, keep-alive pipe without access rule or client check, double-click race, single pane, no release on disconnect: listed under the same heading.
- compare.py now fails on empty outputs; it does not know the expected file count; 36 x 5 and distinct runtimes were checked separately and recorded under gate 4. run_all.sh continues after a failed direction: listed.
- register.ps1 resolves the folder to a full path first.
Round 2 (all verified by the driver; plain facts):
- Results BT2 Outcome no longer names a Japanese fallback; it states comments took the fallback, tracked deletions partly answered with fallback in force, range tracking and formatting held for what was probed.
- "LanguageIDOther always equals LanguageID" removed; the observed readings per text script are listed instead.
- Subscript: stated as not exercised. "Back to Latin" procedure described literally (re-applies the saved Latin values; never reads from the target text).
- Whether Word switches a language value by itself for Japanese/Arabic: stated as not established (East Asian value was pre-set).
- Cross-script carrying of values (e.g. bold to right-to-left bold), non-Latin source, Chinese/Korean, mixed formatting: listed in spec 6.2 as not shown and as obligations for the section 10 formatting tests.
- Which language property to write for East Asian or right-to-left text: stated in spec 6.3a as to be settled by a probe.
- Spec 7.2 restores both clauses of the probe 3 fallback and says it overrides step 2 of section 7 and 7.3 while it stands; 7.3 row cross-references it.
- unregister.ps1 (no same-user check, reports success when removing nothing, ignores Word's disabled list) and probes.ps1 (Word started before error handling, English style name, fixed output path): listed under "Limits of the build test code".
- Raw result files are outside the repository: stated in the results file.
- Probe 4 heading now says "held for what was probed"; the raw Japanese and Arabic snapshots are quoted.
Round 3 (all verified by the driver; plain facts):
- Spec section 10 "Tracked changes" row now carries both clauses of the standing fallback.
- AddinShell build needs Office interop assemblies and extensibility.dll at fixed assembly-cache paths, the .NET Framework 4.8 targeting pack: stated under "Build prerequisites and exact recipe".
- ct2w/CMakeLists.txt does not check SPM_ROOT / SPM_EXTRA_LIBS; the four library files are named in the results file; a missing list fails at link time: stated.
- net11.0 projects have no global.json; SDK 11.0.101 was used: stated. recommended-tools.json now lists the .NET 11 SDK and uv; it still names Visual Studio 18 Community and E:/C#/word-plugin-spike literally: stated in the results file.
- Arabic: Name, NameAscii, NameOther, NameBi read empty until written; NameFarEast kept its value: corrected in results and spec.
- Results "What changes in the specification" now lists all the section 13 bullets.
- MKL/OpenMP redistribution terms: already an open item in spec 13 (unchanged by this range).
Round 4: clean, no findings.
Test audit (already dealt with; do not re-raise as capstone findings): untested wire bytes, add-in side of the pipe, stub startup paths, wrapper error returns, message order, malformed JSON, JSON escaping, newline inside an output. These are logged as tracked debt and stated in the results file.
Round 5 (all verified by the driver; plain facts):
- compare.py passed when one file named no runtime: fixed (NORT), tested.
- compare.py accepted `outputs` given as a string: fixed, tested.
- compare.py summary line did not mention extra files: fixed, tested.
- Parent-exit test pinged without hello: fixed (hello first).
- Results file said 3 of 3 stub tests in one place and 5 cases in another: reconciled.
- The runtime name is a self-reported label, not provenance: stated in the results file; a provenance check is a product-plan matter.
- The peer cannot verify test runs from the repository: known; the driver ran 13 of 13 and 5 of 5 and the 36-file gate (exit 0) on this commit.
