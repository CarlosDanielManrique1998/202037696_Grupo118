registro_mpu = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H", 
        "bit_mask": 0xFF, 
        "sampling_rate": 1000
    }, 
    "0x3D": {
        "register_name": "ACCEL_YOUT_H", 
        "bit_mask": 0xFF, 
        "sampling_rate": 1000
    }, 
    "0x6B": {
        "register_name": "PWR_MGMT_1", 
        "bit_mask": 0x40, # Máscara para el bit de suspensión (SLEEP)
        "sampling_rate": 100   # Tasa ajustada a valor numérico entero
    }
}
