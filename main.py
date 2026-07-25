import json
import os
import random
import datetime


def tambahtugas():
    while True:
        kode_unik = str(random.randint(100, 999))
        if kode_unik in database["task"]:
            continue
        else:
            break
    user = input("silahkan tambahkan tugas:")
    database["task"]["IDT" + kode_unik] = {
        "deskripsi": user,
        "status": "belum selesai"
    }
    print("""====tugas berhasil ditambahkan====""")


def lihattugas():
    print("=" * 10, "awal list", "=" * 10)
    for ID in database["task"]:
        print("[", ID, "]", database["task"][ID]["deskripsi"], "\t\t:", database["task"][ID]["status"])
    print("=" * 10, "akhir list", "=" * 10)


def tandaiselesai():
    while True:
        user = input("silahkan masukan IDT:")
        if user not in database["task"]:
            print("#" * 4, "g ada", user, "di database", "#" * 4)
        else:
            break
    database["task"][user]["status"] = "sudah selesai"
    print("""===tugas selesai""")


def hapusdata(jenisdata: str):
    while True:
        ID = input(f"Silahkan masukan ID {'T:' if jenisdata == 'task' else 'F:'}")
        if ID not in database[jenisdata]:
            print("#" * 4, "g ada", ID, "di database", "#" * 4)
        else:
            break
    del database[jenisdata][ID]
    print(f"====berhasil mengahapus {ID} ====")
# ------------------------------------------------------


# function untuk 2 tugas yaitu tambah tambah pemasukan dan pengeluaran
def tambah_data_finance(jenisdata: str):
    nominal = 0
    while True:
        kode_unik = str(random.randint(100, 999))
        if kode_unik not in database["finance"]:
            break

    while True:
        try:
            nominal = int(input(f"masukan jumlah {jenisdata}: "))
            if nominal < 500:
                print("#" * 9, "input tidak valid", "#" * 9)
            else:
                break
        except ValueError:
            print("data yang dimasukan harus berupa angka")

    while True:
        deskripsi_pemasukan = str(input("masukan deskripsinya: "))
        if deskripsi_pemasukan.isnumeric():
            print("data yang dimasukan harus berupa string")

        else:
            database["finance"]["IDF" + kode_unik] = {
                            "deskripsi": deskripsi_pemasukan,
                            "jenis": jenisdata,
                            "nominal": nominal}
            print("====data berhasil ditambahkan====")
            break


def lihatcatatankeuangan():
    pemasukanfinance = 0
    pengeluaranfinance = 0
    print("=" * 10, "awal list", "=" * 10)
    for IDF in database["finance"]:
        print(
            "[", IDF, "]", database["finance"][IDF]["deskripsi"],
            "(", database["finance"][IDF]["jenis"], ")",
            "\t\t:", database["finance"][IDF]["nominal"])

    for ID in database["finance"]:
        if database["finance"][ID]["jenis"] == "pemasukan":
            pemasukanfinance += database["finance"][ID]["nominal"]
        else:
            pengeluaranfinance -= database["finance"][ID]["nominal"]

    total = pemasukanfinance + pengeluaranfinance
    print("=" * 9, "laporan", "=" * 9)
    print("total pemasukan mu\t: RP  ", pemasukanfinance)
    print("total pengeluaran mu\t: RP ", pengeluaranfinance)
    print("saldo akhir:\t\t: RP  ", total)
    print("=" * 10, "akhir list", "=" * 10)
# --------------------------------------------------------------


def ambil_input_suhu(a):
    while True:
        print(
            " 1. celcius \n",
            "2. fahrenhait \n",
            "3. kelvin \n",
            "4. reamur",
        )
        try:
            user = int(input(f"masukan satuan suhu {a}: "))
        except ValueError:
            print("tolong hanya masukan angka")
        else:
            if user not in range(1, 5):
                print(f"tidak ada pilihan {user} di list")
            else:
                return user


def konversi_suhu():
    print("=" * 8, "awal", "=" * 8)
    dit = {
        1: "celcius",
        2: "fahrenhait",
        3: "kelvin",
        4: "reamur"}

    satuan_awal = ambil_input_suhu("pertama")

    while True:
        try:
            suhu_awal = int(
                input("masukan suhu awal:"))
        except ValueError:
            print("tolong hanya masukan angka")
        else:
            break

    satuan_kedua = ambil_input_suhu("kedua")

    konversi = {
        ("celcius", "fahrenhait"): 9 / 5 * suhu_awal + 32,
        ("celcius", "kelvin"): suhu_awal + 273,
        ("celcius", "reamur"): 4 / 5 * suhu_awal,
        ("fahrenhait", "celcius"): 5 / 9 * (suhu_awal - 32),
        ("fahrenhait", "kelvin"): 5 / 9 * (suhu_awal + 459.4),
        ("fahrenhait", "reamur"): 4 / 9 * (suhu_awal - 32),
        ("kelvin", "celcius"): suhu_awal - 273,
        ("kelvin", "fahrenhait"): 9 / 5 * suhu_awal - 459.4,
        ("kelvin", "reamur"): 4 / 5 * (suhu_awal - 273),
        ("reamur", "celcius"): 5 / 4 * suhu_awal,
        ("reamur", "fahrenhait"): 9 / 4 * suhu_awal + 32,
        ("reamur", "kelvin"): 5 / 4 * suhu_awal + 273,
    }
    print("hasil konversi", dit[satuan_awal],
          "ke", dit[satuan_kedua], "adalah:")
    if satuan_awal == satuan_kedua:
        print(suhu_awal)
    else:
        hasil_konversi = konversi[dit[satuan_awal], dit[satuan_kedua]]
        print(hasil_konversi)


