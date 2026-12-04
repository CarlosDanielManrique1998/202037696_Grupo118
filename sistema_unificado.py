import time


MAPA_BME680 = {
    "0x60": {"nombre": "Filtro", "status": True, "calib": 12, "lim": 100},
    "0x61": {"nombre": "Gas", "status": True, "calib": 55, "lim": 200},
    "0x62": {"nombre": "Humedad", "status": False, "calib": 88, "lim": 90},
}

ALIAS_BME680 = {
    "filtro": "0x60",
    "gas": "0x61",
    "humedad": "0x62",
}

REGISTRO_MPU6050 = {
    "0x3B": {"nombre": "ACCEL_XOUT_H", "mascara": 0xFF, "hz": 1000},
    "0x3D": {"nombre": "ACCEL_YOUT_H", "mascara": 0xFF, "hz": 1000},
    "0x6B": {"nombre": "PWR_MGMT_1", "mascara": 0x40, "hz": 100},  # sleep
}


def monitorear_baterias(voltios=19.5, max_ciclos=5):
    activo = True
    ciclo = 1
    while activo and ciclo <= max_ciclos:
        print(f"Ciclo {ciclo} | Voltaje: {voltios:.1f}V")
        if voltios > 30:
            print("PELIGRO: Sobretension extrema. Fusible abierto.")
            activo = False
            break
        elif voltios < 21:
            print("Proteccion: Desconexion por descarga profunda.")
            voltios += 1.0
        elif voltios <= 27.5:
            print("Proteccion: Sistema en flotacion segura.")
            voltios += 0.2
        else:
            print("Proteccion: Disipador termico activado.")
            voltios -= 1.5
        ciclo += 1


def controlar_esterilizacion(temperatura=114, max_ciclos=3):
    sistema_activo = True
    ciclo = 0
    while sistema_activo and ciclo < max_ciclos:
        error_sensor = False
        if error_sensor:
            print("PARADA: Falla del sensor.")
            sistema_activo = False
        elif temperatura > 130:
            print("ALERTA: Parada por sobretemperatura.")
            sistema_activo = False
        elif temperatura < 115:
            print("Estado: Calentando resistencia.")
            temperatura += 2
        elif temperatura <= 121:
            print("Estado: Esterilizacion - Fase estable.")
        else:
            print("Estado: Enfriamiento activo.")
            temperatura -= 3
        ciclo += 1
        time.sleep(0.5)


def validar_frecuencia_red(frecuencias_nodo):
    for frecuencia_actual in frecuencias_nodo:
        if frecuencia_actual < 59.5 or frecuencia_actual > 60.5:
            print("DESFASE DETECTADO EN EL INVERSOR SOLAR")
            return False
    return True


def consultar_bme680(entrada):
    clave = ALIAS_BME680.get(entrada.strip().lower(), entrada.strip().lower())
    return MAPA_BME680.get(clave, "Registro no encontrado.")


def consultar_mpu6050(direccion):
    return REGISTRO_MPU6050.get(direccion.strip(), "Registro MPU no encontrado.")


if __name__ == "__main__":
    monitorear_baterias()
    controlar_esterilizacion()
    print(consultar_bme680("gas"))
    print(consultar_mpu6050("0x6B"))
    historial_freq = [60.1, 59.9, 60.0, 59.6, 60.4] * 800
    print("Frecuencia OK:", validar_frecuencia_red(historial_freq))
