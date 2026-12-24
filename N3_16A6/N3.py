"""16 A-6 • Python 3.9+ sin dependencias. Ejecutar en carpeta propia.
Cada celda mide 25 cm. Coordenadas x,y desde 0. Desplazamiento asistido ideal.
El mando local mueve el mueble en línea recta y vuelve por la misma trayectoria.
No se modelan fuerza, giros del mueble, cables, errores de sensores ni personas."""
from pathlib import Path
from collections import deque
import csv
D=Path(__file__).resolve().parent
orden='Limpiar la casa'
def guardar(nombre,rows):
 with (D/(nombre+'.csv')).open('w',newline='',encoding='utf-8-sig') as f:
  w=csv.writer(f);w.writerows(rows)
def rect(x,y,w,h):return {(i,j) for i in range(x,x+w) for j in range(y,y+h)}
def shift(S,v):return {(i+v[0],j+v[1]) for i,j in S}
def near(S):return set().union(*(shift(S,v) for v in dirs))-S
dirs=[(1,0),(0,1),(-1,0),(0,-1)]
rooms={n:rect(x,y,w,h) for n,x,y,w,h in [('Dormitorio 1',0,0,16,16),('Sala',17,0,20,16),('Dormitorio 2',38,0,16,16),('Baño 1',0,17,16,10),('Cocina',17,17,20,10),('Baño 2',38,17,16,10)]}
rooms['Umbrales']=rect(16,10,1,4)|rect(37,10,1,4)|rect(6,16,4,1)|rect(25,16,4,1)|rect(44,16,4,1)
floor=set.union(*rooms.values())
fixed={'Mesada':rect(17,25,20,2),'Sanitarios 1':rect(0,24,6,3),'Sanitarios 2':rect(48,24,6,3)}
target=floor-set.union(*fixed.values())
items={}
def add(n,x,y,w,h):items[n]=rect(x,y,w,h)
for k,x in [(1,0),(2,38)]:
 add('Cama '+str(k),x,0,6,8);add('Escritorio '+str(k),x+11,0,5,3)
 add('Caja '+str(k),x,12,5,3);add('Juguete '+str(k),x+9,7,1,1)
