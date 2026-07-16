def bina_inventori(data_bersih):
    """
    Membina kamus inventori daripada data yang telah dibersihkan.

    Parameter:
        data_bersih (list)

    Return:
        dict
    """

    inventori = {}

    for id_buku, tajuk, harga, stok in data_bersih:

        inventori[id_buku] = (tajuk, harga, stok)

    return inventori


def kemaskini_stok(inventori, id_buku, jumlah_tambahan):
    """
    Menambah stok buku secara dinamik.

    Parameter:
        inventori (dict)
        id_buku (str)
        jumlah_tambahan (int)

    Return:
        dict
    """

    id_buku = id_buku.upper()

    if id_buku in inventori:

        tajuk, harga, stok = inventori[id_buku]

        stok += jumlah_tambahan

        inventori[id_buku] = (tajuk, harga, stok)

    else:

        print("ID Buku tidak dijumpai.")

    return inventori