#non dinamis
Jarak_perjalanan_per_KM = 180 
harga_bensin = 13000

besin_1_liter_untuk_km = 40

jarak = Jarak_perjalanan_per_KM / besin_1_liter_untuk_km

total_biaya_bensin = jarak * harga_bensin

print(total_biaya_bensin)

#dinamis
Jarak_perjalanan_per_KM = float(input("Jarak dalam satuan Kilo Meter : "))
harga_bensin = 13000

besin_1_liter_untuk_km = 40

jarak = Jarak_perjalanan_per_KM / besin_1_liter_untuk_km

total_biaya_bensin = jarak * harga_bensin

print(total_biaya_bensin)
