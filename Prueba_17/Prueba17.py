"""Prueba 17. Python 3.10+, sin dependencias. Escribe CSV en esta carpeta.
Modelo exploratorio de la electrónica N4, sin hardware. Cada ensayo comienza
a la temperatura del aire. La avería se introduce después de 12 horas."""
from math import exp
from pathlib import Path
import csv
D=Path(__file__).parent
P=.31961088; C=3.5*4180; H=60.; local=.0301716*80
# El salto local es un indicador filtrado del punto más caliente, sin añadir potencia.
# Se reservan 0.04 W/K de los 0.20 históricos para las dos orejas.
casos=[
('Referencia',27,''),('Calor',31,''),('Sin orejas',31,'sin'),('Ambiente 32',32,''),
('Sin ventilación',31,'aire'),('Aire y orejas bloqueados',31,'ambos'),
('Filtro obstruido',31,'filtro'),('Filtro sin recambio',31,'simple'),
('Parada del corazón',31,'paro'),('Lectura acoplada',31,'sensor'),
('Calor externo',36,''),('Carga auxiliar',31,'aux')]
def sim(nombre,amb,f,dt=5):
 agua=base=amb;salto=0;maximo=amb;factor=1.;cambio=None;alarma=None;recambio=False
 energia=salida=0.;minimo=1e6;reg=[];aviso='Normal';eventos=[]
 for t in range(0,86400,dt):
  falla=t>=43200
  pico=base+salto
  orejas=f!='sin' and not(falla and f=='ambos')
  ge=1/(5+1/.04) if orejas else 0
  qear=ge*(base-amb)
  superficie=amb+qear/.04
  lectura=amb+(.8 if f=='sensor' else .05)*(superficie-amb)
  lat,rpm=(93,21) if lectura>=30 else (92,15)
  if lectura>=31.5:lat,rpm=110,25
  if lectura>=base and base>amb:rpm=0
  aire=0 if falla and f in ('aire','ambos') else rpm*.5
  atascado=falla and f in ('filtro','simple') and not recambio
  flujo=0 if falla and f=='paro' else lat*.5*(.75 if atascado else 1.)
  minimo=min(minimo,flujo)
  def evento(s):
   nonlocal alarma,aviso
   if s!=aviso:
    if alarma is None:alarma=t
    aviso=s;eventos.append([nombre,t,s,round(pico,5),flujo,aire])
  if flujo==0 and factor>0:factor=0;evento('Corte por caudal cero')
  elif atascado and f=='filtro':
   recambio=True;evento('Cambiar a filtro limpio al próximo paso')
  elif atascado and f=='simple' and factor>.6:
   factor=.6;evento('Caudal bajo sin recambio')
  elif falla and not aire and aviso=='Normal':evento('Alerta de ventilación')
  if pico>=35 and factor>0:factor=0;evento('Inhibición térmica')
  elif pico>=34.5 and factor>.6:factor=.6;evento('Limitar por temperatura')
  if factor<1 and cambio is None:cambio=t
  # 80 % del límite de transferencia impuesto por caudal másico de agua.
  qagua=.80*flujo/60000*4180*(base-agua)
  qpiel=.16*(agua-amb)
  qaire=.60*1.18*1000*aire/60000*max(0,agua-amb)
  aux=.30 if f=='aux' else 0
  if t%600==0 or t in [43200,43200+dt]:
   reg.append([nombre,t,lat if flujo else 0,aire,flujo,agua,base,pico,superficie,lectura,qear,qpiel,qaire,factor,aviso])
  energia+=(P*factor+aux)*dt;salida+=(qear+qpiel+qaire)*dt
  base+=dt*(P*factor-qagua-qear)/H
  agua+=dt*(qagua+aux-qpiel-qaire)/C
  salto=local*factor+(salto-local*factor)*exp(-dt/240)
  maximo=max(maximo,base+salto)
 assert abs(energia-salida-H*(base-amb)-C*(agua-amb))<1e-5
 return [nombre,amb,maximo,base+salto,agua,superficie,lectura,minimo,factor,alarma,cambio,aviso],reg,eventos
def guardar(n,r):
 with (D/(n+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(r)
if __name__=='__main__':
 resultados=[['escenario','ambiente_C','maximo_C','final_C','agua_final_C','oreja_C','sensor_aire_C','min_mL_min','fraccion_final','alerta_s','limite_s','estado']]
 datos=[['escenario','s','pulsos_min','aire_L_min','agua_mL_min','agua_C','soporte_C','pico_C','oreja_C','sensor_C','orejas_W','piel_W','pulmon_W','carga','estado']]
 alertas=[['escenario','s','evento','pico_C','mL_min','aire_L_min']]
 for case in casos:
  row,trace,alarm=sim(*case);fine=sim(*case,dt=1)[0]
  print(row[0],*[round(r,4) if type(r)==float else r for r in row[2:]],round(abs(row[2]-fine[2]),6))
  assert abs(row[2]-fine[2])<.01
  resultados.append(row);datos+=trace;alertas+=alarm
 guardar('Resultados',resultados);guardar('Registro',datos);guardar('Alarmas',alertas)
 # Ensayo separado de filtración ideal. Sin partículas nuevas ni saturación.
 filtrado=[['captura_por_paso','minutos','porcentaje_restante']]
 for eta in (0,.1,.5):
  for t in (0,60,360,720,1440):
   filtrado.append([eta,t,100*exp(-eta*.0465*t/3.5)])
 guardar('Filtro',filtrado)
