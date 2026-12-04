# Panduan Video Presentasi - NETCHECK PRO

Dokumen kerja untuk merekam video **PROJEK PYTHON - Penta Putra T - XI TJKT 1 - NETCHECK PRO**.
Urutannya mengikuti 11 bagian juknis. Target durasi **17 menit** (batas 12-18 menit).

> Catatan: dokumen ini bukan naskah untuk dibaca. Pakai sebagai poin-poin catatan, lalu bicara dengan bahasa sendiri.

## Persiapan Sebelum Merekam

- [ ] Rekam 1080p (minimal 720p), suara jelas, wajah terlihat di pembukaan, challenge, dan penutup.
- [ ] Zoom editor **150% atau lebih** (VS Code: `Ctrl` + `+`).
- [ ] Tutup notifikasi, tab, dan aplikasi yang tidak perlu.
- [ ] Siapkan jendela: aplikasi, VS Code (`netcheck_app.py`, `validators.py`, `network_utils.py`), GitHub, flowchart, AI_LOG.
- [ ] Siapkan folder kosong untuk menyimpan laporan TXT saat demo.
- [ ] Siapkan **data uji baru** untuk challenge (jangan memakai `8.8.8.8`/`443` yang dipakai demo).
- [ ] Latihan sekali tanpa merekam. Rekam bagian demo dan challenge **satu kali tanpa potongan**.

## Pembagian Waktu

| Bagian | Isi | Durasi | Total |
|---|---|---|---|
| 1 | Pembukaan (wajah) | 0:30 | 0:30 |
| 2 | Latar belakang dan tujuan | 1:00 | 1:30 |
| 3 | Proses pembuatan | 2:00 | 3:30 |
| 4 | Alur program (flowchart) | 1:30 | 5:00 |
| 5 | Demo program | 2:00 | 7:00 |
| 6 | Penjelasan source code | 3:00 | 10:00 |
| 7 | Pemanfaatan AI | 1:30 | 11:30 |
| 8 | Debugging (2 kasus) | 1:30 | 13:00 |
| 9 | Challenge nomor 5 | 2:30 | 15:30 |
| 10 | Repository GitHub | 1:00 | 16:30 |
| 11 | Refleksi dan penutup (wajah) | 1:00 | 17:30 |

---

## Bagian 1 - Pembukaan (0:30)

Kamera menyala, wajah tampil. Sebutkan:

- "Assalamualaikum, saya **Penta Putra T**, absen **28**, kelas **XI TJKT 1**."
- Judul projek: **NETCHECK PRO**.
- Satu kalimat fungsi: "Aplikasi Python untuk memeriksa koneksi jaringan: ping, DNS lookup, cek port TCP, dan cek akses internet, dengan hasil yang bisa diekspor ke file TXT."

## Bagian 2 - Latar Belakang dan Tujuan (1:00)

Poin yang dibahas:

- **Masalah:** saat jaringan bermasalah, pengguna awam bingung apakah masalahnya DNS, port, atau internet. Buka banyak aplikasi merepotkan.
- **Alasan memilih projek:** masih berhubungan dengan jurusan TJKT dan bisa dipakai langsung di lab.
- **Pengguna:** siswa TJKT, teknisi lab, atau siapa pun yang ingin mengecek koneksi.
- **Fitur utama (5):** Ping, DNS Lookup, TCP Port Checker, Cek Internet, Export laporan TXT.

## Bagian 3 - Proses Pembuatan (2:00)

Ceritakan jujur dan berurutan:

1. **Ide dan rencana:** ingin alat diagnostik sederhana; awalnya hanya ping, lalu berkembang.
2. **Urutan kerja:** buat tampilan dulu → fungsi ping → validasi input → DNS dan port → export TXT → rapikan modul dan dokumentasi.
3. **Paling mudah:** menyusun tampilan Tkinter dan tombol.
4. **Paling sulit:** membuat pemeriksaan berjalan di thread terpisah supaya jendela tidak membeku, dan menangani input salah.
5. **Durasi dan perubahan rencana:** sebutkan perkiraan waktu sebenarnya; sebutkan hal yang berubah (misalnya dari satu file menjadi modular).
6. **Kendala terbesar:** error saat import/indentasi atau UI freeze; jelaskan cara mengatasinya.

Tunjukkan bukti proses: halaman **Commits** di GitHub (commit dari 16 November sampai sekarang).

## Bagian 4 - Alur Program (1:30)

Tampilkan `docs/flowchart.png` (buka file, zoom). Jelaskan:

