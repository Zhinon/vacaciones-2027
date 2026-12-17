# Verificación local · 13 de noviembre de 2026

- `npm run check`: sintaxis del servidor y del cliente correcta.
- `npm test`: dos pruebas de integración con Miniflare y D1 efímero. Cubren nombres, máximo de cinco participantes, votos, favorita única, comentarios, sugerencias, edición autorizada, revisiones y rechazo de escrituras de otro origen.
- `npm run deploy -- --dry-run --outdir .wrangler/build`: empaquetado de Worker y ocho archivos estáticos correcto. No publica recursos.
- Navegador: ingreso por nombre, voto, favorita, comentario y comparación de dos propuestas. Revisión visual en escritorio y a 390 px de ancho. Los datos de prueba se eliminaron de la base local.
- Revisión de interfaz: sin bloqueos materiales en el alcance revisado. No equivale a una auditoría completa de accesibilidad ni de seguridad.

## Producción

Publicado en https://vacaciones-2027.aranda-ariel-norberto.workers.dev el 13 de noviembre de 2026. D1 remoto con ambas migraciones aplicadas y ADMIN_KEY configurada como secreto del Worker.

Verificación HTTP con solicitudes independientes: seis propuestas disponibles; creación temporal de participante; voto, favorita y comentario persistidos; clave del organizador aceptada sin modificar cotizaciones. Se eliminaron únicamente los registros de prueba creados por esta comprobación. También se abrió la URL en navegador y se verificó el tablero cargado.

El selector de nombres es deliberadamente de confianza y no verifica identidad. Las cotizaciones son evidencia histórica; deben confirmarse antes de reservar.

## Rediseño de playa · 13 de noviembre de 2026

- Sintaxis de cliente y servidor correcta; empaquetado de Worker y doce archivos estáticos correcto.
- Navegador en escritorio (1265 px) y móvil (iframe de 390 px): portada, propuestas, comparación e Investigación. Verificados ingreso por nombre, voto, favorita y publicación de comentario con la base local. Datos de prueba retirados.
- Scroll hasta el final: avance de escena 1.000 y descenso del sol 330 px; capturas de día y atardecer verificadas. Consola sin errores ni advertencias en la sesión final.
- Revisión visual independiente: disposición `ship` en el alcance de las seis capturas y del código revisado. El detector automático no se pudo ejecutar por permisos del launcher.
- El servidor, las migraciones y los datos remotos no se modificaron como parte del rediseño.

Nueva versión publicada: `42859ab7-b236-4987-ae08-a323359ad17c`. Comprobados HTML, cliente y fuente públicos; propuestas remotas idénticas a las anteriores. Vista pública a 855 px revisada sin errores de consola. Revisión adicional `ship` para esa primera pantalla.

Selector de participantes: migración 0003 probada dos veces sin duplicados y aplicada a D1 remoto. Publicados los cinco nombres fijos. Navegador: selección de Charles y recarga conservan la identidad; luego se restauró el selector vacío. Sintaxis de cliente/servidor correcta. Versión publicada `cb4d61c7-51be-49c7-8ffd-74783fb8683c`.

## Vuelos separados · 14/11/2026

Investigación en navegador: 18 rutas y ocho combinaciones de fechas adicionales con URL de cinco adultos, indicador de pasajeros y total grupal. Se verificó el selector de cinco adultos/cero menores, y Natal 3–13/4 se abrió en JetSMART seleccionando Basic en ambos tramos hasta total con tasas, sin continuar a compra.

Tres pruebas de integración pasan: las existentes y una nueva que aplica migración 0004, conserva paquetes y votos, valida 11 vuelos/moneda/fecha/duración, admite los importes ARS mayores al antiguo límite USD y rechaza totales incoherentes y cambios de fechas sin recotizar. Los clientes antiguos siguen recibiendo seis paquetes para no mostrar ARS como USD.

Navegador local: filtro Mendoza, comparación agencia/aerolínea en ARS, informe nuevo y original de paquetes, vista móvil 390px. Los vuelos se muestran sin alojamiento y con llegadas al día siguiente.

Publicado y comprobado en producción: versión `6dfd9cf9-a63e-48bf-9d7a-933e7e20475e`, migración 0004 aplicada. API nueva devuelve 11 vuelos + 6 paquetes; API anterior conserva seis paquetes. Las propuestas y los participantes existentes permanecen iguales. La matriz pública tiene 26 consultas únicas. Navegador público sin errores ni advertencias en la comprobación final.

## Datos privados · 22/11/2026
- Sintaxis de Worker, cliente principal y módulos de pasajeros verificada.
- Cinco pruebas de integración pasan. La nueva prueba cubre rechazo de acceso anónimo/cruzado, validación, nacionalidad y emisor por defecto sin checkbox de autorización, fechas, cifrado sin texto personal ni credencial en D1, ausencia de fichas en el estado público, protección de fichas ajenas, revisión concurrente, lectura de organizador, recuperación/revocación y borrado propio. Worker y módulo se agrupan con esbuild para Miniflare.
- Interfaz local: carga y guardado de datos ficticios, recarga que conserva la ficha por credencial del navegador, cambio de nombre con formulario independiente. Vista 390px con campos en una columna, sin desbordes. No se cargaron datos personales ni perfiles de prueba en producción.
- Primera asignación por confianza al nombre elegido; privacidad posterior por credencial propia del navegador. No es autenticación de identidad y no protege frente a otra persona que use el mismo perfil del navegador.

## Actualización de costos · 17/12/2026

- Investigación: 26 búsquedas ATI para cinco adultos (18 rutas y ocho variantes; cinco errores de proveedor documentados), siete contrastes KAYAK y cuatro armados ATI de siete noches en dos habitaciones 3+2. Promociones base doble separadas de cotizaciones de grupo. Informe y evidencia públicos en `costos-2026-12-17.md/json`.
- Migración 0006 exclusivamente aditiva: 16 propuestas nuevas, sin UPDATE/DELETE de propuestas existentes ni opiniones. Se guardaron copias públicas antes/después, fuera de Git, en `.wrangler/backups` con modo0600. No se consultaron fichas privadas de pasajeros en producción.
- Sintaxis y seis pruebas de integración pasan. Prueba nueva conserva propuestas originales, participantes, votos, favoritos, comentarios, sugerencias y perfiles cifrados; valida fechas, moneda, total para cinco y voto reversible en nueva oferta.
- Navegador local y público: cotizaciones nuevas visibles; selector Anteriores muestra precios históricos con votos, favoritos y comentario; Cómo vamos conserva nombres y votos históricos; Investigación muestra informe actualizado.
- Producción: migración aplicada y Worker publicado, versión `3635cc71-20db-45de-8ccc-301af012b51f`. Verificación remota posterior compara filas completas: 17 propuestas previas, cinco participantes, 14 votos, un favorito, un comentario y cero sugerencias idénticos a la copia inicial. Total 33 propuestas. Sesión Cloudflare vigente, no requirió renovación.

## Argentina predeterminada · 17/12/2026

Nacionalidad y país de residencia vienen completados con Argentina en la primera carga, al cambiar de participante y al volver a abrir una ficha sin esos valores. Se conservan los valores guardados que ya existan. Validación del servidor aplica el mismo valor predeterminado al guardar. Sintaxis y seis pruebas pasan; prueba de fichas comprueba ambos valores omitidos. Publicado como `34bcca41-c07a-476b-81e6-e448b36b7a41`. Sin migración ni modificaciones directas a datos o votos.
