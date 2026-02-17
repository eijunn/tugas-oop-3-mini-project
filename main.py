# ==============================
# SISTEM GATE PASS PONDOK (buat yg mau kabur bayar 2jt aja cukup kok😇)
# By Evandra yg gantengnya no debat, sampe dunia berguncang 😎
# ==============================

izin_list = []  # gatau katanya kaya gini buat nyimpen semua data...


# penanda class user
class User:
    def __init__(self, nama):
        self.nama = nama


# batas class santri
class Santri(User):
    def ajukan_izin(self):
        print("\n📝 AJUKAN IZIN KELUAR")
        alasan = input("Alasan izin : ")
        tanggal = input("Tanggal (DD/MM/YYYY): ")
        jam = input("Jam keluar : ")

        izin = {
            "nama": self.nama,
            "alasan": alasan,
            "tanggal": tanggal,
            "jam": jam,
            "status": "Menunggu Persetujuan"
        }

        izin_list.append(izin)
        print("✅ Izin berhasil diajukan, sek sabar nunggu persetujuan Ustadz e")


# batas class musyrif
class Musyrif(User):
    def lihat_izin(self):
        if len(izin_list) == 0:
            print("📭 Belum ada izin masuk")
            return

        print("\n📋 DAFTAR IZIN SANTRI")
        for i, izin in enumerate(izin_list):
            print(f"""
{i+1}. Nama   : {izin['nama']}
   Alasan : {izin['alasan']}
   Waktu  : {izin['tanggal']} | {izin['jam']}
   Status : {izin['status']}
""")

    def proses_izin(self):
        self.lihat_izin()

        if len(izin_list) == 0:
            return

        pilih = int(input("Pilih nomor izin: ")) - 1

        if pilih < 0 or pilih >= len(izin_list):
            print("❌ Nomor tidak valid, milih o seng bener pinter!")
            return

        print("1. Setujui")
        print("2. Tolak")
        aksi = input("Pilih aksi: ")

        if aksi == "1":
            izin_list[pilih]["status"] = "DITOMPO"
            print("✅ Izin diTOMPO")
        elif aksi == "2":
            izin_list[pilih]["status"] = "ORA OLEH (kecuali arep mbayar 2jt sek)"
            print("❌ Izin tidak diTOMPO")
        else:
            print("⚠️ heh mendo i, kwe ki ngetik opo?")


# mainannya kita disini
while True:
    print("\n===== SISTEM IZIN METU =====")
    print("(bagi yg mau kabur malem2 iso di bahas bareng yo)")
    print("(wes mesti mbayar loh ya)")
    print("1. Login sebagai Santri")
    print("2. Login sebagai Musyrif")
    print("3. Keluar")

    menu = input("Pilih menu: ")

    if menu == "1":
        nama = input("Melebok kan nama santri: ")
        santri = Santri(nama)

        while True:
            print("\n--- MENU SANTRI ---")
            print("1. Ajukan izin")
            print("2. Logout")

            p = input("Pilih: ")

            if p == "1":
                santri.ajukan_izin()
            elif p == "2":
                break
            else:
                print("⚠️ Pilihan orang eneng \ tersedia")

    elif menu == "2":
        nama = input("Melebok kan nama musyrif: ")
        musyrif = Musyrif(nama)

        while True:
            print("\n--- MENU MUSYRIF ---")
            print("1. Lihat izin")
            print("2. Proses izin")
            print("3. Logout")

            p = input("Pilih: ")

            if p == "1":
                musyrif.lihat_izin()
            elif p == "2":
                musyrif.proses_izin()
            elif p == "3":
                break
            else:
                print("⚠️ Pilihan orang eneng \ tersedia")

    elif menu == "3":
        print("👋 Program rampung🤚🖐️")
        break

    else:
        print("❌ heh! menu ne ra ono, kwe ki nek ngetik mbok seng enek wae mendo i")
