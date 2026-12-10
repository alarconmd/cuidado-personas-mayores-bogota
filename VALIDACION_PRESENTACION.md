# Validación de presentación y Business Model Canvas

**Fecha:** 10 de diciembre de 2026  
**Base de contenido:** informe y explorador v1.2, corte normativo 21 de noviembre de 2026, línea base `b641bd4`.

## Entregables

- `Presentacion_Modelo_Negocio_Cuidado_Mayor_Bogota.pptx`: 18 diapositivas, 16:9, editables salvo el canvas insertado como imagen.
- `Business_Model_Canvas_Cuidado_Mayor_Bogota.png`: 3840 × 2160 píxeles, RGB.
- `research/generar_presentacion.py`: fuente reproducible de contenido, fórmulas y diseño.
- `research/validar_presentacion.py`: validación estructural y de contenido.

## Matriz de pruebas

| Prueba | Resultado |
|---|---|
| Compilación de los scripts con `py_compile` | OK |
| Generación de PPTX y PNG | OK |
| Apertura con `python-pptx` y prueba de paquete ZIP | OK |
| Apertura con Microsoft PowerPoint 16.0 | OK; 18 diapositivas |
| Exportación real desde PowerPoint a PDF | OK; 18 páginas |
| Páginas en blanco | Ninguna; la diapositiva 5 es intencionalmente una imagen sin capa de texto PDF |
| Formas fuera del lienzo | Ninguna |
| Ajuste vertical del texto medido con `TextFrame2` de PowerPoint | 0 alertas tras ampliar siete cuadros |
| Revisión visual del mosaico de 18 diapositivas | OK |
| Revisión ampliada de tablas y cierre —diapositivas 4, 8, 12, 13, 14, 17 y 18— | OK |
| Contraste del enlace final | OK; hipervínculo aplicado a la caja, no al estilo del texto |
| Integridad y dimensiones del PNG | OK |
| Correspondencia del canvas PNG con la imagen incrustada en diapositiva 5 | OK; mismo SHA-256 |
| Totales de planta y presencia de supuestos/advertencias | OK |
| `git diff --check` | Sin errores de espacio o marcadores de conflicto |

## Reconciliación numérica

| Modalidad | Cuidadores/auxiliares para 20 / 35 / 50 cupos | Total de personas para 20 / 35 / 50 cupos |
|---|---:|---:|
| Centro día | 6 / 10 / 16 | 14 / 20 / 30 |
| Residencia | 14 / 23 / 33 | 23 / 36 / 49 |

Fases de implementación: 3 personas en diseño/viabilidad, 5 en obra/autorización, 12 para piloto diurno de 12 usuarios, 14 para centro día de 20 cupos y 23 para residencia opcional de 20 cupos.

### Supuestos que deben conservarse

- Son **equivalentes de tiempo completo redondeados**, no mínimos legales universales ni dotación aprobada por SDS.
- Centro día: 10 horas/día, 7 días; un puesto por cada 7 usuarios.
- Residencia: 16 horas diurnas con un puesto por cada 7 usuarios y 8 horas nocturnas con uno por cada 10; nunca menos de dos personas de noche.
- Jornada de cálculo: 42 horas/semana; reserva de 15 % para ausencias; redondeo hacia arriba.
- Dirección, coordinación, activación, administración, alimentación y limpieza son hipótesis de planta. Mantenimiento, salud y transporte se contratan aparte.
- Se debe recalcular con tareas, minutos, dependencia, transferencias con dos personas, distribución física, pausas, SG-SST, suplencias, simultaneidad y evacuación reales.

## Límites

La revisión demuestra integridad y legibilidad de los archivos, no viabilidad del inmueble, suficiencia legal de una planta real, desempeño de dispositivos, disponibilidad de una IPS ni autorización comercial. No se inventan tarifas, salarios, precios ni resultados clínicos. La demo digital referenciada usa datos sintéticos.

## Huellas de los archivos validados

- **PPTX SHA-256:** `e65e608eeb6ae6155379d86716a09cbb3d3b9cfbb94a26d5f98e716e9451012c`
- **PNG SHA-256:** `0ebe07eba0bb039f9fbe75713c56bd31340f1084971e3a35c4f5c684427532bc`
