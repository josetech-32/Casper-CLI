from Casper import metadatos


def test_info_archivo_txt(tmp_path):
    archivo = tmp_path / "prueba.txt"
    archivo.write_text("Prueba de metadatos", encoding="utf-8")
    res = metadatos.info_archivo(str(archivo))
    assert isinstance(res, dict)
    assert len(res) > 0


def test_info_archivo_tamano(tmp_path):
    archivo = tmp_path / "datos.txt"
    archivo.write_text("123456789", encoding="utf-8")
    res = metadatos.info_archivo(str(archivo))
    assert res is not None


def test_info_archivo_nombre(tmp_path):
    archivo = tmp_path / "archivo_test.txt"
    archivo.write_text("contenido", encoding="utf-8")
    res = metadatos.info_archivo(str(archivo))
    assert "archivo_test.txt" in str(res)
