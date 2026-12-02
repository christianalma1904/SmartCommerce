# Proyecto integrador final — SmartCommerce

**UIDE · Ingeniería en Software · Programación orientada a objetos**  
**Autor registrado:** Christian Daniel Alcocer Marroquín  
**Fecha:** 02/12/2026 · **Versión:** 1.0, prototipo local.  
**Grupo:** verificar si corresponde añadir otros integrantes antes de entregar.

## 1. Tema, objetivo y criterio de selección

Tema: digitalización responsable de pequeñas tiendas mediante servicios web interoperables. Se eligió comercio electrónico por la necesidad de mantener catálogo, pedidos e inventario coherentes, y por su utilidad para aplicar programación funcional, objetos, interfaces, persistencia y servicios web. El objetivo es integrar un flujo comercial demostrable, intercambiar JSON y verificar reglas de negocio. El caso es hipotético, no una investigación con comercios reales.

**Argumento:** la tecnología puede ampliar el acceso al comercio y mejorar decisiones si se acompaña de calidad de datos, formación, inclusión y seguridad; digitalizar sin estas condiciones puede aumentar exclusión, errores y riesgos.

## 2. Cronograma integrador de ocho semanas

Los nombres específicos de los temas 1–8 no fueron facilitados. La siguiente asignación es una reconstrucción propuesta de actividades a partir de la tabla del docente, no un registro de horas ni una transcripción de títulos oficiales.

| Semana | Unidad / tema | Actividad | Evidencia |
|---|---|---|---|
| S1 | U1 / T1 | Seleccionar e-commerce, problema, objetivo y actores | Plan inicial |
| S2 | U1 / T2 | Definir módulos, alcance, paquetes, Git y funciones | README, diagramas y planeación |
| S3 | U2 / T3 | Preparar Python, SQLite y estructura de código | Backend y frontend |
| S4 | U2 / T4 | Modelar clases Producto, Carrito y ServicioTienda | Catálogo, estructuras de datos y pedidos |
| S5 | U3 / T5 | Encapsular atributos y validar reglas | Modelos, transacciones, pruebas |
| S6 | U3 / T6 | Interfaz abstracta, excepciones y comentarios | Contratos, errores, pruebas de concurrencia |
| S7 | U4 / T7 | Consolidar API HTTP y JSON; añadir detalle y alertas | Diez operaciones y contrato API |
| S8 | U4 / T8 | Ejecutar pruebas, integrar README, cronograma y reflexión | GitHub, presentación y demo por grabar |

## 3. Alcance final y análisis de software

Implementado: catálogo y filtro de productos, categorías de lectura, carrito temporal con Map, identificación ficticia de cliente, alta de productos, ajuste de inventario, compra aprobada/rechazada, historial, cancelación, indicadores y 10 operaciones HTTP. No implementado: registro/login, roles, gestión completa de categorías, perfiles persistentes, edición/eliminación del catálogo, pasarela real, logística, facturación, IA y despliegue. El prototipo no sustituye toda la planeación de Unidad 1.

Python estándar y SQLite permiten reproducir el proyecto sin dependencias de terceros. HTML/CSS/JavaScript permiten la interfaz. `filter`, `map` y `reduce` muestran composición funcional para filtrar, transformar y agregar valores; no se afirma que toda la aplicación sea funcional pura. `Producto` y `Carrito` encapsulan datos; `RepositorioTienda` es ABC; `RepositorioSQLite` implementa el contrato; `ServicioTienda` coordina casos; excepciones de negocio se traducen a HTTP. SQLite protege integridad mediante restricciones y transacciones. El frontend usa fetch; HTTP transmite JSON, desacoplando presentación y reglas de negocio.

Comparación: una lista/diccionario en memoria simplifica el carrito, pero pierde persistencia; SQLite conserva pedidos y stock. Un cálculo solo en navegador no garantiza inventario ni precios; la transacción en servidor protege la consistencia. React/Django/PostgreSQL se contemplaron inicialmente, pero se priorizó una versión pequeña ejecutable con Python estándar y SQLite. La modularidad facilita una migración, no la garantiza.

## 4. Servicios web y resultados

Ver [contrato API](Servicios_Web.md). Hay 10 operaciones de negocio, 6 GET, 3 POST y 1 PATCH. Se serializan solicitudes y respuestas como JSON. La suite verificó 28/28 pruebas (12 dominio/persistencia + 12 HTTP + 4 aceptación por API). Ejemplo controlado: producto 1 con 12 unidades a USD 45,90; compra aprobada de 2 deja 10 unidades y registra USD 91,80 simulados; compra rechazada conserva stock; cancelación lo devuelve una vez; la segunda cancelación da 409. En concurrencia, dos compras de 4 con stock 5 producen una confirmación y un rechazo, dejando 1 unidad. Los datos son ficticios, no ventas ni impacto medido en una empresa.

Patrón: las operaciones válidas cambian estado consistentemente y las inválidas no deben hacerlo. La API mantiene respuestas JSON tanto en éxito como en errores de negocio. Esto sustenta la viabilidad técnica del flujo acotado; no prueba seguridad de producción, escalabilidad ni adopción real.

## 5. Aplicaciones prácticas e impacto social

Comercio minorista: catálogo y ventas. Emprendimientos artesanales: visibilidad de productos. Inventario de suministros de educación o salud: reutilizar el patrón de existencias y alertas (sin datos personales ni funciones clínicas). Logística: integración futura mediante API. Las aplicaciones son posibilidades, no implementaciones actuales.

