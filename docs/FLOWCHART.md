# Flowchart dan Penjelasan Alur Program NETCHECK PRO

Gambar flowchart: [`flowchart.png`](flowchart.png) (sumber: [`flowchart.svg`](flowchart.svg))

## 1. Dari mana program dimulai?

Program dimulai dari `main.py` baris 6:

```python
def main():
    root = tk.Tk()
    NetCheckApp(root)
    root.mainloop()
```

1. `tk.Tk()` membuat jendela utama.
2. `NetCheckApp(root)` menjalankan `__init__` di `netcheck_app.py` baris 20: menyiapkan tema, membangun header, ringkasan perangkat, tombol tools, dan konsol.
3. `refresh_local_info()` memanggil `get_local_network_info()` di `network_utils.py` untuk mengisi hostname, IP lokal, dan IPv6.
4. `root.mainloop()` membuat program terus menunggu aksi pengguna sampai jendela ditutup.

## 2. Percabangan (if/else) yang ada

| Lokasi | Keputusan | Jika tidak sesuai |
|---|---|---|
| `validators.py` `validate_host()` | Apakah input kosong / IP valid / domain valid? | `raise ValueError`, ditangkap `_get_host()` lalu muncul `messagebox` peringatan. |
| `validators.py` `validate_port()` | Apakah port berupa angka 1-65535? | `raise ValueError`, muncul peringatan "Port harus berupa angka." |
| `netcheck_app.py` `_run_task()` | Apakah `self.busy` masih `True`? | Pemeriksaan baru ditolak dan konsol menulis "Tunggu hingga pemeriksaan sebelumnya selesai." |
| `netcheck_app.py` `export_report()` | Apakah `self.history` kosong? | Muncul info "Belum ada hasil pemeriksaan untuk diekspor." |
| `network_utils.py` `ping_host()` | Apakah sistem Windows? | Memakai opsi `ping -c 4 -W 2` (Linux/macOS). |
| `netcheck_app.py` `start_ping()` | Apakah `returncode == 0`? | Status "PING GAGAL / TIMEOUT" dan log error. |

## 3. Bagian yang berulang

- **`root.mainloop()`** - perulangan utama: menunggu dan memproses event pengguna sampai jendela ditutup.
- **`for button in self.action_buttons`** di `_run_task()` - menonaktifkan/mengaktifkan semua tombol saat pemeriksaan berjalan.
- **`for address in addresses`** di `start_dns()` - menampilkan setiap IP hasil DNS.
- **`for result in results`** di `get_local_network_info()` - mencari alamat IPv6 pertama yang bukan `fe80:`.
- **`while` tidak dipakai**; pengulangan menu dilakukan oleh event loop Tkinter, bukan `while` manual.

## 4. Bagaimana program berakhir?

Saat pengguna menutup jendela, `mainloop()` selesai, `main()` selesai, dan proses Python berhenti. Tidak ada file yang perlu ditutup karena laporan hanya dibuka sementara di dalam `with open(path, "w", encoding="utf-8") as report:`.

## 5. Pseudocode Singkat

```text
MULAI
  buat jendela Tkinter
  bangun tampilan
  tampilkan info perangkat (hostname, IP lokal, IPv6)
  ULANG SELAMA jendela terbuka:
    tunggu pengguna memilih aksi
    JIKA aksi = tutup jendela: BERHENTI
    JIKA aksi = export: tulis history ke file .txt
    JIKA aksi = hapus log: kosongkan history
    JIKA aksi = periksa (ping/DNS/port/internet):
      validasi host dan port
      JIKA tidak valid: tampilkan peringatan, kembali menunggu
      JIKA sedang sibuk: tulis "tunggu", kembali menunggu
      nonaktifkan tombol, jalankan pemeriksaan di thread
      JIKA berhasil: tampilkan hasil sukses
      JIKA gagal: tampilkan pesan error
      aktifkan tombol lagi, simpan hasil ke history
SELESAI
```

## 6. Source Mermaid (untuk diedit di draw.io / Mermaid Live)

```mermaid
flowchart TD
    A([MULAI]) --> B["main(): buat root Tkinter + NetCheckApp"]
    B --> C["Bangun UI: header, info perangkat, tools, konsol"]
    C --> D["refresh_local_info() -> get_local_network_info()"]
    D --> E["root.mainloop(): menunggu aksi pengguna"]
    E --> F{Aksi pengguna?}
    F -->|Tutup jendela| Z([SELESAI])
    F -->|Refresh IP| D
    F -->|Hapus log| G["Kosongkan history + konsol"] --> E
    F -->|Export TXT| H{history kosong?}
    H -->|Ya| I["Info: belum ada data"] --> E
    H -->|Tidak| J["filedialog -> open(path,'w') -> tulis history"] --> E
    F -->|Ping / DNS / Port / Internet| K["Ambil host/port, validasi"]
    K --> L{Input valid?}
    L -->|Tidak| M["messagebox peringatan, aksi batal"] --> E
    L -->|Ya| N{busy?}
    N -->|Ya| O["Log: tunggu pemeriksaan selesai"] --> E
    N -->|Tidak| P["busy=True, tombol nonaktif, status memeriksa"]
    P --> Q["worker() di thread: ping/DNS/TCP/HTTPS"]
    Q --> R{Berhasil?}
    R -->|Ya| S["root.after(): tombol aktif, status sukses, hasil tampil"]
    R -->|Tidak| T["root.after(): tombol aktif, status gagal, log ERROR"]
    S --> U["Tambah hasil ke history (list)"]
    T --> U
    U --> E
```
