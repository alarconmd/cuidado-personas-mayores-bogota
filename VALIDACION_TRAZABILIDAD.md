# Validación del viaje digital — versión 1.2

**Fecha:** 21 de noviembre de 2026. **Alcance:** diferenciación, recorrido digital, privacidad, trazabilidad, costeo, exportaciones e informe.

## Datos y compilación

- 45 actividades A01–A45; 24 controles P01–P24; 16 fases J01–J16 y 14 momentos digitales B01–B14.
- 6 diferenciadores V01–V06; 12 módulos T01–T12; 4 perfiles PV01–PV04; 12 eventos sintéticos E01–E12.
- 24 indicadores K01–K24; 9 etapas H01–H09; 67 dimensiones D01–D67; 65 partidas C01–C65; 78 fuentes.
- `research/validar.py`: validación satisfactoria de conteos, secuencias, identificadores, campos, fuentes, controles, CSV, marcadores y contenido crítico.
- Informe fuente: 41.485 palabras aproximadamente; 380 identificadores únicos; sitio autocontenido, sin dependencias JavaScript/CSS externas.
- `node --check` sin errores en `aplicacion.js`, `arquitectura.js` y `trazabilidad.js`.

## Pruebas funcionales en el HTML ensamblado

- Vista `#trazabilidad`: 6 diferenciadores, 14 pasos, 4 perfiles y 12 módulos presentes.
- Selección B09: detalle “Nutrición: ingrediente, plato e ingesta” correcto.
- PV02 en vista familiar: 6 eventos visibles y 0 eventos técnicos de ubicación; en operación: 7 eventos y 1 ubicación. Se verificó minimización de la vista familiar.
- Activación de fotografía: perfil cambia a PV04, URL queda en `#trazabilidad/PV04` y aparece solamente el evento fotográfico adicional.
- Descargas comprobadas: `dashboard_sintetico.csv` y `viaje_trazabilidad_B01_B14.csv`; copia de declaración operativa.
- Enlaces profundos B13, B14 y T12: detalle correcto y módulo T12 abierto. Búsqueda “RFID”: 8 resultados en la prueba.
- J10 presenta cuatro enlaces a B06, B07, B09 y B10; el enlace B09 cambia correctamente a la vista digital.
- Costeo: C54 inicia en 20 unidades, C57/C63 en cero; al excluir digital desaparecen C54–C65. Prueba C54: 20 × COP 1.000.000 = COP 20.000.000.
- Móvil 390 × 844: `clientWidth` y `scrollWidth` del documento = 375 px, sin desbordamiento horizontal; menú, enlaces y simulador operativos.
- Escritorio 1440 × 1000: sin desbordamiento del documento. La prueba final no registró errores JavaScript ni errores de consola.

## Informe PDF

- 148 páginas; ninguna página sin texto.
- Numeración corregida y comprobada: 14.4 Régimen vigente, 14.5 Decisión recomendada, 14.6 Nutrición y 14.7 Medicamentos/coordinación sanitaria.
- Declaración de diferenciación, sección 13.6, capítulos 14.6–14.7 y Anexo I inspeccionados visualmente.
- Anexo I comienza en la página 56; tabla Markdown convertida en tabla HTML imprimible, con identificadores sin separación forzada.

## Límites de la validación

Las pruebas demuestran coherencia documental y funcionamiento de la simulación, no desempeño de dispositivos, exactitud clínica/metrológica, cumplimiento de un predio, habilitación sanitaria o autorización para administrar medicamentos. Todos los residentes, profesionales, lotes, horas, gramos y resultados del dashboard son ficticios. El sitio no recibe, transmite ni conserva datos personales; únicamente guarda localmente la preferencia de tema. Antes de operar se requieren pilotaje, conceptos aplicables, prestadores verificados, pruebas técnicas, consentimientos y autorizaciones.
