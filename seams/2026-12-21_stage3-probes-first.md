# Fork: how to run the stage 3 probes of Word behaviour

REVIEW-ONLY. Do not edit, create, move, or delete any file. Do not run mutating commands, and do
not start, drive or close Word. The single exception: write your complete analysis to
`.clavity/scratch/stage3-probes/analysis.md`. You may decline or say you need more.

## Goal and success criterion
Goal: answer the stage 3 questions of the table in section 11 of
`docs/superpowers/specs/2026-12-21-word-translator-design.md`, so stage 3 can be planned.
Success: for each question, a result written from raw output that a reader can re-run, and for
each result that leaves a choice, the choice stated for the owner.

The questions (spec 6.1, 6.3a, 7.2; read those sections, they carry the requirement text):
1. Edits inside a tracked range and exactly at its start and end.
2. Several adjacent tracked ranges, including neighbours with nothing between them and the same
   sentence repeated. Requirement: no range ends up on characters other than its own without the
   add-in detecting it; positions are compared, not only text.
3. Whether writing one segment at Replace moves or widens the next segment's range.
4. How long listing the tracked changes and the comments of a large selection takes.
5. Which language property gives the language of text in each script (source default of step 1).

## What exists
- `spikes/bt2/probes.ps1`: PowerShell, starts its own hidden Word through COM from outside the
  process, quits only that instance. Results in `docs/superpowers/build-tests/2026-12-21-results.md`.
- `spikes/bt2/AddinShell`: a .NET Framework 4.8 COM add-in that loads inside Word (in process).
- Constraint: the owner's own Word instance must never be closed or killed; nothing may stay
  registered afterwards. Timing figures follow a rule: measured at top level, twice, idle machine.

## Options seen so far
A. One more PowerShell script from outside the process for all five questions, as in build test 2.
B. Questions 1, 2, 3, 5 from outside the process (behaviour, not speed); question 4 timed inside
   Word through the add-in shell, because calls across the process boundary are slower than the
   product's in-process calls.
C. Everything inside Word through the add-in shell.

My lean: B, with A's timing also taken as an upper bound.

## Open questions (answer in your own words)
1. I think the weak point of A is that a time measured across the process boundary says little
   about the product. Where do you think the weak point is? Say plainly if I am wrong.
2. Is there an option neither A, B nor C that I have not named?
3. Is "positions of Range objects after scripted edits" even the right signal for questions 1 to 3?
   Scripted edits through the object model may not behave like typing, pasting, or Undo by a user.
   Which user actions can the object model not reproduce, and does that matter here?
4. For question 4, what size and make-up of selection is a fair "large selection", and which
   object model calls are the ones whose cost matters? If you do not know how Word behaves, say so
   rather than constructing a story.

For every factual claim about Word's object model, mark it CITED only if you name the page and
quote a sentence from a page you opened; otherwise mark it UNVERIFIED.

## Reply contract
Keep your chat reply to at most 6000 characters; the complete analysis goes to the file above.
Seats, each under its own heading, "no new findings" if nothing: Axiom Breaker, Cascade Analyst,
Literal Implementer, State Corruptor, Blindspot Auditor. Dropped: Mechanism Gamer, Boundary
Smuggler, Resource Vampire (no gate, trust boundary or resource use in a probe script).

Immediately before your terminal verdict, quote verbatim the last line of
`spikes/bt2/probes.ps1` that carries at least 8 letters or digits. Quote it exactly.

End with exactly one line: `[VERDICT: ALIGNED]` if you agree with the lean, otherwise
`[VERDICT: NEGOTIATE - <one-line reason>]`. Put nothing after the terminal token.
