"""17A. Python 3.9 o posterior sin paquetes. Modelo térmico, no validación física."""
from pathlib import Path
import csv,math
D=Path(__file__).parent
def save(name,data):
 with (D/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(data)
# La cuenta de grupos continúa entre sectores para alternar 7 y 8 en P3.
ids=[['id','estado','piso','hemisferio','sector','grupo','neurona']]
sectors=[];cnt=0
for p,(n,k) in enumerate(zip([1000,100,30,100,100,100],[26,32,38,40,40,40]),1):
 for h in 'ID':
  for s in range(1,4):
   a=0
   for g in range(1,n//10+1):
    m=7+cnt%2;cnt+=1;a+=m
    for i in range(1,11):ids.append([f'K{max(1,p-2)}N{i}G{g}S{s}P{p}E{h}','activa' if i<=m else 'espera',p,h,s,g,i])
   sectors.append((p,h,s,n,a,k))
assert cnt==858 and sum(z[4] for z in sectors)==6435 and len(ids)==8581
save('Mapa',ids)
def watts(n,a,k):return (1+(2*n+k*a)/1000)*1.02**2/1000
save('Sectores',[['piso','hemisferio','sector','total','activas','espera','W']]+[[p,h,s,n,a,n-a,watts(n,a,k)] for p,h,s,n,a,k in sectors])
def brain(mode):
 power=[watts(n,{'75':a,'100':n,'25':n-a}[mode],k) for p,h,s,n,a,k in sectors]
 return sum(power),80*max(power)
def rate(mode,b,r,factor=1,flow=1,air=1,ear=1):
 P,delta=brain(mode);L=.5*b*flow;A=.5*r*air
 # Presiones base 10 kPa y 30 Pa a 70 y 15 ciclos/min. Eficiencia elegida 25%.
 pump=factor*10000*(.035/60000)/.25*(b/70)**3
 fan=factor*30*(7.5/60000)/.25*(r/15)**3
 G=.8*4180*L/60000;E=ear/(5+1/.04);V=.16+.6*1.18*1000*A/60000
 aux=pump+fan
 # Derivadas nulas para soporte y agua. Toda la potencia auxiliar llega al agua.
 t=(P*(G+V)+G*aux)/(G*V+E*(G+V))
 return P,delta,L,A,pump,fan,G,E,V,t+delta,P*60000/(4180*L)
def choose(mode,T,factor=1,flow=1,air=1,ear=1,cap=34.5):
 opts=[]
 for b in range(70,111):
  for r in range(15,26):
   P,d,L,A,pump,fan,G,E,V,rise,dw=rate(mode,b,r,factor,flow,air,ear)
   ok=rise+T<=cap and dw<=.10
   if ok:opts.append((pump+fan,b,r,T+rise,dw))
 return min(opts) if opts else None
print('P y delta',brain('75'),brain('100'),brain('25'))
cases=[('Normal','75',t,1,1,1,1) for t in (27,30,31,31.25,31.5,31.75,32,33)]+[('Mitad coste','75',31,.5,1,1,1),('Doble coste','75',31,2,1,1,1),('Filtro -25%','75',31,1,.75,1,1),('Sin pulmones','75',31,1,1,0,1),('Sin orejas','75',31,1,1,1,0),('Base 25','25',27,1,1,1,1),('Base 100','100',27,1,1,1,1)]
cases += [("Todas","100",t,1,1,1,1) for t in (30,31,32)]
tab=[['caso','activas_pct','ambiente','ciclos_bomba','resp_min','T24_C','Teq_C','W_cerebro','W_bomba','W_aire','Wh_total','kJ_disipados','kJ_almacenados','agua_mLmin','aire_Lmin']]
tr=[['caso','ambiente','hora','T_pico','T_agua','W_orejas','W_piel','W_pulmones']]
def run(case,b,r,dt):
 label,mode,T,*args=case
 P,d,L,A,pump,fan,G,E,V,rise,dw=rate(mode,b,r,*args)
 x=y=z=loss=0
 for i in range(86400//dt):
  q=G*(x-y);loss+=dt*(E*x+V*y)
  x+=dt*(P-q-E*x)/60
  y+=dt*(q+pump+fan-V*y)/(3.5*4180)
  z=d+(z-d)*math.exp(-dt/240)
  if dt==5 and (i+1)*dt%3600==0:tr.append([label,T,(i+1)*dt/3600,T+x+z,T+y,E*x,.16*y,(V-.16)*y])
 stored=60*x+3.5*4180*y
 assert abs(stored+loss-86400*(P+pump+fan))<.0001
 return [label,mode,T,b,r,T+x+z,T+rise,P,pump,fan,(P+pump+fan)*24,loss/1000,stored/1000,L,A]
for case in cases:
 opt=choose(*case[1:])
 if opt:
  row=run(case,*opt[1:3],5);fine=run(case,*opt[1:3],1)
  assert abs(row[5]-fine[5])<.001
 else:row=[*case[:3],'Sin par admisible']
 tab.append(row);print([round(x,5) if isinstance(x,float) else x for x in row])
save('Escenarios',tab);save('Horas',tr)
barrido=[['bomba','resp','W_aux','salto_C','T_ambiente_max_C','cumple_salto']]
for b in range(70,111):
 for r in range(15,26):
  P,d,L,A,pump,fan,G,E,V,rise,dw=rate('75',b,r)
  barrido.append([b,r,pump+fan,dw,34.5-rise,dw<=.1])
save('Barrido',barrido)
print('Mejor margen',max((x[4],x[:2]) for x in barrido[1:] if x[-1]))
extra=[['modo','ambiente','objetivo','bomba','resp','T_equilibrio','Wh_dia']]
for mode in ['75','100']:
 for T in [27,30,31,31.5,32]:
  for cap in [34.5,34.9999]:
   x=choose(mode,T,cap=cap)
   if x:extra.append([mode,T,cap,x[1],x[2],x[3],(brain(mode)[0]+x[0])*24])
   else:extra.append([mode,T,cap,'No admisible'])
save('Limites',extra)
comparar=[['pulsos','resp','cumple_salto','T24_C','Teq_C','Wh_totales']]
for b,r in [(70,15),(73,15),(73,17),(73,21),(73,25),(93,21),(110,25)]:
 row=run(('Comparacion','75',31,1,1,1,1),b,r,1)
 comparar.append([b,r,rate('75',b,r)[-1]<=.10,row[5],row[6],row[10]])
save('Comparar',comparar)
