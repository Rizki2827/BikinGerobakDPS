print("Gerobak Fried Ciken Tyren")
print(30 * '-')
print('KODE', ' ', 'Jenis', ' ', 'Harga')
print('D', '    ', 'Dada',  '   ', 'Rp.2500')
print('P', '    ', 'Paha',  '   ', 'Rp.2000')
print('S', '    ', 'Sayap', '  ', 'Rp.1500')
print(30 * '-')

banyak_jenis = int(input("Banyak Jenis : "))
kdp = []
bnp = []
jnp = []
hrg = []
jml = []

for i in range(1, banyak_jenis + 1):
    print(f"Jenis ke - {i}")
    kdp.append(input("Kode Potong [D/P/S] : "))
    bnp.append(int(input("Banyak Potong : ")))

    if kdp[i-1] == 'D' or kdp[i-1] == 'd':
        jnp.append("Dada")
        hrg.append(2500)
        jml.append(bnp[i-1] * 2500)
    
    elif kdp[i-1] == 'P' or kdp[i-1] == 'p':
        jnp.append("Paha")
        hrg.append(2000)
        jml.append(bnp[i-1] * 2000)
    
    elif kdp[i-1] == 'S' or kdp[i-1] == 's':
        jnp.append("Sayap")
        hrg.append(1500)
        jml.append(bnp[i-1] * 1500)
    else:
        jnp.append('unknown')
        hrg.append(0)
        jml.append(bnp[i-1] * 1500)    

print("Gerobak Fried Ciken Tyren")
print(30 * '-')
print("No   Jenis     Harga    Banyak   Jumlah")
print("     Potong    Satuan   Beli     Harga ")
print(30 * '-')

a = 0
while a < banyak_jenis:
    print("%i    %s       %s      %i        %i" % (a+1, jnp[a], hrg[a], bnp[a], jml[a]))
    a = a+1
    
jumlahbay = sum(jml)
pjk = jumlahbay * 0.1
totbay = jumlahbay + pjk

print(30 * '-')

#print(f"Jumlah Bayar {int(jumlahbay)} Pajak {int(pjk)} Total Bayar {int(totbay)}")
print('Jumlah Bayar Rp.', jumlahbay)
print('Pajak 10%    Rp.', int(pjk))
print('Total Bayar  Rp.', int(totbay))



#kdp = kode potong
#bnp = banyak potong
#jnp = jenis potong
#hrg = harga
#jml = jumlah