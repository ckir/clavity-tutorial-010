# Fork: what "improve your writing" does in the first release

Project: a Microsoft Word add-in that translates text inside Word, fully on-device.
Repository state: empty (README + .gitignore only). No code, no spec. This is a design-phase fork.

## Product brief (owner's words, condensed)

- "The most accurate and nuanced machine translator directly in Word."
- No external services: translate whole documents, work on drafts, deliver final work at a professional level.
- Select text and translate it in seconds.
- See the translation before replacing the original text.
- Preserve the original text formatting.
- "Improve your writing and create error-free texts."
- 19 languages: English, Arabic, Chinese (Simplified), Czech, Dutch, French, German, Indonesian, Italian,
  Japanese, Korean, Polish, Portuguese, Russian, Spanish, Swedish, Turkish, Ukrainian, Greek.

## Decisions the owner has already made (settled, but you may challenge them with a substantive reason)

1. Fully on-device. No document text leaves the machine. No cloud call of any kind.
2. Stack: .NET 11, with Python allowed to assist where .NET is not enough.
3. Host: Windows desktop Word only. No Mac, no Word on the web.
4. Hardware floor: any ordinary office laptop, CPU only, 8-16 GB RAM, no dedicated GPU.
   The owner chose this over the driver's recommendation of a GPU/NPU tier.

## The fork

Decision 4 points the translation side at small dedicated translation models. Those translate; they do not
correct or rewrite. So what does "improve your writing and create error-free texts" do in the first release?

- Option A - leave it out of the first release. Ship translation (select, preview, replace, formatting
  kept) first. Writing improvement becomes its own later sub-project with its own design.
- Option B - error correction only. Spelling, grammar, punctuation, shown as suggestions the user accepts
  or rejects. Rule-based checking plus small models on CPU. Coverage likely uneven across the 19 languages.
- Option C - correction plus rewriting (clarity, tone, fluency). Needs a general language model; on an
  8 GB CPU-only laptop that means a small one, slow, and weaker in the less common languages.

Driver's current recommendation: Option A, with the engine interface designed so a correction component
plugs in later. Fallback if error-free output must ship on day one: Option B. The driver would not promise C
on the chosen hardware floor.

## What the driver has NOT verified (treat as unverified, do not assume)

- Which on-device translation models actually cover all 19 languages at usable quality on CPU, their real
  download sizes, their licences (commercial use), and their per-sentence latency on a laptop CPU.
- Whether any rule-based or small-model grammar checker covers all 19 languages offline, and under what
  licence.
- What a small general language model actually achieves on CPU with 8 GB RAM for rewriting in, for example,
  Greek, Ukrainian, Czech, Indonesian.
- How the add-in will talk to Word (classic COM/VSTO on .NET Framework 4.8 versus a web add-in with a local
  .NET 11 process). That is a separate fork and is not decided here, but say so if it changes your answer.

## Goal and success criterion

Goal: pick a first-release scope that produces a product the owner can honestly describe with the brief
above, on the chosen hardware floor.

Success criterion (checkable): a user on an 8 GB CPU-only laptop selects a paragraph, sees a translation
preview within a few seconds, and replaces the original with formatting kept; and every capability the
first release advertises works acceptably in all 19 languages, or is plainly labelled as limited.

## Open questions for the peer

1. The driver's guess is that the weakest point of Option A is commercial, not technical: the brief names
   writing improvement as a headline feature, and deferring it may ship a product the owner does not
   recognise as theirs. Where do you think the weakest point of A is? Say plainly if the guess is wrong.
2. Is there a disposition that neither this file nor the driver has named? The fork is written as three
   options; say what the fourth is, if there is one.
3. Is "which writing features ship first" even the right question? Consider whether the fork is really
   about the engine class (dedicated translation model versus small general language model for
   everything), or about something else entirely.
4. Which claims in this file do you believe are false or out of date? If you cannot support a claim about
   a specific model, size, licence or speed from something you can cite or measure, say so plainly rather
   than constructing a story.

End of fork file: consult token v1writingscope20261221.
