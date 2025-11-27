import csv
import pandas as pd
from tabulate import tabulate
import os


def login():
    os.system('cls')
    teks = """
██████╗░██╗████████╗██████╗░██╗░░░██╗░██████╗██████╗ ██████╗░░█████╗░
██╔════╝██║╚══██╔══╝██╔══██╗██║░░░██║██╔════╝██╔══██╗██╔══██╗██╔══██╗ 
██║░░░░░██║░░░██║░░░██████╔╝██║░░░██║╚█████╗░██████╔╝██████╔╝██║░░██║  
██║░░░░░██║░░░██║░░░██╔══██╗██║░░░██║░╚═══██╗██╔═══╝░██╔══██╗██║░░██║
╚██████╗██║░░░██║░░░██║░░██║╚██████╔╝██████╔╝██║░░░░░██║░░██║╚█████╔╝
 ╚═════╝╚═╝░░░╚═╝░░░╚═╝░░╚═╝░╚═════╝ ╚═════╝░╚═╝░░░░░╚═╝░░╚═╝ ╚════╝░
"""

    print(teks)
    print(
        "▶▶▶▶▶▶▶▶▶▶▶▶▶▶▶▶▶▶▶▶▶[LOGIN]◀◀◀◀◀◀◀◀◀◀◀◀◀◀◀◀◀◀◀◀◀")
    
    username = input("Masukkan username anda: ")
    password = input("Masukkan password anda: ")

    user = []
    with open('user.csv', 'r') as file:
        csv_reader = csv.reader(file, delimiter=',')
        for row in csv_reader:
            user.append(
                {'username': row[0], 'password': row[1], 'role': row[2]})

    for i in user:
        if i['username'] == username and i['password'] == password:
            if i['role'] == 'distributor':
                print("Selamat datang wahai distributor!")
                input("Klik Enter untuk melanjutkan yah...")
                menu_distributor(username)
            else:
                print(f"Selamat datang, {i['username']}!")
                input("Klik Enter untuk melanjutkan yah...")
                menu_petani(username)

    print("Username atau password mu salah!, tolong masukkan user atau password dengan benar!")
    input("Klik Enter untuk melanjutkan yah...")
    return login()


def kelola_jenisjeruk(role, username):
    os.system('cls')
    data_jenisjeruk = pd.read_csv('jenis jeruk.csv')
    data_jenisjeruk = data_jenisjeruk[data_jenisjeruk["petani"]==username]
    data_jenisjeruk.index += 1
    print(tabulate(data_jenisjeruk, headers='keys', tablefmt='fancy_grid'))
    print("⏭⏭⏭⏭ Kelola jenis jeruk Saat Ini ⏮⏮⏮⏮")
    print("1. Tambah Jenis Jeruk")
    print("2. Hapus Jenis Jeruk")
    print("3. Update Jenis jeruk")
    print("4. Keluar")

    pilihan = input("Pilih opsi menu (1/2/3/4): ")
    if pilihan == "1":
        os.system('cls')
        tambah_jenisjeruk(data_jenisjeruk, username)
    elif pilihan == "2":
        os.system('cls')
        hapus_jenisjeruk(data_jenisjeruk)
    elif pilihan == "3":
        os.system('cls')
        update_jenisjeruk(data_jenisjeruk, username)
    elif pilihan == "4":
        os.system('cls')
        if role == "petani":
            menu_petani(username)
    else:
        input("Masukan opsi sesuai nomor yang benar yah anda salah, tekan Enter untuk lanjut")
        kelola_jenisjeruk(role, username)


