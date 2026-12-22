# Capstone review, round 2: build tests for the Word translator add-in

REVIEW-ONLY. Do not edit, create, move, or delete any file. Do not run mutating commands. Respond
with analysis only. The single exception: write your complete analysis to
`.clavity/scratch/build-tests-capstone/analysis-r2.md`. You may decline or say you need more; you must
not act. Do not run the test suite, do not build anything, do not start Word.

## What to review

Repository `E:\C#\word-plugin`, branch `build-tests`. Commit range `8b77e74..ed8b326`. Review ONLY the
files this range added or changed; assume everything else is correct. No global discovery.

Read the committed diff yourself (`git diff 8b77e74..ed8b326`, `git show`). Files:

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

## What changed since round 1

Commit 3fcf490..HEAD folds round 1. Review that commit closely (`git show HEAD`), and the range as a whole.
The round-trip part of `spikes/bt2/probes.ps1` (labels P4b) was rewritten and re-run; the results
file and the spec sections 6.2, 6.3a, 7.2, 8, 10 and 13 were re-worded from it.

## Seats (answer under each heading, in its own voice; "no new findings" if nothing)

- Literal Implementer (new this round): someone will write the product plan from the amended spec
  sections and the results file. Where would they have to guess, or be misled, by what this range wrote?
- Blindspot Auditor (new this round): `register.ps1`, `unregister.ps1` and `probes.ps1` as things a
  person runs. What can they leave behind or destroy? Is anything they do unobservable?
- State Corruptor (new this round): the rewritten probe 4 (does its fixture, order of writes or reuse
  of the range make any printed line mean something other than what the results file says it means?)
  and the engine lifetime code.
- Mechanism Gamer: does every statement in the results file and every spec sentence changed in this
  range follow from an output line that is actually quoted in the results file?
- Axiom Breaker: contradictions between the amended spec sections, or between spec and results.

Each finding must be a REACHABLE defect and cite file and line. No style points, no contrived edges.

Severity vocabulary (use exactly these): `high` = a recorded result or a spec claim is wrong or
unsupported, or a pattern the product inherits is unsafe; `medium` = a real defect in spike code that
the product would likely copy and that the results file does not already list; `low` = real but
confined to throwaway code. Nothing below `low`.

## Open questions (answer each in your own words)

1. I think the remaining weak point is the corrected probe 4 itself: it was written and run once, by
   me, after you found the first version wrong. Where do YOU think it is still weak? Say plainly if
   it is sound.
2. Round 1's code findings about the wrapper, stub and pipe were recorded as a list of limits in the
   results file rather than fixed in the spike code. Is there a disposition better than either
   fixing throwaway code or listing its limits?
3. Is a single probe document with one sentence even a sound basis for the spec's formatting and
   tracked-change statements, or should those statements be framed differently?
4. If you cannot tell from the files whether a statement in the results file is supported, say so
   plainly rather than guessing.

## Reply contract

Keep your chat reply to at most 6000 characters. Write the complete analysis (every seat's prose, every
finding in full) to `.clavity/scratch/build-tests-capstone/analysis-r2.md` - writing that one file is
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
