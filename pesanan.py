def proses_pesanan(inventori, pesanan):
    """
    Memproses pesanan pelanggan.

    Parameter:
        inventori (dict)
        pesanan (list)

    Return:
        tuple
    """

    jumlah_bil = 0

    buku_gagal = []

    for id_buku in pesanan:

        if id_buku not in inventori:

            print("Ralat :", id_buku, "tidak wujud.")

            buku_gagal.append(id_buku)

        else:

            tajuk, harga, stok = inventori[id_buku]

            if stok > 0:

                jumlah_bil += harga

                stok -= 1

                inventori[id_buku] = (tajuk, harga, stok)

            else:

                print("Maaf,", tajuk, "habis stok.")

                buku_gagal.append(id_buku)

    return inventori, jumlah_bil, buku_gagal