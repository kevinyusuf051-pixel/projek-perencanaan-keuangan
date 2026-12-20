class bank:   #class adalah cetakan (blueprint) untuk membuat objek dan class bank menjadi rancangan dasar sebuah sistem balance_data, deposit, withdraw kedalam satu wadah
    def __init__(self, balance=0):  # __init__ adalah methode konstruktor yang otomatis menjalankan perintah python saat objek baru dibuat dari (class). fungsinya untuk menyiapkan nilai awal milik objek tersebut.
        self.balance = balance

    def balance_data(self):   #self adalah referensi ke objek itu sendiri yang sedang dipakai. Saat menulis self.balance = balance, artinya kamu menyimpan balance sebagai milik objek spesifik tersebut (bukan variabel global terpisah). Jadi, kalau kamu punya dua objek berbeda—misalnya akun_budi = bank(10000) dan akun_sari = bank(50000)—self.balance milik Budi dan Sari tidak akan saling tertukar.
        print(f"saldo anda saat ini Rp.{self.balance:,.2f}")

    def deposit(self):
        try:
            jumlah = float(input("masukkan nominal yang ingin anda deposit: "))
        except ValueError:
            return
        
        if jumlah < 10000: 
            print("tidak bisa mendeposit. silahkan masukkan diatas minimal 10000")
            return
        else:
            self.balance += jumlah

    def withdraw(self):
        try:
            jumlah = float(input("masukkan nominal yang ingin anda tarik: "))
        except ValueError:
            return
        
        if jumlah > self.balance:
            print("saldo anda tidak cukup untuk ditarik")
            return
        elif jumlah < 0:
            print("tidak valid. coba lagi")
            return
        else:
            self.balance -= jumlah


    
