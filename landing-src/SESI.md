# Sesi Landing Page — Todo List

## Sesi 23 (17 September 2026) — v1.0.2

### Selesai
- [x] Fon Arab bundle: KFGQPC Uthmanic Script HAFS + Amiri (Regular/Bold)
- [x] Buang tetapan API dari UI (pages_tetapan.py + settings_panel.py + ApiDialog)
- [x] API key hanya dari config/env (get_api_key())
- [x] Butang WhatsApp → butang Kongsi dengan menu popup (WhatsApp/Telegram/Facebook/Instagram)
- [x] Pautan "Baca penuh" tukar dari sunnah.com ke pustakahadith.my/{slug}/{id}
- [x] PustakaHadith.spec: tambah ('fonts', 'fonts') ke datas
- [x] AppxManifest.xml untuk MSIX
- [x] Logo Store: 44x44, 71x71, 150x150, 310x310, Wide, SplashScreen, StoreLogo
- [x] Skrip build_msix.bat

### Pending — Uji Apl (manual)
- [ ] Uji apl — pastikan fon bundel muncul dalam senarai fon Tetapan
- [ ] Uji apl — pastikan teks Arab dipaparkan dengan fon bundel
- [ ] Uji apl — pastikan apl berfungsi tanpa panel API

### Pending — Build
- [ ] Rebuild .exe dengan PyInstaller — JALANKAN MANUAL di terminal:
  ```
  cd D:\Pustaka Quran Hadis\Pustaka\PustakaHadith
  .venv-build\Scripts\python.exe -m PyInstaller PustakaHadith.spec --clean --noconfirm
  ```
- [ ] Run build_msix.bat untuk package MSIX
- [ ] Sign MSIX dengan signtool
- [ ] Upload ke Microsoft Partner Center

### Pautan Baru
- Kongsi multi-platform: WhatsApp, Telegram, Facebook, Instagram (salin teks)
- Pautan "Baca penuh": pustakahadith.my/{slug}/{hadis_id}

---

## Sesi 28–29 (21 September 2026) — Store v1.0.2 Live + Pindah ke Cloudflare

### Selesai
- [x] **Store submission BERJAYA diterbitkan** — v1.0.2.0 live di Microsoft Store (`https://apps.microsoft.com/detail/9MWLXVH2ZC7Q`)
- [x] **Pindah hosting/DNS ke Cloudflare** (Pages + DNS) — URL rasmi kekal `https://pustakahadith.my`
- [x] **Kad Store dl1-p dikemas** ke "v1.0.2 disahkan &amp; live" (781.9 MB) — ms + en
- [x] EXE/7z kekal v1.0.1 (tidak dibina semula) — pautan dl2/dl3 tidak berubah

### Pending (Sesi 28–29 — sudah diselesaikan dalam Sesi 33)
- [x] Deploy semula landing page di Cloudflare dengan kad Store v1.0.2

---

## Sesi 33 (22 September 2026) — Pautan Download → v1.0.2

### Selesai
- [x] **EXE + 7z v1.0.2 dibina** di repo PustakaHadith:
  - `Output/PustakaHadith-Setup-1.0.2-x64.exe` (820,210,212 bait)
  - `Output/PustakaHadith-portable-1.0.2-x64.7z` (802,754,038 bait)
- [x] **`index.html` dikemas ke v1.0.2** (ms + en):
  - dl2 EXE href → `.../v1.0.2/PustakaHadith-Setup-1.0.2-x64.exe`
  - dl3 7z href → `.../v1.0.2/PustakaHadith-portable-1.0.2-x64.7z`
  - dl-note → "Versi 1.0.2" / "Version 1.0.2"
  - dl1 Store kekal v1.0.2 ✅
- [x] `PustakaHadith.iss` Source path → canonical `PustakaQH_dist`
- [x] **Commit + push** landing page (`3525f54`) → Cloudflare auto-deploy
- [x] **GitHub Release `v1.0.2`** — upload EXE + 7z; buang 3 asset v1.0.1 tersalah letak
- [x] **Verifikasi live** — `https://pustakahadith.my` HTTP 200, pautan `.../v1.0.2/...` aktif
- [x] Download EXE + 7z → HTTP 200, saiz betul

### Pending
- [ ] (tiada — Sesi 33 selesai)

---

## Sesi 35 (25 September 2026) — 3 Section Baharu + Footer Lengkap

Semua kerja **landing page sahaja**. 4 commit, semua sudah push (`bd4ce70..d616991` → Cloudflare auto-deploy).

### Selesai

**Section baharu (ikut mockup `mockup_tambah/mockup_3section.html` — diluluskan):**
- [x] **`#mula` — Cara Guna 3 Langkah** (selepas Hero, sebelum `#tampil`)
- [x] **`#soalan` — Soalan Lazim** — 6 item accordion (aria-expanded, buka satu-satu; item pertama dibuka) — antara "Kedudukan Jujur" sebelum band statistik
- [x] **`#kemas-kini` — Changelog v1.0.2** (kad + badge LIVE + 4 item + pautan GitHub Releases) — sebelum `#muat-turun`
- [x] CSS ketiga-tiga section + i18n ms/en penuh → **177 key, semua lengkap** (`node --check` lulus, 2 script)

**Footer KHAS (`#ciri-ai` / `#ciri-darjat` / `#ciri-penanda` — kad Ciri dapat id):**
- [x] 4 item `href="#"` → pautan ke kad Ciri + tooltip penjelasan
- [x] `scroll-padding-top:82px` supaya anchor tak sembunyi bawah nav tetap

**Footer Sumber:**
- [x] Dokumentasi → GitHub `dokumen/`; Kemas Kini → `#kemas-kini`
- [x] **Lesen Data → bukan pautan luar — modal kad penerangan** (4 baris: MIT · teks hadis hadis.my · terjemahan/darjat domain awam · huraian beratribusi + nota komersial; tutup via ✕/klik luar/ESC)
- [x] Biodata Penerbit ditambah — **teks biasa tanpa pautan** (`.foot-plain`)
- [x] "Syarah & Komentar" → **"Syarah & Huraian"** (KM: "komentar" kebiasaan BI)

**Kad Microsoft Store (dl-card MSIX):**
- [x] Badge rasmi **"Get it from Microsoft"** (`img/ms-badge-light.svg` dari get.microsoft.com — variant light sebab tema gelap) + pautan ke Store
- [x] Lencana **ESRB "E" Everyone** (`img/esrb-everyone.svg` dari Wikimedia Commons)
- [x] CSS `.dl-badges`

