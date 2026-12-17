import json
from pathlib import Path
x=json.loads(Path('public/costos-2026-12-17.json').read_text())
origins={'BUE':'Buenos Aires','MDZ':'Mendoza','SCL':'Santiago'}
dests={'NAT':'Natal','MCZ':'Maceió','REC':'Recife','SSA':'Salvador','FOR':'Fortaleza','AUA':'Aruba'}
fmt=lambda n:f'{n:,.2f}'.replace(',','X').replace('.',',').replace('X','.')
report='''# Comparación actualizada · 17 de diciembre de 2026

Cinco adultos argentinos. Salidas del 1 al 15 de abril de 2027, sin salir en marzo; regreso flexible y hasta 14 días contando los vuelos. Orígenes: Mendoza, Buenos Aires y Santiago. Playa y descanso, con comparación de desayuno y all-inclusive.

# Qué elegiría para gastar menos

**Primera opción: Maceió, 14–21 de abril, Pousada Nossa Casa.** ATI mostró USD 2.937,43 para los cinco (USD 587,49 por persona): vuelo directo desde Ezeiza, siete noches y desayuno, en dos habitaciones para tres y dos adultos. Falta llegar a Ezeiza, traslados en destino, comidas, seguro y equipaje adicional. Es la alternativa de vuelo + hotel más económica que pude cotizar efectivamente para cinco; no una garantía del mínimo de todo el mercado.

**Alternativa de hotel: Marinas Maceió**, las mismas fechas, por USD 3.452,92 los cinco. Son USD 515,49 adicionales por grupo, o USD 14,73 por persona y noche. Compararía ubicación, camas y condiciones de ambas antes de elegir.

**Si quieren all-inclusive: pedir primero cotización real de Marsol Natal.** Sigue publicado a USD 1.130 por persona, pero es base doble y los legales hablan de cuatro plazas. No confirma los cinco ni fecha exacta. Entre los all-inclusive que pude armar para cinco, Vila Galé Alagoas dio USD 7.339,13 y Pratagy USD 7.990,71, sin traslados.

**Si priorizan vuelos separados:** Natal desde Buenos Aires, 3–13 de abril, dio ARS 3.170.352 los cinco en KAYAK, ambos tramos directos. Alojamiento aparte. Para Aruba, la consulta en USD más barata de las realizadas fue Santiago por USD 3.852,01 los cinco, con escala en Bogotá; llega de vuelta el 19/4. No se compara directamente con los importes en ARS sin cotización de pago y tipo de cambio.

# Vuelo + hotel cotizado para cinco

Fuente: [armador ATI Maceió, 14/4](https://www.ativiajes.com/paquetes/12/paquete-a-maceio/armar?date=2027-04-14). Consulta MAC-C7RB, cinco adultos, dos habitaciones 3+2. Total leído después de seleccionar y verificar la habitación, no el precio “desde” de la portada. Siete noches, 14–21/4/2027. Modo Básico sin servicios extra.

| Hotel | Comidas | Por persona USD | Total cinco USD | Habitación |
|---|---|---|---|---|
| Pousada Nossa Casa | Desayuno | 587,49 | 2.937,43 | Triple apartment, distribución 3+2 |
| Marinas Maceió | Desayuno buffet | 690,58 | 3.452,92 | Estándar, distribución 3+2 |
| Vila Galé Alagoas | All-inclusive | 1.467,83 | 7.339,13 | Apartment, distribución 3+2 |
| Pratagy Beach | All-inclusive | 1.598,14 | 7.990,71 | Bungalow lujo jardín, distribución 3+2 |

El vuelo elegido fue JetSMART directo: EZE 14/4 06:05 → MCZ 11:00; MCZ 21/4 12:10 → EZE 17:34. El componente aéreo del paquete mostró USD 2.388 para cinco. Esa tarifa dentro del paquete no es una oferta de vuelo suelto al mismo precio.

El hotel Nossa Casa fue USD 549,43 dentro del armado; Marinas USD 1.064,92; Vila Galé USD 4.951,13; Pratagy USD 5.602,71. Son componentes de paquete, no precios de hotel comprado por separado. La selección ofrecía condiciones reembolsables, pero no se verificó fecha límite ni penalización; no asumir cancelación gratuita hasta la salida.

El combo Esencial mostró USD 301 adicionales para cinco: traslados Maceió y city tour. Nossa Casa quedaría aproximadamente USD 3.238,43, sujeto a revalidación del combo. Para Vila Galé o Pratagy confirmar cobertura del traslado por ubicación del resort. No se agregaron carry-on, valija, asientos ni seguro. La web rotula impuestos incluidos; moneda y medio de pago, posibles cargos locales y condiciones finales requieren revalidación antes de pagar.

# ¿Conviene armarlo por separado?

Para las mismas fechas 14–21/4, ATI buscó el vuelo suelto EZE–MCZ directo para cinco por USD 3.233,75. En ese vendedor, el paquete Nossa Casa completo cuesta USD 296,32 menos que ese aéreo solo. Esto favorece el paquete en esa comparación concreta; no demuestra que otras aerolíneas o agencias no tengan un aéreo más barato.

Para ganarle al paquete con compras separadas, la suma de **cinco vuelos + siete noches para cinco + cargos obligatorios equivalentes** debe quedar por debajo de USD 2.937,43. No se obtuvo una cotización independiente de alojamiento con las mismas condiciones; por eso no se inventa un total de viaje separado. Los hoteles y el transporte a Buenos Aires/Santiago deben cotizarse antes de concluir qué origen sale más barato desde Mendoza.

El all-inclusive Vila Galé agrega USD 4.401,70 frente a Nossa Casa: USD 880,34 por persona, o USD 125,76 por persona y noche. Tiene valor por resort y comodidad, pero no es la opción de menor desembolso. Pratagy agrega otros USD 651,58 por grupo respecto de Vila Galé.

# Vuelos: búsquedas reales para cinco en USD

[Buscador ATI](https://www.ativiajes.com/). Cada fila corresponde a una búsqueda con cinco adultos, ida y vuelta, ordenada por precio. Se conserva el mínimo obtenido, incluso si implica una conexión inconveniente. Las duraciones son las informadas por el vendedor. Sin reserva, emisión ni datos personales enviados. Enlaces reproducen la búsqueda; no fijan el precio.

| Origen | Destino | Abril 2027 | USD/persona | USD/cinco | Ida / vuelta | Observación y fuente |
|---|---|---|---|---|---|---|
'''
for r in x['flights']:
 if r.get('currency')!='USD':continue
 def dur(i):m=r[i][2];return f'{m//60}h{m%60:02}'
 def change(route):
  segs=route.split('/');return any(a.split('-')[1]!=b.split('-')[0] for a,b in zip(segs,segs[1:]))
 changes=change(r['outbound'][3]) or change(r['inbound'][3])
 note=('Cambio de aeropuerto; sumar traslado y riesgo. ' if changes else '')+r['outbound'][3]+'; '+r['inbound'][3]
 if '+1' in r['inbound'][1]:note+='; llega al día siguiente'
 report+=f"| {origins[r['origin']]} | {dests[r['destination']]} | {int(r['departureDate'][-2:])}–{int(r['returnDate'][-2:])}/4 | {fmt(r['price'])} | {fmt(r['groupTotal'])} | {dur('outbound')} / {dur('inbound')} | {note}. [Buscar]({r['source']}) |\n"
