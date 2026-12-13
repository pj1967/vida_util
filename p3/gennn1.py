# -*- coding: utf-8 -*-
"""Guía de 10 pasos de mlp-potencia-central -> ayuda.json (+ feeds.json)"""
import json, sys
sys.path.insert(0,"/home/claude/noticias-web/p3")
import mknn1
RAIZ="/home/claude/noticias-web"; PID="mlp-potencia-central"
COLAB=f"https://colab.research.google.com/github/pj1967/vida_util/blob/main/{PID}.ipynb"
S=json.load(open(f"{RAIZ}/p3/salidas_nn1.json",encoding="utf-8"))["salidas"]; C=mknn1.CODE
def cards(*it): return {"t":"cards","items":[{"t":a,"x":b} for a,b in it]}
def etq(k,t,x): return {"t":"etq","k":k,"titulo":t,"x":x}
def tabla(cab,filas,pie=None,nota=None): return {"t":"tabla","cab":cab,"filas":filas,"pie":pie,"nota":nota}
def p(x): return {"t":"p","x":x}
def sec(x): return {"t":"sec","x":x}
def salida(k): return {"t":"salida","x":S[k].strip("\n")}
def leer(ver,leer_,dice,ojo=None):
    d={"t":"leer","ver":ver,"leer":leer_,"dice":dice}
    if ojo: d["ojo"]=ojo
    return d
def esperado(*it): return {"t":"esperado","items":[list(i) for i in it]}
def lineas(*f): return {"t":"lineas","filas":[list(i) for i in f]}
def codigo(k): return {"t":"code","titulo":"Código Python","x":C[k]}
def img(a,x): return {"t":"img","archivo":a,"x":x}
def colab(hasta): return {"t":"colab","url":COLAB,"pasos":[
 "Abre el cuaderno con el botón. Si Colab te lo pide, pulsa «Abrir» y accede con tu cuenta de Google (es gratis).",
 f"Ejecuta las celdas de arriba abajo con ▶ (o Mayús + Intro): primero la de «Preparación» y después las de cada paso hasta el paso {hasta}. Las redes tardan: cada entrenamiento puede llevar de medio minuto a un par de minutos.",
 "Compara lo que sale con el resultado de abajo. Una red empieza con pesos al azar, así que las cifras de los pasos 6 a 10 cambian un poco entre ejecuciones: en «Comprueba tu resultado» se dan rangos medidos con 6 ejecuciones, no valores exactos."]}
def paso(titulo,fuente,intro,expl,key,lin,hasta,res,esp,test):
    return {"titulo":titulo,"fuente":fuente,"intro":intro,"secciones":[
      {"icono":"📖","titulo":"Explicación","sub":"qué hacemos y por qué","c":"#38bdf8","bloques":expl},
      {"icono":"💻","titulo":"Código","sub":"cada línea comentada","c":"#a78bfa","bloques":[codigo(key),lineas(*lin)]},
      {"icono":"▶","titulo":"Ejecutar","sub":"en Google Colab","c":"#fbbf24","bloques":[colab(hasta)]},
      {"icono":"📊","titulo":"Resultado","sub":"lo que sale y cómo se lee","c":"#4ade80","bloques":res},
      {"icono":"✅","titulo":"Comprueba tu resultado","sub":"lo que debería salirte","c":"#4ade80","bloques":[esperado(*esp)]}],
      "test":{"aprobado":70,"cuantas":10,"preguntas":test}}
def q(p_,ok,mal,exp): return {"q":p_,"ok":ok,"mal":mal,"exp":exp}
FUENTE="Cuaderno de Colab · Red neuronal para la potencia de la central (UCI nº 294, Combined Cycle Power Plant)"
P={}
exec(open(RAIZ+"/p3/gennn1_pasos.py",encoding="utf-8").read())
if __name__=="__main__":
    a=json.load(open(RAIZ+"/ayuda.json",encoding="utf-8")); a[PID]=P
    json.dump(a,open(RAIZ+"/ayuda.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
    print({k:len(v["test"]["preguntas"]) for k,v in P.items()})
