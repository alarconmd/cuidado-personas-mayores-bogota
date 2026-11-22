# Verificación de enlaces y trazabilidad

**Fecha de ejecución:** 21 de noviembre de 2026. **Alcance:** versión 1.1, incluida la ampliación arquitectónica.

Se revisaron **81 URLs únicas** procedentes de 77 fuentes y de las páginas operativas de 20 controles, mediante GET con agente de navegador y redirecciones habilitadas.

## Resultado

- **79 URLs:** respuesta HTTP 200.
- **2 URLs:** HTTP 403 por protección anti-bot: Cámara de Comercio de Bogotá (registro mercantil) y SIC (protección de datos). Se conservan los canales institucionales para apertura manual.
- **3 URLs:** requirieron reintento sin validación SSL en este entorno: DNP/CONPES 4143, IDPC y SIC. Las dos primeras respondieron 200; SIC mantuvo 403. Esto no se presenta como validez del certificado ni como contenido verificado.
- **0 URLs:** HTTP 404 en la auditoría final.

Las siete fuentes arquitectónicas nuevas y el canal IDU del control P20 respondieron. Las copias alojadas en Scribd o curadurías son **copias de consulta**, no publicación oficial del ICONTEC; su disponibilidad HTTP no prueba edición vigente. Antes de diseñar/construir deben cotejarse los originales oficiales, especialmente NTC 5017, 4960, 4145 y 4349.

La respuesta HTTP no demuestra vigencia jurídica ni identidad del contenido. Las normas críticas se contrastaron además con textos completos o compilaciones capturados localmente. Un enlace accesible no sustituye acto administrativo, concepto predial ni revisión profesional.

`research/enlaces_resultado.json` es un artefacto local excluido de Git. La comprobación se reproduce desde las URLs de `data/fuentes_*.json`, `data/referentes_*.json` y `data/permisos_*.json`.
