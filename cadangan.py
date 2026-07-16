def analisis_genre(genre_ahmad, genre_siti):
    """
    Melakukan analisis genre menggunakan operasi set.

    Parameter:
        genre_ahmad (set)
        genre_siti (set)

    Return:
        tuple
    """

    persilangan = genre_ahmad.intersection(genre_siti)

    perbezaan = genre_ahmad.difference(genre_siti)

    semua_genre = genre_ahmad.union(genre_siti)

    return persilangan, perbezaan, semua_genre