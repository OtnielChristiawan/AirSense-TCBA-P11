def kategori_pm25(pm25):
    if pm25 < 0:
        raise ValueError("PM2.5 tidak boleh negatif")

    if pm25 <= 15:
        return "Baik"
    elif pm25 <= 55:
        return "Sedang"
    else:
        return "Tidak Sehat"