def tambah_jenisjeruk(data_jenisjeruk, username):
    os.system('cls')
    data_jenisjeruk = pd.read_csv('jenis jeruk.csv')
    data_jenisjeruk.index += 1
    print(tabulate(data_jenisjeruk, headers='keys', tablefmt='fancy_grid'))
    while True:
        try:
            nama_jenisjeruk = input("Masukan nama jeruk: ").capitalize()
            stok_jenisjeruk = float(input("Masukan jumlah stok jeruk: "))
            harga_jenisjeruk = float(input("Masukan harga jeruk: "))
            keuntungan_jenisjeruk = float(input("Masukan keuntungan dari jeruk: "))

            if (data_jenisjeruk['produk'] == nama_jenisjeruk).any():
                print("jenis jeruk sudah terdaftar, silahkan gunakan nama yang lain!😡")
                input("Klik Enter untuk melanjutkan... :p")
        
            else:
                menambahkan_jenisjeruk = pd.DataFrame({"produk": [nama_jenisjeruk], "stok(kg)": [
                                                    stok_jenisjeruk], "harga": [harga_jenisjeruk], "keuntungan": [keuntungan_jenisjeruk], "petani": [username]})
                data_jenisjeruk = data_jenisjeruk._append(menambahkan_jenisjeruk)
                data_jenisjeruk.to_csv('jenis jeruk.csv', index=False)
                print("jenis jeruk berhasil ditambahkan🤑")
                break
        except ValueError:
            print("Input tidak valid! 😡")
    input("Klik Enter untuk melanjutkan yah...")


def hapus_jenisjeruk(data_jenisjeruk):
    os.system('cls')
    data_jenisjeruk1 = pd.read_csv('jenis jeruk.csv')
    print(tabulate(data_jenisjeruk, headers='keys', tablefmt='fancy_grid'))
    while True:
        try:
            index_jenisjeruk = int(input("Masukan index jeruk: "))-1
            if index_jenisjeruk < 0 :
                print("index tidak valid! Masukkan index yang benar 😡 ")
                input("Klik Enter untuk melanjutkan yah...")
                continue
            elif 0 < index_jenisjeruk < len(data_jenisjeruk1)+1:
                data_jenisjeruk1 = data_jenisjeruk1.drop(index=index_jenisjeruk)
                data_jenisjeruk1.to_csv('jenis jeruk.csv', index=False)
                print("jenis jeruk berhasil dihapus")
                break
            else:
                print("index tidak valid! Masukkan index yang benar 😡")
        except ValueError:
            print("Input tidak valid!😡 Masukkan angka.")
    input("Klik Enter untuk melanjutkan yah...")

def update_jenisjeruk(data_jenisjeruk, username):
    os.system('cls')
    data_jenisjeruk1 = pd.read_csv('jenis jeruk.csv')
    data_jenisjeruk1.index += 1
    print(tabulate(data_jenisjeruk, headers='keys', tablefmt='fancy_grid'))
    while True:
        try:
            index_jenisjeruk = int(input("Masukan index jenis jeruk: "))
            if index_jenisjeruk <= 0:
                print("index tidak valid! Masukkan index yang benar 😡")
                input("Klik Enter untuk melanjutkan yah...")
                continue
            elif 0 <= index_jenisjeruk < len(data_jenisjeruk1)+1:
                while True:
                    try:
                        nama_jenisjeruk = input("Masukan nama jeruk: ").capitalize()
                        stok_jenisjeruk = float(input("Masukan stok jeruk: "))
                        harga_jenisjeruk = float(input("Masukan harga jenis jeruk: "))
                        keuntungan_jenisjeruk = float(
                            input("Masukan keuntungan jenis jeruk: "))
                        if data_jenisjeruk1.loc[index_jenisjeruk,"petani"] == username:
                            data_jenisjeruk1.loc[index_jenisjeruk, "produk"] = nama_jenisjeruk
                            data_jenisjeruk1.loc[index_jenisjeruk, "stok(kg)"] = stok_jenisjeruk
                            data_jenisjeruk1.loc[index_jenisjeruk, "harga"] = harga_jenisjeruk
                            data_jenisjeruk1.loc[index_jenisjeruk, "keuntungan"] = keuntungan_jenisjeruk
                            data_jenisjeruk1.to_csv('jenis jeruk.csv', index=False)
                            print("jenis jeruk berhasil diubah")
                        else :
                            print("Hanya bisa mengubah index yang di tampilkan!")
                        break
                    except ValueError:
                        print("Input tidak valid!")
            else:
                print("index tidak valid! Masukkan index yang benar 😡")
            break
        except ValueError:
            print("Input tidak valid!")

    input("Klik Enter untuk melanjutkan...")


