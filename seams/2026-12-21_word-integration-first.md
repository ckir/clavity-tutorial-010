# Fork: how the translator is hosted in Word, and what runs the model

## Decided so far (by the owner; do not reopen without a substantive reason)

- Product: a Microsoft Word add-in that translates selected text offline, shows the translation
  before replacing the original, and preserves formatting. 19 languages, direct any-to-any.
- Windows desktop Word only. Fully on-device: no network call, ever. Model ships inside the installer.
- Preferred language is C# on .NET 11; the owner said Python may assist if .NET 11 is not enough.
- Hardware floor: Intel Core i3-2310M (2 cores / 4 threads, AVX but NO AVX2, no FMA), 8-16 GB RAM, CPU only.
- Engine: M2M-100 418M, int8, beam 4. Measured on the floor machine with CTranslate2 4.9.4 (Python
  wheel, Intel MKL backend, ISA AVX): about 10-20 s per sentence at beam 4, 4-7 s greedy; peak working
  set 847 MB; model load 2.3-3.2 s; 2 threads is faster than 4.
- Preview is sentence-by-sentence (each sentence appears as it is finished).
- First release is translation only (no proofreading / writing improvement).
- The model drops trailing sentences when a segment holds several sentences, so the add-in must split
  text into single sentences itself.

## Verified facts that constrain the fork

- Microsoft Learn, "Get started programming VSTO Add-ins": Office add-ins "cannot be created with
  .NET Core and .NET 5+"; VSTO/COM add-ins run on .NET Framework 4.8 only. So .NET 11 code cannot be
  loaded inside WINWORD.EXE as a managed add-in.
- CTranslate2 4.9.4 has Python and C++ APIs only; there is no official .NET binding.
- Dev machine: Office ProPlus 2021 x64 (16.0.20326), .NET SDK 10.0.102 and 11.0.101, Python 3.14.

## Fork 1 - the Word-side host

- H1. VSTO add-in on .NET Framework 4.8 (ribbon + custom task pane), thin; talks to a local .NET 11
  engine process over a named pipe. Full Word object model (Range, formatting runs, tracked changes).
- H2. Plain COM add-in (IDTExtensibility2 + IRibbonExtensibility, .NET Framework 4.8, no VSTO runtime),
  same split with a local engine process.
- H3. Office.js web add-in (task pane in WebView2) whose pages and API are served from localhost by the
  .NET 11 process; manifest sideloaded or deployed by an administrator.

## Fork 2 - what runs the model

- R1. Python sidecar: embedded Python + the ctranslate2 wheel, packaged with the installer, driven by
  the .NET 11 process (or being the engine process itself).
- R2. Native CTranslate2 C++ library behind a small C wrapper, called from .NET 11 by P/Invoke.
- R3. ONNX Runtime with its official .NET package and an ONNX export of M2M-100 (all-.NET, but speed
  on an AVX-only CPU is unmeasured, and beam search must be implemented in C#).

## Goal and success criterion

Goal: the smallest, most robust design that an ordinary user can install with one installer and that
keeps Word responsive while a sentence takes 10-20 s.
Success: (a) installs per-user or per-machine without manual steps beyond running the installer;
(b) Word UI never blocks during translation and a translation can be cancelled; (c) replacing the
original keeps character and paragraph formatting; (d) no network access at any point; (e) per-sentence
speed no worse than the measured CTranslate2 figures.

## My current lean (challenge it)

H1 or H2 for the host (the COM object model gives the most control over formatting runs, and needs no
localhost web server or certificate), with R2 as the target runtime and R1 as the fallback if building
CTranslate2 from source for Windows proves costly. I have NOT measured R3.