add('Sofá grande',17,0,10,4);add('Cómoda TV',33,2,4,7);add('Escritorio sala',17,13,4,3)
add('Juguete 3',27,9,1,1);add('Juguete 4',31,12,1,1);add('Caja 3',17,18,5,3)
assert sum(map(len,items.values()))==len(set.union(*items.values())) and set.union(*items.values())<=target
foot={p:rect(*p,2,2) for p in sorted(target) if rect(*p,2,2)<=target}
start=(25,14)
def run(mode):
 pos=start;clean=set();path=[];moves=[];initial=set.union(*items.values())
 def walk(dst,obs,what):
  nonlocal pos
  assert dst in foot and not foot[dst]&obs and (not path or dst in near({pos}) or dst==pos)
  pos=dst;new=foot[pos]-clean;clean.update(new)
  path.append((orden,len(path),what,*dst,len(new),len(clean)))
 def sweep(obs,what,goal=None):
  root=pos;assert not foot[root]&obs
  walk(root,obs,what);seen={root};stack=[(root,iter(dirs))]
  while stack and (goal is None or not goal<=clean):
   p,it=stack[-1];v=next(it,None)
   if v is None:
    stack.pop()
    if stack:walk(stack[-1][0],obs,what)
    continue
   q=p[0]+v[0],p[1]+v[1]
   if q in seen or q not in foot or foot[q]&obs:continue
   walk(q,obs,what);seen.add(q);stack.append((q,iter(dirs)))
  while len(stack)>1:
   stack.pop();walk(stack[-1][0],obs,what)
  return seen
 reach=sweep(initial,'Barrido inicial')
 def goto(base,obs,what):
  q=deque([pos]);prev={pos:None}
  while q and base not in prev:
   p=q.popleft()
   for dx,dy in dirs:
    z=p[0]+dx,p[1]+dy
    if z in foot and z not in prev and not foot[z]&obs:prev[z]=p;q.append(z)
  assert base in prev
  route=[];z=base
  while z!=pos:route.append(z);z=prev[z]
  for p in reversed(route):walk(p,obs,what)
 for name,S in items.items():
  stage=mode in ('Secuencia','Fallo','TV_libre','Repaso','Completo') and name.startswith('Cama')
  if stage:
   x=0 if name=='Cama 1' else 38
   box=items['Caja '+name[-1]];parking=shift(box,(10,0));control=(x+3,10)
   goto(control,initial,'Preparar caja '+name[-1])
   assert not rect(x,12,15,3)&((initial-box)|foot[pos]) and parking<=target
   initial=(initial-box)|parking
   reach=sweep(initial,'Apartar caja '+name[-1]+' 2,50 m a la derecha')

  others=initial-S;best=None;reason='Sin trayectoria'
  if mode=='Fijo':reason='Control sin movimiento'
  elif name=='Cómoda TV' and mode not in ('TV_libre','Completo'):reason='TV y cables sin verificar'
  elif mode=='Fallo' and name=='Cama 2':reason='Bloqueo del actuador'
  else:
   for dx,dy in dirs:
    swept=S.copy()
    for k in range(1,11):
     V=shift(S,(k*dx,k*dy))
     if not V<=target or V&others or not any(V<=room and S<=room for room in rooms.values()):break
     swept=swept|V
     if V&S:continue
     if name=='Caja 3' and mode in ('Secuencia','Fallo','TV_libre','Repaso','Completo') and dx!=1:continue
     side=near(S);places=[p for p in reach if foot[p]&side and not foot[p]&swept]
     if not places:continue
     # Buscar un punto de mando conectado y una posición que permita acceder a la huella.
     newobs=others|V
     for base in sorted(places):
      seen={base};q=deque([base]);exposed=set()
      while q and not S<=exposed:
       p=q.popleft();exposed.update(foot[p])
       for a,b in dirs:
        z=p[0]+a,p[1]+b
        if z not in seen and z in foot and not foot[z]&newobs:seen.add(z);q.append(z)
      candidate=(len(exposed&S),-k,dx,dy,base)
      if best is None or candidate>best:best=candidate
      if S<=exposed:break
     if best and best[0]==len(S):break
  sx=sy=0
  if best and best[0]:
   _,neg,dx,dy,base=best;sx,sy=-neg*dx,-neg*dy
   goto(base,initial,'Acercarse a '+name)
   V=shift(S,(sx,sy));assert not V&foot[pos]
   sweep(others|V,'Desplazar y limpiar · '+name,None if mode in ('Repaso','Completo') else S)
   assert pos==base and not foot[pos]&S
   walk(base,initial,'Reponer · '+name);reason='Desplazado y repuesto'
  if stage:
   goto(control,initial,'Volver a caja '+name[-1])
   initial=(initial-parking)|box
   walk(control,initial,'Reponer caja '+name[-1])

   # Reconstruir la conectividad sin modificar el recorrido.
   reach={control};q=deque([control])
   while q:
    p=q.popleft()
    for dx,dy in dirs:
     z=p[0]+dx,p[1]+dy
     if z not in reach and z in foot and not foot[z]&initial:q.append(z);reach.add(z)
  moves.append([orden,name,next(n for n,A in rooms.items() if S<=A),sx/4,sy/4,len(S)/16,len(S-clean)/16,reason])
 assert initial==set.union(*items.values()) and clean<=target
 rows=[[orden,n,len(A&target)/16,len(A&clean)/16,len((A&target)-clean)/16] for n,A in rooms.items()]
 guardar(mode+'_acciones',[['orden','objeto','ambiente','dx_m','dy_m','huella_m2','pendiente_m2','decision']]+moves)
 guardar(mode+'_recorrido',[['orden','paso','accion','x','y','celdas_nuevas','acumuladas']]+path)
 guardar(mode+'_ambientes',[['orden','ambiente','objetivo_m2','limpio_m2','pendiente_m2']]+rows)
 guardar(mode+'_pendientes',[['x','y','objeto']]+[[x,y,next((n for n,A in items.items() if (x,y) in A),'Acceso estrecho')] for x,y in sorted(target-clean)])
 result=[orden,mode,len(target)/16,len(clean)/16,len(target-clean)/16,round(100*len(clean)/len(target),2),sum(bool(r[3] or r[4]) for r in moves),'Mantener' if target-clean else 'Cerrar']
 print(result);return result
if __name__=='__main__':
 results=[run(m) for m in ['Fijo','Asistido','Secuencia','Fallo','TV_libre','Repaso','Completo']]
 assert results[1][3]>results[0][3] and results[3][3]<results[2][3] and results[2][-1]=='Mantener'
 guardar('Resultados',[['orden','escenario','objetivo_m2','limpio_m2','pendiente_m2','porcentaje','movidos','K1']]+results)
