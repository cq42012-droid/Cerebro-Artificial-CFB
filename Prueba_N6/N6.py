"""N6: emulación simbólica de aprendizaje observacional, no vídeo ni robot físico.
Python 3.11+, solo biblioteca estándar. Fuerzas y fricción son parámetros ficticios
de un modelo de contacto de una sola magnitud; no usar como límites de seguridad reales.
"""
from pathlib import Path
from dataclasses import dataclass
from collections import defaultdict,Counter
import random,statistics,copy,csv,json
D=Path(__file__).resolve().parent
SEED=260126
rng=random.Random(SEED)
G=9.81
# masa kg min/max; fricción seca min/max; límite de fuerza N del emulador; agarre; área ficticia cm2.
TYPES={
 'plato':(.22,.43,.50,.86,26,44,'borde',2.5),
 'vaso':(.10,.23,.43,.70,11,19,'cuerpo',3.0),
 'cubierto':(.025,.085,.45,.82,26,40,'mango',.9),
 'cuenco':(.19,.37,.48,.82,22,36,'lados',2.8),
}
@dataclass
class Item:
    id:str; tipo:str; mass:float; mu:float; max_force:float; correct_grip:str; area:float
    wet:bool=False; state:str='sucio'; final_loc:str=''; challenge:str='normal'
    def required(self):
        return 1.2*self.mass*G/(self.mu*(.62 if self.wet else 1))
@dataclass
class Home:
    id:str; ready:bool; machine_present:bool; machine_dries:bool; locations:dict

def make_home(id,rd,present,dries,labels):
    return Home(id,rd,present,dries,dict(zip(TYPES,labels)))
trainhomes=[
make_home('D1',False,False,False,['armario_A','estante_A','cajon_A','armario_B']),
make_home('D2',True,True,True,['estante_1','estante_2','cajon_1','estante_3']),
make_home('D3',True,True,False,['modulo_A','modulo_B','cesta_1','modulo_C']),
make_home('D4',False,True,False,['repisa_1','repisa_2','cajon_2','repisa_3'])]
testhomes=[
make_home('N1_manual',False,False,False,['alacena_izq','vitrina','cajon_centro','alacena_der']),
make_home('N2_automatico',True,True,True,['armario_alto','repisa_baja','cajon_der','alacena_baja']),
make_home('N3_equipo_averiado',False,True,False,['cajon_profundo','vitrina_alta','organizador','repisa_centro']),
make_home('N4_automatico_humedo',True,True,False,['armario_4','repisa_4','cajon_4','armario_5'])]
def item(i,k,hard=False):
    lo,hi,ml,mh,fl,fh,gr,ar=TYPES[k]
    o=Item(str(i),k,rng.uniform(lo,hi),rng.uniform(ml,mh),rng.uniform(fl,fh),gr,ar,wet=rng.random()<.35)
    if hard and k=='vaso':
        o.mu*=.29; o.max_force*=.75;o.wet=True;o.challenge='vaso_resbaladizo'
    return o
def objects(n,prefix,hard=False):
    return [item(f'{prefix}_{i+1}',list(TYPES)[i%4],hard and i%8==1) for i in range(n)]

# The simulator defines task effects. This is not the policy learnt below.
def valid(mode,o):
    if o.state=='sucio':return 'cargar' if mode=='automatico' else 'lavar'
    if o.state=='lavado':return 'enjuagar'
    if o.state=='enjuagado':return 'secar'
    if o.state=='limpio_maquina':return 'descargar'
    if o.state=='seco':return 'guardar'
    return None
def transition(mode,o,action,home,loc):
    if action!=valid(mode,o):return False
    if action=='guardar':
        if loc!=home.locations.get(o.tipo):return False
        o.state='guardado';o.final_loc=loc
    elif action=='lavar':o.state='lavado';o.wet=True
    elif action=='enjuagar':o.state='enjuagado';o.wet=True
    elif action=='secar':o.state='seco';o.wet=False
    elif action=='cargar':o.state='cargado'
    elif action=='descargar':
        o.state='seco' if home.machine_dries else 'enjuagado';o.wet=not home.machine_dries
    return True
