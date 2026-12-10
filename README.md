# Cuidado mayor, reglas claras

Informe normativo, estructural, comercial y operativo para un centro social de cuidado de personas mayores en **Bogotá D.C., Colombia**, con cuidadores, dirección técnica de enfermería y red sanitaria externa.

## Entregables

- **Explorador interactivo:** https://alarconmd.github.io/cuidado-personas-mayores-bogota/
- **Informe de lectura:** https://alarconmd.github.io/cuidado-personas-mayores-bogota/documento.html
- **Informe PDF — 148 páginas:** `Informe_Cuidado_Personas_Mayores_Bogota_21NOV2026.pdf`
- **Presentación ejecutiva — 18 diapositivas:** `Presentacion_Modelo_Negocio_Cuidado_Mayor_Bogota.pptx`
- **Business Model Canvas — PNG 4K:** `Business_Model_Canvas_Cuidado_Mayor_Bogota.png`
- **Fuente editable:** `INFORME_NORMATIVO.md`
- **Módulo arquitectónico:** https://alarconmd.github.io/cuidado-personas-mayores-bogota/#dimensiones
- **Diferenciación y viaje digital:** https://alarconmd.github.io/cuidado-personas-mayores-bogota/#trazabilidad
- **Matrices:** `matriz_actividades.csv`, `ruta_cumplimiento.csv`, `fuentes.csv`, `matriz_dimensiones.csv`, `presupuesto_adecuacion.csv`, `viaje_trazabilidad.csv`, `modulos_trazabilidad.csv` y `perfiles_privacidad.csv`
- **Repositorio:** https://github.com/alarconmd/cuidado-personas-mayores-bogota
- **Verificación técnica:** `VALIDACION_ARQUITECTURA.md`, `VALIDACION_TRAZABILIDAD.md`, `VALIDACION_PRESENTACION.md` y `VERIFICACION_ENLACES.md`

**Corte normativo:** 21 de noviembre de 2026.

## Conclusión central

El escenario recomendado es **centro social autorizado bajo la Ley 1315 + enfermera directora de calidad no clínica + prestadores sanitarios externos verificados**. No ser IPS no elimina la autorización de instalación y funcionamiento, el POT, sanidad, Bomberos, obligaciones laborales, consumidor, datos ni demás capas.

La enfermera puede dirigir y supervisar el cuidado social. Diagnóstico, tratamiento, procedimientos, administración de medicamentos, rehabilitación y telemonitoreo clínico se asignan a prestadores habilitados. La Resolución 1644 de 2026 permite analizar un punto de enlace para telemedicina externa; no habilita al centro para improvisar consultas por mensajería.

## Funciones del sitio

Trece vistas, cuatro presets, configuración en vivo, bloqueadores y condiciones, briefing copiable, 45 actividades, 24 controles con paso a paso, 16 fases originales más 14 momentos digitales, nueve etapas de apertura —incluida la puerta de piloto H09—, análisis POT/estructura, 11 modelos técnicos, 24 indicadores, informe íntegro y 78 fuentes enlazadas.

La vista **Trazabilidad y familia** formula la diferenciación “cuidado verificable con privacidad elegida”, seis ventajas con prueba, 12 módulos T01–T12, cuatro perfiles PV01–PV04 y una simulación de 12 eventos sintéticos con vistas familiar/operación, filtros y exportación. Incluye límites de RFID, RTLS, caídas, nutrición, medicamentos y salud externa; no almacena ni transmite datos personales.

La vista **Dimensiones y costeo** incorpora 67 controles con cota, estatus jurídico/técnico, numeral, aplicación y método de verificación. Cubre acceso, pasillos, rampas y mediacañas, escaleras, ascensores, puertas, baños, duchas, barras, llamados y programa. Su calculadora contiene 65 partidas —incluidas 12 digitales—, parámetros y cantidades editables, precios COP ingresados por el usuario, imprevistos opcionales y exportación CSV. No incluye precios de mercado ficticios ni declara cumplimiento.

El sitio no calcula un porcentaje de cumplimiento ni declara viabilidad. No usa analítica, cookies de seguimiento, fuentes externas de JavaScript/CSS ni servicios de terceros para renderizar. Solo guarda localmente la preferencia de tema.

## Presentación ejecutiva y canvas

