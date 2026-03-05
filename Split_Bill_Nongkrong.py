#tidak dinamis
total_tagihan = 347500
total_orang = 3

pajak = total_tagihan * 0.10

hasil_tambah_pajak = total_tagihan + pajak

total_tagihan_terbaru = (pajak + total_tagihan)/total_orang

print("Total Bayar Sebelum Pajak = ", total_tagihan)
print("Pajak 10%= ", pajak)
print("Pajak ditambah Total Tagihan= ", hasil_tambah_pajak)
print("Total Bayar untuk masing-masing orang =", total_tagihan_terbaru )




#dinamis
total_tagihan = float(input("Masukkan Tagihan :"))
total_orang = float(input("Masukkan Jumlah Orang :"))

pajak = total_tagihan * 0.10

hasil_tambah_pajak = total_tagihan + pajak

total_tagihan_terbaru = (pajak + total_tagihan)/total_orang

print("Total Bayar Sebelum Pajak = ", total_tagihan)
print("Pajak 10%= ", pajak)
print("Pajak ditambah Total Tagihan= ", hasil_tambah_pajak)
print("Total Bayar untuk masing-masing orang =", total_tagihan_terbaru )