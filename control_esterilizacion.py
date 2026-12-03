# Inicialización de variables
sistema_activo = True
temperatura = 100   # Este valor lo pongo para iniciar el ejemplo
frecuencia_muestreo = 1 # Hz

while sistema_activo:
    # Simulación de lectura del sensor MAX31855
    error_sensor = False  # aquí se debería leer el estado real del sensor

    if error_sensor:
        print("PARADA: Falla del sensor (Termopar abierto/corto SCC/SCV)")
        sistema_activo = False

    elif temperatura > 130:
        print("ALERTA CRÍTICA: Parada de emergencia por sobretemperatura")
        sistema_activo = False

    elif temperatura < 115:
        print("Estado: Calentando resistencia")
        temperatura += 2  # incremento simulado

    elif 115 <= temperatura <= 121:
        print("Estado: Esterilización - Fase estable")
        # En fase estable NO se modifica la temperatura
        # Se mantiene el ciclo de espera
        pass

    elif temperatura > 121:
        print("Estado: Enfriamiento activo - Válvula de alivio ON")
        temperatura -= 3  # decremento simulado

    # Simulación de frecuencia de muestreo (1 Hz)
    import time
    time.sleep(1 / frecuencia_muestreo)