**Betulan:**
- [x] **Favicon tak muncul** — punca `href="/favicon.ico"` (absolut, gagal bila buka `file://`) → relatif `favicon.ico` + `apple-touch-icon.png`
- [x] `img/store-logo.png` (tak guna) & `ms-badge-dark.svg` (tak guna) dipadam

### Komitmen (push ke main)
| Commit | Kandungan |
|---|---|
| `4e73dc0` | 3 section baharu + mockup + cloudflare.md |
| `24f573f` | Footer KHAS bernaut + tooltip + scroll-padding |
| `64d7326` | Footer Sumber pautan + Biodata Penerbit + Syarah & Huraian |
| `d616991` | Badge MS Store + ESRB + favicon relatif + modal Lesen Data |

### Semakan
- [x] Latar `img/bg-globe.webp` kekal (`.globe-fixed` + div)
- [x] Susunan section: hero → `#mula` → `#tampil` → `#ciri` → kitab → jujur → `#soalan` → statistik → `#kemas-kini` → `#muat-turun` → `#hubungi`
- [x] i18n: semua `data-i18n` ada dalam TRANS; JS `node --check` lulus
- [x] 3 `href="#"` tinggal — sengaja (logo brand ×2, nav "Utama" → ke atas)

### Pending
- [x] Nav link ke 3 section baharu — pengguna: **"sudah selesai"** (30 Sep). Nota semakan: nav live masih tanpa `href="#mula"`/`"#soalan"` (keputusan ditutup tanpa tambahan link)
- [ ] Biodata Penerbit — kandungan/isi (baru teks sahaja) — **tunggu input pengguna**
- [x] Verifikasi live selepas deploy Cloudflare — **SEMAKAN AUTOMATIK LULUS (30 Sep)**, lihat entri Sesi 36

---

## Sesi 36 (30 September 2026) — Semakan Live Automatik

Semua diperiksa secara automatik dari `https://pustakahadith.my` (tiada perubahan fail):

### Lulus ✅
- **HTTP 200**, 88,237 B, UTF-8 sah
- **3 section baharu wujud**: `#mula`, `#soalan`, `#kemas-kini`
- **Sinkron dgn repo**: kandungan live == `HEAD:landing-page/index.html` — satu-satunya beza ialah **obfuscasi emel Cloudflare** (`/cdn-cgi/l/email-protection`, 4 lokasi) + beacon Cloudflare Insights (injeksi pelayan, normal)
- **Aset semua 200**: `favicon.ico` (14.7 KB) · `apple-touch-icon.png` (10.9 KB) · `img/ms-badge-light.svg` (26.4 KB) · `img/esrb-everyone.svg` (7.0 KB) · `img/bg-globe.webp` (75.1 KB) · `img/logo.png` (34.2 KB) · `manifest.json`
- **Modal Lesen Data** (`licLink` + `lic-*`) ADA · `scroll-padding-top` ADA · latar `bg-globe` ADA
- **i18n**: 173 `data-i18n` unik — **0 hilang** dalam objek TRANS

### Perhatian ⚠️
- **Nav tiada pautan** ke `#mula`/`#soalan` (nav live & tempatan sama) — pengguna kata item ini "sudah selesai"; kemungkinan ditutup tanpa tambahan link
- Semakan visual penuh (render sebenar) tetap perlu pelayar — bahagian ini hanya kandungan/aset/HTTP

## Sesi 37 (30 September 2026) — Changelog landing → v1.0.3

**FINAL ✅** — commit `92768bb` (`index.html`, +19/−19) → push `8b4e7cc..92768bb`
→ Cloudflare auto-deploy → disemak live (10/10 lulus).

### Perubahan
- `#kemas-kini`: tajuk → **"Yang Baharu dalam v1.0.3"**; kad baharu **v1.0.3 · 30 September 2026 · LIVE**
  4 item: (1) saiz tetingkap 1280×720 + maximize 85% · (2) carian kemas — kolum putih + hero baharu
  · (3) kongsi "Info penuh" papar pustakahadith.my · (4) Makluman permulaan ON/OFF + tarikh Hijri
- `cl-more` → "Keluaran lepas: **v1.0.2 (22 Sep)** · v1.0.1 (12 Sep) · v1.0.0 (2 Sep)" (kad v1.0.2 turun ke senarai lepas)
- i18n **ms + en** dikemas kini: `cl-title`, `cl-date`, `cl1`–`cl4`, `cl-more`, `dl-note`
- Butang Setup & 7z → `releases/download/**v1.0.3**/...` (aset Release v1.0.3 sudah live)
- `dl-note` → **Versi 1.0.3**
- **Kad Store (`dl1-p`) KEKAL v1.0.2** — Store masih serve v1.0.2; tukar hanya selepas upload
  MSIX 1.0.3.0 ke Partner Center (tiada claim palsu)

### Semakan automatik (live pustakahadith.my)
- HTTP 200 · tajuk/vnum/tarikh v1.0.3 ADA · kedua-dua butang → URL v1.0.3 ADA ·
  `dl-note` 1.0.3 ADA · TRANS `cl-title`/`cl-more` ms ADA · kad Store v1.0.2 kekal ADA ·
  item changelog lama hilang
- Sintaks: script JS utama `node --check` OK (script1 = JSON-LD, bukan JS) · 173 `data-i18n` — 0 hilang
- Sisa `v1.0.2` dlm fail = **dikehendaki** (cl-more + kad Store sahaja)

### Pending
- Cadangan link nav → `#mula`/`#soalan` (pengguna kata sudah selesai; link tiada — tunggu keputusan)
- Biodata Penerbit — tunggu input teks
- Kad Store → v1.0.3 selepas muat naik MSIX di Partner Center

## Sesi 38 (30 September 2026) — Store v1.0.3 Live + kad Store landing

**FINAL ✅** — pengesahan pengguna: **MSIX 1.0.3.0 dah publish di Microsoft Store**
(halaman Store JS-rendered, versi takdisenaraikan server-side; terima pengesahan).

- Sebelum publish: MSIX v1.0.3 **diuji pasang+lancar LULUS** (1.0.3.0, exe identik
  SHA256 dgn build 29 Sep) + pembersihan pakej/sijil selepas ujian
- Identiti disahkan sepadan dgn pakej Store v1.0.2 (Name/Publisher/DisplayName;
  versi 1.0.3.0 > 1.0.2.0)
- Landing: kad Store `dl1-p` (ms+en) → **"v1.0.3 disahkan & live"** — commit
  `23b65b1` → push `190869e..23b65b1` → Cloudflare auto-deploy