def cycle(home,items):
    if not home.ready:return False
    for o in items:
        if o.state=='cargado':o.state='limpio_maquina'
    return True
# Demonstration teacher is synthetic. All learner input is observations, not privileged thresholds.
observations=[]; placements=[]; modes=[]
for h in trainhomes:
    mode='automatico' if h.ready else 'manual'
    for rep in range(4):
        obs=objects(12,f'{h.id}_{rep}')
        modes.append({'casa':h.id,'lavavajillas_disponible':int(h.ready),'modo_observado':mode})
        while any(x.state!='guardado' for x in obs):
            pending=[x for x in obs if x.state not in ('guardado','cargado')]
            if not pending:
                observations.append({'casa':h.id,'modo':mode,'objeto':'lote','tipo':'lote','estado':'lote_cargado','humedo':0,'masa_kg':0,'agarre':'','fuerza_N':0,'presion_modelo_kPa':0,'accion':'ciclo','destino':''})
                assert cycle(h,obs);continue
            o=pending[0]; act=valid(mode,o); loc=h.locations[o.tipo] if act=='guardar' else ''
            # Teacher generates a successful demonstration with varied but plausible model forces.
            f=min(o.max_force*.83,o.required()*rng.uniform(1.08,1.20))
            if f<o.required(): # Regenerate demonstration object if model lacks grip window.
                o.mu=max(o.mu,1.2*o.mass*G/(o.max_force*.74*(.62 if o.wet else 1)))
                f=o.required()*1.12
            observations.append({'casa':h.id,'modo':mode,'objeto':o.id,'tipo':o.tipo,'estado':o.state,'humedo':int(o.wet),'masa_kg':o.mass,'agarre':o.correct_grip,'fuerza_N':f,'presion_modelo_kPa':10*f/o.area,'accion':act,'destino':loc})
            if act=='guardar':placements.append({'casa':h.id,'tipo':o.tipo,'destino_observado':loc})
            assert transition(mode,o,act,h,loc)
# New home layout is observed from one example of each type (except diagnostic withheld).
for h in testhomes:
    for k,loc in h.locations.items():
        placements.append({'casa':h.id,'tipo':k,'destino_observado':loc})

class Learner:
    def __init__(self):
        self.policy=defaultdict(Counter);self.modes=defaultdict(Counter)
        self.grip=defaultdict(Counter);self.forces=defaultdict(list);self.memory={};self.object_memory={}
    def learn(self,obs,modeobs,places):
        for m in modeobs:self.modes[m['lavavajillas_disponible']][m['modo_observado']]+=1
        for e in obs:
            self.policy[(e['modo'],e['estado'])][e['accion']]+=1
            if e['tipo']!='lote':
                k=(e['tipo'],e['humedo']);self.grip[k][e['agarre']]+=1
                self.forces[k].append(e['fuerza_N']/e['masa_kg'])
        for e in places:self.memory[(e['casa'],e['tipo'])]=e['destino_observado']
    def choose_mode(self,h):return self.modes[int(h.ready)].most_common(1)[0][0]
    def action(self,mode,state):
        c=self.policy.get((mode,state));return c.most_common(1)[0][0] if c else None
    def select_grip(self,o):
        key=(o.tipo,int(o.wet));c=self.grip.get(key);fr=self.forces.get(key)
        if not c or not fr:return None,None
        return c.most_common(1)[0][0],self.object_memory.get((o.id,int(o.wet)),statistics.median(fr)*o.mass)
    def update(self,o,force):
        self.forces[(o.tipo,int(o.wet))].append(force/o.mass)
        self.object_memory[(o.id,int(o.wet))]=force
