# Capstone review, round 3: build tests for the Word translator add-in

REVIEW-ONLY. Do not edit, create, move, or delete any file. Do not run mutating commands. Respond
with analysis only. The single exception: write your complete analysis to
`.clavity/scratch/build-tests-capstone/analysis-r3.md`. You may decline or say you need more; you must
not act. Do not run the test suite, do not build anything, do not start Word.

## What to review

Repository `E:\C#\word-plugin`, branch `build-tests`. Commit range `8b77e74..64c34be`. Review ONLY the
files this range added or changed; assume everything else is correct. No global discovery.

Read the committed diff yourself (`git diff 8b77e74..64c34be`, `git show`). Files:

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

## What changed since round 2

Commits ed8b326..64c34be fold round 2 (`git log --oneline ed8b326..64c34be`, `git diff ed8b326..64c34be`). They change only
`docs/superpowers/build-tests/2026-12-21-results.md` and the spec sections 6.2, 6.3a, 7.2 and 7.3. No code
changed. The approach was to cut statements down to what the probes observed and to list the rest as
not established, not to probe further. Review those two commits closely, and the range as a whole.

## Seats (answer under each heading, in its own voice; "no new findings" if nothing)

- Dependency Cynic (new this round): the build recipe and environment assumptions this range records
  (`spikes/bt1/ct2w/CMakeLists.txt`, `.claude/recommended-tools.json`, the csproj files, the results
  file's build notes). What would stop someone reproducing the build on another machine, that the
  results file does not already say?
- Activation Auditor (new this round): `register.ps1`, `unregister.ps1`, `Ribbon.xml` and the COM
  attributes in `Connect.cs` / `PaneControl.cs`. Is any registry value, GUID, ProgId or callback name
  inconsistent between them, such that the add-in loading in the test was luck?
- Mechanism Gamer: does every statement in the results file and every spec sentence changed in this
  range follow from an output line that is quoted in the results file?
- Axiom Breaker: contradictions between the amended spec sections, or between spec and results.
- Cascade Analyst: only if you see a reachable failure path NOT already in the ledger.

Each finding must be a REACHABLE defect and cite file and line. No style points, no contrived edges.
A statement that something was "not probed" or "not established" is not itself a defect; a defect is
a claim that is wrong, contradicted, or stronger than the quoted evidence.

Severity vocabulary (use exactly these): `high` = a recorded result or a spec claim is wrong or
unsupported, or a pattern the product inherits is unsafe and is not listed; `medium` = a real defect
in spike code that the product would likely copy and that the results file does not already list;
`low` = real but confined to throwaway code. Nothing below `low`.

## Open questions (answer each in your own words)

1. My guess is that what remains is wording residue: a sentence somewhere in the results file or the
   spec that still says more than its quoted output. Where do YOU think the remaining weakness is?
   Say plainly if you think there is none of substance.
2. The folds have now twice replaced a claim with a narrower claim plus a list of what is untested.
   Is there a point at which that list should stop being text in these two files and become
   something else, and what?
3. Is reviewing the wording of a build-test record the right use of further rounds, or is there a
   class of defect in this range that none of the three rounds has looked at?
4. If you cannot tell from the files whether a statement is supported, say so plainly.

## Reply contract

Keep your chat reply to at most 6000 characters. Write the complete analysis (every seat's prose, every
finding in full) to `.clavity/scratch/build-tests-capstone/analysis-r3.md` - writing that one file is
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