- Semak live: HTTP 200, `dl1-p` HTML + TRANS = v1.0.3 ADA; sisa v1.0.2 hanya dlm
  baris "Keluaran lepas" (dikehendaki)
- Script JS: `node --check` OK

## Sesi 38b - 2 Okt 2026 (update halaman Muat Turun)
- Kad portable: 7z -> ZIP - pautan baru releases/download/v1.0.3/PustakaHadith-portable-1.0.3-x64.zip (993.5 MB, SHA-256 4AD4B2D2...41D9CB)
- Teks ms+en dikemas kini: dl3-h/dl3-p/dl3-btn, faq5-q/faq5-a, start1-p (HTML + i18n JSON) - sisa rujukan "7z": 0
- Ikon landing (img/logo.png, favicon.ico, apple-touch-icon.png, logo.jpg) -> video-promo/thumbnail/icon.png (commit ab8eeb1)
- Fakta semakan: EXE sudah v1.0.3; landing langsung tiada pautan .zip dalam sejarah git

## Sesi 38c - 2 Okt 2026 (versi pada kad EXE + ZIP)
- Tajuk kad dikemas kini (HTML + i18n ms/en): dl2-h "Setup EXE" -> "Setup EXE - v1.0.3"
  dan dl3-h "Portable ZIP" -> "Portable ZIP - v1.0.3" (tanda tengah guna "�")
- NOTA utk kemas kini akan datang: dl2-h/dl3-h kena ikut versi release baharu
- FFFD: 0 (disemak selepas edit)

## Sesi 38d - 2 Okt 2026 (ikon brand dibesarkan)
- CSS .brand img: 38x38 (radius 9px) -> 46x46 (radius 11px) - logo nav + footer
- Alasan: ikon baharu berbentuk segi empat (1123x1135) nampak lebih kecil pada saiz lama

## Sesi 39 - 5 Okt 2026 (nav kemas + Biodata Penerbit live)

**FINAL ✅** — 4 commit pushed -> Cloudflare auto-deploy:
`ad74858` (pop-up biodata + foto + baiki nav melimpah) -> `35ba319` (pulangkan pautan Utama,
kandungan ikut BIODATA_PENERBIT.md, buang fimos) -> `319c5d7` (buang pautan akula69,
ayat lahir 1969 ms+en) -> `aec1488` (typo PUSTAHA->PUSTAKA, "dalam dalam"->"dalam",
badge hero MS 1 baris)

### Header nav (2 Pending Sesi 37 = SELESAI)
- Pautan `#mula` (Mula Pantas) + `#soalan` (Soalan Lazim) ditambah; link "Utama" dipulangkan
  (i18n `nav-home` ms "Utama" / en "Home"); burger di bawah 1180px
- CSS: `.nav-links` gap 16px, `a` .88rem + white-space:nowrap, `.nav-cta` 8px 16px/.88rem,
  `.lang-switch` margin 0 0 0 4px
- Ukur: ruang dlm .wrap 1104px, kegunaan 1037px (slack 67px) -> nav MS + EN **1 baris** (screenshot 1400x760)

### Biodata Penerbit (Pending Sesi 37 = SELESAI)
- `#bioModal` dibuka dari pautan bio (foto `img/penerbit.jpg`, 768x1024); kandungan ikut
  `BIODATA_PENERBIT.md`: Ringkasan 3 perenggan (lahir Singapura 1969 ms+en, Reverse Sensor/Proton,
  SCADA, COO 2013, PERISAI/1 Machine, katil pesakit, 62,169 hadis/9 kitab) + Sejarah + jadual
  `bio-stats` 6 baris + nota kaki (SESI.md/README.md)
- CSS: `.lic-row.bio-row` (label `b` kekal inline, bukan display:block) + `.bio-stats`
- Pautan kini `pustakahadith.my · muhd.khairullah@pustakahadith.my` (akula69 = 0 hit, fimos = 0)
- Typo: `PUSTAKA HADITH` (3 tempat: static + ms + en) + buang kata ulang "dalam"
- Disahkan: modal terbuka (`lic-modal open`) + teks via DOM dump; screenshot modal MS

### Badge hero `.eyebrow`
- Masalah: teks MS natural 569px > ruang lajur 552px -> wrap 2 baris + titik gantung
- Fix: font .8rem -> .74rem, letter-spacing 2.5 -> 1.7px, padding 14 -> 12px, gap 8 -> 7px,
  text-align:center + media `min-width:981px and max-width:1099px` (.68rem/1.1px)
- Ukur (probe DOM, clone nowrap): 492/552 @1400 · 426/450 @981 · 1-lajur @600-900 -> **1 baris semua**;
  <=420px wrap tetapi rata tengah (tiada titik gantung kiri)
- EN: 396/552 -> 1 baris sebelum & selepas

### Belum / menunggu pengesahan → SEMUA TUTUP (5 Okt, pengesahan pengguna)
- ~~Semakan pop-up biodata di HP sebenar~~ ✅ disahkan pengguna
- ~~Kongsi FB (salin + tampal) dari app v1.0.3~~ ✅ disahkan visual
- ~~Kad Store `dl1-p` kekal v1.0.2~~ ✅ Store serve v1.0.3, kad OK

## Sesi 39b - 5 Okt 2026 (pop-up biodata: selesa di HP + kurang scroll di desktop)

**FINAL ✅** — sudah commit `e5aa758` (5 Okt).

### Punca sebenar di HP: halaman overflow mendatar
- `.foot-grid{1.2fr 2fr}` + `.foot-cols{repeat(3,1fr)}` tak runtuh pd <=980px -> pd vp 390px
  halaman jadi **543px** (24 elemen terlebih kanan; boleh swipe sisi bawah popup)
- Fix @980px: `foot-grid` 1 lajur + `foot-cols` `repeat(3,minmax(0,1fr))`;
  @600px: `foot-cols` 2 lajur -> **docW 543 -> 375, count 0** (360/390/414 semua lulus)

### Pop-up biodata di HP (<=600px)
- Kad ditahan `max-width:376px` (baris ~40 aksara, senang dibaca) + `.lic-modal` padding 18px,
  padding kad 28/26 -> 22/18
- Teks bio `.88rem` -> **`.95rem`** (lh 1.72); foto `132x176` -> `104x139`
- Jadual `bio-stats` **bertindan** (label atas nilai) — dulu kolum pertama 42% terhimpit
- Ukuran kad: 360->309px · 390->339px · 414->363px · 600->376px (overflowX=false semua)

