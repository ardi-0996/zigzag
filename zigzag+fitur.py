import time, sys, shutil
from datetime import datetime

# Hitung lebar visual emoji (fallback ke len() jika wcwidth tidak tersedia)
try:
    from wcwidth import wcswidth
    def vw(s): return wcswidth(s)
except:
    def vw(s): return len(s)

indent = 0
indentIncreasing = True

# === Fitur 1: Mode Siang/Malam dengan Emoji ===
def get_pattern_speed():
    hour = datetime.now().hour
    if 18 <= hour or hour < 6:
        return "🌙  🌙  🌙  🌙  🌙", 0.15  # Night mode
    return "☀️  ☀️  ☀️  ☀️  ☀️", 0.10     # Day mode

# === Fitur 2: Mode Efisiensi Berdasarkan Runtime ===
start_time = time.time()
def get_efficiency():
    runtime = time.time() - start_time
    if runtime < 60:
        return "HIGH PERFORMANCE", "Cepat", 0.8
    if runtime < 180:
        return "BALANCED", "Normal", 1.0
    return "POWER SAVER", "Lambat", 1.5

# Ambil lebar terminal (fallback 80 jika gagal)
def term_width(default=80):
    try:
        w = shutil.get_terminal_size().columns
        return w if w > 0 else default
    except:
        return default

# Cetak animasi + notifikasi tetap di kanan
def print_fixed(left, notif, width=None):
    width = width or term_width()
    lw, nw = vw(left), vw(notif)
    space = width - lw - nw

    # Jika tidak cukup ruang → pangkas zigzag
    if space < 1:
        cut = 0
        while space < 1 and cut < len(left):
            cut += 1
            truncated = left[:-cut]
            lw = vw(truncated)
            space = width - lw - nw
            if space >= 1:
                left = truncated
                break

        # Jika tetap tidak muat → tampilkan notif saja di kanan
        if space < 1:
            print(" " * max(0, width - nw - 1) + notif, flush=True)
            return

    print(left + " " * max(1, space) + notif, flush=True)

# === Program Utama (Animasi Zigzag + Notifikasi Tetap) ===
try:
    while True:
        mode, speed_label, mod = get_efficiency()
        pattern, base_speed = get_pattern_speed()
        final_speed = base_speed * mod

        left = " " * indent + pattern
        notif = f"[MODE: {mode} | Kecepatan: {speed_label}]"

        print_fixed(left, notif)
        time.sleep(final_speed)

        # Gerakan zigzag
        if indentIncreasing:
            indent += 1
            if indent >= 20:
                indentIncreasing = False
        else:
            indent -= 1
            if indent <= 0:
                indentIncreasing = True

except KeyboardInterrupt:
    print("\nProgram dihentikan.")
    sys.exit()
