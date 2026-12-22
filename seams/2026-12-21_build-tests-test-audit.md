# Test audit: build tests (branch build-tests, range 8b77e74..a314998, repository E:\C#\word-plugin)

REVIEW-ONLY. Do not edit, create, move, or delete any file. Do not run mutating commands. Respond
with analysis only. The one exception: write your full analysis to
`.clavity/scratch/build-tests-test-audit/analysis-r1.md`. If you must build or run anything, do it
in a directory OUTSIDE the repository (`%TEMP%\agy-build-tests-test-audit\`); never run
`register.ps1`, `unregister.ps1` or `probes.ps1`, and never start or close Word. You may decline or
say you need more.

## What this is

The capstone review of this range asked "are there defects". This audit asks a different question:
**would the checks in this range catch the next defect?** The range holds two build tests
(throwaway code that de-risks a product, not the product). Their checks are of three kinds:

1. Automated tests: `spikes/bt2/EngineStub.Tests/StubTests.cs` (xunit, 3 tests) against
   `spikes/bt2/EngineStub/Program.cs`.
2. A gate script: `spikes/bt1/compare.py`, run by hand over two result folders produced by
   `spikes/bt1/run_all.sh` (36 files each). Its self-tests were run by hand and are NOT committed
   as test code.
3. Manual checks recorded in `docs/superpowers/build-tests/2026-12-21-results.md` (the Word test of
   the add-in shell, the Word probes in `spikes/bt2/probes.ps1`, the dependency and speed gates).

Capstone disposition: clean round 4, confirmed by the owner. But note: about ten defects in the
spike code were disposed by LISTING them in the results file under "Limits of the build test code",
not by fixing them. So do not read "the capstone passed" as "the behaviour on those paths is
correct". A missing test on one of those paths must not be specified as "assert what it does today".

## Files to read (audit ONLY these; assume everything else is correct; no global discovery)

- spikes/bt2/EngineStub.Tests/StubTests.cs
- spikes/bt2/EngineStub.Tests/EngineStub.Tests.csproj
- spikes/bt2/EngineStub/Program.cs
- spikes/bt1/compare.py
- spikes/bt1/run_all.sh
- spikes/bt1/ref_ct2.py
- spikes/bt1/Ct2Probe/Program.cs
- spikes/bt1/ct2w/ct2w.cpp
- spikes/bt2/AddinShell/EngineLink.cs
- spikes/bt2/AddinShell/Connect.cs
- docs/superpowers/build-tests/2026-12-21-results.md (sections "Limits of the build test code" and the gate tables)
- docs/superpowers/specs/2026-12-21-word-translator-design.md (section 10, the test table the product must meet)

## Seats (answer under each heading, in its own voice; "no new findings" if nothing)

- Mechanism Gamer: a test or gate that passes without asserting the behaviour it names. For each of
  the 3 xunit tests and for `compare.py`: what wrong implementation would still pass?
- Protocol Pedant: the pipe contract (hello, version, ping, pong, error, line framing, UTF-8) and
  the result-file contract (`outputs` list). Which contract behaviours have no check?
- Cascade Analyst: failure paths with no check (engine exits early, pipe never connects, parent
  already gone, bad arguments, candidate file malformed).
- State Corruptor: out-of-order or repeated messages (ping before hello, two hellos, message after
  an error).
- Boundary Smuggler: malformed or hostile input lines; text needing JSON escaping.

Seats consciously dropped: Resource Vampire, Dependency Cynic and Activation Auditor (their classes
were covered by capstone rounds 3 and 4 and concern builds and registration, not test strength);
Blindspot Auditor and Literal Implementer (no operator procedure under audit).

Severity vocabulary (use exactly these): `high` = a check named in the results file as a gate could
pass on a wrong result; `medium` = a reachable behaviour of code the product is likely to inherit
has no check at all; `low` = real but confined to throwaway code. Skip anything below `low`, but
list the top 1-2 gaps you discarded below that floor.

## Open questions (answer each in your own words)

1. My guess is that the weakest checks are (a) `compare.py`, because it only walks the reference
   folder and nothing committed tests it, and (b) the parent-exit test. Where do YOU think the
   weakest check is? Say plainly if my guess is wrong.
2. For a build test whose code is thrown away, which missing checks are worth writing NOW in the
   spike, and which belong only in the product's test plan (spec section 10)? Is there a third
   place neither of us has named?
3. Is "does the suite cover the stub" even the right question here, given that the largest part of
   what these build tests established was checked by hand in Word? What would you measure instead?
4. If you cannot tell from these files whether a behaviour is checked, say so plainly rather than
   constructing a story.

## Accepted-boundary ledger (do not re-raise)

Empty: this is the first audit. Already known and listed in the results file (do not report these
as new, but you may say a check for one is missing): pings answered without a prior hello; unknown
message type gets no reply; malformed JSON ends the stub with an unhandled exception; the add-in
does not check the hello reply; no read time limits; `compare.py` does not know the expected file
count; `run_all.sh` continues after a failed pair.

## Reply contract

Keep your chat reply to at most 6000 characters. Write the complete analysis (every seat's prose, every
finding in full) to the reply file named in this brief - writing that one file is the only exception to
"do not create any file" - and let the chat reply carry only a one-line summary per seat, then the report
blocks this contract requires, then the echo, then the terminal token. In the ordering above, "your report"
means that compact chat summary, not the full analysis. If the required blocks cannot fit in 6000 characters,
shorten each `detail` and drop the seat lines first: the cap never displaces a required block, the echo or the
terminal token. If the driver also asks you to copy your reply verbatim into its own reply file, that file holds
this compact chat reply; the analysis file is a separate one.

Emit one fenced `json` block: an ARRAY of row objects, one per gap. These keys are DECLARED by this
discipline and no others are accepted - `seat`, `id`, `file`, `line`, `quoted_line`, `claim-type`,
`evidence`, `missing_test`, `severity`, `detail`. `file` and `quoted_line` are REQUIRED in every row.
`quoted_line` must be a VERBATIM line from `file`; the driver locates by that text and treats `line` as
untrusted. `evidence` is `measured` or `reasoned`. `missing_test` is the test's NAME and what it
ASSERTS - a specification, never code, because the driver authors every test itself.

After the json block give a `[VERIFIED: <file>, <file>, ...]` block naming every file you actually
opened. A verdict of EXHAUSTIVE without a non-empty VERIFIED block is invalid.

Immediately before your terminal verdict, quote verbatim the last line of
`spikes/bt2/EngineStub.Tests/StubTests.cs` that carries at least 8 letters or digits. Quote it exactly.

End with exactly one of `[VERDICT: EXHAUSTIVE]` or `[VERDICT: GAPS FOUND]`.

Put nothing after the terminal token. It must be the LAST thing in your reply - no summary, no
"standing by for your feedback", no offer of next steps. Every REQUIRED block comes immediately
BEFORE it, in this order: your report, then any `[VERIFIED: ...]` block, then any closing
disclosures, then the token.
