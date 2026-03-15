### SIMULASI PABRIK OTOMOTIF ###

### NAMA    : M. MUSTHOFA MASYHUR           DOSEN PENGAMPU  : MUHAMMAD AFFANDES, S.T, M.T.
### NIM     : 12550111055                   MATA KULIAH     : PEMROGRAMAN BERORIENTASI OBJEK
### KELAS   : B                             TUGAS           : 5 

from Error_bank import ConnectionError, MoneyError


class Machine:
    def __init__(self, state, money, transaction):
        self.state = state
        self.money = money
        self.transaction = transaction

    def maintenance(self):
        if self.state != "Ready":
            raise ConnectionError("\nINFORMATION: Mohon maaf, mesin masih dalam pemeliharaan!!\n")
        
        return ("\nMesin siap\n")

    def money_state(self):
        if self.money > 0:
            return ("\nLoading.....\n")
        
        raise MoneyError("ERROR: Saldo di mesin ATM kurang!! tekan tombol bantuan untuk melapor kepada petugas terdekat!!")
    
    def transaction_state(self):
        print("Transaksi berhasil!!")


    
