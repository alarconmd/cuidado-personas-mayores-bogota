# Validación del módulo arquitectónico — versión 1.1

**Fecha:** 21 de noviembre de 2026. **Alcance:** sitio local, datos, exportaciones y PDF.

## Datos y compilación

- 67 controles únicos D01–D67; 53 partidas únicas C01–C53; 77 fuentes; 20 trámites/controles.
- Referencias cruzadas, campos, secuencias, JSON y CSV validados por `research/validar.py`.
- Informe generado: 33.937 palabras aproximadamente; sitio autocontenido, sin JavaScript/CSS externos.
- `node --check` sin errores para `aplicacion.js` y `arquitectura.js`.

## Pruebas funcionales en navegador

- Navegación directa a `#dimensiones`: vista y menú activos; 67 filas presentes.
- Filtro “timbre”: tres controles pertinentes; búsqueda global y enlace profundo a D35 operativos.
- Apertura de ficha NTC 5017 desde D35 operativa.
- Prueba aritmética: cantidad 2 × precio COP 1.000 = COP 2.000; imprevistos 10 % = COP 200; total = COP 2.200.
- Parámetros de cuatro baños y dos duchas actualizaron correctamente puerta C20 y ducha C28; ascensor C44 aparece solo al activarlo.
- Exportación CSV comprobada con parámetros, cantidades, precios, subtotales, imprevistos y total.
- Escritorio 1440 × 1000 y móvil 390 × 844: sin desbordamiento horizontal del documento; tablas con desplazamiento interno. Sin errores de consola en el explorador.

## PDF

- 125 páginas; ninguna página sin texto; portada, sección de baños (página 21) y Anexo G (página 116) inspeccionados visualmente.
- Contiene secciones 7.5–7.8, Anexos F/G, cota de puerta abatible hacia el exterior y fuentes con anclas internas.

## Límites

Las pruebas demuestran funcionamiento del software y coherencia documental, no cumplimiento físico de un predio. Las cantidades iniciales son hipótesis; los precios comienzan vacíos. Las NTC deben cotejarse con ediciones ICONTEC oficiales vigentes. La aceptación final requiere profesionales competentes, medición de obra y autoridades.
