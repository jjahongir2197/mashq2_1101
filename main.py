class Avtomobil:
    def __init__(self, brend, model, yil, tezlik=0):
        self.brend = brend
        self.model = model
        self.yil = yil
        self.tezlik = tezlik

    def tezlashtir(self, qiymat):
        self.tezlik += qiymat
        print(f"Tezlik oshirildi: {self.tezlik} km/soat")

    def sekinlashtir(self, qiymat):
        if self.tezlik - qiymat >= 0:
            self.tezlik -= qiymat
        else:
            self.tezlik = 0
        print(f"Tezlik kamaydi: {self.tezlik} km/soat")

    def malumot(self):
        return f"{self.brend} {self.model}, {self.yil}-yil, Tezlik: {self.tezlik} km/soat"


avto = Avtomobil("Chevrolet", "Malibu", 2023)
print(avto.malumot())

avto.tezlashtir(60)
avto.tezlashtir(20)
avto.sekinlashtir(30)

print(avto.malumot())