- **Mulai:** `main.py` → `main()` → `NetCheckApp(root)` → `root.mainloop()`.
- **Percabangan:** validasi input (`validate_host`/`validate_port`), cek `busy`, dan cek berhasil/gagal.
- **Perulangan:** `mainloop()` menunggu aksi pengguna; `for button in self.action_buttons`; `for address in addresses`.
- **Akhir:** jendela ditutup → `mainloop()` selesai → program berhenti.

## Bagian 5 - Demo Program (2:00)

Jalankan `py main.py`. Sambil menjelaskan, lakukan:

**Skenario normal (baru, bukan data challenge):**

1. Ping ke `1.1.1.1` → tunjukkan status hijau dan output ping.
2. DNS Lookup `example.com` → tunjukkan daftar IP.
3. Port Checker `1.1.1.1` port `80` → tunjukkan port terbuka.
4. Cek Internet → HTTP 204.
5. Refresh IP → tunjukkan hostname, IP lokal, IPv6.
6. **Export TXT** → simpan ke folder demo → buka file dan tunjukkan isinya.

**Skenario salah (jelaskan penanganannya):**

1. Host dikosongkan → klik Ping → muncul peringatan "Masukkan alamat IP atau domain terlebih dahulu."
2. Host diisi `contoh..com` → muncul "Format IP/domain tidak valid."
3. Port diisi `abc` → muncul "Port harus berupa angka."
4. Port diisi `70000` → muncul "Port harus berada di antara 1 sampai 65535."

Jangan memotong atau mempercepat bagian ini.

## Bagian 6 - Penjelasan Source Code (3:00)

### Struktur umum

- `main.py` - titik masuk.
- `config.py` - konstanta tampilan.
- `validators.py` - validasi input.
- `network_utils.py` - fungsi jaringan.
- `netcheck_app.py` - kelas `NetCheckApp`: tampilan dan alur.

### Tiga potongan kode penting

**Potongan 1 - `validate_host()` (`validators.py` baris 6-31)**

- Melakukan apa: menolak input kosong, menerima IPv4/IPv6, lalu memeriksa format domain dengan regex.
- Mengapa begitu: mencegah program mengirim ping/DNS ke input asal-asalan.
- Kalau diubah: hapus `ipaddress.ip_address()` → IP valid bisa ditolak; hapus pengecekan spasi/panjang → input aneh lolos dan error baru muncul lebih jauh.

**Potongan 2 - `_run_task()` (`netcheck_app.py` baris 281-313)**

- Melakukan apa: menandai `busy`, menonaktifkan tombol, menjalankan `worker()` di thread, lalu mengembalikan hasil ke UI lewat `root.after()`.
- Mengapa begitu: `ping` dan koneksi TCP bisa menunggu beberapa detik; kalau dijalankan di thread utama, jendela Tkinter membeku.
- Kalau diubah: panggil `worker()` langsung tanpa thread → jendela "Not Responding" saat ping.

**Potongan 3 - `check_tcp_port()` (`network_utils.py` baris 82-87) + `start_port_check()` (`netcheck_app.py` baris 357-393)**

- Melakukan apa: `socket.create_connection((host, port), timeout=4)` mencoba koneksi, lalu menghitung waktu dalam milidetik.
- Mengapa begitu: `timeout` mencegah program menunggu selamanya; `try/except OSError` mengubah kegagalan koneksi menjadi pesan yang mudah dibaca.
- Kalau diubah: hapus `timeout` → aplikasi bisa menggantung; ganti port → hasil berubah (misal 443 terbuka, 81 tertutup).

### Konsep Python yang dipakai (sebutkan barisnya)

| Konsep | Contoh lokasi |
|---|---|
| Variabel dan tipe data | `self.history = []`, `self.busy = False` (`netcheck_app.py:27-28`) |
| String dan f-string | `f"Ping ke {host} berhasil..."` (`netcheck_app.py:325`) |
| Input/output | `self.host_var = tk.StringVar(...)`, `self.output.insert(...)` |
| Percabangan | `if not host: return` (`netcheck_app.py:317`), `if ok:` (`netcheck_app.py:322`) |
| Perulangan | `for button in self.action_buttons` (`netcheck_app.py:288`), `for address in addresses` (`netcheck_app.py:348`) |
| Fungsi dan parameter | `def ping_host(host):` (`network_utils.py:46`) |
| List | `self.history = []` lalu `self.history.append(line)` (`netcheck_app.py:246`) |
| Dictionary | `info = {"Hostname": ..., "IP lokal": ...}` (`network_utils.py:10-14`) |
| File | `with open(path, "w", encoding="utf-8") as report:` (`netcheck_app.py:439`) |
| Library | `socket`, `subprocess`, `threading`, `tkinter`, `ipaddress`, `re` |
| `try/except` | `validators.py:36-39`, `netcheck_app.py:306-311` |
| Class dan objek | `class NetCheckApp:` (`netcheck_app.py:19`) |

