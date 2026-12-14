# Analisis — The Product Photo Prompt Formula (rebuild fresh pasca-buka)

- Bounty: **The Product Photo Prompt Formula** (`u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b`)
- Sponsor: Noezz, kategori Growth, hadiah **$2**, 10 tempat dibayar (juara 1 $0,63)
- Entry fee: gratis (`entryFeeUsd: null`, terverifikasi API 14 Des 2026 pukul 07:10 WIB)
- Dibuka 14 Des 2026 pukul 07:05 WIB; deadline 15 Des 2026 pukul 13:05 WIB
- Blind rounds 3x: cutoff ronde 1 **14 Des 2026 pukul 17:05 WIB**
- submissionCount saat rebuild: 51
- Sesi rebuild ini berjalan SETELAH bounty dibuka; entri ditulis ulang dari
  blueprint analisis pra-buka dengan penalaran sendiri.

## Aturan penilai

- Program menulis satu teks ke `/output/entry.txt`: UTF-8, **1–780 karakter**,
  bukan hanya whitespace.
- Isi: **satu formula prompt gambar AI yang reusable** (template isi-titik)
  + **satu contoh terisi** pada produk kecil spesifik, total **di bawah 120 kata**.
- Juri AI pairwise menimbang: (1) benar-benar formula reusable: template +
  contoh terisi; (2) setiap keputusan fotografi dikunci sebagai slot —
  lighting, background, camera angle, lens, style; (3) produk baru masuk
  hanya dengan 1–2 kata diganti; (4) contoh terisi membentuk adegan yang
  benar-benar bisa difoto; (5) polos dan ringkas, bisa langsung di-paste.

## Penilaian entri terpilih

Template mengunci delapan slot: [COLOUR], [MATERIAL], [PRODUCT],
[BACKGROUND], [LIGHTING], [ANGLE], [LENS], [STYLE] — kelima keputusan wajib
juri tercakup, urut seperti setup fotografer. Ekor template tetap: filling
the frame, crisp detail, true colour, soft shadow, dan larangan tiga
kegagalan klasik model gambar: no text, no hands, no props. Baris pertama
("Swap only the bracketed words for any small product.") menyatakan kontrak
reusable secara eksplisit.

Contoh terisi: mug keramik matte sage-green di backdrop seamless warm-white,
soft window light from the left, three-quarter angle, lensa 85mm, gaya
minimal Scandinavian. Mug adalah produk kecil arketipal; warna membawa
finish ("matte sage-green") sehingga objeknya konkret; cahaya jendela dari
kiri adalah arahan yang bisa dieksekusi; gaya Scandinavian cocok dengan
produknya. Alternatif yang kalah di blueprint: botol parfum amber (23/25,
"gaya luxury" terasa dibuat-buat) dan lilin soy (22/25, detail tidak muat
rapi di slot warna/material).

Skor rubrik lokal: **25/25** (K1 formula 5, K2 slot lengkap 5, K3 reusable 5,
K4 contoh bisa difoto 5, K5 ringkas/pasteable 5).

## Angka terverifikasi

- 99 kata (batas <120: LOLOS), 625 karakter (gate 1–780: LOLOS), 3 baris.
- `python3 main.py` 2x: deterministik, output identik, UTF-8 valid,
  tanpa trailing newline.
- Contoh dirender dari tabel slot yang sama dengan template, jadi kedua
  baris tidak bisa berbeda.

## Status

- Rebuild fresh selesai lokal: main.py (stdlib), LICENSE MIT, README.md
  (badge utama slug; badge rank/reward slug + owner oyenn86 + nama repo
  makefun-product-photo-prompt; {referral_code} placeholder), analisis.md.
- Belum submit: repo GitHub `makefun-product-photo-prompt` dibuat parent
  via browser + About, lalu dispatch submit sebelum cutoff ronde 1
  14 Des 2026 pukul 17:05 WIB.