def catatan_history(username):
    os.system('cls')
    produk = pd.read_csv('jenis jeruk.csv')
    history = pd.read_csv('history.csv')
    tampilkan_jenisjeruk = produk.copy()
    tampilkan_jenisjeruk.index += 1

    print("\nDaftar jenis jeruk Tersedia:")
    kolom_tertentu = tampilkan_jenisjeruk[['produk', 'stok(kg)', 'harga', 'keuntungan']]
    print(tabulate(kolom_tertentu, headers='keys', tablefmt='fancy_grid'))

    while True:
        try:
            jumlah_jenis = int(
                input("\nBerapa jenis jeruk yang ingin dibeli: "))
            if jumlah_jenis <= 0:
                print("Masukkan angka lebih besar dari 0!")
                input("Klik Enter untuk melanjutkan...")
                continue

            elif len(produk)+1 <= jumlah_jenis:
                print(
                    "Jumlah jenis barang yang ingin dibeli melebihi jumlah jeruk yang kami miliki")
                input("Klik Enter untuk melanjutkan...")
                continue
            else:

                keranjang = []
                total_belanja = 0
                total_keuntungan = 0

                for i in range(jumlah_jenis):
                    print(f"\nPembelian ke-{i+1}")

                    while True:
                        try:
                            nomor_jenisjeruk = int(
                                input("Masukkan nomor jeruk: ")) - 1
                            if nomor_jenisjeruk < 0 or nomor_jenisjeruk >= len(produk):
                                print("Nomor jenis jeruk tidak valid!")
                                continue

                            jumlah = float(input("Masukkan jumlah (kg): "))
                            if jumlah <= 0:
                                print("Jumlah harus lebih besar dari 0!")
                                continue

                            stok = float(produk.iloc[nomor_jenisjeruk]['stok(kg)'])
                            if stok == 0:
                                print("Stok jeruk sudah habis!")
                                continue
                            elif jumlah > stok:
                                print(
                                    f"Stok tidak cukup! Stok tersedia: {stok} kg")
                                continue

                            nama = produk.iloc[nomor_jenisjeruk]['produk']
                            harga = float(produk.iloc[nomor_jenisjeruk]['harga'])
                            keuntungan_per_kg = float(
                                produk.iloc[nomor_jenisjeruk]['keuntungan'])
                            subtotal = jumlah * harga
                            subtotal_keuntungan = jumlah * keuntungan_per_kg

                            keranjang.append({
                                'produk': nama,
                                'jumlah': jumlah,
                                'harga': harga,
                                'subtotal': subtotal,
                                'keuntungan': subtotal_keuntungan
                            })
                            total_belanja += subtotal
                            total_keuntungan += subtotal_keuntungan

                            produk.at[nomor_jenisjeruk, 'stok(kg)'] = stok - jumlah
                            break
                        except ValueError:
                            print("Input tidak valid! Masukkan angka.")

                print("\n=== STRUK PEMBELIAN ===")
                print(f"petani: {username}")
                for i in keranjang:
                    print(f"\nProduk: {i['produk']}")
                    print(f"Jumlah: {i['jumlah']} kg")
                    print(f"Harga: Rp {i['harga']:,.0f}/kg")
                    print(f"Subtotal: Rp {i['subtotal']:,.0f}")
                print(f"\nTotal Pembelian: Rp {total_belanja:,.0f}")

                for i in keranjang:
                    new_row = pd.DataFrame({
                        'tanggal': [pd.Timestamp.now().strftime("%Y-%m-%d %H:%M:%S")],
                        'produk': [i['produk']],
                        'jumlah': [i['jumlah']],
                        'harga': [i['harga']],
                        'total': [i['subtotal']],
                        'keuntungan': [i['keuntungan']]
                    })
                    history = pd.concat(
                        [history, new_row], ignore_index=True)

                history.to_csv('history.csv', index=False)
                produk.to_csv('jenis jeruk.csv', index=False)

                input("\nTekan Enter untuk kembali ke menu utama...")
                break

        except ValueError:
            print("Input tidak valid! Masukkan angka.")
            input("Klik Enter untuk melanjutkan...")


def kelola_akun_petani():
    os.system('cls')
    akun_petani = pd.read_csv('user.csv', skiprows=[1])
    akun_petani.index += 1
    print(tabulate(akun_petani, headers='keys', tablefmt='fancy_grid'))
    print("=== Kelola Akun petani ===")
    print("1. Tambah Akun petani")
    print("2. Hapus Akun petani")
    print("3. Kembali")

    pilihan = input("Pilih menu (1/2/3): ")

    if pilihan == '1':
        os.system('cls')
        tambah_akun_petani()
    elif pilihan == '2':
        os.system('cls')
        hapus_akun_petani()
    elif pilihan == '3':
        os.system('cls')
        return
    else:
        print("Pilihan tidak valid!")
        input("Tekan Enter untuk melanjutkan...")
        kelola_akun_petani()


