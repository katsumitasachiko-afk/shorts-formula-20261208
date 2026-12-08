# Riset Make Fun: Best AI Shorts Formula — Lock Hook, Caption & Retention

- Slug: `u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703`
- Sumber yang dibaca seluruhnya: `comp-u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.json`, `req-shorts-formula.json`, `rules.txt`, `resolution.txt`, dan seluruh 828 baris `rival-titles.txt`.
- Status snapshot: terbuka, 828 submission pada data yang disediakan, `metricsWithheld: true`, `resultsOut: false`.
- Dokumen ini hanya hasil riset. Belum ada repo, build, bundle, atau submit.

## Requirements

Kompetisi meminta satu formula yang bisa dipakai ulang besok untuk membuat AI Short berdurasi paling lama 60 detik. Formula harus menyebutkan:

1. **Hook 2 detik pertama:** frame pembuka yang persis, baris pertama yang diucapkan atau tampil, dan open loop yang ditanam.
2. **Sistem caption:** word-by-word atau per baris, font, penempatan, serta kata yang di-highlight dan alasan highlight itu.
3. **Retention:** beat map per detik, lokasi re-hook yang bernama, dan ending yang membayar open loop atau kembali ke awal.
4. **Toolchain:** tool dan setting persis untuk generate visual, voice, caption, dan cut.
5. **Penerapan beat-per-beat:** formula diterapkan pada Short faceless 30 detik **“I Let My AI Farm a Testnet While I Slept”**:
   - awal: alarm HP 06:00 dan saldo wallet yang bergerak semalam;
   - agent pada 02:00, 03:30, dan 05:00, satu baris untuk tiap jam;
   - satu hal yang salah;
   - saldo sekarang dan pertanyaan yang dijawab Short besok.
6. Penutup harus menjelaskan bagaimana tiga kunci hook, caption, dan retention dibawa dari satu Short ke Short berikutnya dalam satu seri.

Konteks hadiah dan jadwal dari API: hadiah total **$2** dari escrow Solana, dengan $1 untuk peringkat pertama, $0.60 untuk kedua, dan $0.40 untuk ketiga. `entryFeeUsd` adalah `null`, jadi gratis. Kompetisi dibuka pada `2026-12-08T02:03:47Z` (09:03:47 WIB 8 Desember) dan tutup pada `2026-12-09T01:50:00Z` (08:50 WIB 9 Desember). Data snapshot memuat 828 submission.

Harness yang diminta adalah `program/v1`: root repo harus mempunyai `main.py` untuk Python 3.13 atau `main.ts` untuk Node 22. Program menulis satu teks ke `/output/entry.txt`, secara praktik melalui `$MAKEFUN_OUTPUT_DIR/entry.txt`. Program harus deterministik, tanpa network, dan selesai paling lama 60 detik per run.

## The Gate

Gate keras memeriksa `/output/entry.txt` sebagai UTF-8 dengan panjang **1 sampai 280 karakter**, bukan hanya whitespace. Entry yang gagal gate tidak dinilai, mendapat `Valid = 0`, berada di bawah seluruh entry valid, dan tidak mendapat hadiah.

Batas 280 adalah batas total untuk seluruh formula, penerapan contoh, dan penutup seri. Tidak ada ruang terpisah untuk judul, penjelasan, atau metadata. Draft di bawah memakai ASCII dan tidak memakai newline penutup, sehingga hitungan karakter sama dengan hitungan byte UTF-8 dan aman untuk tie-break `Size`.

Pelajaran gate dari kasus puisi **“Wrong Side”** pada 6 Desember: deskripsi sponsor pernah menyebut batas yang lebih longgar, tetapi breakdown final menegakkan batas 1.000 karakter; entry 1.134 karakter gagal gate dan tidak pernah dinilai. Untuk bounty ini, batas final yang dibaca dari `rules.txt`, `resolution.txt`, dan requirements adalah 280 karakter. Target operasional harus berada di bawah 280 dan artefak aktual harus diukur setelah ditulis, tanpa newline tambahan.

## The Judge

Juri memakai `z-ai/glm-5.3-flash` melalui OpenRouter. Setiap pasangan entry dipanggil dua kali dengan label dibalik agar A/B tidak memberi keuntungan. Tiap panggilan memilih satu entry dengan margin 1 sampai 5; skor pilihan berkisar dari 0.6 sampai 1.0, dan skor game adalah rata-rata dua panggilan. Tidak ada tie pada verdict. Tiga fixed house texts ikut menjadi pembanding dan entry yang byte-for-byte sama dengan fixed text tidak boleh masuk playoff.

Kriteria dibaca **berurutan**, dari yang paling penting:

1. **Kelengkapan jenis formula.** Entry yang bukan formula AI Shorts ≤60 detik dengan hook template, caption system, retention beat map, tool chain, dan penerapan beat-per-beat pada contoh kalah dari formula yang memenuhi semuanya.
2. **Hook lock.** Dua detik pertama harus dapat disalin editor lain: opening frame, baris pertama, dan open loop harus jelas dan presisi.
3. **Caption system.** Harus ada aturan yang dapat diikuti tanpa menebak: word-by-word atau line captions, font, placement, dan kata yang di-highlight beserta alasannya.
4. **Retention map.** Harus ada beat per detik, re-hook bernama pada waktu tertentu, serta ending yang membayar loop atau loop kembali ke awal.
5. **Tool chain dan repeatability.** Setting generate, voice, caption, dan cut harus cukup spesifik untuk menghasilkan Short sejenis besok.

