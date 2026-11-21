# Verificación de enlaces oficiales

**Fecha de ejecución:** 21 de noviembre de 2026.

Se revisaron **73 URLs únicas** procedentes de las 70 fuentes y de las páginas operativas de los 19 controles, mediante solicitud GET con agente de navegador y redirecciones habilitadas.

## Resultado

- **69 URLs:** respuesta HTTP 200.
- **1 URL:** HTTP 403 en Cámara de Comercio de Bogotá, consistente con protección anti-bot del sitio. Se conserva porque es la página institucional de registro mercantil y no se reemplaza por un intermediario.
- **3 URLs:** error de validación SSL en el entorno de ejecución, no HTTP 404. Corresponden a DNP/CONPES 4143, IDPC y SIC. Se conservan por ser las fuentes institucionales originales y deben abrirse en el navegador para comprobar su contenido.
- **0 URLs:** HTTP 404 en la auditoría final.

La respuesta HTTP no demuestra por sí sola vigencia jurídica ni que el contenido siga siendo idéntico al analizado. Las normas críticas se contrastaron además con compilaciones oficiales y textos completos capturados localmente. Un enlace accesible tampoco sustituye la revisión del acto administrativo o de la versión vigente al radicar un proyecto.

El archivo `research/enlaces_resultado.json` es un artefacto local de ejecución y no se publica. Puede reproducirse la comprobación desde las URLs contenidas en `data/fuentes_*.json`, `data/referentes_*.json` y `data/permisos_*.json`.