def tambah_akun_petani():
    os.system('cls')
    print("=== Tambah Akun petani ===")
    username = input("Masukkan Username petani: ")
    password = input("Masukkan Password petani: ")
    role = 'petani'
    akun_petani = pd.read_csv('user.csv')
    
    if username == "" or password == "" :
        print("Username dan password tidak dapat kosong!")
        input("Klik Enter untuk melanjutkan...")
        kelola_akun_petani()
    elif (akun_petani['username'] == username).any():
        print("Username sudah terdaftar, silahkan gunakan username lain!")
        input("Klik Enter untuk melanjutkan...")
        tambah_akun_petani()
    else:
        menambahkan_akun = pd.DataFrame(
            {"username": [username], "password": [password], "role": [role]})
        akun_petani = akun_petani._append(menambahkan_akun)
        akun_petani.to_csv('user.csv', index=False)
        print("Akun berhasil ditambahkan")
        input("Klik Enter untuk melanjutkan...")


def hapus_akun_petani():
    os.system('cls')
    akun_petani = pd.read_csv('user.csv', skiprows=[1])
    akun_petani.index += 1
    print(tabulate(akun_petani, headers='keys', tablefmt='fancy_grid'))

    while True:
        try:
            index_hapus = int(input("Masukkan index akun yang akan dihapus: "))
            if 0 < index_hapus < len(akun_petani)+1:
                full_data = pd.read_csv('user.csv')
                full_data = full_data.drop(index_hapus)
                full_data.to_csv('user.csv', index=False)
                print("Akun petani berhasil dihapus!")
                break
            else:
                print("index tidak valid! Masukkan index yang benar 😡")

        except ValueError:
            print("Input tidak valid! Masukkan angka.")

    input("Tekan Enter untuk melanjutkan...")


def laporan_keuntungan():
    while True:
        os.system('cls')
        print("=== LAPORAN KEUNTUNGAN ===")
        print("1. Laporan Per Jenis jeruk")
        print("2. Laporan Per Periode")
        print("3. Laporan Keseluruhan")
        print("4. Kembali")

        pilihan = input("Pilih menu (1/2/3/4): ")

        if pilihan == '1':
            os.system('cls')
            history = pd.read_csv('history.csv')
            laporan = history.groupby('produk').agg({
                'jumlah': 'sum',
                'keuntungan': 'sum'
            }).reset_index()
            print("\nLaporan Keuntungan Per Produk:")
            laporan.index += 1
            print(tabulate(laporan, headers='keys', tablefmt='fancy_grid'))

        elif pilihan == '2':
            os.system('cls')
            history = pd.read_csv('history.csv')
            history['tanggal'] = pd.to_datetime(history['tanggal'])

            while True:
                try:
                    print("\nMasukkan tanggal dalam format DD-MM-YYYY")
                    start_str = input("Tanggal Awal: ")
                    end_str = input("Tanggal Akhir: ")

                    start_date = pd.to_datetime(start_str, format='%d-%m-%Y')
                    end_date = pd.to_datetime(
                        end_str, format='%d-%m-%Y') + pd.Timedelta(days=1)

                    if start_date > end_date:
                        print(
                            "Tanggal awal tidak boleh lebih besar dari tanggal akhir!")
                        continue

                    period_name = f"Periode {start_str} s/d {end_str}"
                    break
                except ValueError:
                    print("Format tanggal salah! Gunakan format DD-MM-YYYY")

            filtered = history[
                (history['tanggal'] >= start_date) &
                (history['tanggal'] < end_date)
            ]
            laporan = filtered.groupby(filtered['tanggal'].dt.date).agg({
                'keuntungan': 'sum'
            }).reset_index()
            laporan.index += 1

            print(f"\nLaporan Keuntungan {period_name}:")
            if len(laporan) > 0:
                print(tabulate(laporan, headers='keys', tablefmt='fancy_grid'))
                print(
                    f"Total Keuntungan: Rp {laporan['keuntungan'].sum():,.0f}")
            else:
                print("Tidak ada transaksi pada periode tersebut")

        elif pilihan == '3':
            os.system('cls')
            history = pd.read_csv('history.csv')
            total_keuntungan = history['keuntungan'].sum()

            print("\nLaporan Keseluruhan:")
            print(f"Total Keuntungan: Rp {total_keuntungan:,.0f}")

        elif pilihan == '4':
            break
        input("\nTekan Enter untuk melanjutkan...")
        os.system('cls')


