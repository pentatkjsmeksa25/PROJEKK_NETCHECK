"""Antarmuka Tkinter dan pengatur alur aplikasi NETCHECK PRO."""
import threading
import tkinter as tk
from datetime import datetime
from tkinter import filedialog, messagebox, ttk
import socket

from config import (
    APP_TITLE, WINDOW_SIZE, MIN_WINDOW_SIZE, BG, NAVY, BLUE, TEXT,
    MUTED, GREEN, RED, ORANGE, PANEL, PANEL_ALT, BORDER
)
from validators import validate_host, validate_port
from network_utils import (
    get_local_network_info, ping_host, dns_lookup,
    check_tcp_port, check_internet
)


class NetCheckApp:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry(WINDOW_SIZE)
        self.root.minsize(*MIN_WINDOW_SIZE)
        self.root.configure(bg=BG)

        self.history = []
        self.busy = False

        self._setup_style()
        self._build_header()
        self._build_network_summary()
        self._build_tools()
        self._build_output()

        self.log("NETCHECK PRO siap digunakan.")
        self.log("Masukkan IP/domain tujuan untuk mulai melakukan diagnosis.")
        self.refresh_local_info()

    def _setup_style(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure(
            "TButton", font=("Segoe UI", 9, "bold"),
            padding=(13, 10), background="#203858",
            foreground="#e5edf8", borderwidth=0
        )
        style.map(
            "TButton",
            background=[("active", "#2d527e"), ("disabled", "#26364d")],
            foreground=[("disabled", "#71839b")]
        )
        style.configure(
            "TEntry", fieldbackground="#0e192c",
            foreground="#e5edf8", insertcolor="#e5edf8",
            padding=10, bordercolor="#355174",
            lightcolor="#355174", darkcolor="#355174",
            font=("Segoe UI", 10)
        )
        style.configure(
            "Vertical.TScrollbar", background="#203858",
            troughcolor="#0e192c", bordercolor="#0e192c",
            arrowcolor="#e5edf8"
        )

    def _build_header(self):
        header = tk.Frame(self.root, bg=NAVY, padx=28, pady=20)
        header.pack(fill="x")

        brand = tk.Frame(header, bg=NAVY)
        brand.pack(side="left", fill="x", expand=True)
        tk.Label(
            brand, text="◈  NETCHECK PRO",
            font=("Segoe UI", 25, "bold"), fg="#f4f8ff", bg=NAVY
        ).pack(anchor="w")
        tk.Label(
            brand, text="NETWORK DIAGNOSTIC & MONITORING CENTER",
            font=("Segoe UI", 9, "bold"), fg=BLUE, bg=NAVY
        ).pack(anchor="w", pady=(4, 0))

        tk.Label(
            header, text="● SYSTEM READY",
            font=("Segoe UI", 9, "bold"), fg=GREEN,
            bg="#183653", padx=14, pady=9
        ).pack(side="right", anchor="center")

        accent = tk.Frame(self.root, bg=BLUE, height=3)
        accent.pack(fill="x")

    def _build_network_summary(self):
        wrapper = tk.Frame(self.root, bg=BG, padx=22, pady=16)
        wrapper.pack(fill="x")
        tk.Label(
            wrapper, text="OVERVIEW  /  INFORMASI PERANGKAT",
            font=("Segoe UI", 10, "bold"), fg=MUTED, bg=BG
        ).pack(anchor="w", pady=(0, 9))

        panel = tk.Frame(
            wrapper, bg=PANEL, padx=18, pady=16,
            highlightthickness=1, highlightbackground=BORDER
        )
        panel.pack(fill="x")

        top = tk.Frame(panel, bg=PANEL)
        top.pack(fill="x")
        tk.Label(
            top, text="PERANGKAT LOKAL",
            font=("Segoe UI", 11, "bold"), fg=TEXT, bg=PANEL
        ).pack(side="left")
        self.status_label = tk.Label(
            top, text="● SIAP", font=("Segoe UI", 9, "bold"),
            fg=GREEN, bg="#123b35", padx=12, pady=6
        )
        self.status_label.pack(side="right")

        details = tk.Frame(panel, bg=PANEL)
        details.pack(fill="x", pady=(15, 0))
        self.hostname_label = self._info_tile(details, "NAMA PERANGKAT", "Hostname: -")
        self.local_ip_label = self._info_tile(details, "IP ADDRESS LOKAL", "IP lokal: -")
        self.ipv6_label = self._info_tile(details, "IPV6 ADDRESS", "IPv6: -")

    def _info_tile(self, parent, heading, initial_text):
        tile = tk.Frame(
            parent, bg=PANEL_ALT, padx=13, pady=10,
            highlightthickness=1, highlightbackground=BORDER
        )
        tile.pack(side="left", fill="x", expand=True, padx=(0, 9))
        tk.Label(
            tile, text=heading, bg=PANEL_ALT, fg=BLUE,
            font=("Segoe UI", 8, "bold")
        ).pack(anchor="w")
        label = tk.Label(
            tile, text=initial_text, bg=PANEL_ALT, fg=TEXT,
            font=("Segoe UI", 9), anchor="w"
        )
        label.pack(anchor="w", pady=(5, 0))
        return label

    def _build_tools(self):
        outer = tk.Frame(self.root, bg=BG, padx=22, pady=4)
        outer.pack(fill="x")
        tk.Label(
            outer, text="TOOLS  /  ALAT DIAGNOSTIK",
            font=("Segoe UI", 10, "bold"), fg=MUTED, bg=BG
        ).pack(anchor="w", pady=(0, 9))

        panel = tk.Frame(
            outer, bg=PANEL, padx=18, pady=16,
            highlightthickness=1, highlightbackground=BORDER
        )
        panel.pack(fill="x")

        target_row = tk.Frame(panel, bg=PANEL)
        target_row.pack(fill="x", pady=(0, 14))
        tk.Label(
            target_row, text="IP / DOMAIN TUJUAN",
            bg=PANEL, fg=TEXT, font=("Segoe UI", 8, "bold")
        ).pack(side="left")
        self.host_var = tk.StringVar(value="8.8.8.8")
        self.host_entry = ttk.Entry(
            target_row, textvariable=self.host_var, width=34
        )
        self.host_entry.pack(side="left", padx=(12, 22), ipady=2)
        self.host_entry.bind("<Return>", lambda _event: self.start_ping())

        tk.Label(
            target_row, text="PORT TCP",
            bg=PANEL, fg=TEXT, font=("Segoe UI", 8, "bold")
        ).pack(side="left")
        self.port_var = tk.StringVar(value="443")
        ttk.Entry(target_row, textvariable=self.port_var, width=9).pack(
            side="left", padx=(10, 0), ipady=2
        )

        button_row = tk.Frame(panel, bg=PANEL)
        button_row.pack(fill="x")
        buttons = [
            ("↗  Ping Test", self.start_ping),
            ("⌕  DNS Lookup", self.start_dns),
            ("▣  Port Checker", self.start_port_check),
            ("◎  Cek Internet", self.start_internet_check),
            ("⟳  Refresh IP", self.refresh_local_info),
        ]
        self.action_buttons = []
        for label, command in buttons:
            button = ttk.Button(button_row, text=label, command=command)
            button.pack(side="left", padx=(0, 8), pady=2)
            self.action_buttons.append(button)

    def _build_output(self):
        outer = tk.Frame(self.root, bg=BG, padx=22, pady=15)
        outer.pack(fill="both", expand=True)
        title_row = tk.Frame(outer, bg=BG)
        title_row.pack(fill="x", pady=(0, 9))
        tk.Label(
            title_row, text="LIVE CONSOLE  /  HASIL DIAGNOSTIK",
            bg=BG, fg=MUTED, font=("Segoe UI", 10, "bold")
        ).pack(side="left")
        ttk.Button(
            title_row, text="⇩  Export TXT", command=self.export_report
        ).pack(side="right")
        ttk.Button(
            title_row, text="⌫  Hapus Log", command=self.clear_results
        ).pack(side="right", padx=(0, 8))

        text_frame = tk.Frame(
            outer, bg="#08111f", highlightthickness=1,
            highlightbackground=BORDER
        )
        text_frame.pack(fill="both", expand=True)
        scrollbar = ttk.Scrollbar(text_frame, style="Vertical.TScrollbar")
        scrollbar.pack(side="right", fill="y")
        self.output = tk.Text(
            text_frame, wrap="word", font=("Consolas", 10),
            bg="#08111f", fg="#c8d8ec", insertbackground=TEXT,
            relief="flat", padx=16, pady=14,
            yscrollcommand=scrollbar.set, state="disabled",
            selectbackground="#25476e"
        )
        self.output.pack(fill="both", expand=True)
        scrollbar.config(command=self.output.yview)
        self.output.tag_configure("success", foreground=GREEN)
        self.output.tag_configure("error", foreground=RED)
        self.output.tag_configure("info", foreground=BLUE)
        self.output.tag_configure("muted", foreground=MUTED)

        footer = tk.Frame(self.root, bg=NAVY, padx=22, pady=9)
        footer.pack(fill="x")
        tk.Label(
            footer,
            text="NETCHECK PRO  •  TKJ NETWORK PROJECT",
            bg=NAVY, fg=MUTED, font=("Segoe UI", 8, "bold")
        ).pack(side="left")
        tk.Label(
            footer,
            text="Gunakan hanya pada jaringan yang kamu miliki atau diizinkan.",
            bg=NAVY, fg=MUTED, font=("Segoe UI", 8)
        ).pack(side="right")

    def log(self, message, tag="info"):
        line = f"[{datetime.now().strftime('%H:%M:%S')}] {message}"
        self.history.append(line)
        self.output.configure(state="normal")
        self.output.insert("end", line + "\n", tag)
        self.output.see("end")
        self.output.configure(state="disabled")

    def set_status(self, message, color=GREEN):
        status_bg = {
            GREEN: "#123b35",
            RED: "#4a2635",
            ORANGE: "#49391d",
            BLUE: "#173b58",
        }.get(color, "#203858")
        self.status_label.config(
            text=f"● {message}", fg=color, bg=status_bg
        )

    def refresh_local_info(self):
        info = get_local_network_info()
        self.hostname_label.config(text=f"Hostname: {info['Hostname']}")
        self.local_ip_label.config(text=f"IP lokal: {info['IP lokal']}")
        self.ipv6_label.config(text=f"IPv6: {info['Alamat IPv6']}")
        self.log(
            f"Informasi perangkat diperbarui | Hostname: {info['Hostname']} | "
            f"IP lokal: {info['IP lokal']} | IPv6: {info['Alamat IPv6']}",
            "info"
        )

    def _get_host(self):
        try:
            return validate_host(self.host_var.get())
        except ValueError as exc:
            messagebox.showwarning("Input tidak valid", str(exc))
            return None

    def _run_task(self, description, worker, on_success, on_error=None):
        if self.busy:
            self.log("Tunggu hingga pemeriksaan sebelumnya selesai.", "muted")
            return

        self.busy = True
        self.set_status("SEDANG MEMERIKSA...", ORANGE)
        for button in self.action_buttons:
            button.configure(state="disabled")
        self.log(description, "info")

        def finish(result=None, error=None):
            self.busy = False
            for button in self.action_buttons:
                button.configure(state="normal")
            if error is not None:
                if on_error:
                    on_error(error)
                else:
                    self.set_status("PEMERIKSAAN GAGAL", RED)
                    self.log(f"ERROR: {error}", "error")
            else:
                on_success(result)

        def task():
            try:
                result = worker()
                self.root.after(0, lambda: finish(result=result))
            except Exception as exc:
                error_text = str(exc)
                self.root.after(0, lambda: finish(error=error_text))

        threading.Thread(target=task, daemon=True).start()

    def start_ping(self):
        host = self._get_host()
        if not host:
            return

        def done(result):
            ok, output, elapsed = result
            if ok:
                self.set_status("PING BERHASIL", GREEN)
                self.log(
                    f"Ping ke {host} berhasil. Waktu proses: {elapsed:.1f} ms.",
                    "success"
                )
            else:
                self.set_status("PING GAGAL / TIMEOUT", RED)
                self.log(f"Ping ke {host} gagal atau tidak mendapat balasan.", "error")
            if output:
                self.log(output.replace("\r", ""), "muted")

        self._run_task(
            f"Memulai Ping Test ke {host} ...",
            lambda: ping_host(host),
            done
        )

    def start_dns(self):
        host = self._get_host()
        if not host:
            return

        def done(addresses):
            self.set_status("DNS LOOKUP BERHASIL", GREEN)
            self.log(f"Alamat IP untuk {host}:", "success")
            for address in addresses:
                self.log(f"  • {address}", "info")

        self._run_task(
            f"Melakukan DNS lookup untuk {host} ...",
            lambda: dns_lookup(host),
            done
        )

    def start_port_check(self):
        host = self._get_host()
        if not host:
            return
        try:
            port = validate_port(self.port_var.get())
        except ValueError as exc:
            messagebox.showwarning("Port tidak valid", str(exc))
            return

        def worker():
            try:
                return True, check_tcp_port(host, port)
            except OSError as exc:
                return False, str(exc)

        def done(result):
            ok, value = result
            if ok:
                self.set_status("PORT TERBUKA", GREEN)
                self.log(
                    f"Port TCP {port} pada {host} TERBUKA "
                    f"(respons {value:.1f} ms).",
                    "success"
                )
            else:
                self.set_status("PORT TERTUTUP / TIDAK TERJANGKAU", RED)
                self.log(
                    f"Port TCP {port} pada {host} tidak dapat dihubungi: {value}",
                    "error"
                )

        self._run_task(
            f"Menguji koneksi TCP ke {host}:{port} ...",
            worker,
            done
        )

    def start_internet_check(self):
        def done(result):
            ok, detail = result
            if ok:
                self.set_status("INTERNET TERHUBUNG", GREEN)
                self.log(detail, "success")
            else:
                self.set_status("INTERNET TIDAK TERDETEKSI", RED)
                self.log(detail, "error")

        self._run_task(
            "Memeriksa akses internet melalui HTTPS ...",
            check_internet,
            done
        )

    def clear_results(self):
        self.history.clear()
        self.output.configure(state="normal")
        self.output.delete("1.0", "end")
        self.output.configure(state="disabled")
        self.set_status("SIAP", GREEN)
        self.log("Log berhasil dibersihkan. NETCHECK PRO siap digunakan.", "info")

    def export_report(self):
        if not self.history:
            messagebox.showinfo(
                "Tidak ada data", "Belum ada hasil pemeriksaan untuk diekspor."
            )
            return

        filename = (
            f"NETCHECK_Report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        )
        path = filedialog.asksaveasfilename(
            title="Simpan laporan NETCHECK",
            initialfile=filename,
            defaultextension=".txt",
            filetypes=[("Text file", "*.txt"), ("All files", "*.*")]
        )
        if not path:
            return

        try:
            with open(path, "w", encoding="utf-8") as report:
                report.write("NETCHECK PRO - NETWORK DIAGNOSTIC REPORT\n")
                report.write("=" * 48 + "\n")
                report.write(
                    f"Waktu ekspor: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}\n"
                )
                report.write(f"Perangkat: {socket.gethostname()}\n")
                report.write("=" * 48 + "\n\n")
                report.write("\n".join(self.history))
                report.write("\n")
            messagebox.showinfo(
                "Berhasil", f"Laporan berhasil disimpan:\n{path}"
            )
        except OSError as exc:
            messagebox.showerror("Gagal menyimpan", str(exc))
