# -*- coding: utf-8 -*-
"""Ruido: cifras redondeadas a mano en la prosa (2,72 / 2,7 dB / ±0,62) con el entorno de Colab. 15-12-2026. Idempotente."""
import json,glob
R="/home/claude/noticias-web/";PID="ruido-perfil-aerodinamico"
A=json.load(open(R+"ayuda.json",encoding="utf-8"))
CAM=[("pasa de 1,81 a 2,72 dB y la variación entre trozos se cuadruplica (±0,62)","pasa de 1,81 a 2,79 dB y la variación entre trozos se multiplica por más de tres (±0,47)"),
     ("2,72 dB.","2,79 dB."),("Unos 2,7 dB, con margen","Unos 2,8 dB, con margen"),
     ("unos 2,7 dB","unos 2,8 dB"),("Unos 2,7 dB (validación por configuración)","Unos 2,8 dB (validación por configuración)")]
def w(x):
    if isinstance(x,str):
        for a,b in CAM: x=x.replace(a,b)
        return x
    if isinstance(x,list): return [w(i) for i in x]
    if isinstance(x,dict): return {k:(v if k=="svg" else w(v)) for k,v in x.items()}
    return x
A[PID]=w(A[PID])
json.dump(A,open(R+"ayuda.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
for f in (R+PID+".ipynb",R+"p3/informe10_txt.py"):
    s=open(f,encoding="utf-8").read();t=s.replace("por configuración el error sube a unos 2,7 dB","por configuración el error sube a unos 2,8 dB")
    if t!=s: open(f,"w",encoding="utf-8").write(t); print("corregido",f.split("/")[-1])
F=json.load(open(R+"feeds.json",encoding="utf-8"))
for p in F["proyectos"]:
    if p["id"]==PID:
        for k,v in list(p.items()):
            if isinstance(v,str): p[k]=v.replace("unos 2,7 dB","unos 2,8 dB").replace("2,72 dB","2,79 dB")
json.dump(F,open(R+"feeds.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print("hecho")