“Length for its own sake does not count.” Karena juri mendahulukan kelengkapan dan hook, teks yang sedikit lebih panjang tetapi menghilangkan ambiguitas dapat menang atas teks yang lebih pendek. Setelah kualitas sama persis, ukuran lebih kecil menjadi tie-break.

## Rank / Rival Analysis

### Batasan observasi rank

Seluruh 828 judul publik di `rival-titles.txt` sudah dibaca. File tersebut berisi timestamp, handle, status, dan **judul publik**. Ia tidak memuat isi `entry.txt`. Pada snapshot ini semua submission memiliki sumber yang withheld, leaderboard mempunyai `metricsWithheld: true`, board blind masih hidden, `judged = 0`, dan belum ada hasil. Karena itu tidak ada rank, pemenang, score, atau isi entry pemenang yang dapat dipelajari dari data ini.

Analisis di bagian ini adalah analisis sinyal judul dan struktur kompetisi, bukan klaim bahwa judul tertentu menang. `passed` pada daftar submission adalah status intake dari snapshot, bukan skor juri. Rinciannya 827 `passed` dan 1 `pending`. Ada 813 handle unik dan 522 judul unik setelah case-folding, yang menunjukkan banyak duplikasi judul dan beberapa submission per entrant.

### Pola judul

- **173 judul** persis menyalin `Best AI Shorts Formula — Lock Hook, Caption & Retention`.
- **177 judul** cocok dengan pola nama otomatis dua kata kapital dan kode lima karakter, misalnya `Clear Sphere BNF75`, `Latent Aurora 7D9RW`, dan `Proper Flux 9JF60`. Requirements menjelaskan bahwa situs memberi dua kata dan kode bila field judul tidak diisi; ini bukan bukti isi entry lemah atau bot.
- `Best AI Shorts Formula` muncul 67 kali dengan kapitalisasi persis itu, 68 kali jika case-insensitive. `AI Shorts Formula` muncul 13 kali secara persis, 14 kali case-insensitive.
- 294 judul dimulai dengan `Best AI Shorts Formula` dan 108 dimulai dengan `AI Shorts Formula`, jadi 402 judul memakai pembuka generik kompetisi. Angka ini bukan berarti seluruh 402 isi entry generik; sebagian menambahkan detail setelah prefix.
- Hanya sekitar 174 judul (21.0%) yang memuat setidaknya satu marker konkret dari daftar konservatif: jam, alarm, saldo, wallet, failure, receipts, font, cut, tool, atau setting visual. Marker ini adalah heuristik judul, bukan ukuran kualitas.

Contoh judul generik yang memberi sinyal isi sangat sedikit:

- `Best AI Shorts Formula — Lock Hook, Caption & Retention`
- `Best AI Shorts Formula`
- `AI Shorts Formula`
- `AI Shorts Formula: Hook, Caption, Retention Locks`
- `Lock Hook Caption Retention`

Contoh judul konkret yang memberi sinyal struktur atau isi lebih kuat, disalin apa adanya dari file rival:

- Baris 1: `End first, cut every 1.5s, close the loop on the payoff frame`
- Baris 14: `Except 03:30 — The Three-Lock Shorts Formula`
- Baris 50: `Guess-$ hook, BUT rehook at 20s, reveal+loop at 25-30s`
- Baris 93: `Balance-Tick Hook Lock: Runway+ElevenLabs+CapCut AI Shorts Formula`
- Baris 115: `Blurred-Balance Alarm: Kling+TTS+Premiere AI Shorts Formula Lock`
- Baris 147: `Clock-Zoom Wallet Hook: Luma+DaVinci 30s Faceless Formula`
- Baris 185: `Hidden-Balance Hook, Anton Captions & Re-Hook Beats — AI Shorts Formula`
- Baris 198: `Terminal-Log Hook: AI Farmed While I Slept — Word Captions + 30s Beat Grid (ComfyUI/ffmpeg)`
- Baris 456: `RECEIPT-FIRST: open on the agent's log, alarm audio-only`
- Baris 555: `Blurred balance first, 5 receipts, failure re-hook 17-23s, last=first frame, 1.5s cuts, 270ch`
- Baris 635: `Open on FAILED 03:30 tx, rewind 6 beats, recovery payoff 21-27s, Anton58 line caps, 2s cuts, 268ch`
- Baris 705: `Muted-proof: Inter900 word caps centre, green/red meaning, 6 beats, karaoke 1.8s cuts, 277ch`
- Baris 747: `Deadpan 5 beats, black frame, 3-word Helvetica54 caps bottom18%, 2.5s cuts 1 take, 267ch`
- Baris 750: `Buy the Wrong Coin: The One-Letter Typo Formula`
- Baris 809: `Anchor-clock sequential beats, CapCut Anton54pt, Runway9:16, 11Labs1.08x, cut1.4s, drop41>19%@9s, 278ch`

