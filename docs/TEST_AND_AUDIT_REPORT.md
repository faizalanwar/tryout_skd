# Laporan Pengujian & Audit Offline — SKD CPNS 2026 APK

## 1. Pengujian Otomatis Logika Inti & Audit Offline (`scripts/test_core_logic.mjs`)
Total: **19 lulus, 0 gagal**.

- `index.html` bebas URL eksternal / CDN / font eksternal.
- Tidak ada panggilan HTTP/API eksternal (`fetch('http...')`, `axios`, `XMLHttpRequest`) di `src/`.
- `public/bank/manifest.json` memuat tepat **25 paket** dan **2.750 soal**.
- Komposisi `TRYOUT-01`: tepat 30 TWK, 35 TIU, 45 TKP.
- Skor maksimum terverifikasi **550** (TWK 150 + TIU 175 + TKP 225).
- Batas ambang batas terverifikasi tepat pada nilai batas & di bawah 1 poin untuk seluruh jalur:
  - Umum: TWK ≥ 65, TIU ≥ 80, TKP ≥ 166.
  - Cum Laude & Diaspora: total ≥ 311, TIU ≥ 85.
  - Disabilitas & Papua: total ≥ 286, TIU ≥ 60.
- Logika timer persisten berbasis timestamp `deadline_at`: akurat setelah jeda minimize 42 menit (sisa 3.480 detik) dan tepat clamp ke `0` saat melewati deadline.
- Checksum FNV-1a backup JSON terbukti mendeteksi modifikasi file.
- 90 flashcard tersedia lengkap (30 TWK, 30 TIU, 30 TKP).
- `ExamRunnerPage.tsx` dipastikan memakai `revealAnswer={false}` dan `showExplanation={false}` sehingga kunci jawaban, pembahasan, dan skor TKP tidak pernah tampil selama ujian.
- `public/wasm/sql-wasm.wasm` tersedia lokal untuk preview non-Android.

## 2. Validasi Bank Soal (`docs/BANK_VALIDATION_REPORT.md`)
- Total paket: **25** (110 soal/paket).
- Total soal: **2.750** (750 TWK, 875 TIU, 1.125 TKP).
- Seluruh **1.445** file SVG lokal direferensikan dengan **0 gambar hilang/rusak** (1.500 file orphan dari uji generator awal sudah dibersihkan).
- Distribusi kunci jawaban A–E merata (`A:556, B:584, C:566, D:536, E:508`).
- Error struktural: **0**.
- Catatan peringatan stem teks sama (25 kelompok) seluruhnya berasal dari instruksi gambar/tabel yang unik secara konten (soal Figural SVG, grafik batang, dan tabel P/Q/R).

## 3. Batasan Pengujian di Lingkungan Build Ini (Jujur & Eksplisit)
- **Tidak ada perangkat Android fisik atau emulator terhubung** di lingkungan build ini (`adb devices` kosong), sehingga pengujian langsung pada perangkat Android (instalasi APK, Airplane Mode hardware, kill process & reboot perangkat, penyimpanan hampir penuh) **belum dieksekusi di perangkat nyata** dan perlu dilakukan oleh pengguna setelah menginstal `app-debug.apk` sesuai panduan `docs/INSTALL_GUIDE.md`.
- **Dokumen primer `2026kepmenpanrb674.pdf`** gagal diunduh langsung dari `data-jdih.menpan.go.id` karena kendala DNS lingkungan build; parameter diverifikasi silang dari sumber publik sekunder dan disimpan terpisah di `src/config/regulation.ts` agar mudah diperbarui.
