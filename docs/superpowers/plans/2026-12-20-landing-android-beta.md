# Landing Page — Android Beta Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Paparkan versi Android beta (dalam pembinaan & ujian, APK beta boleh dimuat turun, Google Play akan datang) pada landing page `pustakahadith.my` tanpa mengganggu tawaran Windows sedia ada.

**Architecture:** Ubah suai `landing-page/index.html` (satu fail statik) mengikut mockup yang diluluskan `landing-src/mockup-android/index.html`: tambah seksyen `#android`, banner Android dalam `#muat-turun`, kemas kini teks sedia ada, FAQ baharu, terjemahan EN, dan dua imej WebP telefon baharu dalam `landing-page/img/`. Tiada perubahan pada CSP, redirect, atau fail deploy lain.

**Tech Stack:** HTML/CSS/JS statik (vanilla, sebaris), i18n `data-i18n` + `I18N.en`, Playwright untuk pengesahan pelayar, Cloudflare Pages (auto-deploy dari `main`).

**Spec:** `docs/superpowers/specs/2026-12-20-landing-android-beta-design.md`

## Global Constraints

- APK URL: `https://data.pustakahadith.my/android/PustakaHadith-Beta-0.1.0-beta.2.apk` (atribut `download`).
- PWA URL: `https://app.pustakahadith.my` (`target="_blank" rel="noopener"`).
- Ayat status: "sedang dalam pembinaan dan ujian beta"; "APK beta sudah boleh dimuat turun sekarang; Google Play akan datang"; tiada sebutan penderma/donor; tiada janji tarikh Play Store.
- Imej: `img/android-utama.webp` & `img/android-butiran.webp` (780×1688), `loading="lazy"` `decoding="async"`, `aria-hidden="true"` pada bekas telefon.
- Jangan ubah `_headers`, `_redirects`, `manifest.json`, JSON-LD, hero, modal, borang.
- Semua kunci `data-i18n` baharu mesti ada padanan EN dalam `I18N.en`.

## Review Focus

- Kunci `data-i18n` baharu tanpa padanan EN → teks BM tertinggal selepas tukar EN.
- Perlanggaran kelas CSS baharu dengan gaya sedia ada (`phone`, `grad`, `pill`, `btn`) → ubah rupa elemen lain.
- Overflow mendatar atau nav melimpah pada 390 px / 1400 px selepas seksyen ditambah.
- Imej telefon memaparkan pil `DATA CONTOH` atau tangkapan skrin lama (5 tab) → tidak konsisten dengan PWA v16.
- Zon latar (`kitab-zone`/`dusk-zone`) berubah kedudukan selepas `#android` diselitkan sebelum `#muat-turun`.

---

### Task 1: Aset tangkapan skrin telefon

**Files:**
- Create: `landing-page/img/android-utama.webp`, `landing-page/img/android-butiran.webp`

**Interfaces:**
- Produces: dua fail WebP 780×1688 yang dirujuk oleh Task 2 sebagai `img/android-utama.webp` dan `img/android-butiran.webp`.

- [ ] **Step 1:** Tangkap skrin PWA (viewport 390×844, DPR 2) dalam mod DB penuh + M4: Utama (`#/`) dan Butiran Bukhari #1 (`#/hadis/bukhari/1`), tanpa pil `DATA CONTOH`.
- [ ] **Step 2:** Tukar ke WebP kualiti 82; sahkan saiz & dimensi (`android-utama.webp` 58.9 KB, `android-butiran.webp` 106.6 KB, 780×1688).
- [ ] **Step 3:** Commit bersama Task 2 (aset binari dalam `landing-page/img/`).

### Task 2: Kemas kini `landing-page/index.html`

**Files:**
- Modify: `landing-page/index.html`

**Interfaces:**
- Consumes: imej daripada Task 1.
- Produces: seksyen `#android`, banner `.and-banner` dalam `#muat-turun`, kunci i18n baharu (`k-and`, `and-badge1`, `and-badge2`, `h-and`, `p-and`, `and-l1..3`, `and-cta1`, `and-cta2`, `and-note`, `and-b-title`, `and-b-tag`, `and-b-p`, `and-b-cta`, `and-b-cta2`, `q7`, `q7a`) + kemas kini `hero-badge`, `p7`, `f7h`, `f7p`, `dl-note`, `q3a`.

- [ ] **Step 1:** Lencana hero → `v1.2.1 · Windows &amp; Android Beta` (HTML + EN).
- [ ] **Step 2:** Kemas kini `p7`, `f7h`, `f7p`, `dl-note`, `q3a` (HTML + EN) mengikut spec.
- [ ] **Step 3:** Selitkan `<section class="sec" id="android">` sebelum `<!-- ============ MUAT TURUN ============ -->` dan banner `.and-banner` sebelum `<div class="dl">`; tambah `<details>` FAQ `q7` selepas `q6`.
- [ ] **Step 4:** Tambah blok CSS dan kunci `I18N.en` (padding `toTop`).
- [ ] **Step 5:** Sahkan: `node --check` skrip sebaris lulus; semua `data-i18n` ada dalam `I18N.en`; 0 aksara FFFD baharu; `img/android-*.webp` wujud.

### Task 3: Pengesahan pelayar & pautan

**Files:**
- Test: skrip Playwright sementara (dipadam selepas ujian)

- [ ] **Step 1:** Render `file://.../landing-page/index.html` pada 1400×900 dan 390×844: 0 ralat konsol, 0 permintaan imej gagal, tiada overflow mendatar baharu berbanding baseline.
- [ ] **Step 2:** Tukar bahasa EN: `h-and`, `and-cta1`, `q7`, `hero-badge`, `f7h` memaparkan teks EN.
- [ ] **Step 3:** §Semak pautan APK `curl -I` → 200 `application/vnd.android.package-archive`, saiz 1,505,044; PWA 200.

### Task 4: Commit, deploy & rekod sesi

**Files:**
- Modify: `landing-src/SESI.md`

- [ ] **Step 1:** `git add` hanya fail berkaitan (`landing-page/index.html`, 2 imej WebP, `landing-src/mockup-android/`, spec, plan, `landing-src/SESI.md`); commit & push `main`.
- [ ] **Step 2:** Tunggu deploy Cloudflare; sahkan live `https://pustakahadith.my` mengandungi `id="android"`, `and-banner`, `q7`, imej `android-utama.webp`/`android-butiran.webp` 200, header CSP kekal.
- [ ] **Step 3:** Tambah entri sesi baharu dalam `landing-src/SESI.md` (kronologi di atas atau bawah ikut gaya fail sedia ada) dan commit/push.