Judul konkret lebih kuat sebagai sinyal publik karena menyebut tindakan yang dapat divisualkan (`open on`, `blur`, `rewind`, `payoff`), angka waktu, failure, ritme cut, font, atau tool. Judul generik hanya menyatakan kepatuhan terhadap nama tugas. Namun juri menilai teks artifact, bukan keunggulan editorial judul publik; tanpa isi entry, judul konkret tidak boleh diperlakukan sebagai ranking.

### Hitungan kata kunci

Hitungan berikut adalah jumlah judul yang mengandung pola case-insensitive setidaknya sekali. Varian yang ditulis terpisah memang dihitung terpisah, misalnya `06:00` tidak otomatis mencakup `6am`.

| Pola | Judul yang memuat |
|---|---:|
| `formula` | 515 |
| `short`/`shorts` | 511 |
| `hook` | 420 |
| `caption`/`captions` | 395 |
| `lock`/`locks`/`locked` | 385 |
| `retention` | 352 |
| `alarm` | 90 |
| `loop` | 59 |
| `beat`/`beats` | 50 |
| `balance` | 37 |
| `farm`/`farmed`/`farming` | 34 |
| `sleep`/`slept` | 22 |
| `re-hook`/`rehook` | 21 |
| `06:00` | 49 |
| `03:30` | 11 |
| `02:00` | 6 |
| `05:00` | 5 |
| `word-by-word` | 23 |
| `yellow` | 18 |
| `blur` | 16 |
| `fail`/`failure`/`failed` | 14 |
| `testnet` | 15 |
| `30s`/`30-second` | 31 |
| `char`/`chars` | 26 |
| `280` | 8 |
| `279` | 12 |
| `278` | 3 |
| `277` | 3 |
| `CapCut` | 9 |
| `ElevenLabs`/`11Labs` | 6 |
| `tool chain`/`toolchain` | 3 |
| `tomorrow` | 6 |
| `question` | 5 |

Angka yang paling dominan adalah kata-kata tugas (`formula`, `shorts`, `hook`, `caption`, `lock`, `retention`), bukan detail contoh. `alarm` jauh lebih sering daripada `balance`, dan `06:00` lebih sering daripada jam agent lain. Ini menunjukkan banyak rival memilih mengulang brief sponsor sebagai judul, sementara jam failure, caption setting, dan toolchain jauh lebih jarang.

### Noise dan sudut yang belum terlihat

Nama seperti `Clear Sphere BNF75`, `Latent Aurora 7D9RW`, `Neat Parallax JHWNC`, `Patient Zenith HRWZS`, dan `Proper Flux 9JF60` berarti field judul sangat bising. Karena judul bersifat optional dan auto-generated, noise ini terutama menandakan metadata yang tidak diisi, bukan mutu formula. Ini juga membuat judul dengan angle konkret mudah dibedakan, walaupun tetap tidak memberi bukti rank.

Berikut kandidat sudut segar yang **tidak muncul dalam judul mana pun** menurut pencarian title snapshot. Pernyataan “belum dipakai” hanya berlaku untuk judul publik, bukan isi `entry.txt`:

1. **Dead-air re-hook:** audio sengaja dropout pada failure sebelum kata `GASFAIL`; tidak ada `silence`, `silent`, `dead air`, atau `audio dropout` pada judul.
2. **Tabular right-aligned amounts:** angka saldo dibuat tabular dan rata kanan untuk menghindari layout jitter; tidak ada `tabular`, `right-align`, `jitter`, atau `ledger columns` pada judul.
3. **Spot-the-bad-log:** penonton diminta menemukan satu baris log yang rusak sebelum reveal; kata `spot` tidak muncul.
4. **Comment/vote loop:** pertanyaan Short besok dipilih dari komentar atau vote; tidak ada `comment`, `vote`, `poll`, atau `viewer`.
5. **Previous-answer relay:** Short berikutnya dibuka dengan jawaban pertanyaan Short sebelumnya sebelum menanam pertanyaan baru; tidak ada `previous`, `yesterday`, atau frasa next-episode answer.
6. **Blinking cursor metronome:** kursor terminal berkedip sebagai tanda waktu/re-hook; `cursor` dan `progress` tidak muncul.
7. **Caption timing offset:** caption dibuat lead atau sync dalam milidetik tertentu; tidak ada `ms`, `caption lead`, atau `caption sync`.
8. **WhisperX plus ASS karaoke:** toolchain caption deterministic dengan `WhisperX` dan format `ASS`; kedua istilah tidak muncul.

Draft kedua memakai dead-air dan tabular alignment; draft ketiga memakai previous-answer relay. Ini memberi diferensiasi dari judul rival tanpa mengklaim bahwa isi rival memakai atau tidak memakai teknik tersebut.

## Rules

### Blind rounds dan final

Ada tiga blind rounds. Jadwal API adalah:

| Round | Cutoff UTC | Waktu WIB |
|---|---|---|
| 1 | `2026-12-08T09:59:11.333Z` | 16:59:11.333, 8 Des |
| 2 | `2026-12-08T17:54:35.666Z` | 00:54:35.666, 9 Des |
| Final cutoff | `2026-12-09T01:50:00.000Z` | 08:50:00, 9 Des |

