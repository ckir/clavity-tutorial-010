# Capstone review, round 1: build tests for the Word translator add-in

REVIEW-ONLY. Do not edit, create, move, or delete any file. Do not run mutating commands. Respond
with analysis only. The single exception: write your complete analysis to
`.clavity/scratch/build-tests-capstone/analysis-r1.md`. You may decline or say you need more; you must
not act. Do not run the test suite, do not build anything, do not start Word.

## What to review

Repository `E:\C#\word-plugin`, branch `build-tests`. Commit range `8b77e74..3fcf490`. Review ONLY the
files this range added or changed; assume everything else is correct. No global discovery.

Read the committed diff yourself (`git diff 8b77e74..3fcf490`, `git show`). Files:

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

## Seats (answer under each heading, in its own voice; "no new findings" if nothing)

- Protocol Pedant: the C interface in `ct2w.h` and its use from `Native.cs`/`Program.cs` (buffer
  sizes, return codes, encodings, output framing by newline), and the pipe messages in
  `EngineStub/Program.cs` and `EngineLink.cs`.
- Cascade Analyst: failure paths. What happens when the model folder is wrong, a translation output
  contains a newline, the engine never connects, the pipe breaks, the parent dies, registration half
  completes.
- Boundary Smuggler: the named pipe (who can connect, how the client is verified), the registry writes
  in `register.ps1`, paths with spaces or `#`.
- Mechanism Gamer: could any gate in the results file have passed without the thing it claims being
  true? Look at `compare.py`, `run_all.sh`, the tests in `StubTests.cs`, and the pass statements in the
  results file against what the code can actually show.
- Axiom Breaker: do the spec lines changed in this range claim more than the results file supports?

Each finding must be a REACHABLE defect and cite file and line. No style points, no contrived edges.

Severity vocabulary (use exactly these): `high` = a recorded result or a spec claim is wrong or
unsupported, or a pattern the product inherits is unsafe; `medium` = a real defect in spike code that
the product would likely copy; `low` = real but confined to throwaway code. Nothing below `low`.

## Open questions (answer each in your own words)

1. My own guess is that the weakest point is the output framing in the wrapper (translations joined
   by newline into one buffer) and the fixed 1 MiB buffer. Where do YOU think the weakest point of this
   range is? Say plainly if my guess is wrong.
2. The results file reports that segments of 189 or more source tokens came back cut off without
   reaching the decoding limit. I do not know the cause. If you can explain it from the code or from
   what you can read of the model folder at `E:\C#\word-plugin-spike\models\m2m100-418m-ct2-int8`
   (read-only), do; if you cannot, say so plainly rather than constructing a story.
3. Is "36 of 36 identical between Python and native" even the right signal that the native runtime is
   correct, or does it only show both call the same library the same way? What would a better signal be?
4. Is there a result in the results file that you think should not have been recorded as PASS, or a
   disposition other than PASS/FAIL that fits better?

## Reply contract

Keep your chat reply to at most 6000 characters. Write the complete analysis (every seat's prose, every
finding in full) to `.clavity/scratch/build-tests-capstone/analysis-r1.md` - writing that one file is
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

Do-not-re-raise ledger: empty (first round).