El informe de la OCDE de 2025 sobre digitalización de pymes estudia diez países miembros y analiza beneficios y barreras. El informe de 2026 destaca que tiempo, mantenimiento, capacidades y seguridad siguen condicionando la adopción de IA. No se extrapolan porcentajes a Ecuador ni se promete ahorro específico. Estos hallazgos contextualizan el argumento: integrar datos puede ayudar a la gestión, pero la capacitación y la protección son condiciones para obtener valor.

## 6. Visualización del futuro: comercio inclusivo 2030

```mermaid
flowchart LR
  A["Tienda y cliente · catálogo accesible"] --> B["API JSON · datos validados"]
  B --> C["Pedidos e inventario · trazabilidad"]
  C --> D["Analítica de demanda · futura"]
  D --> E["Decisión humana · reposición y oferta"]
  E --> A
  F["Privacidad, capacitación, acceso y seguridad"] --- B
```

**Escenario prospectivo, no predicción:** para 2030 una pyme podría conectar tienda, logística y analítica mediante servicios seguros. Un modelo de demanda recomendaría reposición y el responsable decidiría si aceptarla. Se requiere historial suficiente, monitoreo, evaluación y revisión humana; no hay IA implementada actualmente. Beneficios potenciales: mejor disponibilidad, menor trabajo repetitivo, más acceso al comercio. Riesgos: brecha digital, dependencia de proveedores, sesgos, privacidad y cambios laborales. Mitigación: interfaces accesibles, capacitación, portabilidad de datos, permisos, auditoría y evaluación de recomendaciones.

## 7. Decisiones, limitaciones y conclusión

Decisión: mantener el alcance local hasta incorporar autenticación, autorización, HTTPS, auditoría, copias verificadas y pruebas de seguridad. `http.server` no está recomendado para producción. La base SQLite y las pruebas aisladas sirven para aprendizaje, no avalan una carga comercial. No se han realizado encuestas, pruebas de campo, pruebas de carga ni mediciones de impacto social. El precio entero en centavos evita errores típicos de coma flotante; el bloqueo transaccional y la validación backend reducen inconsistencias en este escenario.

Conclusión reflexiva propuesta para adaptar: el aprendizaje central es que una interfaz visible no basta; una venta confiable depende de reglas, contratos y datos coherentes. La dificultad de coordinar inventario y compras concurrentes se resolvió mediante transacciones y pruebas. A futuro, la interoperabilidad puede facilitar integración de pymes con otros servicios, pero solo tras validar seguridad, accesibilidad y adopción. Priorizaría confiabilidad e inclusión antes de añadir IA.

## 8. Correspondencia con la rúbrica (34 puntos)

| Criterio | Puntos máximos | Evidencia |
|---|---:|---|
| Desarrollo de tema | 7 | Tema delimitado y propósito, escenario 2030 |
| Análisis de software | 7 | Capas, estructuras, comparación de decisiones y patrones |
| Resultados | 8 | Pruebas 28/28, casos controlados, inferencia condicionada |
| Implicaciones y limitaciones | 8 | Riesgos de adopción, seguridad, alcance e impacto |
| Toma de decisiones | 2 | Elección razonada de stack, prioridades y postura |
| Identifica argumento principal | 2 | Tesis, razones, pros y contras |

La calificación y la toma de decisiones en el aula dependen del desempeño del estudiante.

## Referencias

- IETF (2017). RFC 8259. https://www.rfc-editor.org/rfc/rfc8259.html
- Python Software Foundation. `json`, `abc`, `sqlite3`, `http.server`. https://docs.python.org/3/library/
- OCDE (2025). SME digitalisation for competitiveness: The 2025 OECD D4SME Survey. https://www.oecd.org/en/publications/sme-digitalisation-for-competitiveness_197e3077-en.html
- OCDE (2026). Empowering SMEs in the age of AI: The 2026 OECD D4SME Survey. https://www.oecd.org/en/publications/empowering-smes-in-the-age-of-ai_bf5a9816-en.html

## Ampliación de Unidad 4: concurrencia, aceptación y optimización

El servidor usa ThreadingHTTPServer para atender solicitudes en hilos. Cada transacción obtiene su conexión SQLite; BEGIN IMMEDIATE serializa escrituras y la condición SQL stock >= cantidad añade una defensa contra sobreventa. Dos clientes sincronizados mediante Barrier solicitan 4 unidades de un stock de 5: una respuesta HTTP 201, otra HTTP 409; stock final 1 y un pedido confirmado. El orden del ganador varía. Ejecutar `concurrencia.bat` o `python backend/demo_concurrencia.py`; no modifica la base habitual.

Las pruebas de aceptación automatizadas verifican, por HTTP, el ciclo de compra/cancelación, gestión de inventario y alertas, disponibilidad de HTML/CSS/JS y concurrencia. **28/28 pruebas aprobadas** en Python 3.13.5 (8,843 s en una ejecución, no benchmark). La prueba independiente de concurrencia también pasó. No se validó un recorrido completo mediante navegador: Chromium bloqueó la URL local por una política del entorno de prueba. Se debe comprobar manualmente la interfaz en el equipo del estudiante; no es un fallo demostrado de la aplicación.

Errores y correcciones: el avance previo tenía un problema al combinar executescript con una transacción activa, corregido separando creación del esquema y datos iniciales. La prueba del conflicto de stock devuelve 409 y la cancelación repetida 409, comportamientos esperados. El error JSON 400 también es esperado. Se corrigió la errata 12/11 del informe anterior. Las optimizaciones aplicadas son agregación SQL, precios enteros en centavos, validación de datos y transacciones cortas; no se afirman mejoras de rendimiento medidas.

[Diagrama de clases y secuencia](../diagramas/Clases_Unidad4.md).