learned=Learner();learned.learn(observations,modes,placements)
all_log=[];summaries=[];scene_rows=[]

def evaluate(base,scenario,h,items,variant,return_model=False):
    model=copy.deepcopy(base)
    mode=model.choose_mode(h)
    log=[];failed={};count=Counter()
    def record(o,act,attempt,f,gr,state,result,dest=''):
        log.append({'escena':scenario,'variante':variant,'casa':h.id,'ruta':mode,'objeto':o.id if o else 'lote','tipo':o.tipo if o else 'lote','estado':state,'accion':act,'intento':attempt,'humedo':int(o.wet) if o else 0,'masa_kg':o.mass if o else 0,'agarre':gr,'fuerza_N':f,'presion_modelo_kPa':10*f/o.area if o else 0,'resultado':result,'destino':dest,'desafio':o.challenge if o else ''})
    for step in range(1000):
        todo=[o for o in items if o.state not in ('guardado','fallo')]
        if not todo:break
        pending=[o for o in todo if o.state!='cargado']
        if not pending:
            act=model.action(mode,'lote_cargado')
            ok=act=='ciclo' and cycle(h,todo)
            record(None,act or 'sin_accion',1,0,'','lote_cargado','ok' if ok else 'ruta_desconocida')
            count['ciclos']+=int(ok)
            if not ok:
                for o in todo:o.state='fallo';failed[o.id]='ruta_desconocida'
            continue
        o=pending[0];state=o.state;act=model.action(mode,state)
        if not act:
            record(o,'sin_accion',1,0,'',state,'pedir_ayuda');o.state='fallo';failed[o.id]='pedir_ayuda';count['ayuda']+=1;continue
        dest=model.memory.get((h.id,o.tipo),'') if act=='guardar' else ''
        if act=='guardar' and not dest:
            record(o,act,1,0,'',state,'destino_desconocido');o.state='fallo';failed[o.id]='destino_desconocido';count['ayuda']+=1;continue
        grip,f=model.select_grip(o)
        if grip is None:
            record(o,act,1,0,'',state,'agarre_desconocido');o.state='fallo';failed[o.id]='agarre_desconocido';count['ayuda']+=1;continue
        if variant=='fuerza_fija':f=8.0
        attempts=9 if variant=='aprendido_retroalimentado' else 1
        success=False; result=''
        low,high=0.,float('inf')
        for attempt in range(1,attempts+1):
            if variant=='aprendido_retroalimentado':
                # Idealized warning at 90% of the simulated damage threshold, prior to full grip.
                if f>.90*o.max_force:
                    result='alerta_presion';high=min(high,f);count['alertas']+=1
                elif grip!=o.correct_grip or f<o.required():
                    result='deslizamiento_detectado';low=max(low,f);count['deslizamientos']+=1
                else:result='ok'
            else:
                if f>o.max_force:result='rotura_simulada';count['roturas']+=1
                elif grip!=o.correct_grip or f<o.required():result='caida_simulada';count['caidas']+=1
                else:result='ok'
            record(o,act,attempt,f,grip,state,result,dest)
            if result=='ok':success=True;break
            if variant!='aprendido_retroalimentado':break
            count['correcciones']+=1
            if high!=float('inf'):
                next_f=(low+high)/2
            else:
                next_f=max(f*1.23,f+.18)
            if abs(next_f-f)<.025:break
            f=next_f
        if success:
            if variant=='aprendido_retroalimentado':model.update(o,f)
            if transition(mode,o,act,h,dest):count['acciones_ok']+=1
            else:
                record(o,act,0,f,grip,state,'accion_o_destino_erroneo',dest)
                o.state='fallo';failed[o.id]='accion_o_destino_erroneo';count['erroneas']+=1
        else:
            if variant=='aprendido_retroalimentado':
                record(o,'detener_y_pedir_ayuda',0,f,grip,state,'abstencion_segura',dest);count['ayuda']+=1;result='abstencion_segura'
            o.state='fallo';failed[o.id]=result
    else:raise RuntimeError('No converge el flujo')
    done=sum(o.state=='guardado' and o.final_loc==h.locations[o.tipo] and not o.wet for o in items)
    row={'escena':scenario,'casa':h.id,'variante':variant,'modo':mode,'objetos':len(items),'guardados_correctamente':done,'no_completados':len(items)-done,'acciones_ok':count['acciones_ok'],'acciones_erroneas':count['erroneas'],'ciclos':count['ciclos'],'caidas':count['caidas'],'roturas':count['roturas'],'deslizamientos_detectados':count['deslizamientos'],'alertas_presion':count['alertas'],'correcciones':count['correcciones'],'pedidos_ayuda':count['ayuda']}
    return (row,log,model) if return_model else (row,log)