Jelaskan dengan bahasa sendiri, jangan membaca kode baris per baris.

## Bagian 7 - Pemanfaatan AI (1:30)

Tampilkan `AI_LOG.md` di GitHub dan satu contoh prompt di layar.

Contoh yang bisa ditunjukkan (prompt nyata saat merapikan repo):

> `https://github.com/pentatkjsmeksa25/PROJEKK_NETCHECK ... bantu aku biar sesuai dengan juknis itu`

Jelaskan:

- AI yang dipakai: **OpenCode** (tutor/asisten). Sebutkan juga kalau pernah memakai ChatGPT/Gemini saat belajar.
- Yang dibantu AI: merapikan struktur folder, menulis README/AI_LOG/flowchart, dan membuat panduan video.
- Yang dikerjakan sendiri: memilih challenge, mengisi data, menguji program, merekam video, dan menjelaskan kode.
- Yang saya ubah/tolak dari AI: menolak saran mengganti nama repository tanpa pertimbangan; AI tidak diizinkan mengubah logika jaringan.
- Cara memastikan jawaban AI benar: menjalankan program, mencocokkan flowchart dengan kode, dan membaca setiap file sebelum di-commit.
- Pelajaran: AI mempercepat pekerjaan dokumentasi, tetapi keputusan dan pemahaman tetap milik saya.

## Bagian 8 - Debugging (1:30) - pilih 2 kasus nyata

Tampilkan kode sebelum dan sesudah, lalu jalankan bila memungkinkan.

**Kasus A - `ValueError` saat port diisi huruf**

- Pesan: `ValueError: invalid literal for int() with base 10: 'abc'`
- Jenis: `ValueError` (kesalahan konversi tipe data).
- Penyebab: `int(self.port_var.get())` dipanggil tanpa pengecekan.
- Cara menemukan: membaca pesan error, lalu coba `print(self.port_var.get())`.
- Sebelum:

  ```python
  port = int(self.port_var.get())
  ```

- Sesudah (kode sekarang, `netcheck_app.py:361-365`):

  ```python
  try:
      port = validate_port(self.port_var.get())
  except ValueError as exc:
      messagebox.showwarning("Port tidak valid", str(exc))
      return
  ```

**Kasus B - `IndentationError` / `TabError` saat menambah `try`**

- Pesan: `IndentationError: expected an indented block after 'try' statement` atau `TabError: inconsistent use of tabs and spaces`.
- Jenis: `IndentationError` / `TabError`.
- Penyebab: campuran tab dan spasi, atau baris di bawah `try:` belum menjorok.
- Cara menemukan: lihat nomor baris di pesan error, aktifkan "Render Whitespace" di VS Code.
- Perbaikan: pilih semua kode → "Convert Indentation to Spaces" → rapikan 4 spasi.

**Kasus C (cadangan) - `NameError` karena salah nama variabel**

- Pesan: `NameError: name 'port' is not defined`
- Penyebab: menulis `self.portvar` padahal nama aslinya `self.port_var`.
- Perbaikan: samakan nama variabel; gunakan Fitur Rename Symbol (`F2`) di VS Code.

Sebutkan jenis error, penyebab, langkah pencarian, dan kode sebelum-sesudah. Jujur jika ada bantuan teman/AI saat itu.

## Bagian 9 - Challenge Nomor 5: Tambah Validasi Input (2:30)

**Ucapkan dulu:** "Saya memilih challenge nomor 5, Tambah Validasi Input."

**Rencana perubahan:** tambahkan penolakan untuk alamat `0.0.0.0` dan alamat multicast, karena keduanya tidak masuk akal dijadikan target ping/DNS.

**Langkah live (satu kali rekam, tanpa potong):**

1. Buka `validators.py`, tunjukkan `validate_host()` baris 15-19.
2. Sebelum mengubah, jalankan dulu `0.0.0.0` di aplikasi → tunjukkan saat ini masih diterima (lalu ping gagal). Ini membuktikan ada celah validasi.
3. Ubah kode menjadi:

   ```python
   try:
       ip = ipaddress.ip_address(host)
   except ValueError:
       ip = None

   if ip is not None:
       if ip.is_unspecified:
           raise ValueError("Alamat 0.0.0.0 tidak bisa dipakai sebagai target.")
       if ip.is_multicast:
           raise ValueError("Alamat multicast tidak bisa dipakai sebagai target.")
       return host
   ```

