gaji_pokok = float(5000000)
tunjangan = float(750000)


potongan_bpjs = 0.02 * (gaji_pokok + tunjangan)

potongan_pajak = 0.05 * (gaji_pokok + tunjangan)

potongan = potongan_bpjs + potongan_pajak

gaji_bersih = gaji_pokok + tunjangan - potongan

print("potongan BPJS = ", potongan_bpjs)
print("potongan Pajak = ", potongan_pajak)
print("total gaji bersih : ", gaji_bersih)