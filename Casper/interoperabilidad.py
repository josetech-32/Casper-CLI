import json
import platform
import subprocess


def detectar_os():
    sistema = platform.system()
    if sistema == "Windows":
        return "Windows"
    elif sistema in ["Linux", "Darwin"]:
        return "Linux/macOS"
    else:
        raise OSError(f"Sistema operativo no compatible: {sistema}")


def ejecutar_comando(cmd):
    try:
        resultado = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True,
            encoding='utf-8',
            errors='ignore'
        )
        return [
            line.strip()
            for line in resultado.stdout.splitlines()
            if line.strip()
        ]
    except Exception as e:
        return [f"Error: {str(e)}"]


def enumerar_sistema():
    os_actual = detectar_os()
    datos = {
        "sistema_operativo": os_actual,
        "hostname": "",
        "usuario_actual": "",
        "interfaces_red": [],
        "puertos_escucha": [],
        "procesos_activos": [],
        "servicios_activos": [],
        "usuarios_sistema": []
    }

    if os_actual == "Windows":
        h = ejecutar_comando('powershell -Command "$env:COMPUTERNAME"')
        datos["hostname"] = h[0] if h else ""
        u = ejecutar_comando('powershell -Command "$env:USERNAME"')
        datos["usuario_actual"] = u[0] if u else ""
        datos["interfaces_red"] = ejecutar_comando(
            'powershell -Command "Get-NetIPAddress | '
            'Select-Object IPAddress, InterfaceAlias"'
        )
        datos["puertos_escucha"] = ejecutar_comando(
            'powershell -Command "Get-NetTCPConnection -State Listen | '
            'Select-Object LocalAddress, LocalPort"'
        )
        datos["procesos_activos"] = ejecutar_comando(
            'powershell -Command "Get-Process | Select-Object Id, Name"'
        )
        datos["servicios_activos"] = ejecutar_comando(
            'powershell -Command "Get-Service | '
            'Where-Object Status -eq \'Running\' | '
            'Select-Object Name, Status"'
        )
        datos["usuarios_sistema"] = ejecutar_comando(
            'powershell -Command "Get-LocalUser | '
            'Select-Object Name, Enabled"'
        )
    else:
        h = ejecutar_comando("hostname")
        datos["hostname"] = h[0] if h else ""
        u = ejecutar_comando("whoami")
        datos["usuario_actual"] = u[0] if u else ""
        datos["interfaces_red"] = ejecutar_comando("ip addr || ifconfig")
        datos["puertos_escucha"] = ejecutar_comando(
            "ss -tlnp || netstat -tlnp"
            )
        datos["procesos_activos"] = ejecutar_comando("ps aux")
        datos["servicios_activos"] = ejecutar_comando(
            "systemctl list-units --state=running --no-pager"
        )
        datos["usuarios_sistema"] = ejecutar_comando("cat /etc/passwd")

    return datos


if __name__ == "__main__":
    print(json.dumps(enumerar_sistema(), indent=4, ensure_ascii=False))
