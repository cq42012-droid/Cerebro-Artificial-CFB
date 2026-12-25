"""16 A-9. Agua idealizada. Python 3, sin dependencias. Cargas ilustrativas."""
from pathlib import Path
import csv
cp=4180 # J/(kg K), densidad aproximada 1 kg/L
G=.6*1.18*1000*(25*.5/60000) # W/K, modelo de aire 16 A-8
with Path(__file__).with_name('Balance.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['carga_W','agua_entrada_C','agua_retorno_C','L_min','aire_C','pulmon_W','resto_por_disipar_W','reserva_L','s_para_subir_2K_sin_piel'])
 for q in [10,50,100]:
  for t in [27,32,35,40]:
   for L in [.5,1]:
    lung=max(0,G*(35-t)) # derivar aire caliente si no puede enfriar
    net=q-lung
    w.writerow([q,33,35,60*q/(2*cp),t,lung,net,L,L*cp*2/net])
print('Reserva sin salida de calor (s)',.5*cp*2/50)
