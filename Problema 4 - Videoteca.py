# Fase 5 - Evaluación Final POA
# Problema 4: Videoteca digital


def contar_titulos_populares(catalogo, umbral_calificacion, anio_limite):
    """Cuenta cuántos títulos tienen calificación >= umbral y año >= anio_limite."""
    contador = 0  # aquí voy sumando los títulos que sí cumplen
    for fila in catalogo:
        anio = fila[1]
        calificacion = fila[2]
        # los dos criterios se tienen que cumplir al mismo tiempo
        if calificacion >= umbral_calificacion and anio >= anio_limite:
            contador += 1
    return contador


def main():
    # Matriz: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
    catalogo = [
        ["Inception", 2010, 8.8, "Ciencia ficción"],
        ["Parásitos", 2019, 8.5, "Thriller"],
        ["Titanic", 1997, 7.9, "Drama"],
        ["Coco", 2017, 8.4, "Animación"],
        ["Cars 2", 2011, 6.1, "Animación"],
        ["Oppenheimer", 2023, 8.3, "Drama"],
        ["El Padrino", 1972, 9.2, "Crimen"],
        ["Dune", 2021, 8.0, "Ciencia ficción"],
    ]

    # Criterios que voy a usar
    umbral_calificacion = 8.0
    anio_limite = 2015

    total = contar_titulos_populares(catalogo, umbral_calificacion, anio_limite)

    print("=== Videoteca digital ===")
    print(f"Criterios: calificación >= {umbral_calificacion} y año >= {anio_limite}")
    print(f"Total de títulos que cumplen ambos criterios: {total}")


main()
