"""Generate additive quotes from browser observations on 2026-12-17. Never modify votes."""
import json
from pathlib import Path
from urllib.parse import urlencode
DATE='2026-12-17'
# Totals are the booking totals shown for FIVE adults, not one-person fares multiplied.
raw='''BUE REC 14 21 709.41 3547.07 JA 04:39 09:45 306 AEP-REC 10:55 16:40 345 REC-AEP
SCL MCZ 14 21 732.73 3663.65 JA 04:52 11:00+1 1748 SCL-AEP/EZE-MCZ 12:10 14:14+1 1624 MCZ-EZE/AEP-SCL
BUE NAT 03 13 637.86 3189.30 JA 04:15 09:35 320 EZE-NAT 10:35 16:30 355 NAT-AEP
MDZ NAT 07 17 1045.32 5226.61 LA 17:30 23:55+1 1825 MDZ-GRU/VCP-BSB/BSB-NAT 16:15 12:00+1 1185 NAT-BSB/BSB-GRU/GRU-MDZ
SCL NAT 07 17 709.71 3548.53 JA 06:23 09:35+1 1572 SCL-AEP/EZE-NAT 10:35 21:22 707 NAT-AEP/AEP-SCL
BUE MCZ 14 21 646.75 3233.75 JA 06:05 11:00 295 EZE-MCZ 12:10 17:34 324 MCZ-EZE
MDZ MCZ 07 17 1127.15 5635.74 LA 17:30 23:00+1 1770 MDZ-GRU/GRU-MCZ 03:15 19:05 950 MCZ-GRU/GRU-SCL/SCL-MDZ
SCL MCZ 07 17 846.25 4231.27 JA 06:23 11:00+1 1657 SCL-AEP/EZE-MCZ 12:10 10:22+1 1392 MCZ-EZE/AEP-SCL
BUE REC 07 17 771.06 3855.29 G3 04:00 16:05 725 AEP-GIG/GIG-REC 02:55 12:40 585 REC-GIG/GIG-AEP
MDZ REC 07 17 916.35 4581.75 LA 17:30 01:40+1 490 MDZ-GRU/GRU-REC 12:35 12:00+1 1405 REC-GRU/GRU-MDZ
SCL REC 07 17 777.76 3888.81 LA 13:40 23:25 525 SCL-BSB/BSB-REC 03:55 16:20 805 REC-CGH/GRU-SCL
MDZ FOR 07 17 1110.10 5550.49 LA 17:30 06:45+1 795 MDZ-GRU/GRU-REC/REC-FOR 19:50 12:00+1 970 FOR-GRU/GRU-MDZ
SCL FOR 07 17 777.18 3885.89 LA 17:00 03:35+1 575 SCL-GRU/GRU-FOR 20:55 13:55+1 1080 FOR-GRU/GRU-SCL
BUE AUA 08 18 971.07 4855.36 AV 07:10 15:50 580 EZE-BOG/BOG-AUA 17:20 15:40+1 1280 AUA-BOG/BOG-EZE
MDZ AUA 08 18 1394.78 6973.91 LA 20:05 18:10+1 1385 MDZ-SCL/SCL-LIM/LIM-AUA 19:15 06:20+1 605 AUA-LIM/LIM-MDZ
SCL AUA 08 18 770.40 3852.01 AV 06:40 15:50 610 SCL-BOG/BOG-AUA 17:20 04:45+1 625 AUA-BOG/BOG-SCL
BUE NAT 07 17 637.86 3189.30 JA 04:15 09:35 320 AEP-NAT 10:35 16:30 355 NAT-AEP
BUE MCZ 07 17 757.36 3786.79 JA 06:05 11:00 295 EZE-MCZ 12:10 17:34 324 MCZ-EZE
BUE MCZ 06 13 733.46 3667.30 JA 06:05 11:00 295 EZE-MCZ 12:10 17:34 324 MCZ-EZE
BUE NAT 14 21 637.86 3189.30 JA 04:15 09:35 320 AEP-NAT 10:35 16:30 355 NAT-AEP
SCL AUA 14 21 770.40 3852.01 AV 06:40 15:50 610 SCL-BOG/BOG-AUA 17:20 04:45+1 625 AUA-BOG/BOG-SCL'''
rows=[]
for line in raw.splitlines():
 o,d,a,b,pp,total,carrier,t1,t2,m1,r1,t3,t4,m2,r2=line.split()
 out='2027-04-'+a;back='2027-04-'+b
 source='https://www.ativiajes.com/vuelos/resultados?'+urlencode(dict(type='round_trip',origin=o,dest=d,originLabel=o,destLabel=d,out=out,adults=5,children='',cabin='Y',currency='USD',**{'in':back,'ret':back}))
 rows.append(dict(origin=o,destination=d,departureDate=out,returnDate=back,price=float(pp),groupTotal=float(total),currency='USD',carrier=carrier,outbound=[t1,t2,int(m1),r1],inbound=[t3,t4,int(m2),r2],source=source,status='quoted',adults=5,checkedAt=DATE))
