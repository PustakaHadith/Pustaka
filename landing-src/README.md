# landing-src — fail dalaman (tidak diterbitkan)

Folder ini menyimpan dokumen, mockup dan aset sumber yang **tidak sepatutnya**
boleh diakses di `https://pustakahadith.my`.

Cloudflare Pages menerbitkan keseluruhan folder `landing-page/`. Oleh itu, fail
di sini sengaja diletakkan **di luar** folder itu.

## Kandungan

| Fail | Tujuan |
|---|---|
| `SESI.md` | Rekod sesi dan keputusan landing page |
| `cloudflare.md` | Nota konfigurasi deploy (tanpa rahsia) |
| `BIODATA_PENERBIT.md` | Sumber kandungan modal Biodata Penerbit |
| `FACEBOOK_POST.md` | Draf kandungan promosi |
| `mockup-pro.html` | Prototaip reka bentuk Pro (rujukan sejarah) |
| `mockup_tambah/` | Prototaip section tambahan |
| `redirect/.htaccess` | Redirect lama Netlify (tidak digunakan di Cloudflare) |
| `logo-master.png` | Logo sumber 1123×1135 |
| `bg-globe-master.png` | Latar sumber (PNG 2 MB) |
| `logo.jpg` | Aset logo lama |
| `img/app-*.png` | Tangkap layar sumber 1366×768 (versi WebP yang dideploy) |
| `img/bukh-ro.png`, `img/muslim-ro.png` | Kover alternatif yang tidak digunakan |
| `img/esrb-everyone.svg` | Lencana ESRB yang tidak digunakan |

## Peraturan

- Jangan letak fail dari folder ini ke dalam `landing-page/`.
- Jangan simpan token, Zone ID, Account ID atau rahsia lain dalam repo — repo ini awam.
- Jika perlu mengemas kini dokumen, edit di sini dan rujuk `landing-page/` untuk aset awam.