### Desktop (>=760px) — besar & panjang supaya tak payah scroll banyak
- `#bioModal .lic-card`: `max-width` **520 -> 880px**, `max-height` 85 -> 88vh,
  padding 34/36/30
- `#bioModal .lic-rows` jadi **grid 2 lajur** (Ringkasan | Sejarah) — kandungan kolum kanan
  (jadual 6 baris) jadi lebih pendek dari susunan bertindan
- Kesan: `scrollHeight` 1562 -> 1199; skrin **1400x900: scroll perlu 916 -> 407px (-55%)**
- 820px (2 lajur mula) hingga 1400px disemak; pop-up Lesen `#licModal` kekal 520px/1 lajur

## Sesi 39c - 5 Okt 2026 (pembetulan fakta: tarikh bermula)

**FINAL ✅** — sudah commit `577334e` (5 Okt).

- Salah fakta lama: "projek peribadi pada **30 Ogos 2026** / kurang daripada enam
  minggu" — pengguna: penyelidikan dimulakan **bertahun-tahun lebih awal**,
  aplikasi mula **Mei 2026** (bukan 30 Ogos)
- Teks baharu dipasang di **4 tempat**: static `bio2-v` (MS), i18n `bio2-v` ms,
  i18n `bio2-v` en, `BIODATA_PENERBIT.md` —
  "lahir daripada penyelidikan peribadi yang dijalankan bertahun-tahun; aplikasi
  desktop ini pula mula dibangunkan pada **Mei 2026** dan sampai ke versi 1.0.3
  Microsoft Store pada awal **Oktober 2026** — lebih kurang lima bulan dari kod
  pertama kepada edaran awam" (EN: years of personal research / May 2026 /
  October 2026 / about five months)
- Disahkan via DOM dump MS & EN: `30 Ogos 2026`/`30 August 2026` = 0 hit,
  `enam minggu`/`six weeks` = 0 hit; `Mei/May 2026`, `bertahun-tahun`/`years of
  personal research`, `lima bulan`/`five months` semuanya hadir

## Sesi 39d - 5 Okt 2026 (pengesahan akhir + analisa Android + kebersihan repo)

**FINAL ✅** — semua commit/push selesai (outer `71887d9`, app `e1166e1`).

### Pengesahan pengguna — TUTUP semua item tertunggak
- Pop-up biodata di **HP sebenar** ✅ · **Kongsi FB** (salin + tampal) ✅ ·
  **Kad Store → v1.0.3** ✅ — tiada lagi item "menunggu pengesahan"

### Analisa ke Android (rujukan LOKAL — sengaja tidak commit)
- Folder baharu `analisa-android/ANALISA_ANDROID.md` (di luar `PustakaHadith/`,
  dalam path `Pustaka`) — 3 jalan: PWA 10–15 hari (cadangan) / Chaquopy 15–25 /
  rewrite Kotlin 25–40; peta aset diukur (`hadis.db` 353.9 MB, indeks FAISS
  91.1 MB, `.cache_models` 940.9 MB → tukar ONNX int8 ~35 MB); storan telefon
  380–530 MB (sekali muat turun, ikut bahasa jimat ~40–50%); storan PC dev
  20–35 GB (penuh) / 10–15 GB (guna HP sendiri) / PWA ~0–1 GB

### Kebersihan GitHub — 107 fail dilepas, kekal lokal
- Repo luar `Pustaka`: 67 → **40** fail track — `video-promo/` + `img/` di-lepas
  (`.gitignore` baharu, commit `aa341b1`); track semula
  `video-promo/LANGKAH_4_EKSPORT_UPLOAD.md` sahaja (228 baris — mod terakhir
  tak pernah commit, simpanan awan, commit `71887d9`)
- Repo app `PustakaHadith`: 217 → **138** — `dokumen/` `screenshots/` `docs/`
  `msix/` `mockup/` + 2 html dilepas (commit `e1166e1`); CI (compileall .py) dan
  `semak.py` lokal tak terjejas
- Semua fail kekal di disk; isi lama masih dalam sejarah GitHub (history rewrite
  ditolak — risiko tinggi)

## Sesi 40 - 9 Okt → 28 Nov 2026 (v1.1.0 → v1.2.0 → reka bentuk Pro live)

**FINAL ✅** — `main` = `origin/main` = `48ec7cd`; `https://pustakahadith.my` live (HTTP 200).

### 40a — 9 Okt 2026: landing v1.1.0 (`b9544a5`)
- Changelog + butang `dl2`/`dl3` + `dl-note` → v1.1.0 (MS+EN); kad Store `dl1-p` kekal v1.0.3
- `FACEBOOK_POST.md`, `cloudflare.md`, `redirect/.htaccess` dikemas kini; redirect → `pustakahadith.my`

### 40b — 25 Nov 2026: landing v1.2.0 (`edc9ea9`)
- 29 rujukan versi: changelog 24 Nov + kad Store/EXE/ZIP → v1.2.0, terjemahan MS+EN

### 40c — 27–28 Nov 2026: prototaip `mockup-pro.html` (17 commit, `b32fd4e` → `7e7a223`)
- Entrance hero + parallax/glow ikut kursor, butang magnet, tilt 3D kad kitab & ciri
- Slide gambar horizontal auto 2s → 4 saat, pause bila kursor masuk, guard
  `motionOK`/`hoverOK`/`prefers-reduced-motion`
- Popup pautan 7-Zip (dialog tengah viewport, terjemahan EN), reset ke halaman
  utama masa load/refresh, posisi tatal kekal untuk back/forward
- Kover Bukhari/Muslim rata mengikut templat 9 kitab: fail baharu
  `img/bukh-flat.png`, `img/muslim-flat.png` (`14a3005`); prototaip guna kover
  templat (`7e7a223`)

### 40d — 28 Nov 2026: publish Pro ke `index.html` (`a20b657` → `48ec7cd`)
- Pilihan pengguna **B — timpa + pulihkan fungsi**; `mockup-pro.html` TIDAK diubah
- `index.html` ditimpa dengan reka bentuk Pro; 3 fungsi lama dipulihkan: modal
  **Lesen Data** (`#licModal`), modal **Biodata Penerbit** (`#bioModal`), borang
  `mailto:` (`buildMailto`, `info2@pustakahadith.my`)
- 23 kunci EN (21 lama + `f-lic`, `f-bio`); `aria-label` tutup MS/EN melalui
  `data-i18n-aria`
- Borang: `required` pada nama/tajuk/mesej; newline sebenar `%0A%0A`
  (bukan `%250A%250A`)