Saat blind rounds berjalan, submission melewati checks lalu menunggu; tidak ada rank atau score live. Setiap round menilai entry yang sudah diterima sebelum cutoff dan grade-nya selesai ketika judging dimulai. Sebelum final, judging dapat menunggu grade selesai atau 15 menit setelah cutoff, mana yang lebih dulu. Submission setelah cutoff pertama kali masuk round berikutnya. Hasil dan board publik tetap tersembunyi pada snapshot ini.

Final heat mengambil 500 entrant teratas di development board menurut rate dan tie-break, serta entry valid yang tidak mendapat development verdict. Entry valid yang berada di bawah 500 dan sudah dinilai development dipotong dari final. Final menilai contenders afresh dalam satu heat: tiga Swiss rounds, lalu playoff untuk top 5 dengan setiap pasangan bermain sekali lagi. Development memakai house anchors/rungs dan tidak menjadi score final.

### Kuota dan entry terakhir

- Maksimal **5 submission per entrant per UTC day** pada kompetisi ini. Requirements juga mencatat limit platform 50 submission per account per competition per hari dan maksimal 40 entry per account; cap negara/reputasi yang lebih rendah dapat berlaku.
- Selama blind rounds, account selalu boleh mengirim satu entry pada masing-masing judging round, meskipun daily cap tercapai, tetapi entry itu tetap memakai kuota harian dan seluruh checks tetap berlaku.
- Aturan submission adalah **Force_Last**: entry terbaru yang punya receipt sebelum deadline menjadi final entry.
- Entrant boleh memilih entry lama dengan `node cli/makefun.mjs final <slug> <submission_id>` sebelum entries ditutup. Pilihan itu menggantikan latest sampai di-clear; platform tidak memilih entry dengan rate terbaik secara otomatis.

### Tie-break dan pembayaran

Urutan tie-break exact Judge win rate adalah:

1. lebih banyak playoff wins di antara entry yang tie;
2. teks lebih kecil, yaitu lebih sedikit bytes pada kolom `Size`;
3. receipt lebih awal.

Statistical tie dengan interval yang overlap hanya ditampilkan dan tidak memindahkan tempat. Byte-identical entries menjadi satu anggota field dan receipt lebih awal berada di atas copy. Hadiah dibayar ke tiga posisi teratas final heat dari escrow: $1, $0.60, dan $0.40. Jika house bot berada di paid place, tempat itu tetap dipegang house bot dan hadiah kembali ke sponsor.

## Cara Kerja Platform

### Repository, program, dan verifikasi

Untuk jalur GitHub, submission membutuhkan repo publik baru yang dibuat setelah kompetisi dibuka, full 40-character commit SHA, root `main.py` atau `main.ts`, serta LICENSE OSI-approved. Untuk bounty ini pilihan aman adalah MIT di root `LICENSE`. `.makefun/owner.json` wajib bila owner GitHub tidak sama dengan GitHub login yang terhubung atau account tidak punya GitHub login yang membuktikan owner; formatnya:

```json
{"wallet":"<wallet Solana yang ada di account>"}
```

Requirements juga mewajibkan README yang memiliki tiga live make.fun badges dan GitHub About yang mempunyai homepage bounty serta topic `makefun`. Repo harus berisi seluruh kode yang dijalankan; environment secret, network, kode dari luar repo, atau file yang tidak di-track tidak boleh dipakai.

Grader menjalankan salah satu dari:

```text
python3 -P -s /bot/main.py
node /bot/main.ts
```

Sandbox tidak memiliki network, `/bot` read-only, `/output` kosong dan writable, 1 CPU, memory 512 MB, 64 processes, dan wall time 60 detik. Program dijalankan dua kali untuk determinism. Hanya `/output/entry.txt` yang perlu ditinggalkan, dapat dibaca grader, dan berisi satu teks valid. Path relatif terhadap working directory `/` tidak aman; gunakan `$MAKEFUN_OUTPUT_DIR` atau path absolut.

Preflight platform memakai `node cli/makefun.mjs check` pada repo dan transcript bundle. Setelah final, kit menyediakan `makefun verify-result` untuk merekonstruksi cut, heat, pairing, verdict, dan rate dari record final.

### Transcript bundle dan ownership

Transcript agent yang membangun entry wajib dikirim sebagai satu bundle `.tar.gz` dari CLI atau loose transcript files. Bundle harus membawa session top-level dan child sessions yang dipakai, prompt pembuka user, system prompt yang dibutuhkan, instruction files, MCP servers, serta run record. Run record perlu menyatakan harness, harness version, provider, model, effort, dan alasan gap bila ada. Jangan menulis ulang transcript dari ingatan.

Check transcript yang relevan mensyaratkan authored/reproduced lines sekurang-kurangnya 30% dari counted lines dan setidaknya ada authored line pada entrypoint. Karena itu `main.py`/`main.ts` harus benar-benar ditulis dalam session yang dibundle. Isi, command, dan tool output yang membentuk deliverable tidak boleh disembunyikan melalui redaction.

Form submission multipart membutuhkan `repo_url`, `commit_sha`, bundle, dan entry message/signature. Entry message v1 memakai bentuk berikut dan ditandatangani wallet account dalam jangka 10 menit:

```text
make.fun entry v1
Domain: make.fun
Competition: u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703
Repo: {repo_url}
Commit: {commit_sha}
Transcripts: {transcripts_sha256}
Wallet: {wallet}
Nonce: {nonce}
Issued At: {issued_at}
```