# Failed searches are not proof that an airline/route has no seats.
for o,d,a,b in [('BUE','SSA','07','17'),('MDZ','SSA','07','17'),('SCL','SSA','07','17'),('BUE','FOR','07','17'),('MDZ','MCZ','14','21')]:
 rows.append(dict(origin=o,destination=d,departureDate='2027-04-'+a,returnDate='2027-04-'+b,adults=5,status='supplier_error',source='https://www.ativiajes.com/',checkedAt=DATE))
# Separate comparator evidence, keeping the original displayed currency.
for o,d,pp,total,a,b,carrier,t1,t2,m1,r1,t3,t4,m2,r2 in [
 ('BUE','NAT',634071,3170352,'03','13','JA','04:15','09:35',320,'EZE-NAT','10:35','16:30',355,'NAT-AEP'),
 ('MDZ','NAT',953018,4765086,'07','17','LA/G3','17:30','02:00+1',510,'MDZ-GRU/GRU-NAT','17:50','13:05+1',1155,'NAT-GRU/GRU-MDZ')]:
 rows.append(dict(origin=o,destination=d,departureDate='2027-04-'+a,returnDate='2027-04-'+b,price=pp,groupTotal=total,currency='ARS',carrier=carrier,outbound=[t1,t2,m1,r1],inbound=[t3,t4,m2,r2],source=f'https://www.kayak.com.ar/flights/{o}-{d}/2027-04-{a}/2027-04-{b}/5adults?sort=price_a',status='quoted',adults=5,checkedAt=DATE))
comparators=[dict(origin=o,destination=d,price=pp,groupTotal=total,currency='ARS',departureDate='2027-04-07',returnDate='2027-04-17',adults=5,checkedAt=DATE,status='quoted',source=f'https://www.kayak.com.ar/flights/{o}-{d}/2027-04-07/2027-04-17/5adults?sort=price_a',note=note) for o,d,pp,total,note in [
 ('BUE','SSA',765069,3825342,'LATAM: AEP 18:20 → SSA 01:10 (+1); SSA 07:20 → EZE 16:00. Alternativa EZE 17:00 al mismo precio.'),
 ('MDZ','SSA',859569,4297841,'LATAM/GOL: MDZ 17:30 → SSA 01:10 (+1); SSA 18:30 → MDZ 13:05 (+1).'),
 ('SCL','SSA',692885,3464423,'GOL: SCL 09:15 → SSA 01:00 (+1); SSA 05:00 → SCL 19:25.'),
 ('BUE','FOR',837419,4187091,'Varias aerolíneas: AEP 15:57 → FOR 04:55 (+1); FOR 10:15 → AEP 23:30. LATAM alternativa ARS843282, total4216410.')]]
