
# Sistem Pengambilan Keputusan untuk Menentukan Peringkat Siswa Penerima Beasiswa
# (Djovita Asmara)

# 1. DATA SISWA
siswa = [
    {"nama": "Budi", "disiplin": 92, "kerjasama": 87,
     "motivasi": 90, "tanggung_jawab": 90, "spiritual": 75},

    {"nama": "Citra", "disiplin": 95, "kerjasama": 80,
     "motivasi": 70, "tanggung_jawab": 95, "spiritual": 60},

    {"nama": "Eka", "disiplin": 96, "kerjasama": 76,
     "motivasi": 80, "tanggung_jawab": 76, "spiritual": 88},

    {"nama": "Andi", "disiplin": 90, "kerjasama": 80,
     "motivasi": 75, "tanggung_jawab": 85, "spiritual": 80},

    {"nama": "Dedi", "disiplin": 88, "kerjasama": 78,
     "motivasi": 80, "tanggung_jawab": 85, "spiritual": 75},
]

# 2. MENENTUKAN BOBOT KRITERIA
bobot = {
    "disiplin": 0.25,
    "kerjasama": 0.30,
    "motivasi": 0.15,
    "tanggung_jawab": 0.20,
    "spiritual": 0.10
}

# 3. MENGHITUNG NILAI AKHIR
for data in siswa:
    nilai_akhir = (
        data["disiplin"] * bobot["disiplin"] +
        data["kerjasama"] * bobot["kerjasama"] +
        data["motivasi"] * bobot["motivasi"] +
        data["tanggung_jawab"] * bobot["tanggung_jawab"] +
        data["spiritual"] * bobot["spiritual"]
    )

    data["nilai_akhir"] = nilai_akhir

# 4. MENGURUTKAN BERDASARKAN NILAI TERTINGGI
siswa.sort(
    key=lambda x: x["nilai_akhir"],
    reverse=True
)

# 5. MENENTUKAN PERINGKAT
for nomor, data in enumerate(siswa, start=1):
    data["peringkat"] = nomor

# 6. MENAMPILKAN HASIL
print("=" * 110)
print("PENILAIAN PERINGKAT SISWA PENERIMA BEASISWA")
print("=" * 110)

print(
    f"{'Nama':^10}"
    f"{'Disiplin':^12}"
    f"{'Kerjasama':^12}"
    f"{'Motivasi':^12}"
    f"{'Tanggung Jawab':^18}"
    f"{'Spiritual':^12}"
    f"{'Nilai Akhir':^14}"
    f"{'Rangking':^10}"
)

print("-" * 110)

for data in siswa:
    print(
        f"{data['nama']:^10}"
        f"{data['disiplin']:^12}"
        f"{data['kerjasama']:^12}"
        f"{data['motivasi']:^12}"
        f"{data['tanggung_jawab']:^18}"
        f"{data['spiritual']:^12}"
        f"{data['nilai_akhir']:^14.2f}"
        f"{data['peringkat']:^10}"
    )

print("=" * 110)

# 7. MENAMPILKAN SISWA PENERIMA BEASISWA TERBAIK
terbaik = siswa[0]

print("\nSISWA PENERIMA BEASISWA TERBAIK:")
print("Nama          :", terbaik["nama"])
print("Nilai Akhir   :", terbaik["nilai_akhir"])
print("Rangking      :", terbaik["peringkat"])
