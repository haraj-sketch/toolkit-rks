# Toolkit RKS

Program CLI berbasis Python untuk praktikum RKS101 (Algoritma dan Pemrograman).

## Pembuat
- **Nama:** Harajaki Dachi
- **NIM:** 4332601010
- **Kelas:** RKS 1A Pagi

## Fitur
- **Cek Port:** Memeriksa daftar port dari `ports.txt` (menandai port `21`, `23`, `3389` sebagai berisiko) dan menangani kondisi jika berkas belum ada.
- **Hash Teks:** Menghasilkan 16 karakter awal hash SHA-256 dari teks masukan.
- **Cek Integritas Berkas:** Menyimpan *baseline* hash SHA-256 berkas dan mendeteksi perubahan isi berkas.

## Cara Menjalankan
```bash
python P10-4332601010-HARAJAKI_DACHI.py