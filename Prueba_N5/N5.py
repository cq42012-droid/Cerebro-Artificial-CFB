"""N5: simulación agregada de 86.000 millones, 24 h.
Requiere Python 3 y numpy. No emula la lógica ni los materiales reales.
"""
from pathlib import Path
import csv
import numpy as np
D=Path(__file__).resolve().parent
def save(name,header,rows):
    with (D/(name+'.csv')).open('w',newline='',encoding='utf-8-sig') as f:
        w=csv.writer(f);w.writerow(header);w.writerows(rows)
# Tomo 1, p.37. Reparto en 6 sectores por piso, múltiplos de 40.
counts=[]
for p,n in enumerate([30_000_000_000,23_000_000_000,16_000_000_000,16_000_000_000,990_000_000,10_000_000],1):
    q,r=divmod(n//40,6)
    for s in range(6):
        counts.append(40*(q+(s<r)))
N=np.array(counts,dtype=np.int64)
A=N*3//4
B=A.copy(); B[0]=N[0]; B[1:6]-=(B[0]-A[0])//5
assert N.sum()==86_000_000_000 and A.sum()==B.sum()==64_500_000_000
assert N.sum()//10==8_600_000_000 and (B<=N).all()
V=.510
save('Sectores',['piso','K','hemisferio','sector','neuronas','grupos_10','activas_base','activas_pico','espera_base'],
     [[i//6+1,max(1,i//6-1),'I' if i%6<3 else 'D',i%3+1,n,n//10,a,b,n-a] for i,(n,a,b) in enumerate(zip(N,A,B))])
# Modelos de intercambio térmico: cada sector con R=80 K/W y C=3 J/K
# (tau=240 s), inspirado en 17A. Se añade un soporte de 60 J/K,
# agua 3,5 L, pulmón y orejas. Intercambio ideal sector-medio con suma cero.
# R,C, corriente y capacidades son HIPÓTESIS, no propiedades medidas.
def run(current,concentrate,k,beats,breaths,dt=5,constant=False):
    p0=V*current*1e-12*(A+.1*(N-A))
    p1=V*current*1e-12*(B+.1*(N-B))
    assert abs(p0.sum()-p1.sum())<1e-12
    L=.5*beats; Air=.5*breaths
    pump=10000*(.035/60_000)/.25*(beats/70)**3
    fan=30*(7.5/60_000)/.25*(breaths/15)**3
    aux=pump+fan; g=.8*4180*L/60_000
    ear=1/30; ventilation=.16+.6*1.18*1000*Air/60_000
    x=np.full(36,27.0); y=water=27.; rejected=0.; peak=27.; tpeak=0; hhot=0
    first={34.5:None,35:None,37:None}
    hrows=[]; hmax=27; hoff=0
    for i in range(86400//dt):
        t=i*dt; hour=t/3600
        ambient=31 if constant else 29-2*np.cos(2*np.pi*(hour-5)/24)
        p=p1 if concentrate and 17<=hour<18 else p0
        q=(x-y)/80
        mutual=k*(x.mean()-x)/80
        qwater=g*(y-water); qe=ear*(y-ambient); qv=ventilation*(water-ambient)
        rejected+=dt*(qe+qv)
        x=x+dt*(p-q+mutual)/3
        y+=dt*(q.sum()-qwater-qe)/60
        water+=dt*(qwater+aux-qv)/(3.5*4180)
        hot=int(np.argmax(x)); T=float(x[hot])
        if T>peak: peak,tpeak,hhot=T,(t+dt)/3600,hot
        for lim in first:
            if first[lim] is None and T>=lim:first[lim]=(t+dt)/3600
        if T>hmax: hmax,hoff=T,(t+dt)/3600
        if (t+dt)%3600==0:
            hrows.append([(t+dt)//3600,ambient,T,hmax,hoff,y,water,float(x.min()),float(x.mean()),qe,qv,p.sum(),aux])
            hmax=T;hoff=(t+dt)/3600
    stored=(x-27).sum()*3+(y-27)*60+(water-27)*3.5*4180
    total=(p0.sum()+aux)*86400
    imbalance=stored+rejected-total
    assert abs(imbalance)<1e-5*max(1,total)
    return dict(corriente_pA=current,concentrada=int(concentrate),acoplamiento=k,pulsaciones=beats,respiraciones=breaths,ambiente='31 constante' if constant else '27-31 ciclo',potencia_cerebro_W=float(p0.sum()),potencia_aux_W=aux,Wh_24h=total/3600,calor_kJ=total/1000,Tmax_C=peak,hora_pico=tpeak,piso_pico=hhot//6+1,hemisferio_pico='I' if hhot%6<3 else 'D',sector_pico=hhot%3+1,primera_34_5_h=first[34.5],primera_35_h=first[35],primera_37_h=first[37],T24_C=float(x.max()),T_agua_24_C=water,disipados_kJ=rejected/1000,almacenados_kJ=stored/1000,residuo_J=imbalance),hrows
if __name__=='__main__':
    scenarios=[]; hours=[]
    def add(c,conc,k,b=73,r=15,const=False):
        row,h=run(c,conc,k,b,r,constant=const)
        ident=len(scenarios)+1
        scenarios.append(dict(id=ident,**row))
        hours.extend([[ident,*z] for z in h])
        print(ident,c,conc,k,b,r,const,round(row['Tmax_C'],3),round(row['hora_pico'],3),round(row['Wh_24h'],3),flush=True)
    for c in [1,10,20,30,50,100]:
        for conc,k in [(False,0),(True,0),(True,3),(False,3)]:
            add(c,conc,k)
    for b,r in [(73,21),(110,25)]:
        add(20,True,3,b,r)
    add(20,True,3,const=True)
    add(30,True,3,const=True)
    save('Escenarios',list(scenarios[0]),[list(z.values()) for z in scenarios])
    save('Horas',['id','hora_final','ambiente_C','max_fin_C','max_hora_C','hora_pico','soporte_C','agua_C','sector_min_C','sector_media_C','W_orejas','W_piel_pulmon','W_cerebro','W_aux'],hours)
    # Convergencia numérica en el escenario de estrés del pico.
    coarse,_=run(30,True,3,73,15)
    fine,_=run(30,True,3,73,15,dt=1)
    diff=abs(coarse['Tmax_C']-fine['Tmax_C'])
    save('Verificacion',['variable','dt_5s','dt_1s','diferencia'],[['Tmax_C',coarse['Tmax_C'],fine['Tmax_C'],diff]])
    assert diff<.01
    # El modelo es lineal respecto a I con refrigeración fija.
    # Límite calculado de forma conservadora por minuto usando todos los sectores
    # a través de bisección en el máximo de 24 h.
    limits=[]
    for conc,k in [(False,0),(True,0),(True,3),(False,3)]:
        lo,hi=0.,100.
        for _ in range(11):
            mid=(lo+hi)/2
            row,_=run(mid,conc,k,73,15,dt=10)
            if row['Tmax_C']<=34.5:lo=mid
            else:hi=mid
        limits.append([int(conc),k,lo,hi,34.5])
    save('Limites',['concentrada','acoplamiento','corriente_max_inferior_pA','corriente_max_superior_pA','techo_C'],limits)
    # Equilibrio prolongado a 31 C constantes, con carga normal o pico permanente.
    steady=[]
    for c in [14,20,30]:
        for conc in [False,True]:
            p=V*c*1e-12*((B if conc else A)+.1*(N-(B if conc else A)))
            P=p.sum()
            g=.8*4180*36.5/60_000
            G=.16+.6*1.18*1000*7.5/60_000
            E=1/30
            aux=10000*(.035/60_000)/.25*(73/70)**3+30*(7.5/60_000)/.25
            support=(P*(g+G)+g*aux)/(g*G+E*(g+G))
            peak=31+support+80*(p.max()+3*p.mean())/4
            steady.append([c,int(conc),31,peak])
    save('Equilibrio',['corriente_pA','pico_permanente','ambiente_C','max_equilibrio_C'],steady)