rows+=comparators
rows.append(dict(origin='BUE',destination='MCZ',departureDate='2027-04-10',returnDate='2027-04-20',price=709947,groupTotal=3549734,currency='ARS',adults=5,checkedAt=DATE,status='quoted',source='https://www.kayak.com.ar/flights/BUE-MCZ/2027-04-10/2027-04-20/5adults?sort=price_a',note='LATAM ida AEP11:45 → MCZ23:00; JetSMART vuelta MCZ12:10 → EZE17:34.'))
Path('public/costos-2026-12-17.json').write_text(json.dumps(dict(checkedAt=DATE,adults=5,flights=rows),ensure_ascii=False,indent=2)+'\n')
origins={'BUE':'Buenos Aires','MDZ':'Mendoza','SCL':'Santiago de Chile'}
destinations={'NAT':'Natal','MCZ':'Maceió','REC':'Recife / Porto de Galinhas','FOR':'Fortaleza','AUA':'Aruba'}
carriers={'JA':'JetSMART','LA':'LATAM','G3':'GOL','AV':'Avianca','LA/G3':'LATAM / GOL'}
def duration(m):return f'{m//60}h{m%60:02d}'
quotes=[]
# Select practical short-list, with broader search evidence in the report.
chosen=[('BUE','NAT','03','ARS'),('BUE','MCZ','14','USD'),('BUE','REC','14','USD'),('MDZ','REC','07','USD'),('SCL','MCZ','14','USD'),('SCL','FOR','07','USD'),('BUE','AUA','08','USD'),('MDZ','AUA','08','USD'),('SCL','AUA','08','USD'),('MDZ','NAT','07','ARS')]
for o,d,a,c in chosen:
 r=next(x for x in rows if x['origin']==o and x['destination']==d and x['departureDate'].endswith(a) and x.get('currency')==c)
 arrival=int(r['returnDate'][-2:])+(1 if '+1' in r['inbound'][1] else 0)
 p=dict(id=f'dic17-vuelo-{d.lower()}-{o.lower()}',type='flight',destination=destinations[d],hotel=carriers[r['carrier']],country='Aruba' if d=='AUA' else 'Brasil',origin=origins[o],dates=f"{int(a)}–{int(r['returnDate'][-2:])} abril 2027",departureDate=r['departureDate'],returnDate=r['returnDate'],arrivalDate=f'2027-04-{arrival:02d}',tripDays=arrival-int(a)+1,nights=int(r['returnDate'][-2:])-int(a),price=r['price'],groupTotal=r['groupTotal'],currency=c,regime='Solo vuelo',evidence='search',checkedAt=DATE,revision=1)
 p['flight']=' / '.join(r['outbound'][3].split('/'))+' · vuelta '+r['inbound'][3]
 p['outbound']=f"{int(a)}/4 · {r['outbound'][3]} · {r['outbound'][0]} → {r['outbound'][1]}"
 p['inbound']=f"{int(r['returnDate'][-2:])}/4 · {r['inbound'][3]} · {r['inbound'][0]} → {r['inbound'][1]}"
 p['duration']=duration(r['outbound'][2])+' ida · '+duration(r['inbound'][2])+' vuelta'
 p['baggage']='Tarifa mínima sin equipaje de bodega; confirmar artículo personal y carry-on en el vendedor.'
 p['includes']=['Ida y vuelta buscada para cinco adultos','Total de grupo mostrado por el buscador']
 p['pending']=['Alojamiento para cinco','Traslados y comidas','Equipaje adicional y asientos','Seguro']+(['Llegar al aeropuerto de salida y eventual noche'] if o!='MDZ' else [])
 p['note']='Consulta del 17/12/2026. No hay reserva ni tarifa garantizada. La moneda de cobro y cargos finales deben confirmarse antes de pagar.'
 if o=='SCL' and d=='MCZ':p['note']+=' El mínimo demora 29h08 de ida y 27h04 de vuelta y cambia AEP/EZE. Para 7–17/4 apareció LATAM a USD855,44 por persona (USD4277,18 los cinco), 9h/10h05 sin cambio de aeropuerto; comparar también la distinta duración de estadía.'
 p['climate']='Ver informe original para orientación climática; no es un pronóstico.';p['source']=r['source'];quotes.append(p)
