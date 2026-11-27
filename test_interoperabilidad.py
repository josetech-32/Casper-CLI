import sys
from Casper import interoperabilidad


def test_detectar_os_actual():
    os_detectado = interoperabilidad.detectar_os()
    assert os_detectado in ["Windows", "Linux/macOS"]


def test_ejecutar_comando_limpia_lineas():
    cmd = f'"{sys.executable}" -c "print(\'hola\\n\\n  mundo  \')"'
    salida = interoperabilidad.ejecutar_comando(cmd)
    assert isinstance(salida, list)
    assert "hola" in salida
    assert "mundo" in salida


def test_enumerar_sistema_estructura(monkeypatch):
    monkeypatch.setattr(
        interoperabilidad, "detectar_os", lambda: "Linux/macOS"
    )
    monkeypatch.setattr(
        interoperabilidad, "ejecutar_comando", lambda cmd: ["simulado"]
    )

    datos = interoperabilidad.enumerar_sistema()

    assert datos["sistema_operativo"] == "Linux/macOS"
    assert datos["hostname"] == "simulado"
    assert datos["usuario_actual"] == "simulado"
    assert isinstance(datos["interfaces_red"], list)
    assert isinstance(datos["puertos_escucha"], list)
    assert isinstance(datos["procesos_activos"], list)
    assert isinstance(datos["servicios_activos"], list)
    assert isinstance(datos["usuarios_sistema"], list)
