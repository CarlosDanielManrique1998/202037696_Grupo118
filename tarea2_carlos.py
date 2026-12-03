# Tarea 2 - Control de voltaje en banco de baterias (Sensor INA219)
chequeo_baterias = True
voltios = 19.5  # Voltaje inicial para recorrer el ciclo
ciclo_actual = 1
limite_muestreo = 15

print("Iniciando monitoreo de planta...")

while chequeo_baterias and ciclo_actual <= limite_muestreo:
    print(f"Ciclo {ciclo_actual} | Lectura del sensor: {voltios:.1f}V")

    if voltios > 30:
        print("  -> PELIGRO: Sobretension extrema. Fusible abierto.")
        chequeo_baterias = False
        break
    elif voltios < 21:
        print("  -> Proteccion: Desconexion de carga por descarga profunda.")
        voltios += 1.0
    elif 21 <= voltios <= 27.5:
        print("  -> Proteccion: Sistema operativo en flotacion segura.")
        voltios += 0.2
    else:
        print("  -> Proteccion: Disipador termico activado por calentamiento.")
        voltios -= 1.5

    ciclo_actual += 1
    print("-" * 50)

print("Protocolo de monitoreo finalizado exitosamente.")
