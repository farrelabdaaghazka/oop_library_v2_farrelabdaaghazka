from penulis import Penulis
from buku import Buku

class ManajerPerpustakaan:
    def __init__(self):
        self.koleksi = []
        self.terurut = False

    def validasi_id_unik(self, id_baru):
        for buku in self.koleksi:
            if buku.get_id() == id_baru:
                return False
        return True

    def tambah_buku_baru(self):
        try:
            id_b = int(input("Masukkan ID Buku (Angka): "))
            if self.validasi_id_unik(id_b):
                judul = input("Masukkan Judul Buku: ")
                nama_p = input("Masukkan Nama Penulis: ")
                negara_p = input("Masukkan Asal Negara Penulis: ")

                p = Penulis(nama_p, negara_p)
                b = Buku(id_b, judul, p)

                self.koleksi.append(b)
                self.terurut = False
                print(f"[SUKSES] '{judul}' karya {p.nama} berhasil ditambahkan.")
            else:
                print("Error: ID sudah ada!")
        except ValueError:
            print("Error: Input ID harus angka.")

    def tampilkan_koleksi(self):
        print("\nID\t\t| Informasi Buku")
        print("-" * 75)
        if not self.koleksi:
            pass
        else:
            for b in self.koleksi:
                print(f"[{b.get_id():<5}\t] Buku: {b.get_judul():<20} | Penulis: {b.penulis.nama} ({b.penulis.kewarganegaraan})")
        print("\n")

    def urutkan_koleksi(self):
        n = len(self.koleksi)
        for i in range(n):
            for j in range(0, n - i - 1):
                if self.koleksi[j].get_id() > self.koleksi[j + 1].get_id():
                    self.koleksi[j], self.koleksi[j + 1] = self.koleksi[j + 1], self.koleksi[j]

        self.terurut = True
        print("\n[SISTEM] Koleksi berhasil diurutkan.")

    def cari_buku(self, id_target):
        kiri = 0
        kanan = len(self.koleksi) - 1

        while kiri <= kanan:
            mid = (kiri + kanan) // 2
            if self.koleksi[mid].get_id() == id_target:
                return self.koleksi[mid]
            elif self.koleksi[mid].get_id() < id_target:
                kiri = mid + 1
            else:
                kanan = mid - 1
        return None