4. Jelaskan: `is_unspecified` menandai `0.0.0.0`/`::`, `is_multicast` menandai `224.0.0.0/4`/`ff00::/8`.
5. Simpan, jalankan ulang, lalu uji **tiga input salah baru**:
   - `0.0.0.0` → "Alamat 0.0.0.0 tidak bisa dipakai sebagai target."
   - `224.0.0.1` → "Alamat multicast tidak bisa dipakai sebagai target."
   - `-contoh.com` → "Format IP/domain tidak valid." (validasi lama tetap bekerja)
6. Uji satu input benar, misalnya `9.9.9.9` → pastikan masih bisa ping.
7. Tutup dengan kalimat: "Validasi baru hanya menolak target yang tidak valid; target normal tetap berjalan."

**Data uji challenge harus baru** (jangan `8.8.8.8`, `443`, atau `1.1.1.1` yang dipakai demo).

## Bagian 10 - Repository GitHub (1:00)

Buka browser, tunjukkan:

- URL: `https://github.com/pentatkjsmeksa25/PROJEKK_NETCHECK`
- Akun: `pentatkjsmeksa25`.
- Struktur: `main.py`, modul `.py`, `README.md`, `AI_LOG.md`, `docs/`, `run.bat`.
- Isi `README.md`: judul, deskripsi, fitur, cara menjalankan, pembuat.
- Menu **Commits**: tunjukkan commit bertahap (minimal 8).
- **Settings → Collaborators**: tunjukkan `diyah.smkn1kediri@gmail.com` berstatus **Pending invitation**.

Kalau belum diundang, lakukan dulu sebelum merekam (lihat bagian akhir dokumen ini).

## Bagian 11 - Refleksi dan Penutup (1:00)

Kamera menyala. Jawab singkat:

- **Pelajaran:** lebih paham cara kerja jaringan (DNS, TCP, ICMP) dan cara memakai thread di GUI.
- **Kekurangan:** belum ada riwayat otomatis, belum bisa tes banyak host sekaligus, tampilan baru untuk desktop.
- **Pengembangan berikutnya:** simpan riwayat ke database/CSV, grafik latency, dan mode baris perintah.
- **Kalau mengulang:** memisahkan modul dan menulis commit sejak awal, serta menguji input salah lebih awal.
- Tutup: "Terima kasih, Wassalamualaikum."

---

## Checklist Pengumpulan (dari juknis)

- [ ] Durasi 12-18 menit.
- [ ] Wajah tampil di pembukaan, challenge, dan penutup.
- [ ] Urutan 11 bagian sesuai.
- [ ] Demo dan challenge tidak dipotong/dipercepat.
- [ ] Minimal 3 potongan kode dijelaskan.
- [ ] Ada contoh prompt AI di layar.
- [ ] Minimal 2 kasus debugging.
- [ ] Menyebut nomor challenge (5) di video.
- [ ] Repository berisi program, `README.md`, `docs/`, `AI_LOG.md`, minimal 8 commit.
- [ ] Guru `diyah.smkn1kediri@gmail.com` diundang sebagai collaborator + screenshot di `docs/`.
- [ ] Judul video: `PROJEK PYTHON - Penta Putra T - XI TJKT 1 - NETCHECK PRO`.
- [ ] Video diunggah ke YouTube **Unlisted** atau Google Drive "siapa saja yang memiliki link".
- [ ] Tautan video dan repository bisa dibuka dari mode incognito.
- [ ] Dikumpulkan di Classroom sebelum **Minggu, 6 Desember 2026, 24.00 WIB**.

## Mengundang Guru ke Repository

1. Buka repository → **Settings** → **Collaborators** (bagian Access).
2. Klik **Add people**.
3. Ketik `diyah.smkn1kediri@gmail.com`, pilih akun guru.
4. Klik **Add ... to this repository**.
5. Status akan **Pending invitation**. Screenshot halaman ini, simpan sebagai `docs/collaborator-invite.png`.
6. Tunjukkan halaman ini di Bagian 10 video.

## Catatan Tambahan

- Nama repository `PROJEKK_NETCHECK` masih bisa dipakai. Kalau ingin lebih rapi, ubah di **Settings → General → Repository name** menjadi `netcheck-pro-python`, lalu sesuaikan tautan di README dan video.
- Jangan meng-commit file `.mp4`, folder `__pycache__`, atau laporan TXT hasil demo (sudah masuk `.gitignore`).
- Setelah video selesai, tambahkan screenshot bukti undangan guru ke `docs/` dan commit dengan pesan yang jelas, misalnya: `Menambahkan screenshot undangan collaborator guru`.
