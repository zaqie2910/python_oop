class Perpustakaan: # mesin  Perpustakaan

    def __init__(self): #  def __init__(self) ==> Biar jalan otomatis saaat bikin objetc
        self.data_buku = [] # (self. ==> milik si perspus)  (data_buku ==> tempat nyimpen buku) ( { [] ==> lits kosong)
        self.id_otomatis = 1 # Buku Pertama mulai pake = 1

    def tambah_buku(self):  # Tambah buku 
        print("\n=== TAMBAH BUKU ===")
        judul = input("Masukkan judul   : ")    # nanti kita masukin judul dan kate gori nya 
        kategori = input("Masukkan kategori: ")

        try : # Dipaksa angka ( Pake int & input ( makan nya kao huruf / simbol kaga bisa ))
            stok = int(input("Masukkan stok    : "))
        except:
            print("Stok harus angka!")
            return  # kenpa retrun karna ( kalo gagal --> print Eror --> retrun berenti)

        self.data_buku.append({  # nyimpen buku ke ( data_buku )
            "id": self.id_otomatis, # satu buku isi nya bisa ( dictionary. )
            "judul": judul,
            "kategori": kategori,
            "stok": stok
        })

        print("Buku berhasil ditambahkan!")
        self.id_otomatis += 1   # Biar ID selanjut nya berbeda

    def tampil_buku(self):  # tampilin buku yg udah ada di ( data_buku )
        print("\n=== DAFTAR BUKU ===")

        if len(self.data_buku) == 0: # kalo kosong ( kasih pesan berenti )
            print("Belum ada buku!")
            return

        for buku in self.data_buku:  # ngabil buku dari ( data_buku / rang yg disediakan)
            print(f'ID: {buku["id"]} | '  # ngambil Buku nya pake ID 
                  f'Judul: {buku["judul"]} | '
                  f'Stok: {buku["stok"]}')

    def pinjam_buku(self): # kalo mau minjem
        self.tampil_buku() # Nanti bakalan Tampilin ( Buku yg mau di pin )

        try:
            id_pinjam = int(input("Masukkan ID buku: ")) # masukin ID, BUku yg mau di pinjem
        except:
            print("ID harus angka!") # kalo try : gagal ( Masuk nya ke except )
            return

        for buku in self.data_buku:
            if buku["id"] == id_pinjam:
                if buku["stok"] > 0:
                    buku["stok"] -= 1
                    print("Buku berhasil dipinjam!")
                else:
                    print("Stok habis!")
                return

        print("Buku tidak ditemukan!")
    def Kembalikan_buku(self):
        self.tampil_buku()

        try:
            id_kembali = int(input("Masukkan ID buku yang dikembalikan: "))
        except:
            print("ID harus angka!")
            return

        for buku in self.data_buku:
            if buku["id"] == id_kembali:
                buku["stok"] += 1
                # Styled terminal output for successful return
                try:
                    GREEN = "\033[92m"
                    RESET = "\033[0m"
                    print()
                    print(GREEN + "================================" + RESET)
                    print(GREEN + "✓ Buku berhasil dikembalikan! Terima kasih." + RESET)
                    print(GREEN + f'Judul : {buku["judul"]}' + RESET)
                    print(GREEN + "================================" + RESET)
                    print()
                except:
                    # Fallback plain message if terminal doesn't support colors
                    print("Buku berhasil dikembalikan!", f"Judul: {buku['judul']}")
                return

        print("Buku tidak ditemukan!")

    def menu(self):
        while True: # bakalan di ulang sampai si pemiling pilih "0/NOL"
            print("\n=== MENU ===")
            print("1. Tambah Buku")
            print("2. Tampilkan Buku")
            print("3. Pinjam Buku")
            print("4. Kembalikan Buku")
            print("0. Keluar")

            pilih = input("Pilih: ")

            if pilih == "1":
                self.tambah_buku()
            elif pilih == "2":
                self.tampil_buku()
            elif pilih == "3":
                self.pinjam_buku()
            elif pilih == "4":
                self.Kembalikan_buku()
            elif pilih == "0":
                print("Program selesai!")
                break
            else:
                print("Pilihan salah!")

app = Perpustakaan() #==> biar bisa jalan di terminal
app.menu()
