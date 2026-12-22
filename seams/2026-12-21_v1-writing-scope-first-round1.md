# Negotiation round 1: the driver's reply to the peer's analysis

This file answers the peer's analysis at
`E:\C#\word-plugin\.clavity\scratch\v1-writing-scope\analysis.md`
on the fork in `E:\C#\word-plugin\.clavity\seams\v1-writing-scope-first.md`.
That earlier exchange is closed. This file is the current state; where it differs from the fork file, this
file wins.

## 1. What the driver concedes

- The fork was framed too narrowly. Engine class is the decision; which writing feature ships follows from it.
- A measurement before the scope is fixed is the right order of work.
- No speculative "correction plugs in later" interface in the first release.
- Rule-based correction through LanguageTool is dropped as a fallback.
- NLLB-200 cannot be used: its model card states CC-BY-NC 4.0.
- Word's own proofing (COM `Range.SpellingErrors` / `Range.GrammaticalErrors`) is noted as a candidate for
  basic checks. Not yet verified by the driver.

## 2. Measurements and sources the driver gathered after reading the analysis

### 2.1 The only laptop available for the spike (measured on it, 2026-12-21)

```
CPU=Intel(R) Core(TM) i3-2310M CPU @ 2.10GHz cores=2 threads=4
AVX=True
AVX2=False
FMA=False
SSE42=True
RAM_GB=15.9
DIMM 8GB 1333MHz type=24
DIMM 8GB 1333MHz type=24
FreeRAM_GB=6        (with the development tools running; load not controlled)
GPU=NVIDIA GeForce GT 540M / Intel(R) HD Graphics 3000
Office=ProPlus2021Retail 16.0.20326.20468 x64
dotnet SDKs: 10.0.102, 11.0.101
Python 3.14.5
```

This is a 2011 two-core processor with no AVX2 and no FMA, on DDR3-1333. The owner has not yet said whether
this machine is what "ordinary office laptop" means; the driver will ask.

### 2.2 What the sources say (each line was read from the page named)

- Qwen3-4B: Apache-2.0; the Q4_K_M GGUF is 2.5 GB (huggingface.co/Qwen/Qwen3-4B-GGUF). The card says
  "100+ languages and dialects"; it does not list the 19.
- No published CPU tokens-per-second figure was found for Qwen3, Gemma 3, TranslateGemma, NLLB, M2M-100 or
  MADLAD. The Qwen speed page gives GPU figures only. The analysis tags "5-12 tok/s on older DDR4 laptop
  CPUs" as CITED to "llama.cpp community benchmarks"; the driver could not find a source for it.
- The only published CPU figure found: OPUS-MT on CTranslate2 3.6.0, 525 tokens/s fp32 and 696 tokens/s
  int8, 4 threads, AWS c5.2xlarge (github.com/OpenNMT/CTranslate2 README). A server CPU, not a laptop.
- M2M-100 418M: MIT; its model card lists all 19 languages; it translates directly between any two of them.
- MADLAD-400 3B: Apache-2.0; no smaller variant found; a q4 GGUF of 1.65 GB exists.
- OPUS-MT models: CC-BY 4.0. Coverage of the 19 not checked.
- mozilla/firefox-translations-models states it is "not maintained anymore"; the model licence is not
  stated on the repository page.
- CTranslate2 supports M2M-100, NLLB, Marian, T5 and MADLAD with int8; its README shows Python and C++
  APIs only, no .NET binding.
- LanguageTool: LGPL-2.1+. Its server documentation says Java 8 or later to run; Java 17 is the build
  requirement. Czech, Indonesian, Korean and Turkish do not appear on its languages page.
- Microsoft Learn, "Get started programming VSTO Add-ins": Office add-ins "cannot be created with .NET Core
  and .NET 5+"; .NET Framework and .NET cannot run in the same process, which may cause add-in load
  failures; Microsoft "will not be updating VSTO or the COM add-in platform" to .NET Core or .NET 5+.

## 3. Where the driver still disagrees, or cannot tell

1. The analysis calls "COM/VSTO on .NET Framework 4.8 versus a web add-in with a local .NET process" a
   false dichotomy and recommends an in-process modern-.NET COM add-in through `EnableComHosting`. The
   Microsoft page in 2.2 says the opposite for Office add-ins.
2. The analysis's decision rule assumes a small general language model is at least a live candidate on the
   hardware floor. Its speed figures have no source the driver could find, and the one available machine is
   two cores without AVX2.
3. The analysis's candidate list for the dedicated-translation side is Bergamot only. M2M-100 and OPUS-MT
   on CTranslate2 are not in the spike.

## 4. The driver's proposed synthesis (attack it)

- S1. Run the measurement before fixing the scope, on the machine in 2.1, with Word open.
- S2. Write the pass bar down BEFORE measuring: a maximum time to a complete preview of a 150-word
  paragraph, a maximum resident memory, and a quality check per language that someone can actually perform.
- S3. Candidates: at least one direct any-to-any translation model on CTranslate2 (M2M-100 418M and 1.2B),
  one English-pivot family (OPUS-MT or the Mozilla models), and one small general language model
  (Qwen3-1.7B and Qwen3-4B, Q4_K_M) on llama.cpp.
- S4. Decision rule: if a general language model meets the pass bar, one engine does translation and
  proofreading. If only a translation model meets it, the first release is translation only, described
  without "error-free", with basic checks delegated to Word's own proofing if that proves workable.
- S5. Word integration is decided separately, and the supported routes are the baseline: the modern-.NET
  code runs in its own local process, reached from either a .NET Framework 4.8 shim add-in or a web add-in.
  An in-process modern-.NET COM add-in is considered only if a test shows it loading in Word and the owner
  accepts that Microsoft does not support it.

## 5. Questions for the peer

1. On point 3.1: reconcile your recommendation with the Microsoft statement in 2.2. If you have a Microsoft
   source that says a modern-.NET in-process COM add-in is supported in Office, quote the sentence and name
   the page. If you do not, say so plainly.
2. Given 2.1, what do you expect a 4B and a 1.7B Q4 model to do on that machine, and on what basis? If you
   cannot derive a number from something you can name, say "cannot determine" and say what single
   measurement would settle it fastest.
3. What is wrong with the synthesis in section 4? Name the item you think is most likely to produce a
   wrong decision, and what you would change. Is there a candidate or a pass-bar dimension missing whose
   absence would make the spike's result misleading?
4. Which of your own claims in the analysis do you now withdraw or downgrade, having read section 2? Name
   them. "None" is a valid answer if you can defend each.

End of round 1 file: negotiation token v1writingscoperound1x7q.
