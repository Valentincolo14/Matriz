import random
import time
import math

# Función para crear matriz de 1000x1000 con valores aleatorios 0-255
def crear_matriz(filas, columnas):
    return [[random.randint(0, 255) for _ in range(columnas)] for _ in range(filas)]

# Medición del tiempo de creación
inicio_creacion = time.time()
matriz = crear_matriz(1000, 1000)
tiempo_creacion = time.time() - inicio_creacion

print("\nPrimera fila completa:")
print(matriz[0])
print(f"Tiempo de creación de matriz: {tiempo_creacion:.4f} segundos")

def calcular_estadisticas(matriz):
    # Aplanar la matriz
    valores = [valor for fila in matriz for valor in fila]
    n = len(valores)
    
    # Cálculo de mínimo y máximo
    minimo = min(valores)
    maximo = max(valores)
    
    # Cálculo de la media
    media = sum(valores) / n
    
    # Cálculo de la desviación estándar
    suma_cuadrados = sum((x - media) ** 2 for x in valores)
    desviacion = math.sqrt(suma_cuadrados / n)
    
    return minimo, maximo, media, desviacion

# Medición del tiempo de cálculo
inicio_calculo = time.time()
minimo, maximo, media, desviacion = calcular_estadisticas(matriz)
tiempo_calculo = time.time() - inicio_calculo

print("\nEstadísticas calculadas sin librerías:")
print(f"Mínimo: {minimo}")
print(f"Máximo: {maximo}")
print(f"Media: {media:.2f}")
print(f"Desviación estándar: {desviacion:.2f}")
print(f"Tiempo de cálculo: {tiempo_calculo:.4f} segundos")

def aplanar_matriz(matriz):
    return [valor for fila in matriz for valor in fila]

# Aplanar la matriz
matriz_aplanada = aplanar_matriz(matriz)

# Guardar en archivo
nombre_archivo = "matriz_1000x1000.txt"
inicio_guardado = time.time()

with open(nombre_archivo, 'w') as f:
    for valor in matriz_aplanada:
        f.write(f"{valor}\n")

tiempo_guardado = time.time() - inicio_guardado

print(f"\nTiempo para guardar matriz en archivo: {tiempo_guardado:.4f} segundos")
print(f"Archivo guardado como: {nombre_archivo}")