def logout():
    os.system('cls')
    input("Anda telah logout. Sampai jumpa!")
    os.system('cls')
    login()


def menu_petani(username):
    while True:
        os.system('cls')
        teks = """
    ██████╗░██╗████████╗██████╗░██╗░░░██╗░██████╗██████╗ ██████╗░░█████╗░
    ██╔════╝██║╚══██╔══╝██╔══██╗██║░░░██║██╔════╝██╔══██╗██╔══██╗██╔══██╗ 
    ██║░░░░░██║░░░██║░░░██████╔╝██║░░░██║╚█████╗░██████╔╝██████╔╝██║░░██║  
    ██║░░░░░██║░░░██║░░░██╔══██╗██║░░░██║░╚═══██╗██╔═══╝░██╔══██╗██║░░██║
    ╚██████╗██║░░░██║░░░██║░░██║╚██████╔╝██████╔╝██║░░░░░██║░░██║╚█████╔╝
     ╚═════╝╚═╝░░░╚═╝░░░╚═╝░░╚═╝░╚═════╝ ╚═════╝░╚═╝░░░░░╚═╝░░╚═╝ ╚════╝░
    """

        print(teks)

        print(
            f"▶▶▶▶▶▶▶▶▶▶▶▶▶▶▶▶▶▶▶ MENU UTAMA (nama petani: {username}) ◀◀◀◀◀◀◀◀◀◀◀◀◀◀◀◀◀◀◀◀◀")
        print("1. Kelola jenis jeruk")
        print("2. Logout")

        pilihan = input("Pilih menu (1/2): ")

        if pilihan == '1':
            os.system('cls')
            kelola_jenisjeruk("petani", username)
        elif pilihan == '2':
            os.system('cls')
            logout()
        else:
            print("Pilihan tidak valid!")
            input("\nTekan Enter untuk melanjutkan...")


def menu_distributor(username):
    while True:
        os.system('cls')
        teks = """
    ██████╗░██╗████████╗██████╗░██╗░░░██╗░██████╗██████╗ ██████╗░░█████╗░
    ██╔════╝██║╚══██╔══╝██╔══██╗██║░░░██║██╔════╝██╔══██╗██╔══██╗██╔══██╗ 
    ██║░░░░░██║░░░██║░░░██████╔╝██║░░░██║╚█████╗░██████╔╝██████╔╝██║░░██║  
    ██║░░░░░██║░░░██║░░░██╔══██╗██║░░░██║░╚═══██╗██╔═══╝░██╔══██╗██║░░██║
    ╚██████╗██║░░░██║░░░██║░░██║╚██████╔╝██████╔╝██║░░░░░██║░░██║╚█████╔╝
     ╚═════╝╚═╝░░░╚═╝░░░╚═╝░░╚═╝░╚═════╝ ╚═════╝░╚═╝░░░░░╚═╝░░╚═╝ ╚════╝░
    """

        print(teks)

        print(
            f"▶▶▶▶▶▶▶▶▶▶▶▶▶▶▶▶▶▶▶ MENU UTAMA (nama distributor: {username}) ◀◀◀◀◀◀◀◀◀◀◀◀◀◀◀◀◀◀◀◀◀")
        print("1. Transaksi & history")
        print("2. Laporan Keuntungan")
        print("3. Kelola Akun petani")
        print("4. Logout")

        pilihan = input("Pilih menu (1/2/3/4/5): ")

        if pilihan == '1':
            os.system('cls')
            catatan_history(username)
        elif pilihan == '2':
            os.system('cls')
            laporan_keuntungan()
        elif pilihan == '3':
            os.system('cls')
            kelola_akun_petani()
        elif pilihan == '4':
            os.system('cls')
            logout()
        else:
            print("Pilihan tidak valid!")
            input("\nTekan Enter untuk melanjutkan...")

login()