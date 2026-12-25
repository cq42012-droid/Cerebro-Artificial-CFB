"""16 A-8. Simulación térmica media, no pulsátil. Python 3 sin dependencias."""
import csv
from pathlib import Path
p=[(1+n*(2+a)/1000)*1.02**2/1000 for n,a in [(1000,26),(100,32),(30,38),(100,40),(100,40),(100,40)] for _ in range(6)]
P=sum(p);local=80*max(p)
with Path(__file__).with_name('Pulmon.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['ambiente_C','ciclos_min','L_ciclo','fraccion_efectiva','L_min','G_extra_W_K','P_total_W','P_pulmon_W','T_soporte_C','T_pico_C','margen_C'])
 for t in [27,32]:
  for rpm in [0,12,16,20,25]:
   for e in [.3,.6,1.]:
    flow=rpm*.5
    g=e*1.18*1000*flow/60000 # m3/s por densidad y cp
    rise=P/(1/5+g)
    peak=t+rise+local
    assert abs(rise/5+rise*g-P)<1e-10
    w.writerow([t,rpm,.5,e,flow,g,P,rise*g,t+rise,peak,35-peak])
    if e==.6 or rpm==25:print(t,rpm,e,peak,rise*g)
g=.6*1.18*1000*12.5/60000
print("R local máxima a 32 C", (35-32-P/(.2+g))/max(p))
print("Con 64 K/W",32+P/(.2+g)+64*max(p))
