# Tarea 3 - Mapa de registros I2C del sensor BME680
mapa_bme680 = {
    "0x60": {
        "nombre": "Configuracion de Filtro",
        "status": True,
        "calib_val": 12,
        "limit": 100
    },
    "0x61": {
        "nombre": "Control de Gas",
        "status": True,
        "calib_val": 55,
        "limit": 200
    },
    "0x62": {
        "nombre": "Datos de Humedad",
        "status": False,
        "calib_val": 88,
        "limit": 90
    }
}

alias_registros = {
    "filtro": "0x60",
    "configuracion de filtro": "0x60",
    "gas": "0x61",
    "control de gas": "0x61",
    "humedad": "0x62",
    "datos de humedad": "0x62"
}

MAX_INTENTOS = 3
intentos_realizados = 0

while intentos_realizados < MAX_INTENTOS:
    entrada = input("Ingrese direccion o nombre: ").strip().lower()
    dir_hex = alias_registros.get(entrada, entrada)
    registro_encontrado = mapa_bme680.get(dir_hex)

    if registro_encontrado is not None:
        print(f"[OK] Registro encontrado: {dir_hex.upper()}")
        print(registro_encontrado)
        break
    else:
        intentos_realizados += 1
        print(f"[ERROR] El registro '{entrada}' no existe.")
