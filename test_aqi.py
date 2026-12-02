
import pytest
from aqi import kategori_pm25


def test_pm25_nilai_0():
    assert kategori_pm25(0) == "Baik"


def test_pm25_batas_baik():
    assert kategori_pm25(15) == "Baik"


def test_pm25_sedang():
    assert kategori_pm25(30) == "Sedang"


def test_pm25_batas_sedang():
    assert kategori_pm25(55) == "Sedang"


def test_pm25_tidak_sehat():
    assert kategori_pm25(60) == "Tidak Sehat"


def test_pm25_negatif():
    with pytest.raises(ValueError):
        kategori_pm25(-1)
