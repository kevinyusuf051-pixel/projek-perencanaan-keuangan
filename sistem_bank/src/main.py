class bank:   
    def __init__(self, balance=0):  
        self.balance = balance

    def balance_data(self):   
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


    
