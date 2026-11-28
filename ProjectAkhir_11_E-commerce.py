produk_atasan=[
    {
        "nama":"Kaos Polos",
        "kategori":"Atasan",
        "harga":60000,
        "stok":35
    },
    {
        "nama":"Kemeja Flanel",
        "kategori":"Atasan",
        "harga":100000,
        "stok":20
    }
]

produk_bawahan=[
    {
        "nama":"Celana Jeans",
        "kategori":"Bawahan",
        "harga":160000,
        "stok":15
    },
    {
        "nama":"Celana Training",
        "kategori":"Bawahan",
        "harga":120000,
        "stok":10
    }
]

produk_aksesoris=[
    {
        "nama":"anting",
        "kategori":"aksesoris",
        "harga":150000,
        "stok":30
    },
    {
        "nama":"cincin",
        "kategori":"aksesoris",
        "harga":120000,
        "stok":34
    }
]

produk = produk_aksesoris+produk_atasan+produk_bawahan
riwayat_transaksi = []
data_pelanggan = []

def login_admin():
    print("======= LOGIN ADMIN =======")

    nama = input("Masukkan nama: ")
    username = input("Masukkan username: ")
    password = input("Masukkan password: ")

    if (nama == "fashion" and
        username == "fashionstore" and
        password == "fashion2026"):

        print("Login berhasil!")
        print("Selamat datang, Admin Fashion Store")
        return True

    else:
        print("Nama, username, atau password salah!")
        print("Tidak dapat masuk ke menu Admin!")
        return False

def registrasi():
    print("======= REGISTRASI PELANGGAN =======")

    nama = input("Masukkan nama: ")
    username = input("Masukkan username: ")
    password = input("Masukkan password: ")

    for pelanggan in data_pelanggan:
        if (pelanggan["nama"] == nama and
            pelanggan["username"] == username and
            pelanggan["password"] == password):

            print("Pelanggan sudah terdaftar!")
            print("Selamat datang kembali,", nama)
            return pelanggan

    akun = {
        "nama": nama,
        "username": username,
        "password": password,
        "keranjang": []
    }

    data_pelanggan.append(akun)

    print("Registrasi berhasil!")
    print("Selamat datang,", nama)

    return akun

def lihat_produk():
    print("======= DAFTAR PRODUK =======")

    for p in produk:
        print("Nama     :", p["nama"])
        print("Kategori :", p["kategori"])
        print("Harga    :", p["harga"])
        print("Stok     :", p["stok"])
        print("----------------------------")

def lihat_riwayat_transaksi():
    print("======= RIWAYAT TRANSAKSI =======")

    if not riwayat_transaksi:
        print("Belum ada transaksi!")

    else:
        for transaksi in riwayat_transaksi:
            print("Username       :", transaksi["username"])
            print("Nama Produk    :", transaksi["nama"])
            print("Jumlah         :", transaksi["jumlah"])
            print("Total Harga    :", transaksi["total"])
            print("Metode Bayar   :", transaksi["metode"])
            print("--------------------------------")

def menu_admin():
    print("____________________________")
    while True:
        print("________ MENU ADMIN ________")
        print("1.| Tambah Produk        |")
        print("2.| Lihat Produk         |")
        print("3.| Tambah Stok          |")
        print("4.| Hapus Produk         |")
        print("5.| Riwayat Transaksi    |")
        print("6.| Logout               |")

        pilih = int(input("pilih menu di atas:"))

        if pilih == 1:
            nama = input("nama produk:")
            kategori = input("kategori:")

            try:
                harga = int(input("Harga: "))
                stok = int(input("Stok: "))

                if not nama or not kategori or harga <= 0 or stok < 0:
                    print("Data produk tidak valid!")
                    continue

                produk.append({
                    "nama": nama,
                    "kategori": kategori,
                    "harga": harga,
                    "stok": stok
                })

                print("Produk berhasil ditambahkan!")

            except ValueError:
                print("harga dan stok harus berupa angka!")

        elif pilih == 2:
            lihat_produk()

        elif pilih == 3:
            nama = input("Masukkan nama produk: ")

            for p in produk:
                if p["nama"].lower() == nama.lower():
                    print("Stok saat ini:", p["stok"])

                    try:
                        jumlah = int(input("Masukkan jumlah stok tambahan: "))

                        if jumlah <= 0:
                            print("Jumlah stok harus lebih dari 0!")
                            break

                        else:
                            p["stok"] += jumlah
                            print("Stok berhasil ditambahkan!")
                            print("Stok sekarang:", p["stok"])
                            break

                    except ValueError:
                        print("Jumlah stok harus berupa angka!")
                        break

            else:
                print("Produk tidak ditemukan!")

        elif pilih == 4:
            nama = input("Masukkan nama produk yang ingin dihapus: ")

            for p in produk:
                if p["nama"].lower() == nama.lower():
                    print("Produk ditemukan:", p["nama"])

                    konfirmasi = input("Yakin ingin menghapus produk? (ya/tidak): ")

                    if konfirmasi.lower() == "ya":
                        produk.remove(p)
                        print("Produk berhasil dihapus!")
                    else:
                        print("Penghapusan dibatalkan!")

                    break

            else:
                print("Produk tidak ditemukan!")

        elif pilih == 5:
            lihat_riwayat_transaksi()

        elif pilih == 6:
            print("Admin berhasil logout!")
            break

        else:
            print("Pilihan tidak tersedia!")

