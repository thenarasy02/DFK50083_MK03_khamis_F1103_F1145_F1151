from pembersihan import bersihkan_data
from inventori import bina_inventori
from inventori import kemaskini_stok
from cadangan import analisis_genre
from pesanan import proses_pesanan


data_mentah = " b031:pYtHon gUeRiLa:27.50:20 , b032:dAtA aNaLyTiCs pRo:88.90:2 , b033:aSas kEsIhAtAn dAtA:60.00:0 "



data_bersih = bersihkan_data(data_mentah)



inventori = bina_inventori(data_bersih)

print("==============================================")
print("             INVENTORI ASAL")
print("==============================================")

for id_buku, maklumat in inventori.items():

    print("{:<8} {:<28} RM {:>6.2f}   Stok : {:>3}".format(
        id_buku,
        maklumat[0],
        maklumat[1],
        maklumat[2]
    ))



kemaskini_stok(inventori, "B032", 10)

print("\n==============================================")
print("       INVENTORI SELEPAS TAMBAH STOK")
print("==============================================")

for id_buku, maklumat in inventori.items():

    print("{:<8} {:<28} RM {:>6.2f}   Stok : {:>3}".format(
        id_buku,
        maklumat[0],
        maklumat[1],
        maklumat[2]
    ))


# -----------------------------
# Analisis Genre
# -----------------------------

genre_ahmad = {"Teknologi", "Sains", "Biografi", "Fiksyen"}

genre_siti = {"Masakan", "Sains", "Novel", "Teknologi", "Kesihatan"}

persilangan, perbezaan, semua_genre = analisis_genre(
    genre_ahmad,
    genre_siti
)


# -----------------------------
# Pesanan
# -----------------------------

pesanan = ["B031", "B033", "B031", "B999"]

inventori, jumlah_bil, buku_gagal = proses_pesanan(
    inventori,
    pesanan
)



print("\n==============================================")
print("          INVENTORI SELEPAS PESANAN")
print("==============================================")

for id_buku, maklumat in inventori.items():

    print("{:<8} {:<28} RM {:>6.2f}   Stok : {:>3}".format(
        id_buku,
        maklumat[0],
        maklumat[1],
        maklumat[2]
    ))

print("\n==============================================")
print("            ANALISIS GENRE")
print("==============================================")

print("Genre kedua-dua pelanggan :", persilangan)

print("Genre Ahmad sahaja        :", perbezaan)

print("Semua genre               :", semua_genre)

print("\n==============================================")

print("Jumlah Bil : RM {:.2f}".format(jumlah_bil))

print("Buku Gagal Dibeli :", buku_gagal)