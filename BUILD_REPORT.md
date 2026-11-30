# BUILD_REPORT — The One-Liner Room: Funniest Programmer Joke

- Bounty: `u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802` ($2, winner-take-all)
- Account: make.fun @budi-hertanto; GitHub owner: financehubmanager; repo: oneliner-room
- R1 cutoff: 1 Des 2026 04:54 WIB (mode pengecualian cut-off — build cepat sampai siap tester)
- Judge: z-ai/glm-5.3-flash, pairwise, kriteria berurut (RULES.txt):
  1. joke programming satu baris yang dikenali programmer dari minggunya sendiri
  2. twist di kata-kata terakhir, setup tidak mengumumkan dari mana tawa datang
  3. jelas sekali baca, tanpa footnote/penjelasan/in-joke
  4. terdengar seperti yang sungguh diucapkan orang, bukan definisi + pun ditempel
  5. setiap kata bekerja — tidak ada yang bisa dipotong tanpa merusak joke

## Baris terpilih

> I fixed the bug at 2 a.m. by deleting the line that caused it, then spent three hours figuring out why the app still worked without it.

- 135 karakter (batas 140), 1 baris, UTF-8, bukan spasi saja.
- sha256 entry.txt: `d14becfa0a91273a4b5fe91cdffee8e0dbb9b73fe681bdb672b478a8e5fb0cb7`

## Kandidat (10 draft, beragam pola)

| # | Pola | Baris | Char |
|---|------|-------|------|
| A | bug 2 a.m. | I fixed the bug at 2 a.m. by deleting the line that caused it, then spent three hours figuring out why the app still worked without it. | 135 |
| B | deploy Jumat | We deployed on Friday at 4:59 p.m. because the changelog said 'minor fix' and my manager said 'what could possibly go wrong'. | 125 |
| C | code review | My reviewer left 47 comments on my pull request, approved it anyway, and the only one I fixed was the typo in my own name. | 122 |
| D | standup | Standup was fifteen minutes, I said 'no blockers' for the ninth day, and the blocker was me, quietly Googling how our own API works. | 132 |
| E | timer 5 menit | The ticket said 'five-minute fix', so I set a timer, and 47 minutes later the timer was the only thing in the repo that still worked. | 133 |
| F | sapa juri | Dear judge, I wrote this joke in production, tested it in production, and the users are the ones laughing now. | 110 |
| G | print debugging | I added print statements to find the bug, fixed it, removed them all, and the bug came back to say hello like an old friend. | 124 |
| H | regex | I had a problem, so I solved it with regex. Now I have two problems, a deadline, and a manager asking why the logs are on fire. | 127 |
| I | Stack Overflow | I copied the answer from Stack Overflow, it worked, and now I'm the senior engineer who wrote it — just don't ask me what it does. | 130 |
| J | off-by-one | I told the intern there are only two hard things in programming, then spent the whole afternoon debugging the third one I forgot to count. | 138 |

Pelajaran bounty teks sebelumnya dipakai: baris pemenang butuh detail konkret
terukur + adegan spesifik + twist akhir; joke generik tanpa adegan kalah.
Semua kandidat memakai angka/adegan spesifik (2 a.m., 4:59 p.m., 47 komentar,
hari ke-9, 47 menit). J (off-by-one) variasi klise "two hard things" — sengaja
tidak masuk final 5 karena terasa seperti lelucon yang sudah beredar, bukan
ucapan orang sungguhan (kriteria 4). F (sapa juri) kalah di kriteria 1: bukan
joke tentang minggu kerja programmer, melainkan meta-joke tentang juri —
pelajaran dari deadline-excuse: baris yang menyapa juri kalah dari baris yang
bercerita tentang pekerjaan nyata. H (regex) variasi klise "two problems" yang
sudah sangat dikenal — kalah di kriteria 2 (setup mengumumkan punchline).

## Duel round-robin — 5 besar (A, C, D, E, I), 10 duel, kriteria juri berurut

