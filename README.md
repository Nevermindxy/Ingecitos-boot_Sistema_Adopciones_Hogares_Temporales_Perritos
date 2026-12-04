# Huellitas — CI como clave primaria

Usa sistema_perritos.sql para una instalación nueva. Si ya existe la base, respáldala antes de eliminarla manualmente; no se incluye DROP DATABASE. Si necesitas conservar registros, debes obtener los CI reales y migrar las relaciones antes de usar esta versión. No uses la migración antigua como sustituto.

El CI admite 5 a 10 dígitos y complemento opcional -1A (regla del proyecto, no verificación oficial). Se conserva como texto. ON UPDATE CASCADE permite corregir el CI y actualizar sus referencias.

2. Ajusta usuario, contraseña y puerto de MySQL en conexion.py si es necesario.
3. Ejecuta `python -m pip install -r requirements.txt` y `python main.py`.
4. Usuario admin, contraseña somosingecitos (demostración local, no producción).

Cambios: nombres de mínimo dos letras, límites de columnas, teléfonos locales de ocho dígitos, direcciones de mínimo cinco caracteres, raza seleccionable y personalizada, calendario independiente con aceptar/cancelar, reportes en tabla antes de mostrar gráficas, selector Markov de 1 a 60 periodos. Sin dotenv. El calendario permite navegar libremente; adopción e inicio de estadía mantienen la regla de fecha actual, y el registro de perros no permite fechas futuras. El modelo Markov conserva las ponderaciones heurísticas anteriores. No es una predicción mensual validada.

Reemplaza los cinco archivos Python modificados; conserva los demás de Huellitas_corregido. No necesitas configurar_login.py ni .env. Se comprobó sintaxis y validaciones básicas, no la interfaz completa ni MySQL real. Comprueba especialmente calendario, altas, cambios de raza y gráficas en tu equipo.

## CI del responsable del hogar
Se conserva id_hogar como clave primaria. El CI del responsable es obligatorio y puede repetirse entre hogares. Para una base existente, agregar primero ci_responsable VARCHAR(15) NULL, completar los CI reales y luego cambiar a NOT NULL. Para una instalación nueva usar el SQL completo.

## Reportes Excel y alimentación
Instala las dependencias con `python -m pip install -r requirements.txt`. Ejecuta `python main.py`. Los cuatro reportes tienen botón Generar Excel. Los archivos XLSX contienen tablas y resumen (las gráficas se muestran en pantalla). El costo es estimado, con tarifa editable de Bs 6 por día. Se cuentan días desde el registro hasta la adopción, descontando asignaciones hasta su cierre real; una asignación vencida sin cerrar sigue fuera del albergue. Se incluye el ingreso y retorno y se excluye la salida. No se registran compras ni tarifas históricas. Los datos de prueba son para una base vacía. SQL sin cambios, ubicado en base_de_datos. No se necesita recrear la base existente.
