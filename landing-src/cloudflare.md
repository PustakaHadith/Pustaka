# Cloudflare Configuration — pustakahadith.my

> **Fail dalaman.** Disimpan dalam `landing-src/` dan **tidak** diterbitkan ke web.
> Repo GitHub ini awam — jangan simpan token, Zone ID, Account ID atau rahsia lain di sini.
> Simpan nilai sensitif dalam dashboard Cloudflare atau pengurus rahsia.

## Gambaran keseluruhan

Landing page PustakaHadith dihoskan pada **Cloudflare Pages**.

- **Domain:** `https://pustakahadith.my`
- **Branch produksi:** `main`
- **Output directory:** `landing-page/`
- **Build command:** tiada (tapak statik)
- **Custom domain:** `pustakahadith.my`
- **`www.pustakahadith.my`:** redirect ke domain utama (disahkan 6 Dis 2026)
- **Repo:** `https://github.com/PustakaHadith/Pustaka.git`

Nama projek Pages tepat perlu disemak di dashboard (kemungkinan `pustakahadith-my`
atau `pustakahadith-landing`).

## Struktur folder

```text
Pustaka/
├── landing-page/          ← HANYA folder ini diterbitkan
│   ├── index.html
│   ├── manifest.json
│   ├── favicon.ico
│   ├── apple-touch-icon.png
│   ├── _headers
│   ├── _redirects
│   ├── robots.txt
│   ├── sitemap.xml
│   ├── 404.html
│   └── img/
├── landing-src/           ← fail dalaman, TIDAK diterbitkan
│   ├── SESI.md
│   ├── cloudflare.md
│   ├── BIODATA_PENERBIT.md
│   ├── FACEBOOK_POST.md
│   ├── mockup-pro.html
│   ├── mockup_tambah/
│   ├── redirect/          ← .htaccess lama Netlify
│   ├── img/               ← PNG tangkap layar & aset tidak digunakan
│   └── logo-master.png, bg-globe-master.png
└── docs/                  ← spec dan pelan kerja
```

Jangan letak fail `.md`, mockup, atau aset sumber di dalam `landing-page/`
kerana Cloudflare Pages akan menerbitkan kesemua fail dalam folder itu.

## Cara deploy

```powershell
# 1. Semak perubahan
git status --short

# 2. Stage fail secara eksplisit (jangan guna git add -A)
git add landing-page/index.html landing-page/manifest.json
git add landing-page/img/logo-96.png landing-page/img/logo-192.png landing-page/img/logo-512.png
git add landing-page/img/og-pustakahadith.jpg

# 3. Commit
git commit -m "perf: optimumkan aset landing page"

# 4. Push — Cloudflare auto-deploy dari main
git push origin main

# 5. Semak deployment di Cloudflare Dashboard → Pages → Deployments
```

Selepas 1–2 minit, sahkan live:

```powershell
# Kandungan mesti mengandungi penanda unik
(Invoke-WebRequest 'https://pustakahadith.my' -UseBasicParsing).Content -match 'og-pustakahadith.jpg'
```

Jika auto-deploy tidak berlaku, jangan push semula atau force push. Semak
deployment di dashboard dan minta arahan.

## Cache dan header

- HTML: `public, max-age=0, must-revalidate` (Cloudflare default)
- Imej: `public, max-age=86400` (1 hari) melalui `_headers`
- `_headers` menetapkan CSP, HSTS 1 tahun, `X-Frame-Options: DENY`,
  `nosniff`, `Referrer-Policy` dan `Permissions-Policy`; URL `*.pages.dev`
  di-`noindex`.
- CSP turut membenarkan beacon Cloudflare Web Analytics:
  `script-src https://static.cloudflareinsights.com` dan
  `connect-src https://cloudflareinsights.com` (21 Dis 2026, commit `63bba6e`).
- `_redirects` menang atas aset/cache: semua laluan fail dalaman lama
  dihantar 302 ke `/tiada-halaman` (404). Ini perlu kerana cache dalaman
  Pages boleh menyajikan aset yang telah dipadam sehingga seminggu selepas
  deploy; purge zone sahaja tidak semestinya membersihkannya.

## Senarai semak deploy

- [ ] `index.html` dibuka di pelayar tanpa ralat konsol
- [ ] Tukar MS ↔ EN; modal Lesen dan Biodata diterjemah
- [ ] Semua rujukan tempatan wujud
- [ ] Tiada fail dalaman dalam `landing-page/`
- [ ] `robots.txt`, `sitemap.xml`, `404.html`, `_headers`, `_redirects` disemak
- [ ] Laluan lama (`.md`, `.htaccess`) pulang 404/redirect selepas deploy
- [ ] Purge cache zone jika fail lama masih disajikan
- [ ] CSP/HSTS aktif tanpa ralat konsol di live
- [ ] Live disahkan dengan penanda unik
- [ ] Mobile 360/390/414 px disemak

## Nota keselamatan

- Token API, Zone ID dan Account ID **tidak** direkod dalam fail ini.
- Jika token penuh pernah dimasukkan ke dalam git, putar semula token di dashboard.
- Sejarah git masih menyimpan versi lama fail ini; jangan anggap redaksi semasa
  sebagai pembersihan sejarah.

---

*Kemas kini: Sesi 41 — 6 Disember 2026*
