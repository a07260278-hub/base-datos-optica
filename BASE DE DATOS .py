import sqlite3

DB_NAME = "optica_historial.db"


def conectar():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def crear_tablas():
    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS pacientes (
                id_paciente INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                telefono TEXT,
                edad INTEGER
            );
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS historiales_clinicos (
                id_historial INTEGER PRIMARY KEY AUTOINCREMENT,
                id_paciente INTEGER NOT NULL,
                fecha_consulta TEXT NOT NULL,
                od_esfera REAL,
                od_cilindro REAL,
                od_eje INTEGER,
                oi_esfera REAL,
                oi_cilindro REAL,
                oi_eje INTEGER,
                diagnostico TEXT,
                notas TEXT,
                FOREIGN KEY (id_paciente) REFERENCES pacientes (id_paciente) ON DELETE CASCADE
            );
        """)
        conn.commit()


def registrar_paciente():
    print("\n--- 1. Registrar nuevo paciente ---")
    nombre = input("Nombre completo: ").strip()
    if not nombre:
        print("El nombre es obligatorio.")
        return
    telefono = input("Teléfono (opcional): ").strip()
    edad_texto = input("Edad (opcional): ").strip()
    edad = int(edad_texto) if edad_texto.isdigit() else None

    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO pacientes (nombre, telefono, edad) VALUES (?, ?, ?);",
            (nombre, telefono if telefono else None, edad),
        )
        conn.commit()
        print(f"Paciente registrado con ID #{cursor.lastrowid}.")


def ver_pacientes():
    print("\n--- Lista de pacientes ---")
    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id_paciente, nombre, telefono, edad FROM pacientes ORDER BY id_paciente;")
        filas = cursor.fetchall()

    if not filas:
        print("No hay pacientes registrados.")
        return

    for id_p, nombre, tel, edad in filas:
        edad_str = f"{edad} años" if edad is not None else "N/D"
        tel_str = tel if tel else "N/D"
        print(f"ID: {id_p} | Nombre: {nombre} | Tel: {tel_str} | Edad: {edad_str}")


def leer_float_opcional(mensaje):
    while True:
        valor = input(mensaje).strip().replace(",", ".")
        if valor == "":
            return None
        try:
            return float(valor)
        except ValueError:
            print("Ingresa un número válido (ej. -1.25 o 0.50) o deja vacío.")


def leer_int_opcional(mensaje):
    while True:
        valor = input(mensaje).strip()
        if valor == "":
            return None
        if valor.isdigit():
            return int(valor)
        print("Ingresa un número entero válido (ej. 180) o deja vacío.")


def agregar_historial():
    print("\n--- 2. Agregar historial clínico ---")
    ver_pacientes()
    id_texto = input("\nIngresa el ID del paciente: ").strip()
    if not id_texto.isdigit():
        print("ID inválido.")
        return
    id_paciente = int(id_texto)

    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT nombre FROM pacientes WHERE id_paciente = ?;", (id_paciente,))
        paciente = cursor.fetchone()
        if not paciente:
            print("No existe un paciente con ese ID.")
            return

        print(f"Registrando consulta para: {paciente[0]}")
        fecha = input("Fecha de consulta (AAAA-MM-DD, ej. 2026-12-07): ").strip()
        if not fecha:
            print("La fecha es obligatoria.")
            return

        print("Ojo Derecho (OD):")
        od_esf = leer_float_opcional("  Esfera (ej. -1.50): ")
        od_cil = leer_float_opcional("  Cilindro (ej. -0.75): ")
        od_eje = leer_int_opcional("  Eje 0-180 (ej. 90): ")

        print("Ojo Izquierdo (OI):")
        oi_esf = leer_float_opcional("  Esfera (ej. -1.25): ")
        oi_cil = leer_float_opcional("  Cilindro (ej. -0.50): ")
        oi_eje = leer_int_opcional("  Eje 0-180 (ej. 110): ")

        diagnostico = input("Diagnóstico (ej. Miopía y astigmatismo): ").strip()
        notas = input("Notas / tipo de lente sugerido: ").strip()

        cursor.execute(
            """
            INSERT INTO historiales_clinicos (
                id_paciente, fecha_consulta,
                od_esfera, od_cilindro, od_eje,
                oi_esfera, oi_cilindro, oi_eje,
                diagnostico, notas
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
            """,
            (
                id_paciente, fecha,
                od_esf, od_cil, od_eje,
                oi_esf, oi_cil, oi_eje,
                diagnostico if diagnostico else None,
                notas if notas else None,
            ),
        )
        conn.commit()
        print("Historial clínico guardado correctamente.")


def consultar_historial_paciente():
    print("\n--- 3. Consultar historial por paciente ---")
    ver_pacientes()
    id_texto = input("\nIngresa el ID del paciente a consultar: ").strip()
    if not id_texto.isdigit():
        print("ID inválido.")
        return
    id_paciente = int(id_texto)

    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT nombre FROM pacientes WHERE id_paciente = ?;", (id_paciente,))
        paciente = cursor.fetchone()
        if not paciente:
            print("Paciente no encontrado.")
            return

        cursor.execute(
            """
            SELECT id_historial, fecha_consulta,
                   od_esfera, od_cilindro, od_eje,
                   oi_esfera, oi_cilindro, oi_eje,
                   diagnostico, notas
            FROM historiales_clinicos
            WHERE id_paciente = ?
            ORDER BY fecha_consulta DESC, id_historial DESC;
            """,
            (id_paciente,),
        )
        registros = cursor.fetchall()

    print(f"\n=== Historial de: {paciente[0]} ===")
    if not registros:
        print("Este paciente aún no tiene consultas registradas.")
        return

    for r in registros:
        id_h, fecha, od_e, od_c, od_ej, oi_e, oi_c, oi_ej, diag, notas = r
        print(f"\nConsulta #{id_h} | Fecha: {fecha}")
        print(f"  OD -> Esfera: {od_e} | Cilindro: {od_c} | Eje: {od_ej}")
        print(f"  OI -> Esfera: {oi_e} | Cilindro: {oi_c} | Eje: {oi_ej}")
        print(f"  Diagnóstico: {diag or 'N/D'}")
        print(f"  Notas: {notas or 'N/D'}")


def buscar_paciente_por_nombre():
    print("\n--- 4. Buscar paciente por nombre ---")
    termino = input("Escribe parte del nombre: ").strip()
    if not termino:
        print("Ingresa un texto para buscar.")
        return

    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id_paciente, nombre, telefono, edad FROM pacientes WHERE nombre LIKE ? ORDER BY nombre;",
            (f"%{termino}%",),
        )
        resultados = cursor.fetchall()

    if not resultados:
        print("No se encontraron coincidencias.")
        return

    for id_p, nombre, tel, edad in resultados:
        print(f"ID: {id_p} | Nombre: {nombre} | Tel: {tel or 'N/D'} | Edad: {edad if edad is not None else 'N/D'}")


def eliminar_registro_historial():
    print("\n--- 5. Eliminar un registro de historial ---")
    id_texto = input("Ingresa el ID del historial a eliminar: ").strip()
    if not id_texto.isdigit():
        print("ID inválido.")
        return
    id_hist = int(id_texto)

    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id_historial FROM historiales_clinicos WHERE id_historial = ?;", (id_hist,))
        if not cursor.fetchone():
            print("No existe ese registro de historial.")
            return

        confirmar = input(f"¿Seguro que deseas eliminar el historial #{id_hist}? (s/n): ").strip().lower()
        if confirmar == "s":
            cursor.execute("DELETE FROM historiales_clinicos WHERE id_historial = ?;", (id_hist,))
            conn.commit()
            print("Registro eliminado.")
        else:
            print("Operación cancelada.")


def menu():
    crear_tablas()
    while True:
        print("\n===============================")
        print("   HISTORIAL CLÍNICO - ÓPTICA")
        print("===============================")
        print("1. Registrar nuevo paciente")
        print("2. Agregar historial clínico")
        print("3. Consultar historial de un paciente")
        print("4. Buscar paciente por nombre")
        print("5. Eliminar registro de historial")
        print("6. Ver todos los pacientes")
        print("0. Salir")

        opcion = input("\nElige una opción (0-6): ").strip()

        if opcion == "1":
            registrar_paciente()
        elif opcion == "2":
            agregar_historial()
        elif opcion == "3":
            consultar_historial_paciente()
        elif opcion == "4":
            buscar_paciente_por_nombre()
        elif opcion == "5":
            eliminar_registro_historial()
        elif opcion == "6":
            ver_pacientes()
        elif opcion == "0":
            print("Saliendo del sistema. ¡Hasta pronto!")
            break
        else:
            print("Opción no válida. Elige un número del 0 al 6.")


if __name__ == "__main__":
    menu()