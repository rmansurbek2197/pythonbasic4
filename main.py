class MatnIshlaydigan:
    def __init__(self, matn):
        self.matn = matn

    def soz_chop(self):
        return self.matn.split()

    def teskari_matn(self):
        sozlar = self.soz_chop()
        teskari_sozlar = [soz[::-1] for soz in sozlar]
        return ' '.join(teskari_sozlar)

    def matnni_qayta_ishla(self):
        return self.teskari_matn()

def asosiy_funksiya():
    matn = input("Matn kiriting: ")
    matn_ishlaydigan = MatnIshlaydigan(matn)
    qayta_ishlangan_matn = matn_ishlaydigan.matnni_qayta_ishla()
    print("Teskari matn: ", qayta_ishlangan_matn)
    sozlar = matn_ishlaydigan.soz_chop()
    print("So'zlar: ", sozlar)
    for i, soz in enumerate(sozlar):
        print(f"{i+1}-so'z: {soz}")
    print("Matnni qayta ishlovchi dastur ishladi")

class SozIshlaydigan:
    def __init__(self, soz):
        self.soz = soz

    def sozni_teskari(self):
        return self.soz[::-1]

    def sozni_katta(self):
        return self.soz.upper()

    def sozni_kichik(self):
        return self.soz.lower()

    def soz_info(self):
        print(f"So'z: {self.soz}")
        print(f"Teskari so'z: {self.sozni_teskari()}")
        print(f"Katta so'z: {self.sozni_katta()}")
        print(f"Kichik so'z: {self.sozni_kichik()}")

def soz_info_funksiya(sozlar):
    for soz in sozlar:
        soz_ishlaydigan = SozIshlaydigan(soz)
        soz_ishlaydigan.soz_info()
        print()

def bosh_funksiya():
    asosiy_funksiya()
    matn = input("Matn kiriting: ")
    sozlar = matn.split()
    soz_info_funksiya(sozlar)

bosh_funksiya()