La presentación `Presentacion_Modelo_Negocio_Cuidado_Mayor_Bogota.pptx` resume el modelo en 18 diapositivas: propuesta de valor, Business Model Canvas, portafolio e ingresos, admisión, interdependencias, viaje del cliente, trazabilidad y privacidad, habilitación, planta por fases y escala, economía unitaria, ruta H01–H09, indicadores y plan de 90 días. El archivo `Business_Model_Canvas_Cuidado_Mayor_Bogota.png` es la versión autónoma en 3840 × 2160 píxeles.

El escenario de planta —no un mínimo legal ni una dotación aprobada por SDS— parte de 42 horas semanales, 15 % de reserva para ausencias y redondeo hacia arriba. Propone 3 personas en diseño, 5 en obra/autorización, 12 para un piloto diurno de 12 usuarios y 14 para centro día de 20 cupos; la residencia de 20 cupos requeriría 23 bajo los mismos supuestos. Para 20/35/50 cupos, los totales son 14/20/30 en centro día y 23/36/49 en residencia. Deben recalcularse con dependencia, minutos de tarea, distribución física, turnos, pausas, suplencias y evacuación reales.

Regeneración y validación local:

```bash
python -m pip install -r requirements-presentacion.txt
python research/generar_presentacion.py
python research/validar_presentacion.py
```

`research/generar_presentacion.py` contiene el contenido, las fórmulas y el diseño; `research/validar_presentacion.py` comprueba estructura, conteos, contenido crítico, límites de las formas, integridad del PPTX y correspondencia del canvas incrustado con el PNG.

## Uso local

No requiere instalación para visualizar:

```bash
python -m http.server 8877
```

Abrir `http://127.0.0.1:8877/`. También puede abrirse `index.html` directamente; el servidor facilita descargas y rutas relativas.

## Regenerar

El generador usa solo la biblioteca estándar de Python:

```bash
python research/generar.py
python research/validar.py
node --check research/aplicacion.js
node --check research/arquitectura.js
node --check research/trazabilidad.js
```

Edite los JSON de `data/` y los capítulos Markdown de `reporte/`; no edite únicamente el HTML generado. `generar.py` reconstruye el informe, el explorador, la versión de lectura y los CSV desde la misma fuente.

Para actualizar la evidencia documental local se requieren `requests`, `beautifulsoup4` y `pypdf`:

```bash
python research/capturar_fuentes.py
```

Los textos completos se guardan en `research/fuentes/`, excluidos de Git. El manifiesto local conserva URL, estado, bytes y SHA-256. El repositorio publica citas y enlaces, no copias masivas de compilaciones jurídicas.

## Cambios 2026 incorporados

- **Resolución Conjunta 1989:** derogó el procedimiento conjunto SDS-SDIS de 2013; no eliminó la autorización nacional de la Ley 1315. El informe explica la limitación del canal distrital localizado.
- **Resolución 2080:** revocó la 1732 de 2026, que no fue publicada en Diario Oficial; continúa la Resolución 3100 y sus modificaciones.
- **Resolución 1644:** derogó la 2654 de 2019 y actualizó telesalud, telemedicina, teleorientación, nodos y puntos de enlace.
- **POT y curadurías:** se usa el texto compilado del Decreto 555, artículos 233 y 243, y el Decreto 1538 de **2005** para accesibilidad. Desde 2023 los conceptos de uso del suelo se radican en curadurías; se advierte la instrucción presencial publicada por Curaduría 1 en mayo de 2026.

## Estructura

- `data/`: contenido estructurado, una sola fuente para sitio y anexos.
- `reporte/`: análisis narrativo por capítulos.
- `research/plantilla.html`, `estilos.css`, `aplicacion.js`: fuentes del explorador.
- `research/arquitectura.js`, `arquitectura.css`: matriz dimensional y calculadora, integradas al HTML autocontenido por el generador.
- `research/trazabilidad.js`, `trazabilidad.css`: diferenciación, viaje digital, perfiles de privacidad y dashboard sintético.
- `research/generar.py`: compilación.
- `research/validar.py`: referencias, conteos, marcadores y archivos.
- `research/capturar_fuentes.py`: evidencia local opcional.
- `index.html`: explorador autocontenido generado.
- `documento.html`: informe de lectura e impresión.

## Advertencia

Investigación técnico-documental, no concepto jurídico, autorización, certificado de cumplimiento ni concepto de uso del suelo. No se proporcionó un predio real, capacidad, licencia o perfil clínico. La operación exige validación predial, expediente completo, respuesta de autoridades y profesionales competentes. En particular, el canal posterior a la Resolución Conjunta 1989 debe confirmarse con la Secretaría Distrital de Salud; un radicado no equivale a autorización.
