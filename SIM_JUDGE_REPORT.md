# SIM-JUDGE REPORT — u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802

- Model proxy: deepseek/deepseek-v4.1-flash:free (deepseek; BUKAN juri asli z-ai/glm-5.3-flash — sinyal RELATIF, bukan prediksi rank)
- NEW: /tmp/sim/oneliner-new
- OLD: /tmp/sim/oneliner-old
- REF: REF-Oneliner-I — known result: builder internal I, round-robin 2-2
- Panggilan deepseek: 4 (max 8/run) | token total: 21564
- Panel win rate NEW: 0.50 (1.0/2 duel)

## Verdict: WORTH SUBMIT (weak)

new beats old, but loses most reference duels: the revision is a real improvement yet still below published top entries; submit if the cutoff is near, otherwise iterate on the reference-duel reasons

## Duel

### NEW vs OLD

- call order NEW-first: winner OLD margin +2, deciding criterion #2; reason: B wins because its final-word twist is stronger and its wording is tighter; A is natural but the punchline is less sharp and 'at 2 a.m.' is not doing essential work.
  - k1: tie — Both are one-line programmer jokes with recognizable bug/ticket/repo details.
  - k2: B — B's punchline lands on the final words; A's twist is clear but less sharp.
  - k3: tie — Both are readable without footnotes or a second pass.
  - k4: tie — Both sound like spoken anecdotes rather than definitions.
  - k5: B — B's words all serve the setup and punchline; A's 'at 2 a.m.' is slightly removable.
- call order OLD-first: winner NEW margin +3, deciding criterion #1; reason: B wins on the first criterion as the more recognizable and cleaner one-line programmer joke, and it is also clearer and more natural.
  - k1: B — B is a cleaner, more recognizable one-line programmer joke; A's repo/timer image is slightly muddled.
  - k2: tie — Both land their twist at the final words without telegraphing it.
  - k3: B — B is immediately clear; A's 'timer in the repo' is slightly confusing.
  - k4: B — B sounds like a real late-night debugging anecdote; A feels more constructed.
  - k5: B — B's words all serve the joke; A's 'in the repo' is unnecessary and muddles the image.
- **hasil duel: NEW (avg margin +0.5)**

### NEW vs REF-Oneliner-I

- call order NEW-first: winner REF-Oneliner-I margin +2, deciding criterion #2; reason: B wins on the twist and clarity: the Stack Overflow confession lands cleanly at the last words, while A's joke is a bit more convoluted.
  - k1: tie — Both are recognizable one-line programmer jokes.
  - k2: B — B's final confession is a sharper, cleaner twist than A's delayed confusion.
  - k3: B — B reads instantly, while A's logic can require a second pass.
  - k4: tie — Both sound like something a programmer would actually say.
  - k5: B — B is tighter; A's setup has slightly more explanatory padding.
- call order REF-Oneliner-I-first: winner REF-Oneliner-I margin +2, deciding criterion #2; reason: Both qualify as one-line programmer jokes, but A's last-word twist is sharper and less telegraphed by its setup, giving it the edge on criterion 2.
  - k1: tie — Both are one-line programmer jokes recognizable to programmers.
  - k2: A — A's final admission delivers a cleaner reversal; B's twist is slightly more expected from its setup.
  - k3: tie — Both are clear on first read without explanation.
  - k4: tie — Both sound like natural spoken anecdotes.
  - k5: tie — Both are tightly worded, with no major wasted words.
- **hasil duel: REF-Oneliner-I (avg margin -2.0)**

## Framing yang direplikasi (RULES.txt kit, dossier-view/v1)

- Contact sheet: cover di atas muat 768x480, sisanya sebaris di bawah di sel kecil (140px), tidak pernah diperbesar; satu JPEG per entry.
- Outline: outline.txt bila ada, else teks dossier.json dipotong ~3.500 karakter, else daftar file + deklarasi pertama.
- Duel: tanpa seri, margin 1-5, 2 panggilan (dua urutan), skor = rata-rata; kriteria pertama yang berbeda memutuskan kecuali kriteria berikut berbeda jauh lebih besar.

## Batasan jujur

- Model proxy (deepseek) seleranya BERBEDA dari juri asli (GLM-5.3-flash). Sim mengukur 'apakah revisi mengalahkan versi lama / referensi DI MATA MODEL INI', bukan rank asli.
- 4 anchor house tidak diketahui (screenshot/dossier mereka tidak tersedia), jadi tidak ada kalibrasi win rate absolut.
- Dinamika playoff/Swiss (Thankful: 3 game Swiss tidak cukup masuk playoff) tidak bisa disimulasikan dari duel.
- 1-2 duel per pasangan = sampel kecil; ulangi panel bila hasilnya split/imbang sebelum mengambil keputusan submit.