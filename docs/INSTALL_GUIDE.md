# Panduan Instalasi APK Android — SKD CPNS 2026

## Persyaratan Perangkat
- Android **6.0 (API 23)** atau lebih baru (target Android 14 / API 34).
- Ruang penyimpanan kosong minimal ±50 MB untuk instalasi dan database lokal.
- **Tidak memerlukan koneksi internet**, tidak perlu akun, tidak perlu login.

## Langkah Instalasi Langsung
1. Salin file `app-debug.apk` dari:
   `e:\temp\tryout_skd\android\app\build\outputs\apk\debug\app-debug.apk`
   ke memori perangkat Android Anda (via kabel USB, Bluetooth, atau penyimpanan lokal).
2. Buka aplikasi pengelola file (*File Manager*) di ponsel Android dan ketuk file `app-debug.apk`.
3. Jika diminta izin **Instal dari sumber tidak dikenal**, aktifkan untuk File Manager Anda.
4. Ketuk **Instal** dan tunggu hingga proses selesai.
5. Buka aplikasi **SKD CPNS 2026** dari layar utama.

## Instalasi via ADB (Opsional)
```powershell
& "D:\AndroidSdk\platform-tools\adb.exe" install -r "e:\temp\tryout_skd\android\app\build\outputs\apk\debug\app-debug.apk"
```

## Menguji Mode Offline (Airplane Mode)
1. Aktifkan **Mode Pesawat (Airplane Mode)** di perangkat Android.
2. Tutup paksa aplikasi lalu buka kembali.
3. Pastikan seluruh 25 paket, soal figural bergambar SVG, pembahasan, timer CAT, bookmark, riwayat, analisis, dan backup JSON tetap berfungsi penuh tanpa jaringan.

## Catatan Pembaruan APK (Data Pengguna Aman)
- Selama APK baru memiliki `applicationId` sama (`id.skdcpns2026.cat`) dan versi lebih tinggi, data pengguna di SQLite (`skd_cpns_2026_user`) tidak akan terhapus karena migrasi database bersifat non-destruktif (`CREATE TABLE IF NOT EXISTS` & `schema_migrations`).
- Sebelum mengganti perangkat atau melakukan instal ulang bersih, gunakan menu **Pengaturan → Export Backup JSON**.
