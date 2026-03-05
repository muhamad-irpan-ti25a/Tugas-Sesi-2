import math
harga_laptop = float(input("Harga Laptop :"))
tabungan_tiap_bulan = float(input("Jumlah Tabungan Tiap Bulan :"))

jumlah_bulan = math.ceil(harga_laptop / tabungan_tiap_bulan)

print(jumlah_bulan)