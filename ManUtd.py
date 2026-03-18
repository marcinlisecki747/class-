class Klub:
    def __init__ (self,nazwa):
        self.nazwa = nazwa
        self.punkty = 0
        self.zwycięztwa = []
        self.porażki = []
        self.trofeum = []
        self.remisy = []
        self.zaw = ()
        self.bilans = []
        self.miejsce = []
        self.straconebr = []
        self.zdobytebr = []
        self.mecze = 30

    def podaj_nazwe(self):
        print(self.nazwa)

    def dodaj_punkty_por(self)->None:
        self.punkty += 0
    
    def dodaj_punkty_rem(self)->None:
        self.punkty += 7

    def dodaj_punkty_zw(self)->None:
        self.punkty += 45
        
    def pokaz_punkty(self):
        print(f"punkty: {self.punkty}")

    def zwyc(self,a:int)->None:
        self.zwycięztwa.append(a)
        print(f"zwycięstwa: {self.zwycięztwa}")

    def rem(self,a:int)->None:
        self.remisy.append(a)
        print(f"remisy: {self.remisy}")
    
    def por(self,a:int)->None:
        self.porażki.append(a)
        print(f"porażki:{self.porażki}")

    def strbr(self,a:int)->None:
        self.straconebr.append(a)
        print(f"stracone bramki:{self.straconebr}")

    def zdbr(self,a:int)->None:
        self.zdobytebr.append(a)
        print(f"zdobyte bramki:{self.zdobytebr}")
    
    def bilbr(self)->None:
        self.bilans = self.zdobytebr[0] - self.straconebr[0]
        print(f"bilans bramkowy:{self.bilans}")

    def tabela(self,a:int)->None:
        self.miejsce.append(a)
        print(f"miejsce w tabeli:{self.miejsce}")
    
    def srpunkty(self)->None:
        srp = self.punkty/self.mecze
        print(srp)

    def srbrzd(self)->None:
        srbz = self.zdobytebr[0]/self.mecze
        print(f"srednia zdobytych bramek na mecz: {srbz}")
    
    def srbrstr(self)->None:
        srbs = self.straconebr[0]/self.mecze
        print(f"srednia straconych bramek na mecz: {srbs}")

    def kolejny_mecz(self)->None:
        self.mecze += 1
        self.zwycięztwa[0] += 1
        self.zdobytebr[0] += 2
        self.punkty += 3
ul = Klub("Manchester United")
def info():
    ul.podaj_nazwe()
    print("w tym sezonie")
    ul.dodaj_punkty_por()
    ul.dodaj_punkty_rem()
    ul.dodaj_punkty_zw()
    ul.pokaz_punkty()
    ul.zwyc(15)
    ul.rem(7)
    ul.por(8)
    ul.strbr(41)
    ul.zdbr(54)
    ul.bilbr()
    ul.tabela(3)
    ul.srpunkty()
    ul.srbrzd()
    ul.srbrstr()
info()
ul.kolejny_mecz()
info()

