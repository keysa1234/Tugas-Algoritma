class Mahasiswa:
    def __init__(self, nama, nim):
        self._nama = nama
        self._nim = nim
        self._nilai_matakuliah = {}  # dictionary {mata_kuliah: nilai}

    # Properti read-only untuk nama
    @property
    def nama(self):
        return self._nama

    # Properti read-only untuk nim
    @property
    def nim(self):
        return self._nim

    # Method untuk menambah atau mengubah nilai mata kuliah
    def tambah_nilai(self, mata_kuliah, nilai):
        self._nilai_matakuliah[mata_kuliah] = nilai

    # Properti untuk menghitung rata-rata nilai
    @property
    def nilai_rata_rata(self):
        if len(self._nilai_matakuliah) == 0:
            return 0
        total = sum(self._nilai_matakuliah.values())
        return total / len(self._nilai_matakuliah)


# Contoh penggunaan
mhs = Mahasiswa("muamarkeysa", "241011450089")

mhs.tambah_nilai("Matematika", 75)
mhs.tambah_nilai("Fisika", 80)
mhs.tambah_nilai("Kimia", 85)

print("Nama:", mhs.nama)
print("NIM:", mhs.nim)
print("Nilai rata-rata:", mhs.nilai_rata_rata)