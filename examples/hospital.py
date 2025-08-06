from autopista import AutopistaDigital

def ejemplo_hospital():
    hospital = AutopistaDigital(
        nombre="Hospital San Marcos",
        velocidad=9,
        exposicion=8,
        resiliencia=3,
        conciencia=4
    )
    
    hospital.agregar_punto_quiebre("Bombas de insulina IoT", severidad=10)
    hospital.agregar_punto_quiebre("Historiales médicos en nube pública", severidad=9)
    hospital.agregar_punto_quiebre("Conexión ambulancias-radiobases", severidad=8)
    
    print(hospital.implantar_airbag("Bombas de insulina IoT"))
    print(hospital.rediseñar_asfalto("Historiales médicos en nube pública"))
    
    print("\nSIMULACIÓN DE NAVEGACIÓN ÉTICA:")
    print(hospital.navegar_curva("Bombas de insulina IoT"))
    print(hospital.navegar_curva("Historiales médicos en nube pública"))
    print(hospital.navegar_curva("Conexión ambulancias-radiobases"))
    
    print(hospital.manifesto_seguridad())

if __name__ == "__main__":
    ejemplo_hospital()
