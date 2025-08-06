# 🛣️ Autopista Digital v3.3.0

**"Donde la ética es el asfalto"**

```python
from autopista import AutopistaDigital

# Inicializar sistema
sistema = AutopistaDigital(
    nombre="Infraestructura Crítica",
    velocidad=8,
    exposicion=7,
    resiliencia=5,
    conciencia=6
)

print(f"Riesgo calculado: {sistema.calcular_riesgo():.2f}")
