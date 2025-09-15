HSB = 0
while HSB <= 0 :
    HSB = input('Harga Satuan Barang : Rp ') #HPB==>Harga Satuan Barang
    HSB = int(HSB)
    if HSB <= 0:
        print('Harga Satuan Barang Error')

BB = 0
while BB <= 0 :
    BB = input('Banyak Barang : ') #BB==>Banyak Barang
    BB = int(BB)
    if BB <= 0 :
        print("Berat Barang Error")

print ('test')
HPB = int(HSB) * int(BB) #HPB ==>Harga Penjualan Barang
print("Harga Penjualan Barang : Rp ", HPB)
PPN = HPB * 0.11
print("Harga PPN 11% : Rp " , PPN)
HPBSPPPN = int(HPB) + int(PPN) #HPBSPPN ==>Harga Penjualan Barang Setelah PPN
print("Harga Penjualan Barang Setelah PPN : Rp ", HPBSPPPN)