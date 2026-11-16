# NETCHECK PRO - Versi Modular

Aplikasi desktop pemeriksaan jaringan menggunakan Python dan Tkinter.

## Struktur folder

```text
NETCHECK_PRO_MODULAR/
├── main.py
├── netcheck_app.py
├── network_utils.py
├── validators.py
├── config.py
└── README.md
```

## Fungsi setiap modul

- `main.py`: titik masuk untuk menjalankan aplikasi.
- `netcheck_app.py`: tampilan Tkinter dan alur interaksi pengguna.
- `network_utils.py`: fungsi pemeriksaan jaringan (IP lokal, ping, DNS, port TCP, internet).
- `validators.py`: validasi alamat IP/domain dan nomor port.
- `config.py`: konfigurasi judul, ukuran jendela, dan warna aplikasi.

## Cara menjalankan

1. Pastikan Python 3 sudah terpasang.
2. Buka folder ini di VS Code.
3. Buka terminal pada folder proyek.
4. Jalankan:

```bash
python main.py
```

Tidak perlu menginstal library pihak ketiga. Tkinter biasanya sudah disertakan pada instalasi Python Windows.

## Fitur

- Input IPv4, IPv6, atau domain.
- Ping test.
- DNS lookup.
- TCP port checker.
- Pemeriksaan akses internet.
- Informasi hostname, IPv4 lokal, dan IPv6.
- Log hasil dan ekspor laporan TXT.

## Catatan

Ping dapat gagal walaupun host aktif karena ICMP mungkin diblokir firewall atau jaringan.
Port yang gagal dihubungi berarti koneksi TCP tidak berhasil dari perangkat ini; penyebabnya bisa port tertutup, firewall, atau host tidak terjangkau.
Gunakan alat ini hanya pada jaringan dan perangkat yang kamu miliki atau memiliki izin untuk mengujinya.


## Tampilan desktop
Versi ini menggunakan tema dark navy dengan aksen cyan, panel informasi perangkat,
tombol diagnostik, dan konsol hasil bergaya terminal. Fitur diagnostik dan struktur
modular tetap dipertahankan.