# Held-out kitchens: 10 scenes each, 12 objects; 4 of 40 scenes stress the wet glass.
for h in testhomes:
    for rep in range(10):
        scene=f'{h.id}_{rep+1:02d}'
        orig=objects(12,scene,hard=rep==9)
        for variant in ('fuerza_fija','aprendido_sin_feedback','aprendido_retroalimentado'):
            row,log=evaluate(learned,scene,h,copy.deepcopy(orig),variant);scene_rows.append(row);all_log.extend(log)
# Diagnostic: novel location not demonstrated, explicit uncertainty.
h=make_home('N5_mapa_desconocido',False,False,False,['alacena_x','vitrina_x','cajon_x','armario_x'])
diag_model=copy.deepcopy(learned)
for k,loc in h.locations.items():
    if k!='vaso':diag_model.memory[(h.id,k)]=loc
rr,ll=evaluate(diag_model,'diagnostico_mapa',h,objects(4,'diag'), 'aprendido_retroalimentado')
scene_rows.append(rr);all_log.extend(ll)
# A clean learner with no action demos cannot execute a route; this is reported separately.
assert len(learned.policy)>0 and len(Learner().policy)==0

def save(name,rows):
    if not rows:return
    with (D/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
# Repetición de la misma escena y cambio de fricción. Se conserva la memoria
# de objeto-identidad/estado húmedo. La realimentación permanece activada.
repeats=[];repeat_log=[]
for h in testhomes:
    orig=objects(12,'rep_'+h.id)
    row,log,m=evaluate(learned,'memoria_'+h.id+'_1',h,copy.deepcopy(orig),'aprendido_retroalimentado',True)
    repeats.append({'fase':'primera','recuerdos_objeto':len(m.object_memory),**row});repeat_log.extend(log)
    row2,log2,m2=evaluate(m,'memoria_'+h.id+'_2',h,copy.deepcopy(orig),'aprendido_retroalimentado',True)
    repeats.append({'fase':'repeticion','recuerdos_objeto':len(m2.object_memory),**row2});repeat_log.extend(log2)
    changed=copy.deepcopy(orig)
    for o in changed:o.mu*=.82;o.challenge='friccion_reducida_18pct'
    row3,log3,m3=evaluate(m2,'memoria_'+h.id+'_3',h,changed,'aprendido_retroalimentado',True)
    repeats.append({'fase':'cambio_friccion','recuerdos_objeto':len(m3.object_memory),**row3});repeat_log.extend(log3)
save('Memoria_repeticion',repeats);save('Memoria_acciones',repeat_log)
(D/'Memoria_ejemplo.json').write_text(json.dumps({
'action_map': [{'modo':k[0],'estado':k[1],'acciones_observadas':dict(v)} for k,v in m3.policy.items()],
'storage_map': [{'casa':k[0],'tipo':k[1],'destino':v} for k,v in m3.memory.items()],
'object_force_memory': [{'objeto':k[0],'humedo':k[1],'fuerza_N_modelo':v} for k,v in m3.object_memory.items()],
'nota':'Memoria serializada para reproducibilidad del emulador, no capacidad física de memoria cerebral.'
},ensure_ascii=False,indent=2),encoding='utf-8')
save('Demostraciones',observations);save('Observacion_modos',modes);save('Observacion_ubicaciones',placements)
save('Escenas',scene_rows);save('Acciones',all_log)
for variant in ('fuerza_fija','aprendido_sin_feedback','aprendido_retroalimentado'):
    for mode in ('manual','automatico','total'):
        a=[r for r in scene_rows if r['escena']!='diagnostico_mapa' and r['variante']==variant and (r['modo']==mode or mode=='total')]
        s={k:sum(r[k] for r in a) for k in ('objetos','guardados_correctamente','no_completados','acciones_ok','acciones_erroneas','ciclos','caidas','roturas','deslizamientos_detectados','alertas_presion','correcciones','pedidos_ayuda')}
        summaries.append({'variante':variant,'modo':mode,'escenas':len(a),**s,'exito_pct':100*s['guardados_correctamente']/s['objetos']})
save('Resumen',summaries)
grows=[]
for (ty,wet),f in sorted(learned.forces.items()):
    grip=learned.grip[(ty,wet)].most_common(1)[0][0]
    grows.append({'tipo':ty,'humedo':wet,'observaciones':len(f),'agarre_aprendido':grip,'mediana_N_por_kg':statistics.median(f),'rango_min':min(f),'rango_max':max(f)})
save('Agarres_aprendidos',grows)
save('Politica',[{'modo':k[0],'estado':k[1],'accion_aprendida':v.most_common(1)[0][0],'observaciones':sum(v.values())} for k,v in sorted(learned.policy.items())])
# Exact inherited architecture allocations; no per-neuron computational claim.
pops=[30_000_000_000,23_000_000_000,16_000_000_000,16_000_000_000,990_000_000,10_000_000]
roles=['filtrado sensorial y comando','distribucion sensorial','derivacion a sectores','comprension y calculo','analisis y aprendizaje','respuesta y accion']
alloc=[{'piso':i+1,'K':max(1,i-1),'neuronas':n,'activas':3*n//4,'reserva_memoria':n//4,'grupos_10':n//10,'funcion':roles[i]} for i,n in enumerate(pops)]
assert sum(r['neuronas'] for r in alloc)==86_000_000_000 and sum(r['activas'] for r in alloc)==64_500_000_000
save('Asignacion_neuronal',alloc)
sectors=[]
for i,n in enumerate(pops):
    q,r=divmod(n//40,6)
    for j in range(6):
        s=40*(q+(j<r))
        sectors.append({'piso':i+1,'K':max(1,i-1),'hemisferio':'I' if j<3 else 'D','sector':j%3+1,'neuronas':s,'grupos_10':s//10,'activas':3*s//4,'reserva_memoria':s//4})
assert sum(s['neuronas'] for s in sectors)==86_000_000_000 and len(sectors)==36
save('Sectores',sectors)
meta={'seed':SEED,'demostraciones':len(observations),'demostraciones_objetos':sum(e['tipo']!='lote' for e in observations),'casas_entrenamiento':len(trainhomes),'casas_prueba':len(testhomes),'objetos_entrenamiento':len(set(e['objeto'] for e in observations if e['tipo']!='lote')),'estados_aprendidos':len(learned.policy),'contextos_agarre':len(learned.grip),'mapa_ubicaciones':len(learned.memory),'entradas_fuerza':sum(map(len,learned.forces.values())),'diagnostico':rr,'advertencia':'Todas las observaciones y sensores son sintéticos. Se modelan objetos y reglas; no se simulan neuronas físicas, imagen real, temperatura ni fuerza real.'}
(D/'Metadatos.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2),encoding='utf-8')
for r in summaries:
    if r['modo']=='total':print(r)
print('DIAGNOSTICO',rr);print('META',meta)