- Regresi: komit `db79943` mengandungi mojibake (PowerShell baca UTF-8 sebagai
  ANSI) → dibaiki `79378e6` dengan Python UTF-8 eksplisit
- Reviewer segar: 1 *Important* (`required` hilang) → dibaiki `48ec7cd` bersama
  `aria-label` EN untuk 2 butang tutup
- Spec + plan di-commit awal `35fa6e6`; ledger
  `.superpowers/sdd/2026-11-28-publish-landing-pro/progress.md`

### Fail dalam `landing-page/` terjejas sejak Sesi 39d
- `index.html` — **ditimpa** dengan reka bentuk Pro + fungsi dipulihkan (5 commit)
- `mockup-pro.html` — prototaip + 17 penambahbaikan (sumber reka bentuk; kekal
  tidak disentuh masa publish)
- `img/bukh-flat.png`, `img/muslim-flat.png` — **baharu** (`14a3005`)
- `img/abudaud-ro.png`, `img/ahmad-ro.png`, `img/darimi-ro.png`,
  `img/iibn-majah-ro.png`, `img/malik-ro.png`, `img/nasai-ro.png`,
  `img/tirmizi-ro.png` — **dikemas kini** (`65e95a0`); 9/9 kover `512×512`
- `FACEBOOK_POST.md`, `cloudflare.md`, `redirect/.htaccess` — kemas kini v1.1.0
  (`b9544a5`)
- `BIODATA_PENERBIT.md` — **modified secara lokal, luar skop**; sengaja tidak
  di-commit
- `img/logo_300x300.png` — **untracked, luar skop**; sengaja tidak di-commit
- `SESI.md` — entri ini

### Verifikasi (bukti segar)
- `git status -sb`: `## main...origin/main`; `HEAD` = `origin/main` = `48ec7cd`,
  `git diff HEAD origin/main` kosong
- Lokal: 8/8 Unicode, 20/20 rujukan tempatan sah, 0 ID bertindih, 0 kunci EN
  hilang, 0 ralat konsol
- Borang: kosong `checkValidity():false`, diisi `true`; URL `mailto:` dengan
  `%0A%0A`
- Live: HTTP 200 + 8/8 penanda (7-Zip, Lesen, Biodata, `mailto:`, borang +
  `required`, Arab, kover, tiada mojibake); deploy Cloudflare ~75 saat selepas push
- Reviewer: 0 Critical; semua isu Important selesai. Minor (focus-trap, fallback
  subjek, petik kunci) ditangguhkan — pariti dengan halaman lama

## Sesi 41 - 6 Disember 2026 (P0 + P1 + P2 landing: fail dalaman, aset, SEO, aksesibiliti)

**Status: P0 + P1 + P2 live di `main`; semua fail lama/aset tidak digunakan 302 → 404; token API perlu diputar.**

### Skop P0 sebenar
1. **Fail dalaman terdedah** — dipindahkan keluar daripada folder deploy.
2. **Prestasi aset** — latar 2 MB, logo 255 KB dan OG 1.37 MB dioptimumkan.

**Nota pembetulan:** analisa awal mendakwa 21 kunci EN modal hilang. Semakan
semula menunjukkan ia **positif palsu** — kunci ditulis dengan petikan berganda
(`"lic-title"`), manakala pengesah awal hanya mengira petikan tunggal. Ujian
betul mendapati **179/179 kunci lengkap**. Ujian pelayar mengesahkan modal EN
memaparkan "Data & Software License" dan "Publisher Profile". Tiada perubahan
terjemahan dibuat.

### Perubahan
- Fail dipindah ke `landing-src/`: `SESI.md`, `cloudflare.md`,
  `BIODATA_PENERBIT.md`, `FACEBOOK_POST.md`, `mockup-pro.html`,
  `mockup_tambah/`, `logo.jpg`, `logo.png` (master), `bg-globe.png` (master).
- `landing-page/test_upload.html` (0 bait) dipadam.
- `cloudflare.md` dikemas: Zone ID, Account ID dan awalan token API dibuang;
  panduan deploy dikemas; amaran repo awam ditambah.
- `index.html`: `bg-globe.webp` (2.0 MB → 74 KB), `logo-96.png` (255 KB → 5 KB),
  OG `og-pustakahadith.jpg` 1200×630 (1.37 MB → 75 KB), preload hero,
  `fetchpriority`, `width/height`, `decoding=async`, meta OG/Twitter.
- `manifest.json`: ikon 192/512, `scope`, `lang`, `description`.
- Rujukan relatif `mockup-pro.html` dan `BIODATA_PENERBIT.md` dikemas.
- `landing-src/README.md` menerangkan fail dalaman dan peraturan deploy.

### Verifikasi (bukti segar)
- `verify_p0.ps1`: **17/17 PASS** — tiada fail dalaman, tiada ID/token,
  WebP, logo <30 KB, OG 1200×630 <300 KB, 179/179 EN, rujukan sah,
  0 FFFD, 0 ID bertindih, preload, muatan kritikal <500 KB.
- `node --check` skrip inline: OK; `manifest.json`: JSON sah.
- Pelayar `localhost:8765`: **0 ralat konsol**; MS lalai, EN berfungsi;
  modal Lesen/Biodata EN lengkap; `bg-globe.webp` 200 (74 KB),
  `logo-96.png` 200 (5 KB); jumlah transfer **385 KB**.
- OG 1200×630 (75 KB) dan logo-96 (4.9 KB) disemak visual.

### P1 - SEO, keselamatan dan 404 (siap di branch yang sama)
- `robots.txt`: benarkan crawl, rujuk `sitemap.xml`.
- `sitemap.xml`: satu URL utama, `lastmod` 2026-12-06.
- `404.html`: halaman jenama (MS/EN), `noindex`, laluan mutlak, paut ke `/`
  dan `/#muat-turun`. `404.html` di peringkat akar mematikan fallback SPA
  Cloudflare Pages — betul untuk tapak satu halaman ini.
- `_headers`: CSP (`'self'` + Google Fonts + `'unsafe-inline'` untuk style/script
  sebaris), HSTS 1 tahun, `X-Frame-Options: DENY`, `nosniff`,
  `Referrer-Policy`, `Permissions-Policy`, cache imej 1 hari, dan `noindex`
  untuk URL `*.pages.dev`.
- `index.html`: JSON-LD `SoftwareApplication` (62,169 hadis, 9 kitab, 4 bahasa,
  percuma, Windows x64, v1.2.0) + `meta theme-color`.
