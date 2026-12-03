import time


# Diccionario del sensor BME680 (Aporte Carlos Manrique)
mapa_bme680 = {
    "0x60": {"nombre": "Filtro", "status": True, "calib_val": 12, "limit": 100},
    "0x61": {"nombre": "Gas", "status": True, "calib_val": 55, "limit": 200},
    "0x62": {"nombre": "Humedad", "status": False, "calib_val": 88, "limit": 90}
}

alias_bme680 = {
    "filtro": "0x60",
    "gas": "0x61",
    "humedad": "0x62"
}

# Diccionario del sensor MPU6050 (Aporte Jonathan Castaneda)
registro_mpu = {
    "0x3B": {"register_name": "ACCEL_XOUT_H", "bit_mask": 0xFF, "rate": 1000},
    "0x3D": {"register_name": "ACCEL_YOUT_H", "bit_mask": 0xFF, "rate": 1000},
    "0x6B": {"register_name": "PWR_MGMT_1", "bit_mask": 0x40, "rate": 100}
}


def monitorear_baterias():
    chequeo_baterias = True
    voltios = 19.5
    ciclo_actual = 1
    limite_muestreo = 5

    while chequeo_baterias and ciclo_actual <= limite_muestreo:
        print(f"Ciclo {ciclo_actual} | Voltaje: {voltios:.1f}V")
        if voltios > 30:
            print("PELIGRO: Sobretension extrema. Fusible abierto.")
            chequeo_baterias = False
            break
        elif voltios < 21:
            print("Proteccion: Desconexion por descarga profunda.")
            voltios += 1.0
        elif 21 <= voltios <= 27.5:
            print("Proteccion: Sistema en flotacion segura.")
            voltios += 0.2
        else:
            print("Proteccion: Disipador termico activado.")
            voltios -= 1.5
        ciclo_actual += 1


def control_esterilizacion():
    temperatura = 114
    for ciclo in range(1, 4):
        if temperatura > 130:
            print("ALERTA: Parada por sobretemperatura.")
            break
        elif temperatura < 115:
            print("Calentando resistencia...")
            temperatura += 2
        elif 115 <= temperatura <= 121:
            print("Esterilizacion en fase estable.")
        else:
            print("Enfriamiento activo.")
            temperatura -= 3
        time.sleep(0.5)


def validar_frecuencia_red(frecuencias_nodo):
    for frecuencia_actual in frecuencias_nodo:
        if frecuencia_actual < 59.5 or frecuencia_actual > 60.5:
            print("DESFASE DETECTADO EN EL INVERSOR SOLAR")
            return False
    return True


def consultar_bme680(dato):
    clave = alias_bme680.get(dato.strip().lower(), dato.strip().lower())
    registro = mapa_bme680.get(clave)
    if registro:
        print(f"Registro {clave}: {registro}")
    else:
        print("Registro no encontrado.")


if __name__ == "__main__":
    print("--- 1. MONITOREO DE BATERIAS ---")
    monitorear_baterias()
    print("\n--- 2. CONTROL ESTERILIZACION ---")
    control_esterilizacion()
    print("\n--- 3. CONSULTA SENSOR BME680 ---")
    consultar_bme680("gas")
    print("\n--- 4. VALIDACION FRECUENCIA RED ---")
    historial_freq = [60.1, 59.9, 60.0, 59.6, 60.4] * 800
    print("Frecuencia OK:", validar_frecuencia_red(historial_freq))
