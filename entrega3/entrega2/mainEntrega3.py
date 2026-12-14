"""
Ajedrez en consola - Fundamentos de la Programación (Entrega 3).

Qué hace: Partida de ajedrez entre dos jugadores en consola con validación de 
reglas, detección de jaque, jaque mate y tablas, gestión robusta de errores,
guardado/carga de partida y generación de estadísticas visuales.

Cómo ejecutarlo: python mainEntrega3.py
Requisitos previos: pip install matplotlib

Órdenes disponibles:
  - '<origen> <destino>' (ej. 'e2 e4'): Realiza un movimiento en la partida.
  - 'estadisticas': Muestra el recuento de jugadas por consola y gráfica con Matplotlib.
  - 'exportar': Exporta el historial de movimientos a 'partida.csv'.
  - 'salir': Finaliza la partida (también soportado con Ctrl+C o Ctrl+D / Ctrl+Z).

Archivos utilizados / generados:
  - partida.txt: Historial de partida para guardar y restaurar estado.
  - partida.csv: Fichero CSV exportado con el historial numerado.

Retos opcionales realizados: Ninguno.
"""

from infraestructura.consola import f_ejecutar_bucle_principal

if __name__ == "__main__":
    f_ejecutar_bucle_principal()