- Ujian: `verify_p1.py` **61/61 PASS**; pelayan ujian dengan header CSP:
  **0 ralat konsol**, fon 200, JSON-LD sah, borang `mailto:` betul,
  11/11 laluan fail dalaman pulang **404**, halaman 404 disemak visual.

### Deploy live, cache Pages dan footer
- Deploy P0 + P1 ke `main` (commit `ca00941`) dan live disahkan: header CSP,
  HSTS, aset WebP/logo/OG baru, `robots.txt`, `sitemap.xml`, JSON-LD dan
  halaman 404.
- Purge zone pertama tidak membersihkan cache dalaman Pages untuk
  `.md`/`.htaccess` (nilai `Age` lama kekal; `?cb=` baharu pulang 404).
  Ini selari dengan dokumentasi Pages: aset lama boleh kekal sehingga
  seminggu selepas deploy, dan purge zone sahaja tidak semestinya
  membersihkannya.
- Fix: `_redirects` menghantar semua laluan lama ke `/tiada-halaman`
  (302) yang pulang **404**. Dokumentasi Cloudflare: redirect sentiasa
  diutamakan, termasuk jika aset lama masih ada dalam cache Pages.
- Live selepas `_redirects` (commit `40f69a9`): **10/11** laluan lama
  kini 302 → 404. `/logo.jpg` masih 200 daripada cache zone ketika itu.
- Selepas purge URL `/logo.jpg` di dashboard: **11/11** laluan lama
  kini 302 → 404; `verify_redirects.py` dan `verify_live.py` lulus
  sepenuhnya (12/12 laluan fail dalaman).
- Footer dikemas kini (commit `5ea2367`): MS
  `Teks hadis kerjasama daripada hadis.my`, EN
  `Hadith text in collaboration with hadis.my`; live disahkan.

### Regresi nisbah tangkap layar (commit `868f777`)
- Atribut `width="1366" height="768"` yang ditambah pada tangkap layar hero
  dan panel showcase menjadi `height:768px` (presentational hint) kerana CSS
  tidak menetapkan `height:auto`. Ini mengatasi `aspect-ratio`, jadi hero
  dirender **544×768 (0.70, hampir menegak)** dan panel **935×768 (1.22)**
  — bukan 16:9.
- Fix: tambah `height:auto` pada `.win img` dan `.pane img`. Atribut
  `width/height` dikekalkan untuk mengelakkan CLS.
- Live selepas deploy: hero **542.7×305.3 = 1.778 (tepat 16:9)**;
  panel **935×561 = 1.667 (16:9.6, reka bentuk asal)**.
- `verify_p1.py` ditambah semakan `height:auto` + `aspect-ratio` untuk
  kedua-dua pemilih (**65/65 PASS**): regresi ini tidak akan berulang.

### P2 - aksesibiliti, kandungan dan aset (commit `992215f`)
- **Focus trap modal** Lesen/Biodata: senarai `FOCUSABLE` dinamik,
  Tab/Shift+Tab berpusing dalam modal, Escape menutup, fokus dipulihkan
  ke pautan pembuka, `aria-hidden` dikemas kini.
- Modal kini boleh difokus serta-merta: `visibility` bertukar tanpa
  kelewatan semasa buka (`transition: visibility 0s linear 0s`), fade
  opacity kekal; reflow `.lic-card` sebelum fokus. Sebelum ini fokus
  gagal kerana modal masih `visibility:hidden` pada tick yang sama.
- **Alt** tangkap layar detail: `Detail hadis` →
  `Paparan detail hadis: teks Arab, transliterasi, terjemahan dan darjat`.
- **Typo biodata Melayu** dibetulkan: `jurutera kejuruteraan`→
  `jurutera pengeluaran`, ruang sebelum `(1989)`, `menerbit`→`menerbitkan`,
  `teks Hadis`→`teks hadis`, `Malaysia Pertama`→`pertama Malaysia`,
  koma selepas `hidup`, `daripada ... hingga`, `Muka surat`→`Halaman`,
  `projek :`→`projek:`, `Bermula` selepas titik bertindih.
- **Aset tidak digunakan** dipindah ke `landing-src/img/`: 5 PNG tangkap
  layar, `bukh-ro.png`, `muslim-ro.png`, `esrb-everyone.svg`
  (jimat ~7.1 MB daripada deploy). `_redirects` menghantar lapan laluan
  lama ke `/tiada-halaman` (302 → 404).
- Ujian: `verify_p2.py` **51/51 PASS**; focus trap diuji dengan kunci
  pelayar sebenar pada live (buka → fokus butang tutup; Shift+Tab dan
  Tab berpusing dalam modal; Escape menutup dan memulihkan fokus).
  `verify_p0.ps1` 17/17, `verify_p1.py` 65/65, `verify_live.py` 28/28,
  `verify_redirects.py` 19/19.
- Nota: konsol live menunjukkan **1 ralat sedia ada** — beacon
  `static.cloudflareinsights.com` disekat CSP (`script-src`). Bukan
  daripada P2; perlu keputusan sama ada benarkan domain itu atau
  matikan Web Analytics.

### Pending
- Putar token API: Zone ID, Account ID dan awalan token pernah tersedia
  melalui `/cloudflare.md` yang di-cache.
- Keputusan: benarkan beacon Cloudflare Web Analytics dalam CSP atau
  matikannya di dashboard.

### Sesi seterusnya - 7 Disember 2026
- [ ] **Latar landing page lebih segar dan profesional** (belum mula).
  Mulakan dengan brainstorming pilihan visual, kemudian laksana dan uji
  (desktop + mudah alih, kontras teks, prestasi aset).
### Sesi 42 - 8 Disember 2026 (landing v8 fix + Hubungi)
- **Punca 404 imej/menu (deploy v8)**: `bc74b5c` menambah `<base href="/landing-page/">` pada `landing-page/index.html`. Tapak dihidang di root (`https://pustakahadith.my/`, output `landing-page/`) jadi semua laluan relatif jadi `/landing-page/...` -> imej/menu 404 (HTML 200, WebP 200). Disahkan: `/landing-page/img/nabawi.webp` 404, `/img/nabawi.webp` 200.
- **Fix v8 + deploy**: bina semula v8 dari `bc74b5c` tanpa baris `base` (tiada rujukan `/landing-page/`), sahkan tiada BOM/base, `dusk-zone/bg-mosque/masjid-samar` kekal. Commit `09dd53d` push `main` (auto-deploy Cloudflare).
- **Borang Hubungi**: tambah medan `Emel` wajib (`type="email"`, `nama@contoh.com`) selepas Nama; `buildMailto()` sertakan `Nama + Emel + Mesej`; label EN `f-e: Email` ditambah. Commit `dd3acb3` push `main`.
- **Imej penerbit (Hubungi sahaja, Biodata kekal)**: kad Hubungi guna `landing-page/img/penerbit-hubungi.jpg` (imej lampiran baru). Modal Biodata guna `landing-page/img/penerbit-bio.jpg` (imej asal, nama fail berasingan untuk elak cache `/img/*` max-age 1 hari); `img/penerbit.jpg` dipulihkan ke asal. Commit `61f2d91` push `main`.
- **Nota**: Cloudflare CDN/browser cache boleh kekalkan versi lama (perlu Ctrl+F5/incognito/purge). Revert sementara semalam: `50f1f5b`. Fail untracked lain dalam repo tidak disentuh.