report+='''
# Contraste en KAYAK · moneda ARS

Todos los resultados siguientes se leyeron con cinco pasajeros, no la tarifa para uno multiplicada. Son resultados del comparador; no se validó el cobro final en cada vendedor. Equipaje básico y alojamiento aparte.

| Origen | Destino | Abril 2027 | ARS/persona | ARS/cinco | Fuente |
|---|---|---|---|---|---|
'''
for r in x['flights']:
 if r.get('currency')!='ARS':continue
 report+=f"| {origins[r['origin']]} | {dests[r['destination']]} | {int(r['departureDate'][-2:])}–{int(r['returnDate'][-2:])}/4 | {fmt(r['price'])} | {fmt(r['groupTotal'])} | [Buscar]({r['source']}) |\n"
report+='''
Natal BUE 3–13/4: EZE 04:15 → NAT 09:35; NAT 10:35 → AEP 16:30. Son aeropuertos diferentes en Buenos Aires. Natal MDZ 7–17/4: LATAM/GOL, 8h30 de ida y 19h15 de vuelta, escala GRU; llega a Mendoza el 18/4. El itinerario mínimo ATI MDZ–NAT era más largo y cambiaba GRU/VCP: evitarlo como primera recomendación.

Salvador BUE 7–17/4: LATAM AEP 18:20 → SSA 01:10 (+1), regreso SSA 07:20 → EZE 16:00. Mendoza–Salvador: LATAM/GOL, vuelve el 18/4. Santiago–Salvador: GOL SCL 09:15 → SSA 01:00 (+1), vuelta SSA 05:00 → SCL 19:25. Para Imbassaí o Praia do Forte falta transporte terrestre.

Fortaleza BUE 7–17/4: mínimo ARS837.419 por persona / ARS4.187.091 los cinco, con varias aerolíneas, ida AEP15:57 → FOR04:55 (+1), vuelta FOR10:15 → AEP23:30. LATAM apareció por ARS843.282 / ARS4.216.410 con itinerario distinto. Reconfirmar protección de conexiones antes de comprar combinaciones.

Maceió BUE 10–20/4 también se contrastó: ARS709.947 por persona / ARS3.549.734 los cinco, LATAM ida con escala (AEP11:45 → MCZ23:00), JetSMART directo vuelta (MCZ12:10 → EZE17:34). [Búsqueda para cinco](https://www.kayak.com.ar/flights/BUE-MCZ/2027-04-10/2027-04-20/5adults?sort=price_a). No comparar su duración de diez noches con el paquete de siete como si fueran equivalentes.

# Fechas y horarios que cambian la decisión

Maceió en ATI baja de USD3.786,79 (7–17/4, diez noches) y USD3.667,30 (6–13/4, siete noches) a USD3.233,75 (14–21/4, siete noches) para cinco. El ahorro del 14–21 frente al 6–13 es USD433,55 por grupo, con igual duración de estadía.

Recife baja de USD3.855,29 (7–17/4, GOL con escala) a USD3.547,07 (14–21/4, JetSMART directo). Natal mostró USD3.189,30 tanto 3–13 como 7–17 y 14–21; cambiar fechas no abarató esa tarifa en ATI. Aruba desde Santiago dio USD3.852,01 tanto 8–18 como 14–21; la vuelta llega al día siguiente.

Santiago–Maceió mínimo 14–21/4 USD3.663,65 implica 29h08 de ida, 27h04 de vuelta y cambios AEP/EZE. El 7–17/4 el mínimo JetSMART USD4.231,27 también cambia aeropuertos; LATAM a USD4.277,18 demora 9h/10h05, mucho más razonable por USD45,91 extra los cinco. No elegir automáticamente el menor precio sin leer el itinerario.

# Otras promociones de abril

[Viajobien Natal all-inclusive](https://www.viajobien.com/paquetes/natal---all-inclusive-/23593?month=4&keyword=paquetes-a-brasil): Marsol USD1.130, El Aram Imira USD1.316, Esmeralda USD1.345 por persona en base doble, siete noches. Aéreo JetSMART directo con artículo personal y traslados. La publicación limita la promoción a cuatro plazas y no da fecha exacta: no se calcula un supuesto total disponible para cinco. Requiere una nueva cotización 3+2.

[Gruv Aruba abril](https://gruvtravel.com/paquetes/aruba-9): siete noches, base doble. Coconut Inn desayuno USD1.396; Courtyard desayuno USD2.145; Divi Village all-inclusive USD2.774; RIU Palace all-inclusive USD3.279 por persona. Publica aéreo desde Buenos Aires con escala y equipaje de mano y traslados; excluye city tax. No confirma cinco plazas ni fecha exacta, por lo que estos importes no entran en el ranking de totales verificados.

# Alcance y límites de la actualización

Se ejecutaron 26 búsquedas en ATI: 18 combinaciones de tres orígenes × seis destinos y ocho alternativas de fechas. Hubo cinco errores de proveedor (Salvador desde los tres orígenes, Fortaleza desde BUE y Maceió MDZ 14–21). Eso no significa falta de vuelos: se contrastaron Salvador y Fortaleza BUE en KAYAK. Además se leyeron siete búsquedas en KAYAK, cuatro armados de hotel para cinco en ATI y promociones de Natal y Aruba. El calendario de Maceió se revisó del 1 al 15/4; sus valores “desde” no se usaron como total del grupo.

Se priorizaron siete y diez noches por costo; no se probaron todas las fechas ni las 14 duraciones posibles. “Más barato” significa el menor observado dentro de estas consultas y condiciones, no una garantía exhaustiva de todo inventario. En vuelos se conservaron resultados mínimos sin agregar valijas. Las promociones base doble se separaron de los precios cotizados para cinco. No se mezclan USD y ARS ni se supone una conversión; el resultado en ARS puede cobrar en otra moneda.

No se enviaron consultas por WhatsApp, no se completaron reservas y no se utilizaron fichas privadas de pasajeros. Los precios varían y requieren confirmar disponibilidad simultánea para cinco y cargos de pago antes de comprar.

# Votos e historial

Las 17 propuestas anteriores se conservaron sin cambiar sus IDs, precios, revisiones, votos ni comentarios. Las nuevas cotizaciones tienen IDs distintos: un voto por una oferta de noviembre no se convierte en aceptación de otras fechas o precios. El tablero permite ver las propuestas anteriores con sus votos; la sección Cómo vamos conserva ambos grupos.

Los informes del [13/11, paquetes](/investigacion.md) y [14/11, vuelos](/vuelos-abril-2027.md) son históricos. La [evidencia estructurada de diciembre](/costos-2026-12-17.json) conserva consultas, monedas, itinerarios y errores de proveedor. No hay tarifas garantizadas ni asientos bloqueados.
'''
Path('public/costos-2026-12-17.md').write_text(report)
