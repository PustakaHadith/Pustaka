# Landing Page — Kemas Kini Android Beta (Reka Bentuk)

**Tarikh:** 20 Disember 2026
**Status:** Diluluskan pemilik (mockup: `landing-src/mockup-android/index.html`)
**Skop:** `landing-page/index.html` di `pustakahadith.my` (reka bentuk Pro sedia ada)

## Niat & Mengapa

Aplikasi Android PustakaHadith (TWA beta `0.1.0-beta.2`, PWA live di
`app.pustakahadith.my`) sudah boleh dicuba, tetapi landing page masih 100%
Windows (lencana hero "Microsoft Store & GitHub", 3 kad muat turun Windows,
kad ciri "Windows 10/11", FAQ/JSON-LD hanya Windows).

Matlamat kemas kini ini: pengunjung landing page tahu **versi Android sedang
dalam pembinaan & ujian beta**, **APK beta sudah boleh dimuat turun sekarang**,
dan **Google Play akan datang** — tanpa mengganggu tawaran Windows sedia ada.

## Matlamat / Bukan Matlamat / Anti-Matlamat

**Matlamat**
- Seksyen baharu `#android` (sebelum Muat Turun): label `Android · Beta`, pil
  `BETA AWAM` + `Dalam pembinaan & ujian`, tajuk, ayat status, 3 poin ciri,
  butang `Muat Turun APK Beta (1.5 MB)` + `Buka versi web (PWA)`, nota Android
  7.0+ & amaran beta, 2 bingkai telefon dengan tangkapan skrin penuh.
- Banner Android Beta di atas 3 kad Windows dalam `#muat-turun`.
- Kemas kini: lencana hero (`v1.2.1 · Windows & Android Beta`), lead `p7`, kad
  ciri `f7` (`Windows 10/11 & Android (Beta)`), nota `dl-note`, jawapan `q3a`,
  dan item FAQ baharu `q7` ("Ada versi Android?").
- Terjemahan EN lengkap untuk semua kunci baharu/dikemas kini (`I18N.en`).
- APK beta dihoskan di R2: `https://data.pustakahadith.my/android/PustakaHadith-Beta-0.1.0-beta.2.apk`
  (sudah dimuat naik & disahkan 200, 1,505,044 bait, SHA-256 sepadan).

**Bukan matlamat**
- Tiada perubahan pada hero, susunan/3 kad Windows sedia ada, modal, borang,
  CSP/`_headers`, `_redirects`, `manifest.json`, JSON-LD, atau PWA/APK.
- Tiada pautan atau lencana Play Store (belum terbit).

**Anti-matlamat**
- Jangan sebut "penderma/donor" di halaman awam; guna "Google Play: akan datang".
- Jangan janji tarikh Play Store atau dakwa versi Android stabil.
- Jangan guna tangkapan skrin yang memaparkan pil `DATA CONTOH`.

## Kekangan

- Landing page ialah satu fail statik `landing-page/index.html` (CSS & JS
  sebaris); CSP membenarkan `'self'` + `'unsafe-inline'` sahaja — tiada origin
  skrip/imej baharu.
- i18n: teks BM lalai dalam HTML (`data-i18n`), teks EN dalam objek `I18N.en`
  (satu-satunya skrip terjemahan); tukar ke BM = `location.reload()`.
- `data-i18n` diisi melalui `innerHTML`; kunci EN mesti ada untuk setiap kunci
  baharu.
- Imej dalam `landing-page/img/` (dideploy); fail dalaman/mockup kekal di
  `landing-src/`.
- `body` mempunyai zon latar (`kitab-zone`, `dusk-zone`) yang dikira daripada
  kedudukan `#kitab` → `#soalan`; jangan ubah `id`/susunan zon.

## Pendekatan

- **A — Kad Android dalam Muat Turun + kemas kini teks sahaja:** paling kecil,
  risiko rendah, tetapi Android nampak sampingan.
- **B — Seksyen Android khusus + banner Muat Turun + kemas kini teks (DIPILIH):**
  Android dapat pendedahan setara dengan bingkai telefon dan CTA jelas, tanpa
  menyentuh hero Windows yang baharu disahkan. Mockup diluluskan pemilik.
- **C — Hero dwi-platform:** kesan paling besar tetapi mengubah hero Pro yang
  baru live dan memerlukan aset/ujian visual lebih luas.

## Keputusan Reka Bentuk (ditetapkan)

- **Kedudukan:** `<section class="sec" id="android">` sebelum `#muat-turun`
  (selepas `#kemas-kini`), tanpa pautan nav baharu (elak nav melimpah).
- **Imej produksi:** `img/android-utama.webp` (780×1688, 58.9 KB) dan
  `img/android-butiran.webp` (780×1688, 106.6 KB), ditangkap dari PWA mod DB
  penuh + aset M4 (tiada pil `DATA CONTOH`), `loading="lazy"` + `decoding="async"`.
  Dibungkus dalam bingkai `.phone` (CSS mockup), hiasan `aria-hidden="true"`.
- **Pautan:** APK = URL R2 di atas, atribut `download`; PWA =
  `https://app.pustakahadith.my` (`target="_blank" rel="noopener"`).
- **Nada ayat:** "sedang dalam pembinaan dan ujian beta"; "APK beta sudah boleh
  dimuat turun sekarang; Google Play akan datang"; amaran "Versi beta: mungkin
  ada pepijat, maklum balas amat dialu-alukan."
- **CSS:** token & gaya sedia ada (`.card`, `.pill`, `.btn`, `.spec`), kelas
  baharu berawalan `android-`/`and-`/`phone` (lihat mockup).
- **Aksesibiliti:** butang ialah `<a>` sebenar; teks status boleh dibaca; tiada
  perubahan pada focus/aria sedia ada.

## Fail Terjejas

- Ubah: `landing-page/index.html`
- Baharu: `landing-page/img/android-utama.webp`, `landing-page/img/android-butiran.webp`
- Baharu (dalaman, tidak dideploy): `landing-src/mockup-android/**`
- Dokumen: `docs/superpowers/specs/2026-12-20-landing-android-beta-design.md`,
  `docs/superpowers/plans/2026-12-20-landing-android-beta.md`,
  `landing-src/SESI.md`

## Pengesahan

- `node --check` semua skrip sebaris lulus; semua `data-i18n` baharu ada dalam
  `I18N.en`; tiada mojibake/FFFD baharu.
- Playwright (fail setempat): 0 ralat konsol; tiada overflow mendatar baharu
  (sama dengan baseline 390 & 1400); tukar EN memaparkan teks Android EN.
- `curl -I` URL APK → 200 + `application/vnd.android.package-archive`; hash fail
  sepadan.
- Selepas push (`main` → Cloudflare auto-deploy): semak live `https://pustakahadith.my`
  mengandungi `#android`/banner/FAQ/imej baharu (200) + header CSP kekal.
