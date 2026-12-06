"""Programa de calificaciones para el Grupo A."""

TOTAL_ALUMNOS = 22
CUPO_APROBADOS = TOTAL_ALUMNOS // 2
PUNTOS_EXPEDIENTE = 50
NOTA_MINIMA = 70
MATERIAS = ("Matemáticas", "Física", "Lengua", "Historia")
NOMBRES_GENERADOS = (
    "Ana Martínez", "Carlos Rodríguez", "Sofía Pérez", "Diego Hernández",
    "Valentina García", "Mateo Sánchez", "Camila Ramírez", "Luis Torres",
    "Isabella Díaz", "Daniel Morales", "Mariana Castillo", "Javier Cruz",
    "Lucía Fernández", "Andrés Vargas", "Paula Jiménez", "Gabriel Flores",
    "Elena Reyes", "Miguel Herrera", "Natalia Rojas", "Ricardo Mendoza",
    "Adriana Vega", "Fernando Navarro",
)


def mostrar_alumnos_aprobados(alumnos: list[dict]) -> None:
    """Muestra los primeros alumnos registrados y sus puntos acumulados."""
    print("\n" + "=" * 55)
    print("                 ALUMNOS APROBADOS")
    print("=" * 55)
    print(f"{'#':<4}{'Alumno':<35}{'Puntos totales':>16}")
    print("-" * 55)
    for numero, alumno in enumerate(alumnos, start=1):
        print(f"{numero:<4}{alumno['nombre']:<35}{alumno['total']:>16.2f}")
    print("=" * 55 + "\n")


def mostrar_reprobados(alumnos: list[dict]) -> None:
    """Muestra los alumnos que no obtuvieron uno de los cupos de aprobación."""
    print("\n" + "=" * 55)
    print("                    REPROBADOS")
    print("=" * 55)
    if not alumnos:
        print("No hay alumnos reprobados.")
    else:
        print(f"{'#':<4}{'Alumno':<35}{'Puntos totales':>16}")
        print("-" * 55)
        for numero, alumno in enumerate(alumnos, start=1):
            print(f"{numero:<4}{alumno['nombre']:<35}{alumno['total']:>16.2f}")
    print("=" * 55)


def generar_reprobados() -> list[dict]:
    """Crea los últimos 11 alumnos con totales inferiores a 70 puntos."""
    notas_generadas = (
        (4, 4, 4, 4), (3, 4, 5, 4), (5, 3, 4, 4), (2, 5, 4, 4),
        (4, 3, 3, 5), (5, 4, 3, 3), (3, 5, 3, 4), (4, 4, 5, 2),
        (2, 4, 5, 3), (4, 2, 4, 5), (3, 3, 4, 5),
    )
    reprobados = []
    for nombre, notas_del_alumno in zip(NOMBRES_GENERADOS[CUPO_APROBADOS:], notas_generadas):
        notas = dict(zip(MATERIAS, notas_del_alumno))
        reprobados.append({
            "nombre": nombre,
            "notas": notas,
            "total": PUNTOS_EXPEDIENTE + sum(notas.values()),
        })
    return reprobados


def leer_nota(materia: str) -> float:
    """Solicita una calificación válida entre 0 y 10."""
    while True:
        try:
            nota = float(input(f"  {materia} (0 a 10): ").replace(",", "."))
            if 0 <= nota <= 10:
                return nota
            print("    La nota debe estar entre 0 y 10.")
        except ValueError:
            print("    Escribe un número válido.")


def main() -> None:
    alumnos = []
    print("=" * 55)
    print("                 NOTAS - GRUPO A")
    print("=" * 55)
    print(f"Cada alumno comienza con {PUNTOS_EXPEDIENTE} puntos de expediente.")
    print("Las cuatro calificaciones se suman al expediente.")
    print(f"Se requiere un mínimo de {NOTA_MINIMA} puntos; hay {CUPO_APROBADOS} cupos.")
    print("Los últimos 11 alumnos se generarán automáticamente como reprobados.\n")

    for numero in range(1, CUPO_APROBADOS + 1):
        nombre_sugerido = NOMBRES_GENERADOS[numero - 1]
        nombre = input(
            f"Nombre del alumno {numero} [{nombre_sugerido}] (Enter para usarlo): "
        ).strip()
        if not nombre:
            nombre = nombre_sugerido

        while True:
            print("Ingrese las notas:")
            notas = {materia: leer_nota(materia) for materia in MATERIAS}
            total = PUNTOS_EXPEDIENTE + sum(notas.values())
            if total >= NOTA_MINIMA:
                break
            print(
                f"  El total es {total:.2f}. Un alumno aprobado necesita al menos "
                f"{NOTA_MINIMA} puntos; ingrese nuevamente las notas.\n"
            )

        alumnos.append({"nombre": nombre, "notas": notas, "total": total})
        print(f"  Total provisional: {total:.2f} puntos\n")

        # Al registrar los primeros 11 alumnos, se muestran sus nombres y totales.
        if numero == CUPO_APROBADOS:
            mostrar_alumnos_aprobados(alumnos)

    reprobados = generar_reprobados()
    alumnos.extend(reprobados)
    print("Se generaron automáticamente los 11 alumnos reprobados.")
    mostrar_reprobados(reprobados)

    # Ordena por puntaje; a igualdad de puntaje, conserva el orden de registro.
    clasificados = sorted(alumnos, key=lambda alumno: alumno["total"], reverse=True)
    aprobados = [alumno for alumno in clasificados if alumno["total"] >= NOTA_MINIMA][:CUPO_APROBADOS]
    ids_aprobados = {id(alumno) for alumno in aprobados}

    print("\n" + "=" * 72)
    print("RESULTADOS FINALES - GRUPO A")
    print("=" * 72)
    print(f"{'#':<4}{'Alumno':<25}{'Total':>10}   Estado")
    print("-" * 72)
    for posicion, alumno in enumerate(clasificados, start=1):
        estado = "APROBADO" if id(alumno) in ids_aprobados else "NO APROBADO"
        print(f"{posicion:<4}{alumno['nombre']:<25}{alumno['total']:>10.2f}   {estado}")

    print("-" * 72)
    print(f"Aprobados: {len(aprobados)} de {TOTAL_ALUMNOS} (máximo permitido: {CUPO_APROBADOS}).")
    if len(aprobados) < CUPO_APROBADOS:
        print("No hubo suficientes alumnos con 70 puntos o más para completar los cupos.")


if __name__ == "__main__":
    main()
