## Anexo I · Viaje integral del cliente y trazabilidad

B01–B05 preparan la relación; B06–B11 ejecutan y cierran la jornada; B12–B13 ajustan y gestionan complejidad; B14 protege la salida. Se combina con J01–J16 y P21–P24; no reemplaza la ruta asistencial ni el contrato sanitario.

|ID|Momento|Persona mayor|Familia autorizada|Evidencia de cierre|Decisión de no avanzar|
|---|---|---|---|---|---|
|B01|Descubrimiento|Escucha apoyo, no vigilancia.|Demo sintética y límites.|Promesa–prueba–responsable–precio.|No prometer exactitud, cero caídas o salud sin habilitación.|
|B02|Privacidad|Decide por módulos con apoyos.|Acceso limitado por autorización.|Perfil PV, aviso y autorizaciones separadas.|Sin voluntad/base válida, alternativa no digital.|
|B03|Contrato|Comprende módulos y salida.|Precio, límites y canal de emergencia.|Contrato, RACI, SLA real y anexos.|No trasladar responsabilidades ni ocultar terceros.|
|B04|Línea base|Participa en metas sin diagnóstico del cuidador.|Aporta antecedentes autorizados.|Valoración social, conceptos externos y plan.|No aceptar dependencia contraria a art. 3 ni pruebas indiscriminadas.|
|B05|Vinculación|Prueba comodidad y retiro.|Verifica cuenta y accesibilidad.|Dispositivo, roles, cobertura, alternativa y aceptación.|No activar todos los datos ni usar datos reales de prueba.|
|B06|Plan diario|Elige actividades y puede ajustar.|Recibe agenda autorizada.|Plan, turnos, dispositivos, menú y contingencia.|No agendar clínica solo por preferencia.|
|B07|Evento de cuidado|Recibe cuidado privado y respetuoso.|Ve rol, hora, resultado y observación relevante.|ID, autor, timestamp, resultado y corrección aditiva.|Una lectura RFID sola no basta como prueba.|
|B08|Posible caída|Verificación humana y respuesta.|Alerta/cierre si están autorizados.|Acuse, llegada, actuación, 123/IPS y cierre.|No esperar al familiar ni prometer detección total.|
|B09|Nutrición|Comida segura, sabrosa y elegible.|Plan, ficha, porción, consumo/método y sobrante.|Receta–producción–porción–consumo y alérgenos.|Foto no mide ingesta; cuidador no cambia dieta clínica.|
|B10|Medicamento|Autonomía segura o administración por prestador.|Saldo de libro, conciliación y administración externa.|Custodia, lote, prescripción, historia clínica y diferencias.|Saldo digital no garantiza stock; cuidador no administra.|
|B11|Cierre diario|Conoce y puede complementar resultados.|Resumen con fecha de corte y próximos pasos.|Hechos, omisiones, pendientes, accesos y acuse.|No borrar eventos desfavorables ni confundir cierre con alta.|
|B12|Revisión mensual|Interpreta y decide con apoyos.|Comprende cambios y costos autorizados.|Informe externo, historia clínica, plan versionado y cierre.|No diagnóstico por reloj ni batería automática.|
|B13|Alta complejidad|Conoce alternativas y transición.|Prestador, 24/7, riesgos, costos y límites.|Concepto SDS, REPS, ingeniería, contrato y emergencia.|Sin puerta jurídica/técnica no instalar ni publicitar hospitalización.|
|B14|Salida digital|Puede revocar y recibir transición segura.|Acceso revocado y entrega a autorizado.|Baja dispositivo/cuenta, exportación y retención/eliminación.|No borrar historia clínica ni conservar acceso por conveniencia.|

### Tres historias de demostración

**Día autónomo, PV01:** la persona no acepta ubicación continua. Registra higiene, actividad ocupacional, nutrición y preferencias en puntos de lectura. El familiar ve resultados y una recomendación pendiente. Al retirar la manilla se activa tarjeta/registro manual sin perder el paquete base.

**Riesgo de caída, PV02:** se autoriza ubicación por zonas y sensor en horario definido. Un evento resulta falso positivo. Se documenta acuse, verificación, estado, comunicación y ajuste técnico; no se publica el mapa completo. El resultado se usa para mejorar, no para afirmar que el sensor “salvó” a la persona.

**Plan clínico externo, PV03:** la IPS define signos y administración de medicamentos; el centro coordina espacio, custodia y observaciones sociales dentro del alcance. El dashboard muestra el responsable externo, saldo conciliado y fecha de corte. Si se considera hospitalización domiciliaria, se abre B13 y no se activa hasta concepto, habilitación, ingeniería y emergencia.

### Definición de “tiempo real” para el contrato

Cada módulo especifica frecuencia de captura, latencia objetivo medida, disponibilidad, última sincronización visible, comportamiento sin red, alerta fuera de horario y responsable de respuesta. No se emplea “tiempo real” para una lectura almacenada y sincronizada horas después ni para una consulta familiar sin garantía de actualización. La disponibilidad objetivo y las métricas de respuesta se prueban en piloto; el informe no inventa porcentajes ni minutos universales.

### Composición del reporte diario

1. Identidad seudónima, jornada, hora de corte y estado de sincronización.
2. Planes y cuidados: realizados, rechazados, omitidos, reprogramados, resultado y observación.
3. Participación emocional, física, ocupacional y cognitiva en lenguaje social, sin diagnóstico.
4. Nutrición: plan, servido, consumido con método, sobrantes, aceptación, alérgenos y próximos pasos.
5. Medicamentos: custodia/saldo/conciliación y administración externa solo dentro del alcance autorizado.
6. Alertas: acuse, verificación, actuación, cierre y falsos eventos.
7. Recomendaciones externas y responsables; fecha límite o revisión acordada.
8. Pendientes, mensaje de la persona y canal humano de contacto.

### Evidencia de diferenciación al final del piloto

El proyecto debe poder mostrar una muestra de eventos auditados, conciliación nutricional y farmacéutica, alertas cerradas, accesos revisados, retiro simulado por lote, contingencia sin red, cambio de voluntad, baja de dispositivo y reporte accesible. También debe mostrar mejoras o daños detectados. Si la tecnología solo aumenta registros sin mejorar decisiones o experiencia, no se escala.
