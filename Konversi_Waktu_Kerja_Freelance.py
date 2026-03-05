#non dinamis
jam = 5
menit = 45
upah_per_jam = 85000

jam_desimal = jam + (menit/60)

total_bayaran = jam_desimal * upah_per_jam

print("total bayaran : ", total_bayaran)


#dinamis
jam = int(input("Masukkan Jam :"))
menit = int(input("Masukkan Menit :"))
upah_per_jam = float(input("Masukkan Upah Per Jam :"))

jam_desimal = jam + (menit/60)

total_bayaran = jam_desimal * upah_per_jam

print("total bayaran : ", total_bayaran)