source='https://www.ativiajes.com/paquetes/12/paquete-a-maceio/armar?date=2027-04-14'
for slug,hotel,total,regime,note in [
 ('nossa','Pousada Nossa Casa',2937.43,'Desayuno','La más económica de los alojamientos cotizados para cinco. Dos habitaciones, distribución 3+2. Categoría triple apartment; confirmar camas y políticas de cancelación exactas.'),
 ('marinas','Marinas Maceió Hotel',3452.92,'Desayuno','Habitación estándar, desayuno buffet; distribución 3+2. Cuesta USD515,49 más por grupo que Nossa Casa, en las mismas fechas y vuelo.'),
 ('vilagale','Vila Galé Alagoas',7339.13,'All-inclusive','Apartamento all-inclusive, distribución 3+2. Cuesta USD4401,70 más por grupo que Nossa Casa. No justificar esa diferencia sólo por ahorrar comidas: equivale a USD125,76 por persona y noche.'),
 ('pratagy','Pratagy Beach All Inclusive Resort',7990.71,'All-inclusive','Bungalow de lujo con vista al jardín, distribución 3+2. Confirmado total luego de seleccionar habitación. Cuesta USD651,58 más por grupo que Vila Galé.')]:
 quotes.insert(len([p for p in quotes if p.get('type')!='flight']),dict(id='dic17-maceio-'+slug,type='package',destination='Maceió',hotel=hotel,country='Brasil',origin='Buenos Aires',dates='14–21 abril 2027',departureDate='2027-04-14',returnDate='2027-04-21',nights=7,price=round(total/5,3),groupTotal=total,currency='USD',regime=regime,evidence='group',checkedAt=DATE,revision=1,flight='JetSMART directo · EZE–MCZ–EZE · ida 06:05–11:00 / vuelta 12:10–17:34',baggage='Cotización básica; no se agregó carry-on ni valija. Reconfirmar franquicia.',includes=['Vuelo directo ida y vuelta para cinco','Siete noches, dos habitaciones para tres y dos adultos',regime,'Impuestos según pantalla del armador'],pending=['Traslados aeropuerto–hotel–aeropuerto','Equipaje adicional','Seguro','Llegada a Ezeiza y posible noche']+(['Almuerzos, cenas y bebidas'] if regime=='Desayuno' else []),note=note+' Armado en ATI, consulta MAC-C7RB; total mostrado tras verificar habitación. Modo Básico, sin servicios extra. Sin compra ni reserva. El combo Esencial mostró USD301 adicionales para el grupo; incluye traslados Maceió y city tour. Para resorts fuera de la ciudad, confirmar cobertura antes de sumarlo.',climate='Ver informe original.',source=source))
# Published all-inclusive comparison is NOT a quote for five seats.
for slug,destination,hotel,price,regime,src,note in [
 ('marsol','Natal','Marsol Beach Natal',1130,'All-inclusive','https://www.viajobien.com/paquetes/natal---all-inclusive-/23593?month=4&keyword=paquetes-a-brasil','Sigue publicada para abril, base doble. Legales limitan promoción a 4 plazas: no confirma cinco ni habitación triple. JetSMART directo con artículo personal, siete noches y traslados. Fecha exacta por confirmar.'),
 ('aruba','Aruba','The Coconut Inn',1396,'Desayuno','https://gruvtravel.com/paquetes/aruba-9','Promoción de abril en base doble; siete noches con desayuno, aéreo con escala y equipaje de mano, traslados. Sin city tax. Sin fecha exacta ni cinco plazas verificadas.')]:
 quotes.append(dict(id='dic17-publicado-'+slug,type='package',destination=destination,hotel=hotel,country='Aruba' if destination=='Aruba' else 'Brasil',origin='Buenos Aires',dates='Abril 2027 · fechas a confirmar',nights=7,price=price,groupTotal=None,currency='USD',regime=regime,evidence='published',checkedAt=DATE,revision=1,flight='Aéreo según promoción',baggage='Según condiciones de la promoción; reconfirmar para cinco.',includes=['Vuelo y siete noches según publicación',regime,'Traslados según publicación'],pending=['Cotización real para cinco adultos, habitaciones 3+2','Fecha exacta de abril','Equipaje y cargos finales'],note=note,climate='Ver informe original.',source=src))
Path('src/quotes-december.js').write_text('export const decemberQuotes = '+json.dumps(quotes,ensure_ascii=False,indent=2)+';\n')
def sqlstr(s):return "'"+s.replace("'","''")+"'"
sql=['-- ADDITIVE ONLY: existing proposals, votes, favorites, comments and private travelers remain untouched.']
for p in quotes:sql.append('INSERT INTO proposals(id,data,revision) VALUES('+sqlstr(p['id'])+','+sqlstr(json.dumps(p,ensure_ascii=False,separators=(',',':')))+',1);')
Path('migrations/0006_december_quotes.sql').write_text('\n'.join(sql)+'\n')
print('Generated',len(rows),'flight search records and',len(quotes),'new proposals; no existing IDs changed.')
