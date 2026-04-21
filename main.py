class Kitob:
    def __init__(self, nomi, muallifi, janri, soni):
        self.nomi = nomi
        self.muallifi = muallifi
        self.janri = janri
        self.soni = soni

class Kitobxona:
    def __init__(self):
        self.kitoblar = []

    def kitob_qoshish(self, kitob):
        self.kitoblar.append(kitob)

    def kitob_ochirish(self, kitob_nomi):
        for kitob in self.kitoblar:
            if kitob.nomi == kitob_nomi:
                self.kitoblar.remove(kitob)
                return
        print("Kitob topilmadi")

    def kitob_qidirish(self, kitob_nomi):
        for kitob in self.kitoblar:
            if kitob.nomi == kitob_nomi:
                return kitob
        return None

    def kitoblar_royxati(self):
        for kitob in self.kitoblar:
            print(f"Kitob nomi: {kitob.nomi}, Muallifi: {kitob.muallifi}, Janri: {kitob.janri}, Soni: {kitob.soni}")

class Loyiha:
    def __init__(self):
        self.kitobxona = Kitobxona()

    def bosh_menyu(self):
        while True:
            print("1. Kitob qo'shish")
            print("2. Kitob o'chirish")
            print("3. Kitob qidirish")
            print("4. Kitoblar ro'yxati")
            print("5. Chiqish")
            tanlov = input("Tanlovni kiriting: ")
            if tanlov == "1":
                self.kitob_qoshish()
            elif tanlov == "2":
                self.kitob_ochirish()
            elif tanlov == "3":
                self.kitob_qidirish()
            elif tanlov == "4":
                self.kitoblar_royxati()
            elif tanlov == "5":
                break
            else:
                print("Noto'g'ri tanlov")

    def kitob_qoshish(self):
        nomi = input("Kitob nomi: ")
        muallifi = input("Kitob muallifi: ")
        janri = input("Kitob janri: ")
        soni = int(input("Kitob soni: "))
        kitob = Kitob(nomi, muallifi, janri, soni)
        self.kitobxona.kitob_qoshish(kitob)
        print("Kitob qo'shildi")

    def kitob_ochirish(self):
        kitob_nomi = input("Kitob nomi: ")
        self.kitobxona.kitob_ochirish(kitob_nomi)

    def kitob_qidirish(self):
        kitob_nomi = input("Kitob nomi: ")
        kitob = self.kitobxona.kitob_qidirish(kitob_nomi)
        if kitob:
            print(f"Kitob nomi: {kitob.nomi}, Muallifi: {kitob.muallifi}, Janri: {kitob.janri}, Soni: {kitob.soni}")
        else:
            print("Kitob topilmadi")

    def kitoblar_royxati(self):
        self.kitobxona.kitoblar_royxati()

loyiha = Loyiha()
loyiha.bosh_menyu()