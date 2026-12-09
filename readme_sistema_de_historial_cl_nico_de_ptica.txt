========================================================================
SISTEMA DE GESTIÓN DE HISTORIAL CLÍNICO - ÓPTICA
========================================================================

1. DESCRIPCIÓN DEL PROYECTO
------------------------------------------------------------------------
Este proyecto consiste en una aplicación de consola desarrollada en Python 
con SQLite 3 que permite administrar los pacientes y sus historiales 
clínicos en una óptica o consultorio de optometría. 

El sistema cuenta con un menú interactivo manejado por números, validación 
de datos básicos y almacenamiento persistente en un archivo de base de 
datos local (.db).

2. REQUISITOS DEL SISTEMA
------------------------------------------------------------------------
- Python 3.x instalado (el módulo sqlite3 viene incluido de forma nativa).
- No requiere instalación de librerías externas.
- Sistema operativo: Windows, macOS o Linux.

3. INSTRUCCIONES DE USO
------------------------------------------------------------------------
1. Guarda el código fuente con el nombre "optica.py".
2. Abre una terminal o símbolo del sistema en la carpeta donde guardaste 
   el archivo.
3. Ejecuta el comando:
   python optica.py
4. Al iniciar por primera vez, se creará automáticamente el archivo 
   "optica_historial.db" en la misma carpeta.
5. Navega por el sistema ingresando el número correspondiente a la opción 
   deseada en el menú principal (del 0 al 6).

4. FUNCIONALIDADES DEL MENÚ
------------------------------------------------------------------------
[1] Registrar nuevo paciente: Guarda nombre, teléfono y edad.
[2] Agregar historial clínico: Registra fecha de consulta, graduación de 
    Ojo Derecho (OD) y Ojo Izquierdo (OI) (esfera, cilindro y eje), 
    diagnóstico y notas.
[3] Consultar historial de un paciente: Muestra todas las consultas 
    previas de un paciente ordenadas de la más reciente a la más antigua.
[4] Buscar paciente por nombre: Permite filtrar pacientes mediante 
    coincidencias parciales de texto.
[5] Eliminar registro de historial: Borra una consulta específica previa 
    confirmación del usuario.
[6] Ver todos los pacientes: Lista el catálogo completo de pacientes 
    registrados con su ID.
[0] Salir: Cierra la aplicación de forma segura.

5. ESTRUCTURA DE LA BASE DE DATOS
------------------------------------------------------------------------
La base de datos utiliza integridad referencial (PRAGMA foreign_keys = ON) 
y está compuesta por dos tablas con una relación Uno a Muchos (1:N):

TABLA: pacientes
- id_paciente (INTEGER, PK, AUTOINCREMENT): Identificador único.
- nombre (TEXT, NOT NULL): Nombre completo del paciente.
- telefono (TEXT): Número de contacto.
- edad (INTEGER): Edad del paciente.

TABLA: historiales_clinicos
- id_historial (INTEGER, PK, AUTOINCREMENT): Identificador de consulta.
- id_paciente (INTEGER, FK, NOT NULL): Relación con tabla pacientes 
  (con borrado en cascada ON DELETE CASCADE).
- fecha_consulta (TEXT, NOT NULL): Fecha en formato AAAA-MM-DD.
- od_esfera (REAL): Graduación de esfera para Ojo Derecho.
- od_cilindro (REAL): Graduación de cilindro para Ojo Derecho.
- od_eje (INTEGER): Eje (0-180) para Ojo Derecho.
- oi_esfera (REAL): Graduación de esfera para Ojo Izquierdo.
- oi_cilindro (REAL): Graduación de cilindro para Ojo Izquierdo.
- oi_eje (INTEGER): Eje (0-180) para Ojo Izquierdo.
- diagnostico (TEXT): Padecimiento detectado (ej. Miopía, Astigmatismo).
- notas (TEXT): Observaciones adicionales o recomendación de lentes.

========================================================================