def generate_password():
    print("=" * 8, "password generator", "=" * 8)
    while True:
        try:
            userpassword = int(input("masukan jumlah digit password:"))
            break
        except ValueError:
            print("#" * 8, "tolong masukan input yang sesuai", "#" * 8)

    number = "1234567890"
    alphabet = "qwertyuiopasdfghjklzxcvbnm" + "qwertyuiopasdfghjklzxcvbnm".upper()
    special_char = "@#$%&*!"
    gabungan_pass = number + alphabet + special_char 

    hasil_pass = [random.choice(gabungan_pass) for _ in range(userpassword)]
    print("password anda adalah \t:", "".join(hasil_pass))


def tanggaldanjam():
    print("=" * 8, "tanggal & jam", "=" * 8)
    tanggal_sekarang = datetime.datetime.now()

    print("tanggal\t:", tanggal_sekarang.strftime("%x"))
    print("waktu\t:", tanggal_sekarang.strftime("%X"))


if os.path.exists("database.json"):
    with open("database.json", "r") as f:
        database = json.load(f)
        print("data sudah di load")
else:
    database = {"task": {}, "finance": {}}
    with open("database.json", "w") as data:
        data.write(json.dumps(database))
        print("membuat file json")

while True:
    print("=" * 10, "TRACKER", "=" * 10, "\n",
          "1. todolist\n",
          "2. keuangan\n",
          "3. tool\n",
          "4. simpan dan keluar")
    try:
        awal = int(input("pilih sesuai nomor:"))
    except ValueError:
        print("#" * 6, "tolong hanya masukan angka", "#" * 5)
    else:
        if awal not in range(1, 5):
            print("#" * 5, "silahkan pilih nomor yang sesuai", "#" * 5)
        else:
            match awal:
                case 1:
                    while True:
                        print(
                            "====Selamat datang di To-Do List!====\n",
                            "1. Tambah Tugas\n",
                            "2. Lihat Tugas\n",
                            "3. Tandai Selesai\n",
                            "4. Hapus Tugas\n",
                            "5. Keluar dari todolist"
                        )
                        try:
                            user = int(input("pilih sesuai nomor:"))
                        except ValueError:
                            print("#" * 6, "tolong hanya masukan angka",
                                  "#" * 5)
                        else:
                            if user not in range(1, 6):
                                print("#" * 5,
                                      "silahkan pilih nomor yang sesuai",
                                      "#" * 5)
                            elif user in range(3, 5) and not database["task"]:
                                print("#" * 10, "database kosong", "#" * 10)
                            else:
                                if user == 1:
                                    tambahtugas()

                                elif user in range(2, 5):
                                    lihattugas()

                                    if user == 3:
                                        tandaiselesai()

                                    elif user == 4:
                                        hapusdata("task")

                                elif user == 5:
                                    print("=" * 8, "keluar dari todolist",
                                          "=" * 8)
                                    break

                case 2:
                    while True:
                        print(
                            "===selama datang di keuangan====\n",
                            "1. Tambah pemasukan\n",
                            "2. tambah pengeluaran\n",
                            "3. lihat catatan uang\n",
                            "4. Hapus data\n",
                            "5. Keluar dari keuangan"
                        )
                        try:
                            uang = int(input("pilih sesuai nomor:"))
                        except ValueError:
                            print("#" * 6, "tolong hanya masukan angka", "#" * 5)
                        else:
                            if uang not in range(1, 6):
                                print("#" * 5,
                                      "silahkan pilih nomor yang sesuai",
                                      "#" * 5)
                            elif uang in range(3, 5) and not database["finance"]:
                                print("#" * 10, "database kosong", "#" * 10)
                            else:
                                if uang == 1:
                                    tambah_data_finance("pemasukan")

                                if uang == 2:
                                    tambah_data_finance("pengeluaran")

                                elif uang in range(3, 5):
                                    lihatcatatankeuangan()

                                    if uang == 4:
                                        hapusdata("finance")

                                if uang == 5:
                                    print("=" * 8, "keluar dari finance", "=" * 8)
                                    break

                case 3:
                    while True:
                        print("=" * 8, "tool", "=" * 8)
                        print(
                            " 1. konversi suhu \n",
                            "2. kalkulator \n",
                            "3. tanggal & jam \n",
                            "4. password generator \n",
                            "5. keluar dari tool"
                        )
                        while True:
                            try:
                                usertool = int(input("pilih sesuai nomor:"))
                            except ValueError:
                                print("#" * 8, "hanya masukan angka", "#" * 8)
                            else:
                                if usertool not in range(0, 6):
                                    print("#" * 8, "pilih sesuai list",
                                          "#" * 8)
                                else:
                                    break

                        if usertool == 1:
                            konversi_suhu()

                        elif usertool == 2:
                            print("kalkulator dihilangkan karena terlalu bahaya")

                        elif usertool == 3:
                            tanggaldanjam()

                        elif usertool == 4:
                            generate_password()

                        elif usertool == 5:
                            print("=" * 8, "keluar dari tool", "=" * 8)
                            break
                case 4:

                    print("dadahhhhhhhhh")
                    print("=" * 8, "THE END", "=" * 8)
                    with open("database.json", "w") as nulis:
                        nulis.write(json.dumps(database))
                    break
