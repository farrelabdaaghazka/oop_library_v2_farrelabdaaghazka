from manajer_perpustakaan import ManajerPerpustakaan

def main():
    manager = ManajerPerpustakaan()

    while True:
        print("=======================================================")
        print("    LIBSEARCH - DIGITAL ARCHIVE (ASSOCIATION)")
        print("=======================================================")
        print("1. Tambah Buku Baru")
        print("2. Tampilkan Semua Koleksi")
        print("3. Urutkan Koleksi (Bubble Sort)")
        print("4. Cari Buku (Binary Search)")
        print("5. Keluar")

        pilihan = input("\nPilih Menu (1-5): ")

        if pilihan == '1':
            print("\n--- Form Penambahan Buku Baru ---")
            manager.tambah_buku_baru()

        elif pilihan == '2':
            manager.tampilkan_koleksi()

        elif pilihan == '3':
            manager.urutkan_koleksi()

        elif pilihan == '4':
            if not manager.terurut:
                print("\n[Peringatan] Mohon untuk mengurutkan data terlebih dahulu!\n")
            else:
                try:
                    target = int(input("Masukkan ID Buku yang dicari: "))
                    hasil = manager.cari_buku(target)
                    if hasil:
                        print(f"\n[DITEMUKAN] Buku: {hasil.get_judul()}\nDetail Penulis: {hasil.penulis.nama} ({hasil.penulis.kewarganegaraan})\n")
                    else:
                        print(f"\n[HASIL] ID {target} tidak ditemukan.\n")
                except ValueError:
                    print("Error: Input harus angka.\n")

        elif pilihan == '5':
            break
        else:
            print("Pilihan tidak valid.\n")

if __name__ == "__main__":
    main()