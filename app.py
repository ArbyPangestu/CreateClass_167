class persegiPanjang :

    def _init_(self, p, l):
        self.p = p
        self.l = l 

        def luaspersegiPanjang(self) : 
            return self.p * self.l
        
        def kelilingpersegiPanjang(self) :
            return 2 * (self.p + self.l)
        
        def _str_(self):
            return f"persegi panjang dibuat dengaan panjang = {self.p} dan lebar = {self.l}"
        
try :

            panjang = int(input("isikan panjang : "))
            lebar = int(input("isikan lebar : "))

            pp = persegiPanjang(panjang, lebar)

            luas = pp.luaspersegipanjang()
            print(f"luas persegi panjang: {luas}")
            keliling = pp.kelilingpersegipanjang()
            print(f"keliling persegi panjang: {luas}")

except ValueError :
    print("Input harus berupa angka")