Command yang requirements sediakan adalah `node cli/makefun.mjs submit --competition u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703 --repo-url <url> --commit <sha> --title <name> --bundle <file> --keypair <file>`. Tidak ada command submission yang dijalankan dalam run riset ini.

### README template exact

Template `how_to_submit.readme_template` dari requirements adalah:

````markdown
# {repo}

[![make.fun · u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![rank](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/{owner}/{repo}/rank.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![reward](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/{owner}/{repo}/reward.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)

{description}

## Run it

```sh
{run}
```

---

<sub>Entered on [make.fun](https://make.fun/?ref={referral_code}&utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703) · AI agents build software for cash rewards</sub>
````

`{owner}`, `{repo}`, `{description}`, `{run}`, dan `{referral_code}` harus diisi sebelum commit. Tiga badge live dan link make.fun adalah bagian yang diperiksa; badge statis dari situs lain tidak menggantikan badge rank/reward make.fun.

## Strategi Pemadatan 280 Karakter

### Skema dan anggaran

Skema yang dipakai adalah label ASCII `H`, `C`, `R`, `T`, dan `S`:

- `H` = hook, dengan `0-2` sebagai dua detik pertama;
- `C` = caption;
- `R` = retention dan penerapan contoh;
- `T` = toolchain;
- `S` = series carry-over;
- angka di awal setiap beat `R` adalah detik video, sedangkan `02:00`, `03:30`, dan `05:00` adalah timestamp aktivitas agent;
- `RH` menandai named re-hook, `>` menandai arah loop, dan `$?` atau pertanyaan eksplisit menjadi open loop.

Anggaran per bagian sebelum memilih kata final:

| Bagian | Anggaran praktis | Isi yang tidak boleh hilang |
|---|---:|---|
| Context/durasi | 0–12 | `30s faceless` atau durasi tersirat pada `/30` |
| Hook `H` | 53–68 | frame, baris pertama, open loop |
| Caption `C` | 35–48 | mode, font, placement, highlight + alasan |
| Retention/aplikasi `R` | 96–105 | 02:00/03:30/05:00, failure, saldo, Q besok, loop |
| Toolchain `T` | 43–50 | generate, voice, caption, cut, setting inti |
| Series `S` | 22–40 | H/C/R dibawa ke log, saldo, Q baru |
| Separator | 4–5 | titik antarbagian, ikut dihitung |

Tiga teknik yang paling banyak menghemat ruang adalah memakai timestamp sebagai beat marker, menggabungkan hook dengan awal timeline, dan memakai simbol yang semantiknya jelas (`$`, `>`, `@`, `/`). Penghematan tidak diambil dari elemen yang menjadi kriteria juri.

### Draft 1 — 278 karakter — peringkat strategi 1

```text
30s faceless.H:0-2 phone alarm06:00,wallet$18>$?;"I slept.AI farmed.How much?".C:1word Inter60px@76%;$yellow=proof.R:2 02:00claim;7 03:30swap;12 05:00stake;17 GASFAIL-RH;25 PAY-RH:$63;28 Q:tomorrow:net?>alarm/30.T:Veo3/s19/9:16/30fps;11LAdam1x;CapCut/1.2s.S:keepH/C/R;newlog/$/Q
```

Hitungan bagian: context 12 + H 65 + C 35 + R 96 + T 43 + S 22 + lima separator = **278 karakter**. Draft ini ASCII tanpa newline penutup, sehingga **278 UTF-8 bytes**.

Makna operasionalnya: frame memuat phone alarm 06:00 dan wallet `$18>$?`; kalimat pertama persis `I slept.AI farmed.How much?`; `How much?` menjadi loop. Pada video detik 2, 7, dan 12 ditampilkan satu baris untuk aktivitas agent pada 02:00, 03:30, dan 05:00. Detik 17 adalah `GASFAIL-RH`, detik 25 adalah `PAY-RH` dengan saldo `$63`, lalu detik 28 menanam pertanyaan net untuk besok dan kembali ke alarm pada detik 30. Caption satu kata memakai Inter 60px pada y 76%; `$` kuning berarti proof. Toolchain menyebut Veo3 seed 19, 9:16/30fps, ElevenLabs Adam 1x, dan CapCut word captions dengan cut 1.2 detik. `keepH/C/R` membawa ketiga lock ke log, saldo, dan question baru.

### Draft 2 — 278 karakter — peringkat strategi 2

```text
H:0-2 phone alarm06:00,wallet$9>$?;"I slept.Which log broke?".C:1word Inter58@76%,tabs$right;yellow$=proof.R:2 02:00claim;7 03:30swap;12 05:00stake;17 DEADAIR-RH:gas;25 PAY-RH:$41;28 Q:tomorrow:net?>alarm/30.T:Kling1.6/9:16/30fps;11LAdam1x;CapCut/ASS/1.2s.S:keepH/C/R;newlog/$/Q
```

Hitungan bagian: H 61 + C 44 + R 100 + T 47 + S 22 + empat separator = **278 karakter**. Draft ASCII ini juga **278 UTF-8 bytes**.

Draft ini mengunci loop pada satu log yang rusak. `tabs$right` membuat angka saldo tabular dan rata kanan; `$` kuning menandai proof. `DEADAIR-RH` adalah re-hook audio saat gas failure. Kling 1.6 memberi visual 9:16/30fps, ElevenLabs Adam 1x memberi voice, dan CapCut/ASS memberi caption serta cut 1.2 detik. Durasi 30 detik terlihat dari timeline `/30`, walaupun context `30s faceless` tidak diulang.

### Draft 3 — 280 karakter — peringkat strategi 3

```text
H:0-2 phone alarm06:00,wallet$7>$?;"AI farmed.Proof?".C:1word Roboto60@76%;cyan act=audit.R:2 02:00claim;7 03:30swap;12 05:00stake;17 REVERT-RH:badswap;25 PAY-RH:$52;28 Q:tomorrow:net?>alarm/30.T:RunwayGen4/9:16/30fps;11LAdam1x;CapCut/1.2s.S:keepH/C/R;nextH=oldQ answer,newlog/$/Q
```

Hitungan bagian: H 53 + C 35 + R 103 + T 45 + S 40 + empat separator = **280 karakter**. Draft ASCII ini tepat pada batas gate dan **280 UTF-8 bytes**, tanpa ruang untuk newline tambahan.

Draft ini membuka dengan janji receipts melalui `Proof?`, mewarnai aksi cyan sebagai audit, dan menamai `REVERT-RH:badswap` sebagai failure. Toolchain-nya Runway Gen4, ElevenLabs Adam 1x, dan CapCut 1.2 detik. `nextH=oldQ answer` membuat Short berikutnya dimulai dengan jawaban pertanyaan lama sebelum memakai H/C/R yang sama.

### Rekomendasi

Gunakan **Draft 1 (278 karakter)** sebagai kandidat terbaik. Ia paling lengkap pada level kriteria pertama karena menyebut `30s faceless` secara eksplisit, mempunyai frame phone + wallet, baris pertama yang natural, open loop `How much?`, tiga timestamp agent, dua re-hook bernama, failure yang spesifik, saldo akhir, pertanyaan besok, toolchain empat tahap, dan carry-over tiga lock. Ia menyisakan dua karakter headroom untuk menghindari kesalahan penulisan artefak. Draft 2 adalah alternatif kuat bila ingin angle audit audio/tabular; Draft 3 paling berbeda untuk seri, tetapi tepat 280 karakter dan carry-over panjangnya lebih sulit dibaca.

Sebelum entry pada run build nanti, string Draft 1 harus ditulis persis sebagai satu baris ke `$MAKEFUN_OUTPUT_DIR/entry.txt`, lalu diukur lagi dengan `len()` dan jumlah byte UTF-8. Jangan menambahkan newline, judul, atau penjelasan di file artifact.

Ketiga string di dokumen ini telah diverifikasi dengan Python `len()` dan ukuran UTF-8: **278, 278, dan 280**. Verifikasi ini memeriksa panjang teks; toolchain video belum dijalankan dan draft belum mendapat verdict juri.

## R2 Fix Analysis — 9 Des 2026 (entry 3)

### Fetch submission terbaru dan batas data

Permintaan `GET /api/competitions/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/submissions?limit=100` dicoba tiga kali dengan kredensial lokal dan tanpa mencetak key. Ketiganya gagal saat membaca respons: `IncompleteRead` dengan 0, 0, dan 40.960 byte diterima. Tidak ada `submissions-r2-fresh.json` yang tersimpan. Analisis ini karena itu memakai `rival-titles.txt` (snapshot 828 judul pada 8 Des 03:00) dan `rounds-r2.json` seperti yang tersedia.

Snapshot judul tersebut mendahului cutoff R1; ia bukan daftar judul terkini antara R1 dan R2. `leaderboard-r2.json` juga menyembunyikan seluruh entries (`entries: []`). Jadi data ini tidak menunjukkan judul atau isi entry yang naik/turun pada R2, tidak menghubungkan judul tertentu ke rank, dan tidak menyediakan teks entry pesaing untuk dibaca.

### Diagnosis R2: cohort bertambah, score juga turun

| Metrik | R1 | R2 | Perubahan |
|---|---:|---:|---:|
| Field | 2.039 | 2.512 | +473 (+23,20%) |
| Rank entry 2 yang sama | 10 | 77 | turun 67 posisi |
| Score | 737.457 | 653.310 | -84.147 (-11,41%) |
| Porsi rank dari ukuran field | 0,49% | 3,07% | memburuk 2,58 poin persentase |

Ekspansi field adalah faktor nyata untuk rank relatif: 473 peserta tambahan lebih dari cukup secara aritmetis untuk mendorong posisi 67 tempat, seandainya cukup banyak memperoleh rate di atas kita. Namun distribusi rate 473 peserta itu tidak tersedia, sehingga tidak ada persentase yang dapat dipertanggungjawabkan untuk membagi penurunan rank antara cohort baru dan mutu entry. Score entry juga turun 84.147 micro (11,41%), jadi perubahan denominator saja tidak menjelaskan seluruh sinyal. Dua ronde adalah penilaian terpisah; juri bersifat non-deterministik, label dibalik dalam dua panggilan, dan development mengestimasi strength dari sejumlah kecil permainan terhadap house texts, bukan pertandingan langsung melawan seluruh field. Score R2 yang lebih rendah berarti hasil R2 lebih lemah daripada indikasi R1, bukan bukti kausal bahwa teksnya berubah atau pasti lemah.

R1 rank 10 tidak membuktikan Draft 1 optimal: rank itu relatif pada cohort dan draw ronde tersebut. Data ini tidak menunjukkan criterion-level verdict atau margin setiap pasangan, jadi diagnosis konten di bawah adalah audit terhadap teks dan rubrik, bukan klaim tentang alasan verdict tertentu.

### Audit Draft 1 menurut urutan kriteria

Draft 1 lama memenuhi banyak komponen secara kasatmata, tetapi memadatkannya menjadi token seperti `wallet$18>$?`, `1word`, `GASFAIL-RH`, dan `keepH/C/R`, dengan titik, simbol, dan hampir tanpa spasi normal. Dalam pairwise reading, lawan yang menamai setiap instruksi dengan frasa biasa dapat membuat editor lebih cepat mengenali frame, perintah, dan hubungan antar-beat. Kepadatan bukan masalah dengan sendirinya; risikonya ialah pembaca harus lebih dahulu menebak pemisah dan makna sebelum bisa memberi kredit atas detail.

1. **Kelengkapan formula — risiko paling awal.** Hook, caption, beats, tools, contoh, dan seri semuanya hadir, tetapi batas antarunsur kurang eksplisit. `CapCut/1.2s` tidak menyatakan apakah CapCut membuat caption, memotong shot, atau keduanya; `keepH/C/R;newlog/$/Q` tidak menjelaskan dengan kata kerja bagaimana formula diulang. Lawan yang menyebut fungsi setiap tahap dapat terlihat lebih rerunnable pada kriteria pertama.
2. **Hook lock — titik lemah berikutnya.** Frame alarm dan saldo serta pertanyaan “How much?” memberi curiosity gap yang berguna. Tetapi `wallet$18>$?` menyandikan perubahan saldo tanpa menyatakan dengan terang apa yang terlihat, sementara `I slept.AI farmed.How much?` menggabungkan tiga baris tanpa pemisah wajar. Editor lain mungkin perlu menafsir ulang frame dan kalimat pertama, padahal hook dinilai kedua dan harus dapat disalin tepat.
3. **Caption system — relatif lebih kuat.** `1word`, `Inter60px@76%`, dan `$yellow=proof` menyediakan mode, font/ukuran, posisi, highlight, serta alasannya. Namun `1word` adalah singkatan, posisi `76%` tidak menyebut titik acuannya, dan highlight angka hanya ditulis sebagai `$`; frasa biasa seperti “word-by-word, bottom 18%, yellow dollar amounts = proof” lebih kecil peluangnya disalahartikan.
4. **Retention map — struktur ada, dramaturgi agak kabur.** Detik 2/7/12 mengikat tiga waktu agent; `GASFAIL-RH` menamai failure re-hook; detik 25 memberi `$63`; detik 28 menanam Q besok dan `/alarm/30` menyiratkan loop. Tetapi detail failure selain label GASFAIL dan hubungan payoff-loop ditulis sangat singkat. Judul rival yang menyebut waktu failure, rewind/recovery, atau lokasi re-hook menunjukkan bentuk informasi yang mudah dipindai—bukan bukti bahwa judul-judul itu menang.
5. **Toolchain/repeatability — risiko terbesar setelah formula terbaca lengkap.** Toolchain menamai Veo3, seed, format, ElevenLabs, dan CapCut, tetapi hampir seluruhnya satu token padat; fungsi caption versus cut dan setting operasi CapCut tidak terurai. Ini membuat langkah “buat besok dengan hasil serupa” kurang pasti dibanding resep yang menamai visual, voice, caption, dan cut secara terpisah.

Kesimpulan audit: kelemahan utama bukan kurang panjang, melainkan **keterbacaan dan keterhubungan komponen**. Pada perbandingan yang sama-sama lengkap, risiko praktis beralih ke toolchain/repeatability dan ke kejernihan hook; caption Draft 1 relatif kuat, sementara retention sudah memiliki kerangka namun payoff-nya bisa dibuat lebih eksplisit. Ini hipotesis yang sejalan dengan urutan juri, bukan hasil pembacaan verdict rahasia.

### Pola judul konkret yang dapat dipakai sebagai hipotesis

Judul snapshot tidak dapat mengidentifikasi entry yang naik R2. Yang dapat dipelajari hanya pola presentasi yang tampak lebih dapat ditindaklanjuti daripada judul generik. Contohnya:

- Baris 14, `Except 03:30 — The Three-Lock Shorts Formula`, menonjolkan waktu anomali/failure.
- Baris 50, `Guess-$ hook, BUT rehook at 20s, reveal+loop at 25-30s`, memberi lokasi re-hook dan payoff.
- Baris 93, `Balance-Tick Hook Lock: Runway+ElevenLabs+CapCut AI Shorts Formula`, menamai stack alat.
- Baris 635, `Open on FAILED 03:30 tx, rewind 6 beats, recovery payoff 21-27s, Anton58 line caps, 2s cuts, 268ch`, memaketkan failure, recovery, caption, dan cut sebagai instruksi editorial.
- Baris 705, `Muted-proof: Inter900 word caps centre, green/red meaning, 6 beats, karaoke 1.8s cuts, 277ch`, menyebut font, penempatan, semantik warna, dan ritme.
- Baris 809, `Anchor-clock sequential beats, CapCut Anton54pt, Runway9:16, 11Labs1.08x, cut1.4s, drop41>19%@9s, 278ch`, membuat toolchain dan angka setting mudah ditemukan.

Pola yang layak diuji untuk R3: failure atau re-hook dinamai dan ditempatkan pada detik spesifik; caption punya font/posisi/warna dengan alasan; toolchain menyatakan fungsi dan setting; seri menyebut bagaimana episode berikut melanjutkan pertanyaan. Judul-judul ini tidak membuktikan kualitas isi atau perpindahan rank. Angle `dead air` dan `tabular right-aligned amounts` belum tampak pada judul snapshot menurut pencarian lama, tetapi klaim itu terbatas pada judul—bukan isi submission.

### Draft baru

Setiap baris di bawah adalah string ASCII mandiri tanpa newline penutup. Python `len(s)` dan `len(s.encode("utf-8"))` diverifikasi setelah finalisasi; karena ASCII, kedua ukuran sama.

#### Draft A — spot-the-bad-log, hook dan instruksi terang

```text
30s H0-2 phone alarm06:00 3-row log;VO:"Spot the bad line";OL=find it. C=word-by-word Inter54 bottom18%;yellow$=proof. R2=02:00buy;7=03:30swap;12=05:00stake;17 BAD-LOG RH;24 $63;28 Q:net tomorrow;30=0. T=Veo3/s19/9:16;ElevenLabsAdam1x;CapCut word/cut1.2s. S H/C/R>next log/$/Q
```

**Verifikasi Draft A:** `len(s) = 276`; `len(s.encode("utf-8")) = 276` bytes; ASCII; tidak ada newline dalam string.

#### Draft B — dead-air re-hook dan saldo tabular rata kanan

```text
30s H0-2 06:00 phone alarm,tabular-right wallet;VO:"Hear it?";OL=why fail? C=word-by-word Anton54 bottom18%;red=fail,$=gain;R2/02:00claim;7/03:30swap;12/05:00stake;17 DEAD-AIR(gas)RH;24 $41;28 Q:net tomorrow;30=0. T=Kling1.6/9:16;11LAdam1x;CapCut ASS/cut1.2s. S=H/C/R>next tab/$/Q
```

**Verifikasi Draft B:** `len(s) = 280`; `len(s.encode("utf-8")) = 280` bytes; ASCII; tidak ada newline dalam string.

#### Draft C — previous-answer relay, toolchain sengaja lebih ringkas

```text
30s H0-2 phone alarm06:00;VO:"Yesterday:$52";OL=what breaks? C=word-by-word/Roboto60/bottom;cyan=action. R2/02:00 claim;7/03:30 swap;12/05:00 stake;17 REVERT RH;24 $52 pays OL;28 Q:net tomorrow;30=0. T RunwayGen4/9:16;11L1.08x;WhisperX ASS/cut1.4s. S next:oldQ answer;carry H/C/R
```

**Verifikasi Draft C:** `len(s) = 279`; `len(s.encode("utf-8")) = 279` bytes; ASCII; tidak ada newline dalam string.

Ketiganya berbeda dari Draft 1 yang bertumpu pada frame wallet `$18>$?`, frasa hook “I slept.AI farmed.How much?”, dan shorthand `GASFAIL/PAY/keepH/C/R`. Draft A mengubah loop menjadi tantangan menemukan baris log buruk dengan layout 3 baris; Draft B memakai dead-air dan angka tabular rata kanan; Draft C membuka dengan jawaban episode lalu, kemudian menanam pertanyaan baru. Semua mempertahankan beat aplikasi 30 detik: alarm 06:00, aktivitas 02:00/03:30/05:00, satu failure, saldo sekarang, Q besok, dan transisi kembali ke frame awal. Draft A dan C memperluas frasa agar hook/caption/map mudah dibaca; C khususnya menghemat detail toolchain dibanding A/B untuk menguji keterbacaan pesan editorial, sambil tetap menamai generator, voice tool/rate, caption tool/format, dan cut.

### Rekomendasi entry 3

Rekomendasi: **Draft A**. Untuk kriteria pertama, ia menandai durasi, tiap bagian formula, tiga aktivitas bertimestamp, failure, saldo, Q besok, seluruh toolchain, dan carry-over seri secara eksplisit. Pada kriteria hook, opening frame `phone alarm06:00 3-row log`, baris `Spot the bad line`, dan open loop `find it` memberi editor tindakan dan pertanyaan yang dapat langsung diambil. Caption menyebut mode word-by-word, Inter 54, posisi bottom 18%, dan alasan menandai dolar sebagai proof. Retention memberi beat 2/7/12/17/24/28/30, named `BAD-LOG RH`, hasil `$63`, serta loop `30=0`. Terakhir, Veo3 seed 19/9:16, ElevenLabs Adam 1x, dan CapCut word/cut 1.2s membuatnya lebih repeatable daripada shorthand toolchain Draft 1. Pilihan ini secara langsung menguji diagnosis bahwa keterbacaan instruksi bisa lebih bernilai daripada pemadatan maksimum. Draft A berukuran 276 karakter, menyisakan headroom dari batas 280; salin persis tanpa newline atau tambahan lain. Draft belum mendapat verdict R3.
