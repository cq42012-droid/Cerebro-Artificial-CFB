"""16 A-7 · Python 3.10+ y NumPy. Ejecutar en una carpeta propia junto con N3.py."""
import numpy as np, csv, N3, contextlib,io
from pathlib import Path
D=Path(__file__).resolve().parent
def write(n,rows):
 with (D/(n+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(rows)
msg=N3.orden.encode(); bits=np.unpackbits(np.frombuffer(msg,np.uint8));B=len(bits)
n=np.repeat([1000,100,30,100,100,100],6)
base=1+n*(2+np.repeat([26,32,38,40,40,40],6))/1000
zones=[(p,h,s) for p in range(1,7) for h in 'ID' for s in range(1,4)]
scene=['Dormitorio 1','Baño 1','Cocina','Dormitorio 2','Baño 2','Sala']
def power(v,off=None):
 w=base*(v/500)**2
 if off is not None:w[off]=0
 x=v-.35*w*1000/v;core=x-.01*v
 if off is not None:x[off]=core[off]=0
 return w,x,core
def temp(w,t,ambient=27):
 return ambient+w.sum()*.005*(1-np.exp(-t/600))+w*.080*(1-np.exp(-t/240))
# Calibración del pulso, dos muestras con ruido común e individual independientes.
def noise(rng,size):
 return np.sqrt(2)*(35*rng.normal(size=(1,B))+60*rng.normal(size=(size,B)))
def limit(seed):
 r=np.random.default_rng(seed)
 return max(((1-2*bits.astype(float))*noise(r,k)).max() for k in n)/.45
lim=max(limit(i) for i in range(1601,1611))
grid=[['fuente_mV','pulso_uV','min_nucleo_con_pulso_mV','margen_mV','mW','T300_C','Tinf_C','admisible']]
for v in range(470,546,5):
 w,x,u=power(v)
 for a in range(500,2001,50):
  low=u.min()-a/2000
  grid.append([v,a,low,low-475,w.sum(),temp(w,300).max(),temp(w,np.inf).max(),int(low>=480 and a>lim and temp(w,np.inf).max()<35)])
write('Barrido',grid)
best=next(row for row in grid[1:] if row[-1]);v,a=best[:2];print(best,lim)
w,x,u=power(v)
reg=[['id','piso','hemisferio','sector','grupo','neurona','ambiente','X_mV','nucleo_mV','T300_C','Tinf_C']]
for j,(p,h,s) in enumerate(zones):
 for i in range(n[j]):
  reg.append([f'K{max(1,p-2)}N{i%10+1}G{i//10+1}S{s}P{p}E{h}',p,h,s,i//10+1,i%10+1,scene[j%6],x[j],u[j],temp(w,300)[j],temp(w,np.inf)[j]])
assert len(set(r[0] for r in reg))==8581
write('Neuronas',reg)
# P1 lee la orden, P2 la confirma, P3 selecciona destino por ruta.
# P4 coteja superficie objetivo, P5 autoriza el plan y P6 permite la llamada al motor N3.
log=[['ensayo','semilla','piso','hemisferio','sector','sala','X_copias_exactas','nucleo_validas','grupos_con_salida','permiso','tarea']]
def send(seed,mode,scale=1,off=None,ambient=27):
 rng=np.random.default_rng(seed);W,X,U=power(v,off);routes=[bits]*6;ok=0;err=0
 for j,(p,h,s) in enumerate(zones):
  k=j%6;entry=routes[k];status='Bloqueada';total=good=ng=0
  if entry is not None:
   diff=.9*a*entry+scale*noise(rng,n[j])
   mem=diff>=.45*a
   total=int(np.sum((mem==bits).all(axis=1))) if X[j]>0 else 0
   if U[j]-a/2000>=475 and temp(W,np.inf,ambient)[j]<35:
    good=total;err+=int((mem!=bits).any(axis=1).sum())
    votes=mem.reshape(-1,10,B).sum(axis=1);valid=(votes!=5).all(axis=1)
    ng=int(valid.sum());tally=(votes[valid]>5).sum(axis=0)
    if ng>len(votes)/2 and (2*tally!=ng).all():
     out=(2*tally>ng).astype(np.uint8)
     if p==1 or np.packbits(out).tobytes()==msg:
      routes[k]=out;status='Pasa';ok+=good
   if status!='Pasa':routes[k]=None
  if p==4 and len(N3.rooms[scene[k]]&N3.target)/16 != [16,8.875,10,16,8.875,20][k]:routes[k]=None;status='Sin objetivo'
  if p==5 and sum(S<=N3.rooms[scene[k]] for S in N3.items.values()) != [4,0,1,4,0,5][k]:routes[k]=None;status='Sin plan'
  log.append([mode,seed,p,h,s,scene[k],total,good,ng,status,['Filtrar','Confirmar','Dirigir','Comprobar área','Validar ambiente','Autorizar'][p-1]])
 return [mode,seed,ok,err,sum(b is not None for b in routes),ambient,temp(W,300,ambient).max(),temp(W,np.inf,ambient).max()]
res=[['ensayo','semilla','copias_exactas','copias_erroneas_con_tension','permisos','ambiente_C','T300_proyectada_C','Tinf_proyectada_C']]
for seed in range(1800,1820):res.append(send(seed,'Pulso inicial 1150'))
a=int(np.ceil(1.10*a/50)*50) # reserva adicional 10% sobre el primer pulso admisible
assert a==1300 and u.min()-a/2000>=480
for args in [('Normal',1,None,27),('Ruido doble',2,None,27),('Corte P1-D3',1,5,27),('Ambiente 32',1,None,32)]:
 for seed in range(1900,1920):res.append(send(seed,*args))
write('Ramas',log);write('Ensayos',res)
feedback=[['escenario','permiso','m2_cubiertos','pendientes_m2','K1']]
for mode in dict.fromkeys(row[0] for row in res[1:]):
 r=[z for z in res[1:] if z[0]==mode];print(mode,sum(z[2] for z in r),sum(z[3] for z in r),sum(z[4]==6 for z in r),r[0][-3:])
 # Una orden por escenario. Se exige autorización global en los veinte intentos.
 if all(z[4]==6 for z in r):
  with contextlib.redirect_stdout(io.StringIO()):result=N3.run('Repaso')
  feedback.append([mode,'Sí',result[3],result[4],result[-1]])
 else:feedback.append([mode,'No','Sin ejecución','Sin ejecución','Mantener'])
write('Respuesta',feedback);print(feedback)
write('Termica',[['s','Tmax_C','Tmax_ambiente32_C']]+[[i,temp(w,i).max(),temp(w,i,32).max()] for i in range(3601)])
print('W',w.sum(),'mWh',w.sum()/12,'minX',x.min(),'N',u.min(),'T60',temp(w,3600).max(),'Tlim',62-temp(w,np.inf).max())
