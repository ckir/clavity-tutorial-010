# Consult: how the add-in finds tracked changes and comments, now that listing them is measured as slow

REVIEW-ONLY. Do not edit, create, move, or delete any file, except the one reply file
`.clavity/scratch/stage3-listing/analysis.md`. Do not run mutating commands. Do not start Word.
You may decline or say you need more.

## Read these yourself
- `docs/superpowers/build-tests/2026-12-22-stage3-findings.md` (section 2 and "What this means for the spec")
- `docs/superpowers/specs/2026-12-21-word-translator-design.md`: section 5.4, 6.1, section 7 steps 2-3 and the Replace steps, 7.2, section 10 rows "Long selection", "Comments", "Tracked changes"
- raw: `docs/superpowers/build-tests/2026-12-22-stage3-timing-r3-run1-split-1.json` and its siblings

## Goal and success criterion
After the Start click the add-in must (a) refuse a selection that holds unaccepted tracked deletions
(the fallback of 7.2), (b) know which segments overlap a comment, and at Replace (c) notice a segment
that has gained a comment or tracked change since. Word must not be blocked for more than 1 s at a
time (spec 7 step 3, section 10). Selection limit: 200,000 characters, 1,000 segments.
The measured facts in the findings file say the `Revisions` loop and per-range counts cannot meet that.

## Options I can see (none chosen; evenly stated)
1. One-call counts only. Refuse at Start when `selection.Revisions.Count` is above zero, which widens
   the 7.2 fallback from tracked deletions to every unaccepted tracked change. Comments: `Comments.Count`
   in one call, then the loop over comments only when there are some.
2. Read `WordOpenXML` of the selection (whole, or paragraph by paragraph) and find deletions,
   insertions and comment ranges in the XML, mapping them to segments.
3. Keep listing through the object model, and change the rule instead: a lower size limit when the
   selection holds tracked changes, or a longer permitted block with a progress message.
4. Something else.

## Open questions (answer in your own words)
1. Where do you think each option breaks? Name the weakest point of each, and say which measured
   figure in the findings file you rest that on.
2. Is there an option neither the list above nor the spec names?
3. Is "Word not blocked for more than 1 s" the right thing to be protecting here, or is the frame wrong?
4. For the Replace-time recheck (c), what would you do, given 57-160 ms per segment for per-range counts?
5. The findings file reports that creating a range costs about 12 ms and one step of the Revisions
   loop about 130 ms, cause not found. If you cannot explain this, say so plainly rather than
   constructing a story. If you have a hypothesis, say what measurement would confirm or kill it.

Tag every claim about Word's behaviour as MEASURED-IN-FILE (cite the line of the findings file) or
UNVERIFIED. A claim from memory or documentation you did not open is UNVERIFIED.

## Reply format
Seat a small panel (Axiom Breaker, Cascade Analyst, Literal Implementer, Mechanism Gamer; name any
you drop and why), each under its own heading, "no new findings" where true.
Keep your chat reply to at most 6000 characters. Write the complete analysis to
`.clavity/scratch/stage3-listing/analysis.md` - writing that one file is the only exception to "do not
create any file" - and let the chat reply carry only a one-line summary per seat, your recommendation,
then the echo, then the terminal token.
Immediately before your terminal verdict, quote verbatim the last line of this file that carries at
least 8 letters or digits. Quote it exactly.
Put nothing after the terminal token. It must be the LAST thing in your reply. End with exactly one of
`[VERDICT: ALIGNED]`, `[VERDICT: NEGOTIATE - <reason>]`, `[VERDICT: REJECTED - <reason>]`.

End of brief: stage 3 listing consult, 2026-12-22.
