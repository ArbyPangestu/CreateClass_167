class karyawan :

    def __init__(self, nama = str, jabatan = str, gaji = float):
        self.nama = nama
        self.jabatan = jabatan
        self.gaji = gaji

    def tampilkan_info(self):
        return f"Nama :{self.nama}\njabatan ={self.jabatan}\ngaji = {self.gaji}"

    def naikan_gaji(self, tambah:int):
        self.gaji += tambah

try :
    nama = input("Isikan Nama : ")
    jabatan = input ("Isikan Jabatan")
    gaji = int (input("Isikan Gaji"))

    karyawan1 = karyawan(nama=nama, gaji=gaji, jabatan=jabatan)

    print(karyawan1.tampilkan_info())
    print("Gaji awal")
    print(karyawan1.gaji)
    print("Gaji setelah ditambah")
    karyawan1.naikan_gaji(400000)
    print(karyawan1.gaji)

except ValueError :
    print(" nilai gaji harus berupa angka")