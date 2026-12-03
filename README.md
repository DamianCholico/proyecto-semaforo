# Sistema de Semáforo Vehicular en Cruce en "T" con ESP32

Proyecto integrador para las materias de **Circuitos Electrónicos** y **Programación Estructurada** (Universidad de Guadalajara — Centro Universitario de Tlajomulco). Consiste en un semáforo vehicular controlado por un **ESP32** programado en **MicroPython** sobre una maqueta física de cruce en "T" con cableado oculto.

## Integrantes y roles
* **Damián Azael Cholico Cabrera:** Armado físico de la maqueta, cableado oculto, pruebas funcionales, entrega de la maqueta y redacción de documentación/repositorio.
* **Ricardo Esau De La Rosa Celaya:** Apoyo en la compra/adquisición de materiales del proyecto.

## Descripción del proyecto
La maqueta simula un cruce vial en "T" construido sobre cartón pintado con pintura acrílica, con calle principal, paso peatonal y vía secundaria con señalización de **ALTO** y prohibición de giro. Un módulo miniatura de semáforo de 4 pines (`GND`, `R`, `Y`, `G`) se ubica en la franja inferior antes del paso peatonal y ejecuta un ciclo continuo con transiciones parpadeantes alimentado por puerto USB.

## Conexiones y diseño electrónico
* **Lógica y alimentación:** Salidas GPIO configuradas en modo salida (`Pin.OUT`) a nivel nominal de **3.3 V**, tierra común (`GND`) y alimentación mediante USB. El módulo de semáforo incluye resistencias SMD integradas en su tarjeta, por lo que no requiere resistencias externas adicionales.
* **Módulo de semáforo -> ESP32:**
  * `GND` -> `GND`
  * `R` (Rojo) -> `G13` (`GPIO13`)
  * `Y` (Amarillo / Naranja) -> `G14` (`GPIO14`)
  * `G` (Verde) -> `G27` (`GPIO27`)

## Lista de materiales y costos estimados
| Componente / Material | Origen | Costo |
| :--- | :--- | :--- |
| Placa de desarrollo ESP32 (1) | Compra por separado | $184.16 |
| Módulo semáforo miniatura 4 pines (1) | Compra por separado (SMD integradas) | $56.19 |
| Protoboard, cables dupont, LEDs y cableado | Kit electrónico Mercado Libre | $289.73 |
| Cartón, pintura acrílica y acabados | Maqueta cruce en "T" | $75.00 |
| **Total estimado** | | **$605.08** |

## Estructura del repositorio
* `README.md`: Documentación general del proyecto e instrucciones.
* `src/` (o raíz): Código fuente comentado en MicroPython (`main.py`).
* `hardware/`: Esquemático exportado desde KiCad 10.0 (PDF/imagen y archivos del proyecto).
* `docs/`: Reporte técnico en PDF (`reporte_tecnico_semaforo_esp32.pdf`).
* `media/`: Fotos de la maqueta terminada, cableado inferior y video corto de demostración (o enlace al video).

## Instrucciones de armado y ejecución
1. **Conexión física:** Conecta `GND`, `G13`, `G14` y `G27` del ESP32 hacia el módulo de semáforo de 4 pines a través del paso inferior de la maqueta y alimenta el ESP32 por USB.
2. **Carga del código:** Abre **Thonny** (o tu entorno de MicroPython), conecta el ESP32 y sube el script como `main.py` para que inicie automáticamente al energizar la placa.
3. **Pausar arranque automático:** Si necesitas editar o probar cambios en Thonny, detén el ciclo con `Ctrl + C` o renombra el archivo en el ESP32 (por ejemplo, a `semaforo.py`).

## Pruebas y limitaciones
* **Ciclo validado:** Rojo fijo (`5.0 s`), verde fijo (`3.5 s`) + 3 parpadeos (`0.25 s`), y amarillo/naranja fijo (`2.0 s`) + 4 parpadeos (`0.25 s`), operando de forma continua por USB tras corregir la señal amarilla de `G12` a `G14`.
* **Limitaciones:** Emplea un solo módulo de semáforo en la vía principal, sin semáforos independientes en todos los accesos ni sensores vehiculares o peatonales, y requiere alimentación USB.
