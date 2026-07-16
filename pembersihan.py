def bersihkan_data(data_mentah):
    """
    Membersihkan data mentah dan membina senarai buku.

    Parameter:
        data_mentah (str): Data inventori dalam bentuk string.

    Return:
        list: Senarai data buku yang telah dibersihkan.
    """

    data_mentah = data_mentah.strip()

    senarai_buku = data_mentah.split(",")

    data_bersih = []

    for buku in senarai_buku:

        buku = buku.strip()

        data = buku.split(":")

        if len(data) != 4:
            print("Ralat format data :", buku)
            continue

        try:

            id_buku = data[0].upper()
            tajuk = data[1].title()
            harga = float(data[2])
            stok = int(data[3])

            data_bersih.append((id_buku, tajuk, harga, stok))

        except ValueError:

            print("Ralat penukaran data :", buku)

    return data_bersih