### Sesi seterusnya
- [ ] Sahkan live selepas propagasi cache: menu hash + imej v8 + borang Emel + imej Hubungi/Biodata betul.
- [ ] Keputusan: benarkan beacon `static.cloudflareinsights.com` dalam CSP atau matikan Web Analytics.
- [ ] Putar token API jika masih belum (rujuk nota keselamatan `landing-src/cloudflare.md`).
### Sesi 43 - 9 Disember 2026 (macOS: coming soon)
- Blok macOS dalam bahagian Muat Turun (draf belum commit) ditukar kepada status **Sedang dalam pembangunan / Coming soon** — tiada pautan DMG, butang `aria-disabled` (opacity 0.55, cursor not-allowed), teks BM+EN `d4p`/`d4c`.
- `p7`, `dl-note`, `q3a` (BM + EN) dikemas: Windows 10/11 tersedia; macOS (Apple Silicon) akan datang. JSON-LD `operatingSystem` kekal Windows sahaja (tidak mengiklankan macOS sebagai tersedia).
- Commit `fa8c37d` push `main` (Cloudflare auto-deploy). Live disahkan: `Sedang dalam pembangunan` ada, pautan `arm64.dmg` tiada.
- Sebab: DMG v1.2.0-macos sudah dibina (Release prerelease) tetapi belum diuji lancar pada Mac sebenar; status 'coming soon' kekal sehingga pengesahan Fasa 2/3.
### Sesi 44 - 9 Disember 2026 (keputusan edaran macOS)
- Ujian fungsian pada runner macOS arm64 **14/14 lulus** (DB 62,169 hadis, FTS5 BM/Arab, FAISS + model AI, 4 tangkapan skrin UI sebenar); menemui dan membetulkan segfault carian makna (faiss+torch, `OMP_NUM_THREADS=1`). DMG dibina semula: 707,777,890 bait, sha256 `2de5fe56…10404a`.
- **Keputusan pemilik: landing KEKAL "Sedang dalam pembangunan"** — tiada pautan DMG awam — sehingga sekurang-kurangnya seorang pengguna Mac mengesahkan DMG (Gatekeeper + carian AI). Release `v1.2.0-macos` kekal prerelease.
- Pautan DMG boleh diberi terus kepada penguji. Bila disahkan: tukar blok macOS kepada "Muat Turun DMG (macOS)" + jadikan Release normal.
- Tiada perubahan pada `landing-page/index.html` sesi ini; live masih "Sedang dalam pembangunan" (disahkan).
### Sesi 45 - 20 Disember 2026 (Android beta di landing + APK di R2)

**Status: LIVE di `main` (`5b245de`)** - Cloudflare auto-deploy disahkan.

- **APK beta di R2:** `dist/PustakaHadith-Beta-0.1.0-beta.2.apk` (1,505,044 bait, SHA-256 `3DBA34C8...AA9993B`) dimuat naik ke bucket `pustaka-data`, objek `android/PustakaHadith-Beta-0.1.0-beta.2.apk` -> live `https://data.pustakahadith.my/android/PustakaHadith-Beta-0.1.0-beta.2.apk` (200, `application/vnd.android.package-archive`, hash muat turun sepadan).
- **Reka bentuk:** mockup `landing-src/mockup-android/` diluluskan pemilik; spec `docs/superpowers/specs/2026-12-20-landing-android-beta-design.md`, plan `docs/superpowers/plans/2026-12-20-landing-android-beta.md`.
- **`landing-page/index.html`:**
  - Seksyen baharu `#android` (sebelum `#muat-turun`): `Android · Beta`, pil `BETA AWAM` + `Dalam pembinaan & ujian`, tajuk "Kini di telefon anda - beta", ayat status beta, 3 poin ciri, butang `Muat Turun APK Beta (1.5 MB)` (R2) + `Buka versi web (PWA)` (`https://app.pustakahadith.my`), nota Android 7.0+ & "Google Play: akan datang", 2 bingkai telefon.
  - Banner `.and-banner` dalam `#muat-turun` di atas 3 kad Windows; `p7`, `f7h`/`f7p` (`Windows 10/11 & Android (Beta)`), `dl-note`, `q3a` dikemas kini; FAQ baharu `q7` ("Ada versi Android?").
  - Lencana hero -> `v1.2.1 · Windows & Android Beta`.
  - 200 kunci `data-i18n` + 4 aria - 0 hilang dalam `I18N.en` (kunci baharu `k-and`, `and-*`, `q7`, `q7a`).
  - Imej baharu `landing-page/img/android-utama.webp` (780x1688, 58.9 KB) & `android-butiran.webp` (106.6 KB) - tangkapan PWA mod DB penuh + M4 (tanpa pil `DATA CONTOH`), `loading=lazy`.
- **Verifikasi:** `node --check` 3/3 skrip inline lulus; 0 FFFD; Playwright setempat 1400x900 & 390x844: 0 ralat konsol, 0 permintaan gagal, overflow sama seperti baseline; tukar EN memaparkan semua teks Android EN; live `5b245de` disahkan: `#android`/banner/FAQ/imej 200 (`image/webp`), CSP kekal, imej `780x1688` dimuat; 1 ralat konsol sedia ada (beacon Cloudflare vs CSP - belum berubah).
- **Pending:** tiada untuk kemas kini ini. (Nota sedia ada: token API/beacon CSP belum selesai; Play Store Android menunggu penerbit.)
### Sesi 46 - 20 Disember 2026 (draf post FB Android + penutup sesi)

