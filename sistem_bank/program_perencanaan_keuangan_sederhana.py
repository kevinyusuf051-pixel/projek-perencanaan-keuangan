from src.main import bank
sistem_bank = bank(0)
berjalan = True 


while True:
    role = input("anda sebagai apa di account ini?? guest, admin, or customer: ")

    user_name = input("masukkan username anda: ")
    password = input("masukkan password anda: ")

    if role == "customer" and user_name == "kevin1234" and password == "123454321":
        break
    else:
        print("akses ditolak! Role, username, password salah")
    

while True:
    nomor_kartu_bank = input("masukkan nomor kartu bank anda (16 angka): ")
    if len(nomor_kartu_bank) < 0:
        print("anda belum memasukkan nomor kartu anda")
    elif len(nomor_kartu_bank) < 18: 
        print("masukkan nomor kartu anda menggunakan strip disetiap 4 angka")
    else:
        print("anda berhasil login!")
        break
        

while berjalan:
    print("selamat datang kevin!")
    print("1. perlihatkan saldo")
    print("2. deposit")
    print("3. tarik tunai")
    print("4. keluar")

    pilihan = input("silahkan pilih (1-4): ")

    match pilihan:
        case "1":
            sistem_bank.balance_data()
        case "2":
            sistem_bank.deposit()
        case "3":
            sistem_bank.withdraw()
        case "4":
            berjalan = False
        case _:
            print("terimakasih sudah memakai jasa kami!")

    