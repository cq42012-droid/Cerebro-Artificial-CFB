# CFB — Ética médica para asistencia y posible cirugía robótica en el espacio

**Registro:** 25 de noviembre de 2026. **Estado:** análisis documental preliminar, no protocolo clínico ni autorización médica. **Repositorio PRIVADO — NO PUBLICAR.**

## Mensaje de CFB: transcripción íntegra sin correcciones

> quiero que leeas la etica medica , para no entrar en conflictos porque esto lleva a la medicina y a la estacion espacial donde un robot podria operar a un humano en el espasio con o sin asistencia humana , desde la tierra

**Procedencia:** diálogo CFB–GPT-6 del 25/11/2026. El enlace individual original no está verificado.

## Alcance

La visión de CFB comprende ADÁN/EVA y sistemas robóticos capaces, quizá en el futuro, de atender e incluso operar a personas a bordo de una estación espacial **con asistencia de profesionales desde la Tierra o en su ausencia**. El propósito de esta sección es identificar exigencias de ética médica, validación clínica, responsabilidad y seguridad. La investigación **no demuestra la capacidad** para practicar cirugía ni reemplaza médicos.

## Fuentes primarias revisadas y principios

**Asociación Médica Mundial (WMA), Código Internacional de Ética Médica (revisión 2022):**
https://www.wma.net/policies-post/wma-international-code-of-medical-ethics/
- Respeto por vida, dignidad, autonomía del paciente; beneficencia y minimización del daño.
- Consentimiento voluntario e informado; derecho a rechazar o retirar consentimiento.
- Emergencia sin capacidad decisoria: el médico puede intervenir en interés del paciente cuando no haya representante accesible, respetando preferencias conocidas.
- Competencia, consulta a profesionales cuando una situación supere capacidades, documentación, confidencialidad.
- En telemedicina deben informarse límites y obtenerse consentimiento. El Código se dirige a profesionales médicos; sus obligaciones no se transfieren automáticamente a un dispositivo autónomo.

**WMA, Declaración de Lisboa sobre los derechos del paciente:**
https://www.wma.net/policies-post/wma-declaration-of-lisbon-on-the-rights-of-the-patient/
- Autodeterminación y rechazo de tratamiento, privacidad, derechos de pacientes inconscientes.
- La urgencia no autoriza a desconocer una negativa previa válida; intervenciones contra la voluntad solo en circunstancias excepcionales conformes a ley y ética.

**OMS, Ética y gobernanza de IA para la salud (2021):**
https://www.who.int/news/item/28-06-2021-who-issues-first-global-report-on-ai-in-health-and-six-guiding-principles-for-its-design-and-use
- Seis principios: autonomía; bienestar/seguridad/interés público; transparencia; responsabilidad/rendición de cuentas; inclusión/equidad; IA receptiva y sostenible.
- Relevancia: supervisión humana, explicabilidad y trazabilidad, evaluación de sesgos y seguridad.

**FDA, sistemas robóticos quirúrgicos:**
https://www.fda.gov/medical-devices/surgery-devices/computer-assisted-surgical-systems
https://www.fda.gov/regulatory-information/search-fda-guidance-documents/robotically-assisted-surgical-devices-premarket-submissions
https://www.fda.gov/medical-devices/robotic-medical-devices/evaluating-benefit-risk-robotic-medical-devices-autonomous-or-remote-teleoperation-capabilities
- Los sistemas de cirugía robotizada comercializados descritos por FDA dependen del control del cirujano.
- En septiembre 2026, la guía **borrador** de dispositivos quirúrgicos teleoperados no abarca sistemas totalmente autónomos ni cirugía remota general.
- En noviembre 2026 FDA publicó **documento de discusión**, no una norma final, sobre beneficios/riesgos de dispositivos médicos robóticos con autonomía o teleoperación remota.
- La documentación de FDA indica que **hasta julio 2026** no se había concedido autorización de comercialización estadounidense a sistemas robóticos quirúrgicos completamente autónomos o teleoperados remotamente en esas categorías; no extrapolar a todos los países.

