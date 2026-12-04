"""Fungsi inti untuk pemeriksaan jaringan NETCHECK PRO."""
import platform
import socket
import subprocess
import time
from urllib.request import urlopen


def get_local_network_info():
    """Mendapatkan hostname, IPv4 lokal, dan IPv6 non-link-local."""
    info = {
        "Hostname": socket.gethostname(),
        "IP lokal": "Tidak diketahui",
        "Alamat IPv6": "Tidak diketahui",
    }

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        # UDP connect ini hanya menentukan interface/rute lokal; tidak
        # mengirim request aplikasi ke alamat tujuan.
        sock.connect(("1.1.1.1", 80))
        info["IP lokal"] = sock.getsockname()[0]
    except OSError:
        try:
            info["IP lokal"] = socket.gethostbyname(socket.gethostname())
        except OSError:
            pass
    finally:
        sock.close()

    try:
        results = socket.getaddrinfo(
            socket.gethostname(), None, socket.AF_INET6
        )
        for result in results:
            candidate = result[4][0]
            if not candidate.lower().startswith("fe80:"):
                info["Alamat IPv6"] = candidate
                break
    except OSError:
        pass

    return info


def ping_host(host):
    """Ping host menggunakan opsi yang sesuai sistem operasi."""
    if platform.system().lower() == "windows":
        command = ["ping", "-n", "4", "-w", "2000", host]
    else:
        command = ["ping", "-c", "4", "-W", "2", host]

    started = time.perf_counter()
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=12,
            check=False,
        )
        elapsed = (time.perf_counter() - started) * 1000
        output = (result.stdout or result.stderr).strip()
        return result.returncode == 0, output, elapsed
    except FileNotFoundError:
        return False, "Perintah ping tidak ditemukan pada sistem ini.", 0
    except subprocess.TimeoutExpired:
        return False, "Ping melewati batas waktu 12 detik.", 12000
    except OSError as exc:
        return False, f"Ping gagal dijalankan: {exc}", 0


def dns_lookup(host):
    """Mengambil seluruh alamat IP yang ditemukan untuk hostname."""
    results = socket.getaddrinfo(host, None, type=socket.SOCK_STREAM)
    addresses = sorted({item[4][0] for item in results})
    if not addresses:
        raise OSError("Tidak ada alamat IP yang ditemukan.")
    return addresses


def check_tcp_port(host, port):
    """Menguji apakah koneksi TCP ke host:port dapat dibuat."""
    started = time.perf_counter()
    with socket.create_connection((host, port), timeout=4):
        return (time.perf_counter() - started) * 1000


def check_internet():
    """Memeriksa akses HTTPS ke endpoint Google."""
    started = time.perf_counter()
    try:
        with urlopen("https://www.google.com/generate_204", timeout=5) as response:
            status = response.status
        elapsed = (time.perf_counter() - started) * 1000
        return True, f"Akses HTTPS berhasil (HTTP {status}), {elapsed:.1f} ms."
    except Exception as exc:
        return False, f"Akses internet gagal: {exc}"
