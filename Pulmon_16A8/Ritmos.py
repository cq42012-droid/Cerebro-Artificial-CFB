"""16 A-10. Python 3. Modelo hipotético N4. No es una pauta fisiológica."""
import csv
from pathlib import Path
D=Path(__file__).parent
P=.31961088
rows=[]
for case,t,load,liquid,air in [('Reposo supuesto',27,.6,1,1),('Nominal',27,1,1,1),('Calor',31,1,1,1),('Filtro 25% menos caudal',31,1,.75,1),('Aire a la mitad',31,1,1,.5),('Sin ventilación',31,1,1,0),('Exterior 32',32,1,1,1),('Sin bomba',27,1,0,1)]:
 cand=[]
 for bpm in range(70,111):
  for rpm in range(15,26):
   ml=.5*bpm*liquid
   liters=.5*rpm*air
   rise=P*load*60000/(4180*ml) if ml else None
   # Penalización de un salto de temperatura del agua como margen de diseño.
   guard=t+load*(80*.0301716+P/(.2+.1475*liters/12.5))+rise if ml else None
   ok=bool(ml and rise<=.10 and guard<=34.5)
   score=(bpm-70)/70+(rpm-15)/15
   row=[case,t,load,bpm,rpm,ml,liters,rise,guard,ok,score]
   rows.append(row)
   if ok:cand.append(row)
 print(case,min(cand,key=lambda r:r[-1]) if cand else 'bloquear')
with (D/'Ritmos.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['escenario','ambiente_C','carga_relativa','latidos_min','resp_min','agua_mL_min','aire_L_min','salto_agua_C','estimacion_con_margen_C','admisible','coste_relativo']);w.writerows(rows)