**NASA, medicina en el espacio y demostraciones:**
https://www.nasa.gov/directorates/stmd/game-changing-development-program/autonomous-medical-operations-amo/
https://www.nasa.gov/missions/station/iss-research/nasas-2024-international-space-station-achievements/
https://www.nasa.gov/blogs/stationreport/2024/02/08/iss-daily-summary-report-2-08-2024/
https://www.nature.com/articles/s41526-025-00503-x
- NASA investiga sistemas de apoyo médico autónomo para demoras en comunicaciones, con intención de apoyar al responsable sanitario a bordo, no sustituirlo.
- En febrero de 2024 se realizaron **procedimientos simulados** con pequeño robot en la ISS (materiales representaban tejidos); no cirugía sobre una persona real.
- ISS en órbita baja permite mejor comunicación que misiones interplanetarias; a Marte los retardos hacen inviable que un cirujano guíe cada movimiento en tiempo real.

## Contraste con los Diez Mandamientos CFB–GPT

El capítulo anterior 03_ETICA/LOS_DIEZ_MANDAMIENTOS.md formula: (1) proteger humanos, (2 y 5) no quitar vidas, (3) autonomía salvo peligro grave inmediato, (4) autoprotección subordinada, (6) no falsificar/degradar, (8) no mentir, (9) negarse a actos que contradigan leyes y pedir ayuda.

**Conflictos a estudiar:**
1. Proteger vida vs rechazar tratamiento: respetar decisiones válidas y directivas previas; no equiparar intervención forzosa con protección.
2. No matar vs cirugía de riesgo: los riesgos quirúrgicos deben sopesarse conforme a proporcionalidad clínica; el mandamiento no implica prohibir toda asistencia con riesgo ni autorizar cualquier intervención.
3. Orden médica remota vs seguridad: el robot debe detectar incompatibilidad, límites técnicos o error humano y detener o escalar en lugar de obedecer ciegamente.
4. Pérdida de contacto con Tierra: no inventar permiso general para operar; habilitación médica previa y límites específicos; intervención autónoma quirúrgica no validada.
5. Memoria del paciente vs privacidad: acceso mínimo necesario, protección y trazabilidad.
6. Autoaprendizaje vs control de cambios: no permitir modificar por aprendizaje en tiempo real funciones quirúrgicas críticas sin validación específica.

## Protocolo preliminar de ingeniería ética (no clínico)

1. Antes de misión: consentimiento médico específico, preferencias previas y representación decisoria; gobernanza y jurisdicción aplicables, médico responsable y protocolos autorizados.
2. Delimitar actividades por niveles: observar/detectar → asesorar → colaborar con profesional presente → teleoperación → autonomía restringida para tareas **validadas**. **Ninguna cirugía autónoma en paciente sin autorización regulatoria, validación clínica y supervisión profesional apropiadas**.
3. Antes de actuar: confirmar identidad, situación clínica, consentimiento, evaluación beneficio-riesgo, alcance autorizado, capacidad instrumental, esterilidad, condiciones de microgravedad y recursos de emergencia.
4. Durante asistencia: alarmas, límites de fuerza y movimiento, circuitos redundantes, detección de fallos, registro auditable, parada segura y transferencia a persona capacitada cuando corresponda.
5. Si falla la comunicación: continuar solo tareas seguras y específicamente preaprobadas, no suponer cirugía autónoma general; priorizar pedir ayuda y procedimientos de contingencia avalados.
6. Después: documentación, seguimiento clínico, investigación de incidentes y revisión ética independiente.

## Preguntas pendientes

- ¿Cuál sería el marco legal real de la misión y la autoridad sanitaria responsable? ¿Cómo se obtendría consentimiento válido antes de una misión?
- ¿Qué tipo de procedimiento, nivel de autonomía, soporte vital, diagnóstico, anestesia, control de hemorragia y condiciones del entorno se validarían?
- ¿Quién asume responsabilidad cuando el robot ejecuta una acción errónea, o cuando el médico remoto se desconecta?
- ¿Cómo evitar que las comunicaciones y el aprendizaje del sistema vulneren privacidad o estabilidad clínica?
- ¿Qué pruebas independientes, simuladores, experimentos no clínicos y autorizaciones serían obligatorios?

**Esta investigación es de ética y gobernanza, no un manual de cirugía, y no avala la realización de intervenciones médicas mediante un robot no validado.**

---

**CFB y GPT-6 · PRIVADO, NO PUBLICAR.**