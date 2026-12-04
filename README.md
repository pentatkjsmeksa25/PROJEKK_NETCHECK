# NETCHECK PRO

Aplikasi desktop **diagnostik jaringan** berbasis Python dan Tkinter. NETCHECK PRO membantu pengguna memeriksa koneksi ke suatu host (IP atau domain) lewat ping, DNS lookup, pengecekan port TCP, dan pengecekan akses internet. Semua hasil pemeriksaan ditampilkan di konsol aplikasi dan bisa diekspor menjadi laporan `.txt`.

## Fitur

1. **Ping Test** - mengirim 4 paket ICMP ke host tujuan dan menampilkan output ping.
2. **DNS Lookup** - menampilkan seluruh alamat IP yang terdaftar untuk sebuah domain.
3. **TCP Port Checker** - menguji apakah port tertentu pada host bisa dibuka (misalnya `443`).
4. **Cek Internet** - memastikan perangkat benar-benar punya akses HTTPS ke internet.
5. **Informasi perangkat** - menampilkan hostname, IP lokal, dan alamat IPv6 perangkat.
6. **Log dan Export TXT** - riwayat pemeriksaan bisa dibersihkan dan disimpan sebagai laporan.

## Cara Menjalankan

Prasyarat: **Python 3.10 atau lebih baru**. Aplikasi ini hanya memakai library bawaan Python (termasuk Tkinter), jadi tidak perlu `pip install`.

```bash
# 1. Clone repository
git clone https://github.com/pentatkjsmeksa25/PROJEKK_NETCHECK.git
cd PROJEKK_NETCHECK

# 2. Jalankan program
python main.py
```

Di Windows bisa juga dengan klik dua kali `run.bat`, atau lewat PowerShell:

```powershell
py main.py
```

## Struktur Repository

```text
PROJEKK_NETCHECK/
├── main.py              # titik masuk aplikasi
├── netcheck_app.py      # tampilan Tkinter + alur interaksi pengguna
├── network_utils.py     # fungsi pemeriksaan jaringan
├── validators.py        # validasi input host/IP dan port
├── config.py            # judul, ukuran jendela, dan palet warna
├── run.bat              # pembantu menjalankan program di Windows
├── README.md            # dokumentasi ini
├── AI_LOG.md            # catatan jujur penggunaan AI
└── docs/
    ├── FLOWCHART.md     # penjelasan alur program + source Mermaid
    ├── flowchart.png    # gambar flowchart alur program
    ├── screenshot-utama.png
    └── PANDUAN_VIDEO.md # rencana 11 bagian video presentasi
```

## Alur Singkat Program

1. `main.py` membuat jendela Tkinter lalu memanggil `NetCheckApp`.
2. `NetCheckApp` menyusun tampilan: header, ringkasan perangkat, tombol alat diagnostik, dan konsol hasil.
3. Pengguna mengisi IP/domain (dan port), lalu memilih tombol pemeriksaan.
4. `validators.py` memeriksa input. Kalau tidak valid, muncul peringatan dan pemeriksaan dibatalkan.
5. Pemeriksaan dijalankan di **thread terpisah** agar jendela tidak membeku, lalu hasilnya dikembalikan ke UI lewat `root.after()`.
6. Hasil masuk ke `history` (list) dan ditampilkan di konsol. Riwayat bisa diekspor ke file `.txt`.

Flowchart lengkap ada di [`docs/flowchart.png`](docs/flowchart.png) dan penjelasannya di [`docs/FLOWCHART.md`](docs/FLOWCHART.md).

## Teknologi dan Konsep Python yang Dipakai

- `tkinter` / `ttk` untuk antarmuka grafis.
- `socket` untuk DNS, IP lokal, dan koneksi TCP.
- `subprocess` untuk menjalankan perintah `ping` sesuai sistem operasi.
- `urllib.request` untuk mengecek akses HTTPS.
- `threading` + `root.after()` agar pemeriksaan berjalan tanpa membekukan UI.
- `ipaddress` dan `re` untuk validasi input.
- `list`, `dictionary`, `fungsi`, `percabangan`, `perulangan`, `try/except`, dan operasi file (`open(..., "w")`).

## Catatan Penggunaan

- Ping bisa gagal walaupun host aktif karena ICMP diblokir firewall/jaringan.
- Port yang gagal dihubungi berarti koneksi TCP tidak berhasil dari perangkat ini (port tertutup, firewall, atau host tidak terjangkau).
- Gunakan alat ini hanya pada jaringan dan perangkat yang kamu miliki atau punya izin untuk mengujinya.

## Pembuat

**Penta Putra T** - Kelas XI TJKT 1, No. Absen 28
SMKN 1 Kediri - Program Keahlian TJKT
Mata Pelajaran Pilihan: Pemrograman Python
