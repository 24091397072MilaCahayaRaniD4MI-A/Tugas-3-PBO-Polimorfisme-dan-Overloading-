#Superclass
class Transportasi:
    def bergerak(self):
        print("Tranportasi bergerak...")

#Subclass
class Mobil(Transportasi):
    def bergerak(self):
        print("Mobil bergerak di jalan raya.")

class Kapal(Transportasi):
    def bergerak(self):
        print("Kapal berlayar di laut.")

class Pesawat(Transportasi):
    def bergerak(self):
        print("Pesawat terbang di udara.")

#Poliforfisme
daftar_tranportasi = [Mobil(), Kapal(), Pesawat()]
for h in daftar_tranportasi:
    h.bergerak()