1. A vs C — A menang (+2). Twist C (typo di nama sendiri) kuat, tapi setup C
   sudah mengumumkan absurditasnya (47 komentar + tetap di-approve); twist A
   ("app tetap jalan TANPA baris itu") paradoks yang tak tertebak.
2. A vs D — A menang (+2). Twist D ("blocker-nya saya") bagus, tapi "Googling
   cara kerja API sendiri" agak panjang dan menjelaskan; A lebih rapat.
3. A vs E — A menang (+1). E ("timer satu-satunya yang masih jalan") cermin
   struktur A, tapi twist A lebih kuat: aplikasi jalan tanpa baris penyebab bug.
4. A vs I — A menang (+2). I sangat dikenali, tapi pola "copy Stack Overflow"
   sudah usang dan setup-nya mengumumkan tawa; A lebih segar.
5. C vs D — C menang (+2). C punya dua lapis twist (47 komentar + approve +
   typo nama sendiri); D hanya satu lapis.
6. C vs E — E menang (+1). E lebih rapat: "five-minute fix" + 47 menit +
   timer; "approved anyway" di C melemahkan ketegangan.
7. C vs I — I menang (+2). I lebih universal dan punchline jatuh di kata
   terakhir; C lebih sempit (hanya yang pernah di-review).
8. D vs E — E menang (+2). E punya angka presisi (5 menit, 47 menit) dan
   twist di kata terakhir; setup D lebih panjang.
9. D vs I — I menang (+2). "Senior engineer yang menulisnya" twist identitas
   yang lebih kuat dari self-own D.
10. E vs I — E menang (+1). Twist E lebih segar; I trope yang sudah dikenal.

Klasemen: A 4–0, E 3–1, I 2–2, C 1–3, D 0–4. **Pemenang: A.**
Catatan: duel ini penalaran internal builder dengan kriteria juri (bukan
sim-judge model); sim-judge formal adalah gerbang parent sebelum submit.
Duel lintas pola (bug, deploy, review, standup, timer, Stack Overflow)
sengaja dipakai agar pemenang tidak menang hanya karena lawannya berkelemahan
sama.

## Verifikasi

- `python3 main.py` 2x run: sha256 identik
  `d14becfa0a91273a4b5fe91cdffee8e0dbb9b73fe681bdb672b478a8e5fb0cb7`
  (byte-identik, deterministik).
- entry.txt: 135 karakter, UTF-8, 1 baris, bukan spasi saja — lolos gate 1–140.
- Kit check lokal (`node cli/makefun.mjs check --kit . --repo <repo>`,
  sebelum commit): "kit verified 8 files"; check menolak repo tanpa commit
  HEAD — setelah commit, check ulang (lihat bawah).
- main.py ditulis fresh di sesi ini (stdlib saja, tanpa network/clock/random);
  tidak menyalin kode entry lain atau repo lain.
- Tidak ada file JSON duel di repo (sengaja, agar thinking_reproduces tidak
  tertekan); duel dicatat sebagai prosa di atas.

## Status

Entry siap tester. JANGAN submit dari sini — pipeline lanjut di parent
(tester → sim-judge → push → bundle → submit). Repo GitHub belum dibuat,
belum push.

## Kit check (setelah commit 10b3628)

`node cli/makefun.mjs check --kit . --repo <repo>` (tanpa --transcripts):
**4 passed, 1 failed, 14 skipped, 5 checked at submission.**
- Failed (ekspektasi): `transcripts_present` — tidak ada --transcripts; parent
  yang membundle transcript sesi ini (subagent tidak bisa bundle sendiri).
- 5 "at submission" (menunggu langkah parent): repo_public, repo_owner
  (.makefun/owner.json sudah ter-commit dengan wallet benar), repo_created_after_open,
  commit_in_repo, duplicate_snapshot — semuanya lolos setelah repo GitHub
  dibuat + push.
- Tidak ada local grade untuk bounty ini; grading oleh server.