def menu_pelanggan():
    akun = registrasi()

    nama_pelanggan = akun["nama"]
    keranjang = akun["keranjang"]

    while True:
        print("__+________________________")
        print("  |     FASHION STORE")
        print("__+________________________")
        print("1.| tampilkan daftar produk")
        print("2.| cari produk")
        print("3.| tambahkan ke keranjang")
        print("4.| lihat keranjang")
        print("5.| checkout keranjang")
        print("6.| checkout tanpa keranjang")
        print("7.| riwayat transaksi/resi")
        print("8.| keluar")

        pilih = int(input("pilih menu di atas:"))

        if pilih == 1:
            lihat_produk()

        elif pilih == 2:
            print("======= CARI PRODUK =======")

            nama = input("Masukkan nama produk: ")
            kategori = input("Masukkan kategori produk: ")

            for p in produk:
                if p["nama"].lower() == nama.lower():
                    if p["kategori"].lower() == kategori.lower():
                        print("Produk ditemukan!")
                        print("Nama     :", p["nama"])
                        print("Kategori :", p["kategori"])
                        print("Harga    :", p["harga"])
                        print("Stok     :", p["stok"])
                    else:
                        print("Kategori produk tidak sesuai!")
                    break
            else:
                print("Nama produk tidak ditemukan!")

        elif pilih == 3:
            nama = input("Masukkan nama produk: ")

            for p in produk:
                if p["nama"].lower() == nama.lower():
                    print("Produk ditemukan!")
                    print("Nama  :", p["nama"])
                    print("Harga :", p["harga"])
                    print("Stok  :", p["stok"])

                    jumlah = int(input("Masukkan jumlah yang ingin di masukkan ke dalam keranjang: "))

                    if jumlah <= 0:
                        print("Jumlah pembelian tidak valid!")

                    elif jumlah > p["stok"]:
                        print("Stok tidak mencukupi!")

                    else:
                        keranjang.append({
                            "nama": p["nama"],
                            "harga": p["harga"],
                            "jumlah": jumlah
                        })

                        print("Produk berhasil ditambahkan ke keranjang!")

                    break

            else:
                print("Produk tidak ditemukan!")

        elif pilih == 4:
            print("======= KERANJANG PINK =======")

            if not keranjang:
                print("Keranjang masih kosong!")
            else:
                total = 0

                for barang in keranjang:
                    subtotal = barang["harga"] * barang["jumlah"]

                    print("Nama Produk :", barang["nama"])
                    print("Harga       :", barang["harga"])
                    print("Jumlah      :", barang["jumlah"])
                    print("Subtotal    :", subtotal)
                    print("----------------------------")

                    total += subtotal

                print("Total Belanja:", total)

        elif pilih == 5:
            print("======= CHECKOUT =======")

            if not keranjang:
                print("Keranjang masih kosong!")

            else:
                total = 0

                print("======= RINCIAN PEMBELIAN =======")

                for barang in keranjang:
                    subtotal = barang["harga"] * barang["jumlah"]

                    print("Nama Produk :", barang["nama"])
                    print("Harga       :", barang["harga"])
                    print("Jumlah      :", barang["jumlah"])
                    print("Subtotal    :", subtotal)
                    print("----------------------------")

                    total += subtotal

                print("Total pembayaran:", total)

                stok_cukup = True

                for barang in keranjang:
                    for p in produk:
                        if p["nama"] == barang["nama"]:
                            if barang["jumlah"] > p["stok"]:
                                print("Stok", p["nama"], "tidak mencukupi!")
                                stok_cukup = False
                            break

                if stok_cukup:
                    print("======= METODE PEMBAYARAN =======")
                    print("1. Transfer")
                    print("2. COD")

                    metode = input("Pilih metode pembayaran: ")

                    if metode == "1":
                        print("Pembayaran melalui Transfer")
                        konfirmasi = input("Konfirmasi pembayaran? (ya/tidak): ")

                    elif metode == "2":
                        print("Pembayaran melalui COD")
                        konfirmasi = input("Konfirmasi pesanan? (ya/tidak): ")

                    else:
                        print("Metode pembayaran tidak tersedia!")
                        konfirmasi = "tidak"

                    if konfirmasi.lower() == "ya":
                        for barang in keranjang:
                            for p in produk:
                                if p["nama"] == barang["nama"]:
                                    p["stok"] -= barang["jumlah"]
                                    break

                            riwayat_transaksi.append({
                                "nama_pelanggan": nama_pelanggan,
                                "username": akun["username"],
                                "nama": barang["nama"],
                                "jumlah": barang["jumlah"],
                                "total": barang["harga"] * barang["jumlah"],
                                "metode": "Transfer" if metode == "1" else "COD"
                            })

                        keranjang.clear()
                        print("Pembayaran berhasil!")
                        print("Checkout berhasil!")

                    else:
                        print("Pembayaran dibatalkan!")

                else:
                    print("Checkout dibatalkan karena stok tidak mencukupi!")

        elif pilih == 6:
            print("======= CHECKOUT =======")

            nama = input("Masukkan nama produk: ")

            for p in produk:
                if p["nama"].lower() == nama.lower():
                    jumlah = int(input("Masukkan jumlah pembelian: "))

                    if jumlah <= 0:
                        print("Jumlah pembelian tidak valid!")

                    elif jumlah > p["stok"]:
                        print("Stok tidak mencukupi!")

                    else:
                        total = p["harga"] * jumlah

                        print("======= RINCIAN PEMBELIAN =======")
                        print("Nama Produk :", p["nama"])
                        print("Harga       :", p["harga"])
                        print("Jumlah      :", jumlah)
                        print("Subtotal    :", total)
                        print("----------------------------")
                        print("Total pembayaran:", total)

                        print("======= METODE PEMBAYARAN =======")
                        print("1. Transfer")
                        print("2. COD")

                        metode = input("Pilih metode pembayaran: ")

                        if metode == "1":
                            print("Pembayaran melalui Transfer")
                            konfirmasi = input("Konfirmasi pembayaran? (ya/tidak): ")

                        elif metode == "2":
                            print("Pembayaran melalui COD")
                            konfirmasi = input("Konfirmasi pesanan? (ya/tidak): ")

                        else:
                            print("Metode pembayaran tidak tersedia!")
                            konfirmasi = "tidak"

                        if konfirmasi.lower() == "ya":
                            p["stok"] -= jumlah

                            riwayat_transaksi.append({
                                "nama_pelanggan": nama_pelanggan,
                                "username": akun["username"],
                                "nama": p["nama"],
                                "jumlah": jumlah,
                                "total": total,
                                "metode": "Transfer" if metode == "1" else "COD"
                            })

                            print("Pembayaran berhasil!")
                            print("Pembelian berhasil!")

                        else:
                            print("Pembelian dibatalkan!")

                    break

            else:
                print("Produk tidak ditemukan!")

        elif pilih == 7:
            print("======= RIWAYAT TRANSAKSI =======")

            ada_transaksi = False

            for transaksi in riwayat_transaksi:
                if transaksi["nama_pelanggan"] == nama_pelanggan:
                    print("Nama Produk :", transaksi["nama"])
                    print("Jumlah      :", transaksi["jumlah"])
                    print("Total Harga :", transaksi["total"])
                    print("----------------------------")

                    ada_transaksi = True

            if not ada_transaksi:
                print("Belum ada transaksi!")

        elif pilih == 8:
            print("Terima kasih sudah berbelanja!")
            break

        else:
            pass

while True:
    print("____________________________")
    print("       FASHION STORE")
    print("____________________________")
    print("1.| Admin")
    print("2.| Pelanggan")
    print("3.| Keluar")

    pilih = int(input("Pilih menu: "))

    if pilih == 1:
        if login_admin():
            menu_admin()

    elif pilih == 2:
        menu_pelanggan()

    elif pilih == 3:
        print("Terima kasih telah menggunakan Fashion Store")
        break

    else:
        print("Pilihan tidak tersedia!")