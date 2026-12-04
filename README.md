
## Ingecitos Boot

# Sistema de Adopciones y Hogares Temporales de Perritos

> El proyecto consiste en una aplicación de escritorio que permite gestionar los datos de cada perrito, controlar su estado y ubicación, administrar adoptantes, hogares temporales y adopciones. También permite realizar búsquedas, generar reportes estadísticos, realizar proyecciones mediante cadenas de Markov y calcular los costos de alimentación durante la permanencia de los perritos en el albergue.

---

## Integrantes:

| Nombre | GitHub | Link de GitHub | Rol |
| :--- | :--- | :--- | :--- |
| Emilio Walter Garcia Burgoa | Nevermindxy | [Nevermindxy](https://github.com/Nevermindxy) | Developer |
| Ignacio Fernandez Itusaca | AztecA8789 | [AztecA8789](https://github.com/aztecA8789) | Document Master, Developer |
| Brayan Oruña Guarachi | AguaC0nGas | [AguaC0nGas](https://github.com/AguaC0nGas) | Developer |
| Yasser Caba Murillo | Treund22 | [Treund22](https://github.com/Treund22) | Scrum Master, Developer |
| Harold Alvarez Limachi | HaroldAlvarez06 | [HaroldAlvarez06](https://github.com/HaroldAlvarez06) | Product Owner, Developer |

## Pasos para levantar el programa y la base de datos

### Requisitos previos

* **Python:** Versión 3.12 o superior (recomendado, siempre que sea compatible con las dependencias).
* **Servidor MySQL:** Tener instalado XAMPP para utilizar el servidor local.
* **Gestor de BD:** Un programa para ejecutar los archivos `.sql`, como MySQL Workbench, DBeaver o phpMyAdmin de XAMPP.
* **Editor de Código:** Visual Studio Code o el IDE de tu preferencia.
* **Git:** Para clonar el repositorio y gestionar el control de versiones (opcional).

### Instalación y Configuración

**1. Preparar la Base de Datos:**

* Inicia el servicio de **MySQL** desde el panel de control de XAMPP.
* Si utilizas phpMyAdmin, inicia también el servicio de **Apache**.
* Abre tu gestor de base de datos.
* Dirígete a la carpeta `base_de_datos` del proyecto.
* Ejecuta el archivo `sistema_perritos.sql` para crear la base de datos y sus tablas correspondientes.

La base de datos se denomina:

```sql
sistema_perritos
```

Está conformada por las siguientes seis tablas:

| Tabla | Descripción |
| :--- | :--- |
| `perro` | Almacena los datos de los perritos registrados. |
| `adoptante` | Almacena los datos personales de los adoptantes, utilizando el CI como clave primaria. |
| `hogar_temporal` | Registra los hogares temporales, sus responsables, CI y capacidad. |
| `asignacion_temporal` | Registra las asignaciones de perritos a hogares temporales. |
| `adopcion` | Registra las adopciones realizadas. |
| `historial_estados` | Almacena los cambios de estado de cada perrito. |

**2. Descargar el Proyecto:**

* Clona este repositorio o descarga el código fuente.
```bash
https://github.com/Nevermindxy/Ingecitos-boot_Sistema_Adopciones_Hogares_Temporales_Perritos.git
```
* Abre la carpeta principal del proyecto en tu IDE (ej. Visual Studio Code).
* Verifica que los archivos Python y la carpeta `base_de_datos` se encuentren dentro del proyecto.

**3. Instalar Dependencias:**

Abre la terminal integrada de tu IDE y ejecuta los siguientes comandos:

```bash
python -m pip install mysql-connector-python
python -m pip install matplotlib
python -m pip install numpy
python -m pip install tkcalendar
python -m pip install openpyxl
```

También puedes instalar todas las dependencias automáticamente mediante el archivo `requirements.txt`:

```bash
python -m pip install -r requirements.txt
```

Las librerías utilizadas en el proyecto son:

| Librería | Función |
| :--- | :--- |
| `mysql-connector-python` | Permite la conexión entre Python y MySQL. |
| `tkinter` | Permite desarrollar la interfaz gráfica del programa. |
| `tkcalendar` | Permite seleccionar fechas mediante calendarios. |
| `numpy` | Permite realizar operaciones matemáticas y matriciales. |
| `matplotlib` | Permite generar gráficas estadísticas y proyecciones de Markov. |
| `openpyxl` | Permite generar reportes en formato Excel (.xlsx). |

Tkinter normalmente viene incluido en las instalaciones oficiales de Python para Windows.

Para comprobar su funcionamiento, ejecuta:

```bash
python -m tkinter
```

No es necesario instalar Microsoft Excel para generar los reportes.

**4. Configurar la Conexión (Opcional):**

Por defecto, el sistema está configurado para trabajar con el servidor local de MySQL mediante XAMPP.

Si el puerto, usuario o contraseña de MySQL son diferentes, debes modificar los parámetros de conexión.

* **Archivo:** `conexion.py`
* **Clase:** `ConexionDB`
* **Método:** `__init__`
* **Ubicación:** Bloque de conexión `mysql.connector.connect()`.

Busca las siguientes líneas dentro del archivo:

```python
self.conn = mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="",
    database="sistema_perritos",
    autocommit=True
)
```

Los parámetros de conexión son:

| Parámetro | Valor predeterminado | Descripción |
| :--- | :--- | :--- |
| `host` | `localhost` | Dirección del servidor MySQL. |
| `port` | `3306` | Puerto utilizado por MySQL. |
| `user` | `root` | Usuario de la base de datos. |
| `password` | `""` | Contraseña del usuario. |
| `database` | `sistema_perritos` | Nombre de la base de datos. |
| `autocommit` | `True` | Configuración de confirmación automática de operaciones. |

Por ejemplo, si MySQL utiliza el puerto `3307`, modifica la línea:

```python
port=3306,
```

Por:

```python
port=3307,
```

Si el usuario root tiene una contraseña, modifica la línea:

```python
password="",
```

Por:

```python
password="tu_contraseña",
```

Ejemplo de una configuración alternativa:

```python
self.conn = mysql.connector.connect(
    host="localhost",
    port=3307,
    user="root",
    password="tu_contraseña",
    database="sistema_perritos",
    autocommit=True
)
```

Los valores deben coincidir con la configuración de tu servidor MySQL.

No es necesario modificar los demás archivos Python para cambiar estos parámetros.

**5. Cargar Datos de Prueba (Opcional):**

El proyecto cuenta con un archivo SQL que contiene registros ficticios para comprobar el funcionamiento de las diferentes funcionalidades del sistema.

Ubicación del archivo:

```text
base_de_datos/datos_prueba.sql
```

Para cargar los datos de prueba:

* Verifica que hayas ejecutado previamente el archivo `sistema_perritos.sql`.
* Abre tu gestor de base de datos.
* Selecciona la base de datos `sistema_perritos`.
* Abre y ejecuta el archivo `datos_prueba.sql`.

El conjunto de datos de prueba contiene:

| Tabla | Cantidad de registros |
| :--- | ---: |
| Perritos | 15 |
| Adoptantes | 6 |
| Hogares temporales | 4 |
| Asignaciones temporales | 6 |
| Adopciones | 4 |
| Historial de estados | 26 |
| **Total** | **61** |

Los perritos se encuentran distribuidos inicialmente de la siguiente manera:

| Estado | Cantidad |
| :--- | ---: |
| Disponible | 7 |
| Hogar Temporal | 4 |
| Adoptado | 4 |
| **Total** | **15** |

Estos registros permiten comprobar:

* Registro, modificación, eliminación y búsqueda de perritos.
* Registro de adoptantes mediante CI.
* Registro de responsables de hogares temporales.
* Control de capacidad de los hogares temporales.
* Asignaciones activas, finalizadas y vencidas.
* Retorno de perritos al albergue.
* Adopciones directas y desde hogares temporales.
* Historial de cambios de estado.
* Reportes estadísticos.
* Proyecciones mediante cadenas de Markov.
* Cálculo de costos de alimentación.
* Generación de reportes en Excel.

**Importante:** Los datos de prueba son ficticios y están preparados para una base de datos recién creada y vacía. No se recomienda ejecutar el archivo varias veces, debido a que utiliza identificadores específicos y claves primarias que podrían duplicarse.

**6. Ejecutar la Aplicación:**

Finalmente, para iniciar el Sistema de Adopciones, ejecuta el archivo principal con el siguiente comando:

```bash
python main.py
```

Se abrirá la ventana de inicio de sesión del sistema.

Las credenciales predeterminadas para el entorno de demostración son:

| Campo | Valor |
| :--- | :--- |
| Usuario | `admin` |
| Contraseña | `somosingecitos` |

Las credenciales se encuentran definidas dentro del archivo `login.py`, en el método `verificar()`.

Estas credenciales están destinadas únicamente al entorno académico y local del proyecto.

---

## Funcionalidades del Sistema

### Inicio

* Visualización de un resumen general del sistema.
* Cantidad de perritos registrados.
* Cantidad de perritos disponibles, adoptados y en hogares temporales.
* Visualización de alertas de asignaciones temporales.

### Gestión de Perritos

* Registro de nuevos perritos.
* Actualización de datos.
* Eliminación de registros cuando corresponda.
* Búsqueda por nombre o raza.
* Selección de razas mediante una lista desplegable.
* Registro de razas personalizadas mediante la opción Otros.
* Control del estado y ubicación del perrito.
* Selección de fechas mediante calendario.
* Validación de los datos ingresados.

### Gestión de Adoptantes

* Registro de adoptantes mediante su Cédula de Identidad (CI).
* Actualización de datos personales.
* Validación de CI, nombres, apellidos, teléfonos y correos electrónicos.
* Control de registros duplicados.
* Gestión de la información de contacto de los adoptantes.

### Gestión de Hogares Temporales

* Registro de hogares temporales.
* Registro del CI y nombre del responsable.
* Gestión de teléfonos y direcciones.
* Control de la capacidad de cada hogar.
* Actualización de los datos registrados.

### Gestión de Asignaciones Temporales

* Asignación de perritos a hogares temporales.
* Control de disponibilidad y capacidad.
* Registro de fechas de inicio y finalización.
* Validación de intervalos de fechas.
* Finalización de asignaciones temporales.
* Retorno de perritos al albergue.
* Actualización del estado y ubicación del perrito.

### Gestión de Adopciones

* Registro de adopciones.
* Asociación del perrito con el CI del adoptante.
* Registro de fechas y observaciones.
* Actualización automática del estado del perrito.
* Control de adopciones duplicadas.
* Finalización de asignaciones temporales cuando el perrito es adoptado.

---

## Reportes del Sistema

El apartado de reportes permite consultar y analizar la información almacenada en la base de datos.

Cada reporte presenta primero los datos mediante tablas y, cuando corresponde, permite visualizar una gráfica.

### 1. Estadísticas del Sistema

Permite visualizar la distribución de los perritos según su estado:

* Disponible.
* Hogar Temporal.
* Adoptado.

El reporte presenta cantidades, porcentajes y una gráfica estadística.

### 2. Proyección Dinámica mediante Cadenas de Markov

Permite realizar una proyección del comportamiento de los estados de los perritos mediante operaciones matriciales.

La ecuación utilizada es:

```text
V(n+1) = V(n) × P
```

Donde:

* `V(n)` representa el vector de probabilidades del periodo actual.
* `P` representa la matriz de transición.
* `V(n+1)` representa el vector de probabilidades del siguiente periodo.

El usuario puede seleccionar la cantidad de periodos, calcular los resultados y visualizar la tabla y gráfica correspondientes.

Los resultados representan una proyección matemática basada en el modelo implementado y no garantizan la cantidad real de adopciones futuras.

### 3. Reporte de Perritos Adoptados

Permite consultar los registros de adopciones realizadas, incluyendo:

* Datos del perrito.
* Nombre y apellido del adoptante.
* Cédula de Identidad.
* Información de contacto.
* Fecha de adopción.

### 4. Reporte de Costos de Alimentación

Este reporte incorpora la parte contable del proyecto, tomando como referencia el Plan de Negocios del Refugio Huellitas.

Permite calcular el costo estimado de alimentación de cada perrito durante su permanencia en el albergue.

El costo diario predeterminado es de **Bs 6 por perrito**, pudiendo modificarse desde el reporte.

La fórmula utilizada es:

```text
Costo de alimentación = Días en el albergue × Costo diario
```

Por ejemplo, si un perrito permanece 15 días en el albergue:

```text
Costo de alimentación = 15 × 6
Costo de alimentación = Bs 90
```

El reporte permite:

* Seleccionar un intervalo de fechas.
* Modificar el costo diario de alimentación.
* Calcular los días de permanencia de cada perrito.
* Visualizar el costo individual.
* Visualizar el costo total acumulado.
* Generar una gráfica de costos.
* Exportar los resultados a Excel.

El cálculo considera exclusivamente los días que el perrito permanece en el albergue.

| Situación | Genera costo de alimentación |
| :--- | :--- |
| Disponible en el albergue | Sí |
| En hogar temporal | No |
| Retorno al albergue | Sí |
| Adoptado | No |

No se incluyen costos de vacunas, medicamentos, higiene, desparasitación ni gastos generales.

Los resultados representan costos estimados de alimentación y no movimientos reales de caja.

---

## Generación de Reportes en Excel

El sistema permite exportar información mediante la librería `openpyxl`.

Los reportes disponibles para exportación son:

| Reporte | Formato |
| :--- | :--- |
| Estadísticas del sistema | Excel (.xlsx) |
| Proyección dinámica de Markov | Excel (.xlsx) |
| Perritos adoptados | Excel (.xlsx) |
| Costos de alimentación | Excel (.xlsx) |

Para generar un archivo:

1. Ingresa al apartado de Reportes.
2. Selecciona el reporte correspondiente.
3. Consulta o calcula los datos.
4. Presiona el botón de exportación a Excel.
5. Selecciona la ubicación donde deseas guardar el archivo.
6. Guarda el documento generado.

Los archivos generados pueden abrirse mediante Microsoft Excel, LibreOffice Calc u otros programas compatibles con el formato `.xlsx`.

---

## Estructura del Proyecto

```text
Sistema_Adopciones_Hogares_Temporales_Perritos/
│
├── adopciones.py
├── adoptantes.py
├── asignaciones.py
├── calendario.py
├── conexion.py
├── contabilidad.py
├── estilos.py
├── exportaciones.py
├── hogares.py
├── inicio.py
├── login.py
├── main.py
├── markov.py
├── operaciones.py
├── perritos.py
├── reportes.py
├── validaciones.py
│
├── base_de_datos/
│   ├── sistema_perritos.sql
│   └── datos_prueba.sql
│
├── requirements.txt
└── README.md
```

### Descripción de los Archivos

| Archivo | Descripción |
| :--- | :--- |
| `adopciones.py` | Gestión de adopciones. |
| `adoptantes.py` | Gestión de los datos de los adoptantes. |
| `asignaciones.py` | Gestión de asignaciones temporales. |
| `calendario.py` | Selección de fechas mediante calendarios. |
| `conexion.py` | Conexión y operaciones con MySQL. |
| `contabilidad.py` | Cálculo de costos de alimentación. |
| `estilos.py` | Configuración visual de la interfaz gráfica. |
| `exportaciones.py` | Generación de reportes en Excel. |
| `hogares.py` | Gestión de hogares temporales. |
| `inicio.py` | Resumen general del sistema. |
| `login.py` | Inicio de sesión y autenticación. |
| `main.py` | Archivo principal de ejecución. |
| `markov.py` | Operaciones matriciales y proyecciones de Markov. |
| `operaciones.py` | Reglas de negocio y operaciones del sistema. |
| `perritos.py` | Gestión de los datos de los perritos. |
| `reportes.py` | Administración de reportes. |
| `validaciones.py` | Validación de los datos ingresados. |
| `sistema_perritos.sql` | Creación de la base de datos y sus tablas. |
| `datos_prueba.sql` | Registros ficticios para comprobar el sistema. |
| `requirements.txt` | Dependencias necesarias para ejecutar el proyecto. |
| `README.md` | Documentación general del proyecto. |

---

## Tecnologías Utilizadas

| Tecnología | Aplicación |
| :--- | :--- |
| Python | Lenguaje de programación principal. |
| Programación Orientada a Objetos (POO) | Organización del código mediante clases y métodos. |
| Tkinter | Desarrollo de la interfaz gráfica. |
| MySQL | Almacenamiento y gestión de datos. |
| XAMPP | Servidor local de base de datos. |
| NumPy | Operaciones matemáticas y matriciales. |
| Matplotlib | Generación de gráficas. |
| Tkcalendar | Gestión de calendarios. |
| OpenPyXL | Generación de archivos Excel. |
| Git | Control de versiones. |
| GitHub | Gestión colaborativa del repositorio. |
| Visual Studio Code | Entorno de desarrollo. |

---

## Solución de Problemas Frecuentes

### Error de conexión con MySQL

* Verifica que el servicio MySQL esté iniciado en XAMPP.
* Comprueba el puerto utilizado por MySQL.
* Revisa los parámetros de conexión dentro de `conexion.py`.
* Verifica que exista la base de datos `sistema_perritos`.

### Error ModuleNotFoundError

Si Python indica que no encuentra alguna librería, ejecuta:

```bash
python -m pip install -r requirements.txt
```

Si el problema persiste, verifica que Visual Studio Code esté utilizando el intérprete de Python correcto.

### Error relacionado con OpenPyXL

Si aparece el siguiente error:

```text
ModuleNotFoundError: No module named 'openpyxl'
```

Ejecuta:

```bash
python -m pip install openpyxl
```

### Error relacionado con Pillow

Pillow es una dependencia utilizada por Matplotlib para el procesamiento de imágenes.

Si aparece un error relacionado con `PIL` o `_imaging`, puedes reparar su instalación mediante:

```bash
python -m pip install --force-reinstall --no-cache-dir Pillow
```

### Error al cargar los datos de prueba

Verifica que la base de datos se encuentre vacía y que las tablas hayan sido creadas correctamente.

No ejecutes repetidamente el archivo `datos_prueba.sql`, ya que puede provocar conflictos con los identificadores y claves primarias existentes.

---

## Objetivo del Proyecto

Desarrollar una aplicación de escritorio que permita mejorar la organización, el seguimiento y la gestión de los perritos del Refugio Huellitas, facilitando los procesos de adopción, asignación a hogares temporales, análisis estadístico y estimación de costos de alimentación.

---

**Proyecto desarrollado por el equipo Ingecitos Boot.**