- **Draf Facebook disimpan:** `landing-src/FACEBOOK_POST.md` ditulis semula untuk Android beta - Idea A (utama, siap tampal), B (fokus PWA), C (jemput penguji beta), D (pilihan - cari penaja Play Store); draf lama desktop Windows diarkib di bahagian bawah fail. Gambar cadangan PNG: `landing-src/img/android-utama.png` & `android-butiran.png` (salinan tangkapan skrin penuh DB).
- Tiada perubahan pada `landing-page/index.html` sesi ini; live kekal `8ac4479` (`5b245de` untuk landing).
- **Kemas kini (21 Dis 2026):** owner tanya "belum update cloudflare?" - disemak live: Cloudflare Pages sudah auto-deploy `5b245de` (`https://pustakahadith.my/` 200, `Cache-Control: public, max-age=0, must-revalidate`, `cf-cache-status: DYNAMIC`, `id="android"` + lencana `Windows & Android Beta` ada, imej `android-*.webp` 200 `image/webp`, APK R2 200). Tiada purge/tindakan Cloudflare tambahan diperlukan; jika telefon nampak lama -> cache pelayar (`?v=2`/inkognito). Item semak live **DITUTUP**.
- **Keputusan owner (21 Dis 2026):** post FB Android beta **SELESAI**; ujian peranti SW v16 **LULUS**; ujian APK beta + UX Kitab/bab **LULUS BERSYARAT** (syarat belum dinyatakan); Play Store **T.B.A**; token keselamatan **tak jumpa di Cloudflare** (panduan: My Profile -> API Tokens `https://dash.cloudflare.com/profile/api-tokens` atau Account API Tokens; owner lapor hanya tinggal `Cloudflare Agent Token - 2026-12-15`); tangkapan skrin **belum**.
- **Beacon CSP - pilihan owner: BENARKAN (21 Dis 2026):** `landing-page/_headers` dikemas kini - `script-src` + `https://static.cloudflareinsights.com`, `connect-src` + `https://cloudflareinsights.com` (commit `63bba6e`, live ~10 saat). Disahkan live: header CSP baharu aktif; Playwright live: `beacon.min.js` 200, **0 ralat konsol** (ralat CSP lama hilang).
- **Token Cloudflare (21 Dis):** owner semak senarai API Tokens - `android dev` tidak lagi disenaraikan; hanya tinggal `Cloudflare Agent Token - 2026-12-15` (berkaitan login OAuth wrangler 15 Dis; nilai penuh tiada dalam repo). Keputusan revoke/kekalkan oleh owner.
- **Kemas kini (21 Dis 2026, petang):** owner ada beberapa **komen pengguna** untuk ujian APK/UX (item "lulus bersyarat") — akan compile & tunjuk kemudian. Token `Cloudflare Agent Token - 2026-12-15` = kredensial CLI wrangler (bukan digunakan oleh live deploy GitHub → Cloudflare Pages); tiada proses aktif, selamat di-revoke. T.B.A = "to be advised".
- **Kemas kini (22 Dis 2026):** token `Cloudflare Agent Token - 2026-12-15` **di-revoke owner**; kredensial wrangler setempat dibersihkan (`wrangler logout` -> "Successfully logged out"; `wrangler whoami` -> "You are not authenticated"). Live tidak terjejas: landing 200, PWA 200, APK R2 200, `m4/m4.json` 200.
- **Tangkapan skrin diambil semula (22 Dis 2026, atas permintaan owner):** Playwright terhadap PWA live SW v16 dengan DB penuh (62,169 hadis) + aset M4, viewport 390×844 DPR 2 - Utama & Butiran Bukhari #1 tanpa pil `DATA CONTOH`, WebP q82 (780×1688). Hasil **identik bait-demi-bait** dengan `landing-page/img/android-utama.webp` (58,898 bait) & `android-butiran.webp` (106,618 bait) sedia ada; PNG `landing-src/img/` juga sama. Tiada perubahan fail imej / tiada commit imej diperlukan; UI PWA tidak berubah sejak SW v16 (`54f5a4f`).
- **Kemas kini (23 Dis 2026):**
  - Play Store: owner jawab **KIV** (tiada tindakan).
  - **Wordmark asal PustakaHadith (tanpa "v1.0.0"):** owner bekalkan wordmark asal dan pilih guna di **PWA + landing**. `landing-page/index.html`: `.brand b` → `color:#5CBF85` (800), `.brand b i` → `font-weight:300; color:#7FD39A` (commit `beca6fa`, live ~16s). PWA `app.css` sama + SW **v17** (`30b041a`), live ~40s. Disahkan live Playwright: landing `rgb(92, 191, 133)/800` + `rgb(127, 211, 154)/300`; PWA header sama, tiada `v1.0.0`, 0 ralat konsol.
  - **Tangkapan skrin landing dikemas kini** (UI berubah): `android-utama.webp` 59,676 bait & `android-butiran.webp` 106,788 bait (780×1688, WebP q82) + PNG `landing-src/img/`; diambil dari PWA live SW v17, DB penuh + M4, tanpa pil `DATA CONTOH`.
  - **PNG aset jenama (23 Dis 2026, untuk kegunaan lain):** `landing-src/logo-wordmark.png` (800x261 RGBA, "PustakaHadith" sahaja tanpa v1.0.0) dan `landing-src/logo-stacked.png` (647x837 RGBA, ikon logo asal + wordmark + tagline "Perpustakaan Hadis Digital Anda" di bawah). Teks sejajar tepat tepi kiri/kanan logo (lebar 647 = lebar ikon, ikut arahan owner); warna tulisan **seragam ikut teal logo #0E8579** (`Pustaka` bold 800 + `Hadith` light 300 + tagline Segoe UI, semua satu warna). Skrip: `landing-src/jana_logo_png.py` (guna `logo-master.png` + fon Segoe UI Windows, Pillow sahaja). Commit `e001a5d`.
- **Pending:**
  1. Komen pengguna untuk APK/UX beta (owner) - tunggu senarai komen yang dikumpul owner; tindakan susulan selepas diterima.
  2. Play Store Android: T.B.A ("to be advised") - menunggu nasihat/keputusan/penerbit (rujuk `pustaka_android/docs/PLAY_STORE.md`). **Owner: KIV (23 Dis 2026)** - tiada tindakan buat masa ini.
  3. Tangkapan skrin landing (dipantau): dikemas kini 23 Dis 2026 (SW v17, wordmark teal asal); ambil semula hanya bila UI PWA berubah lagi.
- **Jadual jeda:** owner arah **"sambung esok, update sesi"** (22 Dis 2026). Sesi seterusnya: baca Pending di atas, tunggu arahan owner.
