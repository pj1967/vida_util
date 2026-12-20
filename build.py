#!/usr/bin/env python3
"""
Mente Máquina — generador de la web.

Cada vez que se ejecuta:
  1. Lee los feeds RSS de feeds.json y se queda solo con lo relevante
     (inteligencia artificial, robótica, automatización) según las listas de palabras.
  2. Clasifica cada noticia por tema y la guarda en data/articulos.json (sin duplicados).
  3. Lee los resúmenes semanales de data/resumenes/*.json (si los hay).
  4. Regenera la web completa en docs/.

Solo se guardan título, fuente, fecha y enlace a la noticia original.
Uso:  python build.py                  (descarga + genera)
      python build.py --sin-descarga   (solo regenera la web con lo ya guardado)
"""
import argparse
import hashlib
import html
import json
import math
import os
import unicodedata
import re
import shutil
import socket
import sys
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import quote

try:
    from zoneinfo import ZoneInfo
    ZONA = ZoneInfo("Europe/Madrid")
except Exception:  # pragma: no cover
    ZONA = timezone.utc

RAIZ = Path(__file__).resolve().parent
USER_AGENT = "MenteMaquina/1.0 (+lector RSS personal)"
MAX_POR_FEED_DEFECTO = 10
RESUMEN_MAX = 500  # caracteres del extracto del feed, solo para decidir relevancia y tema

MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
         "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
MESES_CORTOS = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago",
                "sep", "oct", "nov", "dic"]
DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]

COLORES = {
    "ia": "#818cf8",
    "robotica": "#c084fc",
    "programacion": "#4ade80",
    "aeronautica": "#38bdf8",
    "otros": "#fb7185",
}

# ----------------------------------------------------------------- estilo
CSS = """
:root{--fondo:#0b1220;--superficie:#111a2c;--superficie2:#16213a;--linea:#22304a;
 --tinta:#e6edf7;--suave:#9aa8bf;--acento:#38bdf8}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth;background:var(--fondo)}
body{margin:0;background:var(--fondo);color:var(--tinta);
 font:16px/1.55 Inter,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
a{color:var(--acento);text-decoration:none}
a:hover{text-decoration:underline}
.contenedor{max-width:1080px;margin:0 auto;padding:0 18px}
header.sitio{padding:30px 0 22px;
 background:radial-gradient(900px 320px at 12% -30%,rgba(56,189,248,.20),transparent 65%),
            radial-gradient(700px 260px at 90% -40%,rgba(129,140,248,.16),transparent 65%)}
.hero{display:flex;align-items:center;gap:18px}
.logo{flex:none;display:block;line-height:0;transition:transform .2s ease}
.logo:hover{transform:translateY(-2px) scale(1.04)}
.logo svg{width:150px;height:auto;overflow:visible}
.hero h1{margin:0;font-size:2.4rem;line-height:1.05;font-weight:800;letter-spacing:-.025em}
.hero h1 a{color:var(--tinta);text-decoration:none}
.hero h1 span{color:var(--acento)}
.lema{margin:6px 0 0;font-size:1.15rem;font-weight:700;display:inline-block;
 background:linear-gradient(90deg,#38bdf8,#818cf8);-webkit-background-clip:text;background-clip:text;color:transparent}
.subtitulo{margin:2px 0 0;color:var(--suave);font-size:.98rem}
.autor{margin:8px 0 0;color:var(--suave);font-size:.9rem}
.autor b,.pie .nombre{color:#f5c451;font-weight:700;letter-spacing:.01em}
.barra{position:sticky;top:0;z-index:50;background:rgba(11,18,32,.92);
 -webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);border-top:1px solid var(--linea);border-bottom:1px solid var(--linea)}
nav.menu{display:flex;flex-wrap:wrap;gap:8px;align-items:center;padding:10px 0}
nav.menu>a,.desplegable summary{display:inline-block;white-space:nowrap;padding:6px 14px;border:1px solid var(--linea);
 border-radius:999px;color:var(--tinta);font-size:.9rem;background:var(--superficie);cursor:pointer;list-style:none}
nav.menu>a:hover,.desplegable summary:hover{border-color:var(--acento);text-decoration:none}
nav.menu>a.activo,.desplegable.activo summary{background:rgba(56,189,248,.14);border-color:var(--acento);
 color:var(--acento);font-weight:600}
.desplegable{position:relative}
.desplegable .sep{display:block;height:1px;background:var(--linea);margin:6px 8px}
.desplegable summary::-webkit-details-marker{display:none}
.desplegable summary::after{content:" \\25BE";font-size:.8em}
.panel{position:absolute;top:calc(100% + 8px);left:0;min-width:260px;display:flex;flex-direction:column;
 background:var(--superficie);border:1px solid var(--linea);border-radius:12px;padding:8px;
 box-shadow:0 14px 34px rgba(0,0,0,.55);z-index:60}
.panel a{display:flex;align-items:center;gap:10px;padding:9px 10px;border-radius:8px;color:var(--tinta)}
.panel a:hover{background:var(--superficie2);text-decoration:none}
main{padding:8px 0 48px}
.intro{margin:26px 0 16px;font-size:1.4rem;font-weight:700;letter-spacing:-.01em}
.intro small{display:block;margin-top:3px;font-size:.88rem;font-weight:400;color:var(--suave)}
.rejilla{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:18px}
.tema-card{position:relative;display:flex;flex-direction:column;gap:12px;background:var(--superficie);
 border:1px solid var(--linea);border-top:3px solid var(--c,var(--acento));border-radius:14px;
 padding:16px 18px 14px;transition:transform .15s ease,border-color .15s ease,box-shadow .15s ease}
.tema-card:hover{transform:translateY(-2px);border-color:var(--c,var(--acento));box-shadow:0 10px 28px rgba(0,0,0,.45)}
.enlace-tema{position:absolute;inset:0;z-index:1;border-radius:14px}
.tema-card header{display:flex;align-items:center;gap:10px}
.punto{display:inline-block;flex:none;width:10px;height:10px;border-radius:50%;background:var(--c,var(--acento));
 box-shadow:0 0 10px var(--c,var(--acento))}
.tema-card h2{margin:0;padding:0;border:0;flex:1;font-size:1.1rem;font-weight:700;color:var(--c,var(--acento))}
.cuenta{font-size:.78rem;color:var(--suave);white-space:nowrap}
.resumen{margin:0;color:var(--tinta);font-size:.96rem;line-height:1.62}
.nota{margin:0;color:var(--suave);font-size:.82rem;font-style:italic}
.fuentes{display:flex;flex-wrap:wrap;gap:6px;align-items:center;font-size:.78rem;color:var(--suave)}
.fuentes a{position:relative;z-index:2;padding:2px 10px;border:1px solid var(--linea);border-radius:999px;
 color:var(--tinta);background:var(--superficie2)}
.fuentes a:hover{border-color:var(--c,var(--acento));text-decoration:none}
.mas{margin-top:auto;padding-top:2px;font-size:.85rem;font-weight:600;color:var(--c,var(--acento))}
.tema-card li.item a{position:relative;z-index:2}
h2{font-size:1.25rem;line-height:1.3;font-weight:700;margin:30px 0 10px;padding-left:12px;
 border-left:4px solid var(--c,var(--acento))}
h2 small{font-size:.85rem;font-weight:400;color:var(--suave);margin-left:6px}
h3{font-size:1rem;margin:20px 0 4px;color:var(--suave);font-weight:600}
h3.semana{font-size:1.1rem;color:var(--tinta);margin:30px 0 10px;padding-top:14px;border-top:1px solid var(--linea)}
h4{margin:0 0 6px;font-size:1rem;color:var(--c,var(--acento))}
.desc{margin:0 0 6px;color:var(--suave)}
.bloque-resumen{background:var(--superficie);border:1px solid var(--linea);border-left:4px solid var(--c,var(--acento));
 border-radius:12px;padding:14px 16px;margin:12px 0}
.bloque-resumen p{margin:0 0 10px;line-height:1.62}
ul.lista{list-style:none;margin:0;padding:0}
li.item{padding:10px 0;border-bottom:1px solid var(--linea)}
li.item:last-child{border-bottom:0}
li.item a.titular{font-weight:600;color:var(--tinta);line-height:1.35}
li.item a.titular:hover{color:var(--acento)}
.meta{display:block;font-size:.8rem;color:var(--suave);margin-top:3px}
.nuevo{display:inline-block;margin-left:6px;padding:0 7px;border:1px solid var(--c,var(--acento));
 border-radius:8px;font-size:.68rem;color:var(--c,var(--acento));font-weight:600}
.etiqueta{color:var(--c,var(--acento));font-weight:600}
ul.flujo li.item{background:var(--superficie);border:1px solid var(--linea);border-left:3px solid var(--c,var(--acento));
 border-radius:10px;padding:11px 14px;margin:8px 0;transition:border-color .15s ease}
ul.flujo li.item:hover{border-color:var(--c,var(--acento))}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 8px}
.chip-tema{font:inherit;font-size:.88rem;cursor:pointer;padding:6px 14px;border-radius:999px;
 border:1px solid var(--linea);background:var(--superficie);color:var(--tinta)}
.chip-tema:hover{border-color:var(--c,var(--acento))}
.chip-tema.activo{background:rgba(56,189,248,.14);border-color:var(--c,var(--acento));
 color:var(--c,var(--acento));font-weight:600}
.boton-mas{display:block;margin:18px auto 0;padding:10px 22px;font:inherit;font-weight:600;color:var(--acento);
 background:var(--superficie);border:1px solid var(--acento);border-radius:999px;cursor:pointer}
.boton-mas:hover{background:rgba(56,189,248,.12)}
.buscador{margin:16px 0 0}
.buscador input{width:100%;padding:11px 14px;font-size:1rem;color:var(--tinta);background:var(--superficie);
 border:1px solid var(--linea);border-radius:10px}
.buscador input::placeholder{color:var(--suave)}
.buscador input:focus{outline:2px solid rgba(56,189,248,.45);border-color:var(--acento)}
.tarjetas{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px;margin:14px 0}
.proyecto{display:flex;flex-direction:column;gap:8px;background:var(--superficie);border:1px solid var(--linea);
 border-radius:14px;padding:16px 18px}
.proyecto h3{margin:0;color:var(--tinta);font-size:1.05rem}
.proyecto p{margin:0;color:var(--suave);font-size:.93rem}
.proyecto a.ir{margin-top:auto;font-weight:600}
.estado{align-self:flex-start;font-size:.72rem;font-weight:700;padding:2px 10px;border-radius:999px;
 border:1px solid var(--acento);color:var(--acento)}
.estado.idea{border-color:var(--suave);color:var(--suave)}
.estado.curso{border-color:#fbbf24;color:#fbbf24}
.estado.publicado{border-color:#4ade80;color:#4ade80}
.fichas{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:10px;margin:12px 0}
.ficha{display:block;padding:12px 14px;border:1px solid var(--linea);border-left:4px solid var(--c,var(--acento));
 border-radius:10px;background:var(--superficie);color:var(--tinta)}
.ficha:hover{border-color:var(--c,var(--acento));text-decoration:none}
.ficha b{display:block}
.ficha span{color:var(--suave);font-size:.85rem}
.vacio{color:var(--suave);font-style:italic}
main p{max-width:70ch}
.bloque-resumen p,.resumen{max-width:none}
footer.pie{border-top:1px solid var(--linea);padding:18px 0 36px;color:var(--suave);font-size:.82rem}
.oculto{display:none!important}
.etiquetas{display:flex;flex-wrap:wrap;gap:6px}
.tag{font-size:.74rem;padding:2px 10px;border-radius:999px;border:1px solid var(--linea);color:var(--suave);background:var(--superficie2)}
.tag.nivel-basico{color:#4ade80;border-color:#2c6b46}
.tag.nivel-medio{color:#fbbf24;border-color:#7a5d17}
.tag.nivel-avanzado{color:#fb7185;border-color:#7d2f3d}
.tag.nivel-experto{color:#c084fc;border-color:#6b3d93}
.tag.area{color:var(--acento);border-color:#1d5b78}
.proyecto{border-top:3px solid var(--nv,var(--linea))}
.icono-card{font-size:1.5rem;line-height:1}
.pie-card{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-top:auto;padding-top:6px;border-top:1px dashed var(--linea)}
.pie-card a.ir{margin-top:0}
.dif{font-size:.74rem;font-weight:700;padding:2px 10px;border-radius:999px;border:1px solid;background:var(--superficie2)}
.leyenda-dif{font-size:.85rem;color:var(--suave);margin:4px 0 10px}
.tiempo{font-size:.8rem;font-weight:700;color:var(--nv,#38bdf8);background:var(--superficie2);border:1px solid var(--linea);border-radius:999px;padding:3px 10px;white-space:nowrap}
.intro-bloque{font-size:1.02rem;color:var(--tinta);margin:6px 0 14px;max-width:760px}

/* === REVISTA === */
.mision{font-size:1.15rem;line-height:1.45;margin:8px 0 14px;padding:14px 18px;border-left:4px solid #4ade80;background:var(--superficie);border-radius:0 14px 14px 0}
.revista{display:grid;grid-template-columns:1.5fr 1fr;gap:16px;margin:14px 0;align-items:start}
.rev-c{padding:16px 18px;border-radius:16px;border:1px solid var(--linea);background:var(--superficie)}
.rev-c .etq{font-size:.72rem;letter-spacing:.1em;text-transform:uppercase;color:#fbbf24;font-weight:700}
.rev-c h3{margin:.3em 0 .4em;font-size:1.25rem}
.rev-c ul{margin:.3em 0;padding-left:1.1em}
.rev-c li{margin:.3em 0}
.rev-c .peq{font-size:.85rem;color:var(--suave)}
.rev-c a.lnk{font-weight:700}
.rev-col{display:grid;gap:16px}
.tend-mini li{display:flex;justify-content:space-between;gap:8px;list-style:none}
.tend-mini ul{padding:0}
.flecha-s{color:#4ade80}.flecha-b{color:#fb7185}.flecha-i{color:var(--suave)}
.sectores{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px;margin:12px 0}
.sector{display:block;padding:14px;border-radius:14px;border:1px solid var(--linea);background:var(--superficie);border-top:3px solid var(--c)}
.sector.principal{border-color:var(--c);box-shadow:0 0 0 1px var(--c) inset;background:radial-gradient(400px 160px at 0% 0%,rgba(56,189,248,.16),transparent 70%),var(--superficie)}
.sector i{font-style:normal;font-size:1.6rem}
.sector h3{margin:.2em 0;font-size:1.05rem}
.sector p{margin:0 0 6px;font-size:.88rem;color:var(--suave)}
.sector small{font-size:.78rem;color:var(--c);font-weight:700}
.barra-t{display:grid;grid-template-columns:200px 1fr 70px;gap:8px;align-items:center;margin:5px 0;font-size:.9rem}
.barra-t div.b{height:12px;border-radius:99px;background:var(--superficie2);overflow:hidden}
.barra-t div.b span{display:block;height:100%;border-radius:99px;background:linear-gradient(90deg,#38bdf8,#a78bfa)}
@media(max-width:760px){.revista{grid-template-columns:1fr}.barra-t{grid-template-columns:110px 1fr 56px}}
.stats-cab{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0 0;font-size:.82rem}
.stats-cab span{padding:3px 12px;border-radius:99px;border:1px solid var(--linea);background:var(--superficie2);color:var(--suave)}
.stats-cab b{color:#4ade80}
.esperado-g{margin:14px 0;padding:18px;border-radius:18px;border:1px solid #4ade8066;background:radial-gradient(500px 220px at 100% 0%,rgba(74,222,128,.12),transparent 70%),var(--superficie)}
.esperado-g h2{margin:0 0 4px}
.esperado-g svg{width:100%;height:auto;border-radius:12px;background:#0a1626;border:1px solid var(--linea);margin-top:8px}
.grafs-res{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px;margin:16px 0}
.grafs-res figure{margin:0;padding:14px;border-radius:16px;background:var(--superficie);border:1px solid var(--linea)}
.grafs-res h4{margin:0 0 6px;color:#4ade80}
.grafs-res img{width:100%;height:auto;border-radius:10px;background:#fff}
.fig-cuaderno{margin:10px 0;padding:12px;border-radius:16px;background:var(--superficie);border:1px solid var(--linea)}
.fig-cuaderno img{width:100%;height:auto;border-radius:10px;background:#fff;display:block}
.fig-cuaderno figcaption{margin-top:6px;font-size:.85rem;color:var(--suave)}
.sec-g{margin:18px 0 0;font-size:1.05rem;color:#4ade80}
.grafs-res svg{width:100%;height:auto;border-radius:10px;background:#0a1626;border:1px solid var(--linea)}
.grafs-res figcaption{margin-top:8px;font-size:.88rem;color:var(--suave)}
.kg{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin-top:12px}
.kg div{padding:10px 12px;border-radius:12px;background:var(--superficie2);text-align:center}
.kg small{display:block;color:var(--suave);font-size:.72rem;text-transform:uppercase;letter-spacing:.08em}
.kg strong{font:800 1.3rem ui-monospace,monospace}
.concl{margin-top:12px;padding:12px 16px;border-radius:12px;border-left:4px solid #4ade80;background:rgba(74,222,128,.09)}
.sub-sm{color:var(--suave);font-size:.8rem}
.idx-sm{margin-top:.4rem;font-size:.85rem}
.idx-sm summary{cursor:pointer;color:#38bdf8}
.idx-lista{list-style:none;margin:.4rem 0 .2rem .2rem;padding:0;columns:2;column-gap:1.5rem}
.idx-lista li{break-inside:avoid;margin:.15rem 0}
.idx-lista .pg{color:var(--suave);font-size:.75rem;white-space:nowrap}
@media(max-width:700px){.idx-lista{columns:1}}
.btn-descarga{display:inline-block;padding:10px 18px;border-radius:999px;background:#4ade80;color:#04121f!important;font-weight:800;margin-right:12px}
.botones-pdf{margin:12px 0}
.btn-ayuda{display:flex;align-items:center;gap:12px;flex-wrap:wrap;background:var(--superficie);border:1px solid #4ade80;border-radius:14px;padding:12px 16px;margin:12px 0}
.btn-ayuda b{display:block}
.btn-ayuda a{margin-left:auto;font-weight:700;border:1px solid #4ade80;border-radius:999px;padding:6px 14px;white-space:nowrap}
.proyecto{position:relative;transition:transform .15s ease,border-color .15s ease,box-shadow .15s ease}
.proyecto:hover{transform:translateY(-2px);border-color:var(--acento);box-shadow:0 10px 28px rgba(0,0,0,.45)}
.proyecto a.ir::after{content:"";position:absolute;inset:0;border-radius:14px}
.destacado h2{margin-top:26px}
.bloque-proy{margin:22px 0 8px;padding:16px 16px 6px;background:rgba(255,255,255,.015);border:1px solid var(--linea);
 border-top:3px solid var(--c);border-radius:14px}
.bloque-proy>h3{display:flex;flex-wrap:wrap;align-items:baseline;gap:10px;margin:0 0 4px;font-size:1.2rem;color:var(--c)}
.bloque-proy>h3 small{font-weight:400;color:var(--suave);font-size:.85rem}
.subcols{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin:10px 0}
.sub{display:flex;flex-direction:column;gap:12px}
.sub h4{margin:0;padding-bottom:4px;border-bottom:1px solid var(--linea);color:var(--suave);font-size:.82rem;
 text-transform:uppercase;letter-spacing:.06em}
.bloque-proy .tarjetas{margin:10px 0}
.cats{display:grid;grid-template-columns:repeat(auto-fit,minmax(225px,1fr));gap:18px;margin:14px 0}
.cats .tema-card{padding:20px 20px 16px;gap:10px}
.cats .tema-card h2{font-size:1.3rem}
.mini{margin:0;padding-left:18px;color:var(--suave);font-size:.88rem}
.mini li{margin:2px 0}
.ayuda{margin:8px 0 2px!important;padding:8px 12px;border-left:3px solid #38bdf8;background:rgba(56,189,248,.06);
 border-radius:0 8px 8px 0;font-size:.88rem!important;max-width:none}
.ayuda b{color:#38bdf8}
.ayuda a{white-space:normal}
.ayuda .sep{color:var(--suave);margin:0 6px}
.tabla-libro{width:100%;border-collapse:collapse;margin:10px 0;font-size:.92rem}
.tabla-libro th,.tabla-libro td{text-align:left;padding:8px 10px;border-bottom:1px solid var(--linea)}
.tabla-libro th{color:var(--suave);font-weight:600;font-size:.82rem}
.visor{width:min(1000px,96vw);height:92vh;max-width:none;padding:0;border:1px solid var(--linea);border-radius:12px;
 background:var(--superficie);color:var(--tinta);overflow:hidden}
.visor[open]{display:flex;flex-direction:column}
.visor::backdrop{background:rgba(0,0,0,.7)}
.visor-barra{display:flex;align-items:center;gap:14px;padding:10px 14px;border-bottom:1px solid var(--linea);font-size:.9rem}
.visor-titulo{flex:1;font-weight:600;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.visor-cerrar{font:inherit;cursor:pointer;padding:5px 12px;border-radius:8px;border:1px solid var(--linea);background:var(--superficie2);color:var(--tinta)}
.visor-marco{flex:1;min-height:0}
.visor-marco iframe{width:100%;height:100%;border:0;background:#fff}
.nivel-bloque{margin:18px 0 6px}
.nivel-bloque h3{display:flex;align-items:baseline;gap:10px;margin:18px 0 2px;font-size:1.05rem;color:var(--c)}
.nivel-bloque h3 small{font-weight:400;color:var(--suave);font-size:.84rem}
.compacta p{display:none}
.compacta{padding:13px 16px}
.num{font-size:.72rem;font-weight:700;color:var(--suave)}
.cabecera-card{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
.esquema{margin:8px 0 8px 20px;padding:0}
.esquema li{margin:4px 0}
.nota-dato{color:#fbbf24;font-size:.82rem}
.ver-todos{display:inline-block;margin:2px 0 8px;font-weight:600}
.migas{margin:22px 0 0;font-size:.88rem}
.ficha-tec{display:grid;grid-template-columns:170px 1fr;gap:0;margin:12px 0;background:var(--superficie);
 border:1px solid var(--linea);border-radius:12px;overflow:hidden}
.ficha-tec dt,.ficha-tec dd{margin:0;padding:11px 14px;border-bottom:1px solid var(--linea)}
.ficha-tec dt{color:var(--suave);font-size:.85rem;font-weight:600;background:var(--superficie2)}
.ficha-tec dd:last-of-type,.ficha-tec dt:last-of-type{border-bottom:0}
ol.pasos{list-style:none;counter-reset:paso;margin:12px 0;padding:0}
ol.pasos>li{counter-increment:paso;position:relative;margin:12px 0;padding:14px 16px 12px 58px;background:var(--superficie);
 border:1px solid var(--linea);border-radius:12px}
ol.pasos>li::before{content:counter(paso);position:absolute;left:14px;top:14px;width:30px;height:30px;border-radius:50%;
 display:flex;align-items:center;justify-content:center;font-weight:800;color:#06122f;background:linear-gradient(135deg,#9be7ff,#3b82f6)}
ol.pasos h4{margin:0 0 6px;color:var(--tinta);font-size:1.02rem}
ol.pasos p{margin:4px 0;font-size:.93rem;max-width:none}
ol.pasos p b{color:var(--acento)}
.entrega{list-style:none;margin:8px 0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:10px}
.entrega li{padding:10px 14px;border:1px dashed var(--linea);border-radius:10px;background:var(--superficie)}
.entrega li span{display:block;color:var(--suave);font-size:.85rem}
.sobre h3{color:var(--tinta);margin-top:24px}
.sobre ul{padding-left:20px}
.tambien{display:block;font-size:.78rem;color:var(--suave);margin-top:2px}
.tambien a{color:var(--suave);text-decoration:underline}
.chips.tiempo{margin:4px 0 8px}
.chip-tiempo{font:inherit;font-size:.82rem;cursor:pointer;padding:4px 12px;border-radius:999px;border:1px solid var(--linea);background:transparent;color:var(--suave)}
.chip-tiempo.activo{border-color:var(--acento);color:var(--acento);font-weight:600}
@media (max-width:560px){
 .subcols{grid-template-columns:1fr}
 .ficha-tec{grid-template-columns:1fr}.ficha-tec dt{border-bottom:0;padding-bottom:2px}
 .hero{gap:12px}.logo svg{width:60px;height:60px}.hero h1{font-size:1.85rem}
 .rejilla,.tarjetas{grid-template-columns:1fr}
 .panel{min-width:230px}
}

/* === REDISEÑO === */
.hero{display:grid;grid-template-columns:1.1fr 1fr;gap:26px;padding:26px;margin:10px 0 18px;border-radius:18px;border:1px solid var(--linea);
 background:radial-gradient(500px 240px at 0% 0%,rgba(56,189,248,.18),transparent 70%),radial-gradient(400px 240px at 100% 100%,rgba(167,139,250,.16),transparent 70%),var(--superficie)}
.hero h1,.hero h2.hero-t{font-size:1.9rem;line-height:1.15;margin:.2em 0 .3em;border:0;padding:0}
.hero .etq{display:inline-block;font-size:.72rem;letter-spacing:.1em;text-transform:uppercase;color:#38bdf8;font-weight:700}
.hero .sub{color:var(--suave);margin:0 0 6px}
.hero .chips2{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0}
.hero .chip2{padding:3px 11px;border-radius:99px;border:1px solid;font-size:.8rem}
.hero .cta{display:inline-block;margin-top:10px;padding:9px 18px;border-radius:999px;background:#4ade80;color:#04121f;font-weight:800}
.hero .flujo-h svg{width:100%;height:auto}
.ap{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin:12px 0}
.ap div{padding:14px 12px;border-radius:14px;background:var(--superficie);border:1px solid var(--linea);text-align:center;font-size:.88rem;position:relative;overflow:hidden}
.ap div::before{content:"";position:absolute;inset:0 0 auto 0;height:3px;background:var(--c)}
.ap i{display:block;font-style:normal;font-size:1.6rem;margin-bottom:4px}
.ap-t{margin:16px 0 0;font-size:1.05rem;color:#4ade80}
.red{padding:16px;margin:12px 0;border-radius:16px;border:1px solid var(--linea);background:var(--superficie)}
.red svg{width:100%;height:auto;display:block}
.red p{margin:6px 0 0;font-size:.86rem;color:var(--suave)}
.red a{cursor:pointer}
.gauge-b{max-width:230px;margin:12px auto;padding:14px;border-radius:16px;background:var(--superficie);border:1px solid var(--linea);text-align:center}
.gauge-b svg{width:100%;height:auto}
.gauge-b small{color:var(--suave);font-size:.85rem}
@media(max-width:760px){.hero{grid-template-columns:1fr}}
.aprenderas{margin:14px 0;padding:16px 20px;border:1px solid #4ade8055;border-left:4px solid #4ade80;border-radius:10px;
 background:rgba(74,222,128,.06)}
.aprenderas h3{margin:0 0 8px;font-size:1.05rem;color:#4ade80}
.aprenderas ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:4px 22px}
.aprenderas li{padding-left:24px;position:relative;font-size:.95rem}
.aprenderas li::before{content:"✓";position:absolute;left:0;color:#4ade80;font-weight:700}
.prog{display:flex;align-items:center;gap:10px;margin:8px 0 12px;font-size:.9rem;color:var(--suave)}
.prog-barra{flex:0 1 220px;height:8px;border-radius:99px;background:var(--linea);overflow:hidden}
.prog-barra i{display:block;height:100%;width:0;background:#4ade80;transition:width .3s}
.hecho-marca{display:none;margin-left:8px;padding:1px 9px;border-radius:99px;font-size:.78rem;font-weight:600;
 color:#052e16;background:#4ade80}
li.hecho .hecho-marca{display:inline-block}
.enlace-paso{display:inline-block;margin:8px 0 2px;padding:8px 14px;border-radius:8px;font-weight:600;font-size:.92rem;
 background:rgba(56,189,248,.12);border:1px solid #38bdf866;text-decoration:none}
.enlace-paso:hover{background:rgba(56,189,248,.22)}
.paso-pag h3.sec{margin:26px 0 8px;font-size:1.12rem;color:var(--tinta);border-bottom:1px solid var(--linea);padding-bottom:4px}
.paso-pag h3.sec .pag{float:right;font-size:.78rem;font-weight:400;color:var(--suave)}
.paso-pag p,.paso-pag li{max-width:72ch}
.paso-pag .fuente{color:var(--suave);font-size:.88rem;margin:0 0 6px}
.callout{margin:12px 0;padding:10px 14px;border-radius:8px;border-left:4px solid #38bdf8;background:rgba(56,189,248,.07);max-width:72ch}
.callout b{display:block;margin-bottom:2px;font-size:.78rem;letter-spacing:.06em;text-transform:uppercase;color:#38bdf8}
.callout.atencion{border-color:#fbbf24;background:rgba(251,191,36,.08)}.callout.atencion b{color:#fbbf24}
.callout.nota{border-color:#a78bfa;background:rgba(167,139,250,.08)}.callout.nota b{color:#a78bfa}
.callout.regla{border-color:#4ade80;background:rgba(74,222,128,.08)}.callout.regla b{color:#4ade80}
.tabla-scroll{overflow-x:auto;margin:10px 0}
.tabla-libro td.num,.tabla-libro th.num{text-align:right;font-variant-numeric:tabular-nums}
.tabla-libro tfoot td{font-weight:600;border-top:2px solid var(--linea)}
.tabla-nota{font-size:.88rem;color:var(--suave);margin:2px 0 10px}
p.paper-btn,p.desp-todos{margin:10px 0}p.paper-btn small{color:var(--tenue,#94a3b8);margin-left:8px}
details.desp-diag{margin:14px 0;border:1px solid var(--linea);border-radius:10px;background:var(--superficie);padding:0 14px 6px}
details.desp-diag>summary{cursor:pointer;padding:12px 0;font-weight:700;color:#38bdf8}
details.desp-diag>summary small{font-weight:400;color:var(--tenue,#94a3b8)}
details.codigo{margin:10px 0;border:1px solid var(--linea);border-radius:8px;background:var(--superficie)}
details.codigo summary{cursor:pointer;padding:8px 12px;font-size:.88rem;font-weight:600;color:#38bdf8}
pre.cod{margin:0;padding:12px 14px;overflow-x:auto;font-size:.82rem;line-height:1.5;border-top:1px solid var(--linea);
 font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
pre.salida{margin:0 0 10px;padding:10px 14px;overflow-x:auto;font-size:.82rem;line-height:1.5;border-radius:8px;
 background:#0a1a12;border:1px solid #4ade8044;color:#bbf7d0;font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
.etiqueta-salida{margin:8px 0 2px;font-size:.78rem;letter-spacing:.06em;text-transform:uppercase;color:#4ade80;font-weight:600}
.copiar{float:right;margin:6px 8px;padding:3px 10px;font-size:.78rem;border-radius:6px;border:1px solid var(--linea);
 background:transparent;color:var(--suave);cursor:pointer}
.val-res{margin:8px 0 14px;color:var(--suave)}.val-res b{color:var(--texto,inherit)}.val-tabla{width:100%;border-collapse:collapse;margin:8px 0}.val-tabla td,.val-tabla th{padding:8px 10px;border-bottom:1px solid var(--linea);text-align:left;vertical-align:top;font-size:.94rem}.val-tabla th{font-size:.78rem;text-transform:uppercase;letter-spacing:.06em;color:var(--suave)}.val-e{display:inline-block;padding:2px 9px;border-radius:999px;font-size:.8rem;font-weight:700;white-space:nowrap;border:1px solid currentColor}.val-cumple{color:#4ade80}.val-parcial{color:#fbbf24}.val-pendiente{color:#fb7185}.val-na{color:#94a3b8}@media print{.val-e{color:#000!important}}
figure.fig{margin:14px 0;padding:12px;border:1px solid var(--linea);border-radius:10px;background:var(--superficie);max-width:560px}
figure.fig svg{width:100%;height:auto;display:block}
figure.fig figcaption{font-size:.84rem;color:var(--suave);margin-top:8px}
.caja-paso{margin:26px 0;padding:16px 18px;border:1px solid var(--linea);border-radius:12px;background:var(--superficie)}
.caja-paso h2{margin-top:0}
.pregunta{margin:16px 0;padding:12px 14px;border:1px solid var(--linea);border-radius:10px}
.pregunta p{margin:0 0 8px;font-weight:600;max-width:none}
.pregunta label{display:block;margin:5px 0;padding:6px 10px;border-radius:8px;border:1px solid var(--linea);cursor:pointer;font-size:.95rem}
.pregunta label:hover{border-color:#38bdf8}
.pregunta input{margin-right:8px}
.pregunta.ok label.marcada{border-color:#4ade80;background:rgba(74,222,128,.12)}
.pregunta.mal label.marcada{border-color:#fb7185;background:rgba(251,113,133,.12)}
.pregunta label.correcta{border-color:#4ade80}
.pregunta .exp{margin:8px 0 0;font-size:.88rem;color:var(--suave);font-weight:400}
.resultado{margin:14px 0;padding:12px 16px;border-radius:10px;font-weight:600}
.resultado.bien{background:rgba(74,222,128,.12);border:1px solid #4ade80}
.resultado.regular{background:rgba(251,191,36,.1);border:1px solid #fbbf24}
.boton{display:inline-block;margin:6px 8px 0 0;padding:9px 16px;border-radius:8px;border:1px solid #38bdf8;background:rgba(56,189,248,.14);
 color:var(--tinta);font-weight:600;font-size:.92rem;cursor:pointer}
.boton:hover{background:rgba(56,189,248,.26)}
.boton.verde{border-color:#4ade80;background:rgba(74,222,128,.14)}
.boton:disabled{opacity:.5;cursor:default}
.evid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px;margin:12px 0}
.evid figure{margin:0;padding:10px;border:1px solid var(--linea);border-radius:10px;background:var(--bg)}
.evid img{max-width:100%;height:auto;border-radius:6px;display:block}
.evid figcaption{font-size:.84rem;color:var(--suave);margin-top:6px}
.evid-vacia{padding:12px 14px;border:1px dashed var(--linea);border-radius:10px;font-size:.92rem;color:var(--suave)}
.evid-vacia code,.paso-pag code.nombre{background:rgba(148,163,184,.15);padding:1px 6px;border-radius:5px;font-size:.84rem;word-break:break-all}
.nav-pasos{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;margin:20px 0}
@media print{
 .caja-paso{break-inside:avoid}
 .copiar,.boton,.nav-pasos{display:none!important}
 .fig-svg text{fill:#000!important}.fig-svg line{stroke:#555!important}.fig-svg circle{fill:#999!important;stroke:#000!important}
 details.codigo>summary{display:none}
 details.desp-diag{border:none;padding:0}
 details.desp-diag>summary{color:#000}
 pre.cod,pre.salida{white-space:pre-wrap;border:1px solid #bbb!important}
}
.labr{margin:16px 0;padding:18px;border-radius:16px;border:1px solid #4ade8066;
 background:radial-gradient(520px 220px at 100% 0%,rgba(74,222,128,.11),transparent 70%),var(--superficie)}
.labr h3{margin:0 0 4px;font-size:1.05rem}
.labr .labr-sub{margin:0 0 12px;color:var(--suave);font-size:.9rem;max-width:none}
.labr-cuerpo{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(240px,1fr);gap:18px;align-items:start}
.labr canvas{width:100%;display:block;border-radius:12px;border:1px solid var(--linea);background:#0a1626;touch-action:none}
.labr-ctl label{display:flex;justify-content:space-between;font-size:.9rem;margin-top:10px}
.labr-ctl label b{color:var(--acento);font-family:ui-monospace,Menlo,Consolas,monospace}
.labr-ctl input[type=range]{width:100%;accent-color:#38bdf8}
.labr-ctl .chk{display:flex;gap:8px;align-items:flex-start;margin-top:10px;font-size:.85rem;color:var(--suave)}
.labr-ctl select{margin-top:6px;width:100%;padding:6px 8px;border-radius:8px;background:var(--superficie2);color:var(--tinta);border:1px solid var(--linea)}
.labr-kpis{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:12px}
.labr-kpi{padding:8px 10px;border-radius:10px;background:var(--superficie2);text-align:center}
.labr-kpi small{display:block;color:var(--suave);font-size:.68rem;text-transform:uppercase;letter-spacing:.07em}
.labr-kpi strong{font:800 1.15rem ui-monospace,Menlo,Consolas,monospace}
.labr-eq{margin-top:12px;padding:10px;text-align:center;border-radius:10px;background:#0a1626;border:1px dashed #38bdf866;
 font:700 1rem ui-monospace,Menlo,Consolas,monospace}
.labr-barra{height:8px;border-radius:99px;background:var(--linea);overflow:hidden;margin-top:6px}
.labr-barra i{display:block;height:100%;width:50%;background:#4ade80;transition:width .15s,background .15s}
.labr-msg{margin-top:10px;font-size:.88rem;color:var(--suave);min-height:2.8em}
.labr-falta{padding:14px;border:1px dashed var(--linea);border-radius:10px;color:var(--suave);font-size:.9rem}
@media(max-width:760px){.labr-cuerpo{grid-template-columns:1fr}}
@media print{.labr-ctl{display:none!important}.labr canvas{border:1px solid #888!important}}
.cards4{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px;margin:12px 0}
.cards4>div{padding:12px 14px;border-radius:12px;background:var(--superficie2);border-top:3px solid var(--c);font-size:.92rem}
.cards4 b{display:block;color:var(--c);font-size:.74rem;letter-spacing:.08em;text-transform:uppercase;margin-bottom:3px}
table.lineas td:first-child{font-family:ui-monospace,Menlo,Consolas,monospace;white-space:pre-wrap;color:#7dd3fc;font-size:.84rem;width:44%;vertical-align:top}
.colab{margin:12px 0;padding:14px 16px;border-radius:12px;border:1px solid #fbbf2466;background:rgba(251,191,36,.07)}
.colab ol{margin:8px 0 0;padding-left:20px;font-size:.92rem}
.colab a.boton{text-decoration:none;color:var(--tinta)}
.esperado{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:10px;margin:10px 0}
.esp{padding:10px 12px;border-radius:10px;border:1px solid #4ade8066;background:rgba(74,222,128,.07)}
.esp small{display:block;color:var(--suave);font-size:.72rem;text-transform:uppercase;letter-spacing:.07em}
.esp strong{font:800 1.1rem ui-monospace,Menlo,Consolas,monospace;color:#4ade80}
.res4{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin:12px 0}
.res4>div{padding:14px;border-radius:14px;background:var(--superficie);border:1px solid var(--linea);text-align:center}
.res4 strong{display:block;font:800 1.7rem ui-monospace,Menlo,Consolas,monospace;color:var(--c)}
.res4 small{color:var(--suave);font-size:.8rem}
.sec-paso{margin:30px 0}
.cpp{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin:14px 0 6px}
.cpp div{padding:12px 14px;border-radius:12px;background:var(--superficie2);border-top:3px solid var(--c);font-size:.92rem}
.cpp b{display:block;color:var(--c);font-size:.74rem;letter-spacing:.08em;text-transform:uppercase;margin-bottom:3px}
.kpis-g{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px;margin:14px 0}
.kpi-g{padding:16px 12px;border-radius:14px;background:var(--superficie);border:1px solid var(--linea);text-align:center;border-top:3px solid var(--c)}
.kpi-g strong{display:block;font:800 1.9rem ui-monospace,Menlo,Consolas,monospace;color:var(--c)}
.kpi-g small{display:block;color:var(--suave);font-size:.82rem;margin-top:2px}
table.glosa{width:100%;border-collapse:collapse;margin:10px 0;font-size:.9rem}
table.glosa td{padding:7px 10px;border-bottom:1px solid var(--linea);vertical-align:top}
table.glosa td:first-child{width:42%;font-family:ui-monospace,Menlo,Consolas,monospace;font-size:.82rem;color:#7dd3fc;word-break:break-word}
.btn-colab{display:inline-block;margin:6px 0;padding:11px 20px;border-radius:10px;font-weight:700;color:#04121f!important;
 background:linear-gradient(90deg,#fbbf24,#fb923c);text-decoration:none!important}
.btn-colab:hover{filter:brightness(1.08)}
.pasos-img{max-width:100%;height:auto;border-radius:10px;border:1px solid var(--linea);display:block}
@media print{table.glosa td:first-child{color:#000!important}.btn-colab,p.paper-btn,p.desp-todos{display:none!important}}
.leer{display:grid;gap:9px;margin:12px 0 22px;padding:14px 16px;border-radius:14px;border:1px solid var(--linea);background:var(--superficie)}
.leer>div{display:grid;grid-template-columns:150px 1fr;gap:10px;font-size:.93rem;max-width:none}
.leer b{font-size:.74rem;letter-spacing:.07em;text-transform:uppercase;color:var(--c);padding-top:2px}
.leer .ojo{padding:8px 12px;border-radius:8px;border-left:4px solid #fbbf24;background:rgba(251,191,36,.08);grid-template-columns:1fr}
.estaticos{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px;margin:12px 0}
.estaticos figure{margin:0;padding:10px;border:1px solid var(--linea);border-radius:12px;background:var(--superficie)}
.estaticos figure.este{border-color:#4ade80;box-shadow:0 0 0 1px #4ade8055}
.estaticos svg{width:100%;height:auto;display:block}
.estaticos figcaption{font-size:.84rem;color:var(--suave);margin-top:6px}
.estaticos figcaption b{color:var(--tinta)}
.flujo-svg{width:100%;max-width:760px;height:auto;display:block;margin:10px 0}
@media(max-width:640px){.leer>div{grid-template-columns:1fr;gap:2px}}
@media print{.leer b{color:#000!important}.estaticos svg text{fill:#000!important}.estaticos svg line,.estaticos svg path{stroke:#444!important}.flujo-svg text{fill:#000!important}}
@media print{
 *{background:#fff!important;color:#000!important;box-shadow:none!important;
   border-color:#bbb!important;text-shadow:none!important;transform:none!important}
 .barra,.buscador,.chips,.boton-mas,.logo,.enlace-tema,.mas{display:none!important}
 body{font-size:11pt}
 a{text-decoration:underline}
 .rejilla,.tarjetas,.cats{display:block}
 .subcols{display:block}
 .tema-card,.bloque-resumen,.proyecto,ol.pasos>li{break-inside:avoid;margin-bottom:12px}
 .chips.tiempo,.proyecto a.ir::after,.visor{display:none!important}
 ol.pasos>li::before{background:#fff!important;border:1px solid #000}
 li.item{break-inside:avoid}
}
"""

LOGO_SVG = '<svg viewBox="2 6 66 52" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Logotipo"><defs><linearGradient id="vlg" gradientUnits="userSpaceOnUse" x1="9" y1="0" x2="52" y2="0"><stop offset="0" stop-color="#38bdf8"/><stop offset="1" stop-color="#4ade80"/></linearGradient><filter id="blg" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="2"/></filter></defs><line x1="9" y1="24" x2="30" y2="16" stroke="#2b3d5c" stroke-width="1.3"/><line x1="9" y1="24" x2="30" y2="32" stroke="#2b3d5c" stroke-width="1.3"/><line x1="9" y1="24" x2="30" y2="48" stroke="#2b3d5c" stroke-width="1.3"/><line x1="9" y1="40" x2="30" y2="16" stroke="#2b3d5c" stroke-width="1.3"/><line x1="9" y1="40" x2="30" y2="32" stroke="#2b3d5c" stroke-width="1.3"/><line x1="9" y1="40" x2="30" y2="48" stroke="#2b3d5c" stroke-width="1.3"/><line x1="30" y1="16" x2="52" y2="32" stroke="#2b3d5c" stroke-width="1.3"/><line x1="30" y1="32" x2="52" y2="32" stroke="#2b3d5c" stroke-width="1.3"/><line x1="30" y1="48" x2="52" y2="32" stroke="#2b3d5c" stroke-width="1.3"/><polyline points="9,40 30,48 52,32" fill="none" stroke="url(#vlg)" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/><polyline points="9,24 30,16 52,32" fill="none" stroke="#38bdf8" stroke-opacity=".5" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/><circle cx="9" cy="24" r="3.9" fill="#0b1220" stroke="#38bdf8" stroke-width="2.4"/><circle cx="9" cy="24" r="1.8" fill="#38bdf8"/><circle cx="9" cy="40" r="3.9" fill="#0b1220" stroke="#38bdf8" stroke-width="2.4"/><circle cx="9" cy="40" r="1.8" fill="#38bdf8"/><circle cx="30" cy="16" r="3.9" fill="#0b1220" stroke="#38bdf8" stroke-width="2.4"/><circle cx="30" cy="16" r="1.8" fill="#38bdf8"/><circle cx="30" cy="32" r="3.9" fill="#0b1220" stroke="#38bdf8" stroke-width="2.4"/><circle cx="30" cy="32" r="1.8" fill="#38bdf8"/><circle cx="30" cy="48" r="3.9" fill="#0b1220" stroke="#38bdf8" stroke-width="2.4"/><circle cx="30" cy="48" r="1.8" fill="#38bdf8"/><circle cx="52" cy="32" r="11.5" fill="#4ade80" opacity=".4" filter="url(#blg)"/><circle cx="52" cy="32" r="9.6" fill="#0b1220" stroke="#4ade80" stroke-width="2.2"/><polygon points="57.45,30.69 59.33,31.01 59.33,32.99 57.45,33.31 56.77,34.93 57.88,36.49 56.49,37.88 54.93,36.77 53.31,37.45 52.99,39.33 51.01,39.33 50.69,37.45 49.07,36.77 47.51,37.88 46.12,36.49 47.23,34.93 46.55,33.31 44.67,32.99 44.67,31.01 46.55,30.69 47.23,29.07 46.12,27.51 47.51,26.12 49.07,27.23 50.69,26.55 51.01,24.67 52.99,24.67 53.31,26.55 54.93,27.23 56.49,26.12 57.88,27.51 56.77,29.07" fill="#4ade80"/><circle cx="52" cy="32" r="2.6" fill="#0b1220"/></svg>'

FAVICON_SVG = '<svg viewBox="0 0 68 64" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Logotipo"><defs><linearGradient id="vlg" gradientUnits="userSpaceOnUse" x1="9" y1="0" x2="52" y2="0"><stop offset="0" stop-color="#38bdf8"/><stop offset="1" stop-color="#4ade80"/></linearGradient><filter id="blg" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="2"/></filter></defs><line x1="9" y1="24" x2="30" y2="16" stroke="#2b3d5c" stroke-width="1.3"/><line x1="9" y1="24" x2="30" y2="32" stroke="#2b3d5c" stroke-width="1.3"/><line x1="9" y1="24" x2="30" y2="48" stroke="#2b3d5c" stroke-width="1.3"/><line x1="9" y1="40" x2="30" y2="16" stroke="#2b3d5c" stroke-width="1.3"/><line x1="9" y1="40" x2="30" y2="32" stroke="#2b3d5c" stroke-width="1.3"/><line x1="9" y1="40" x2="30" y2="48" stroke="#2b3d5c" stroke-width="1.3"/><line x1="30" y1="16" x2="52" y2="32" stroke="#2b3d5c" stroke-width="1.3"/><line x1="30" y1="32" x2="52" y2="32" stroke="#2b3d5c" stroke-width="1.3"/><line x1="30" y1="48" x2="52" y2="32" stroke="#2b3d5c" stroke-width="1.3"/><polyline points="9,40 30,48 52,32" fill="none" stroke="url(#vlg)" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/><polyline points="9,24 30,16 52,32" fill="none" stroke="#38bdf8" stroke-opacity=".5" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/><circle cx="9" cy="24" r="3.9" fill="#0b1220" stroke="#38bdf8" stroke-width="2.4"/><circle cx="9" cy="24" r="1.8" fill="#38bdf8"/><circle cx="9" cy="40" r="3.9" fill="#0b1220" stroke="#38bdf8" stroke-width="2.4"/><circle cx="9" cy="40" r="1.8" fill="#38bdf8"/><circle cx="30" cy="16" r="3.9" fill="#0b1220" stroke="#38bdf8" stroke-width="2.4"/><circle cx="30" cy="16" r="1.8" fill="#38bdf8"/><circle cx="30" cy="32" r="3.9" fill="#0b1220" stroke="#38bdf8" stroke-width="2.4"/><circle cx="30" cy="32" r="1.8" fill="#38bdf8"/><circle cx="30" cy="48" r="3.9" fill="#0b1220" stroke="#38bdf8" stroke-width="2.4"/><circle cx="30" cy="48" r="1.8" fill="#38bdf8"/><circle cx="52" cy="32" r="11.5" fill="#4ade80" opacity=".4" filter="url(#blg)"/><circle cx="52" cy="32" r="9.6" fill="#0b1220" stroke="#4ade80" stroke-width="2.2"/><polygon points="57.45,30.69 59.33,31.01 59.33,32.99 57.45,33.31 56.77,34.93 57.88,36.49 56.49,37.88 54.93,36.77 53.31,37.45 52.99,39.33 51.01,39.33 50.69,37.45 49.07,36.77 47.51,37.88 46.12,36.49 47.23,34.93 46.55,33.31 44.67,32.99 44.67,31.01 46.55,30.69 47.23,29.07 46.12,27.51 47.51,26.12 49.07,27.23 50.69,26.55 51.01,24.67 52.99,24.67 53.31,26.55 54.93,27.23 56.49,26.12 57.88,27.51 56.77,29.07" fill="#4ade80"/><circle cx="52" cy="32" r="2.6" fill="#0b1220"/></svg>'

FAVICON = "data:image/svg+xml," + quote(FAVICON_SVG)

# ----------------------------------------------------------------- interactividad
PORTADA_CSS = r"""
.jg-dif{display:inline-block;font-size:.72rem;font-weight:700;padding:2px 9px;border-radius:999px;white-space:nowrap}
.jg-dif.jgd1{background:#4ade8026;color:#4ade80}.jg-dif.jgd2{background:#38bdf826;color:#38bdf8}
.jg-dif.jgd3{background:#fbbf2426;color:#fbbf24}.jg-dif.jgd4{background:#fb718526;color:#fb7185}
.jg-ley-fila{display:flex;flex-wrap:wrap;gap:8px 20px;font-size:.82rem;color:var(--suave);margin:0 0 8px}.jg-ley{display:flex;align-items:center;gap:7px}.jg-ley i{font-style:normal}
.jg-prog{display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between;margin:0 0 12px;font-size:.9rem;color:var(--suave)}
.jg-prog b{color:var(--tinta)}
.jg-b.hecho{background:#4ade8022;border-color:#4ade80;color:#4ade80}
@media(max-width:600px){.jg-b{padding:3px 8px;font-size:.72rem;margin-right:2px}.jg-tabla td,.jg-tabla th{padding:8px 9px}}

.jg-h3{margin:22px 0 10px;font-size:1.15rem}
.jg-chips{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 12px}
.jg-chip{background:var(--superficie2);color:var(--tinta);border:1px solid var(--linea);border-radius:999px;padding:5px 14px;font:inherit;font-size:.85rem;cursor:pointer}
.jg-chip.on{background:#38bdf8;color:#04121f;border-color:#38bdf8;font-weight:700}
.jg-tabla{overflow-x:auto;border:1px solid var(--linea);border-radius:14px}
.jg-tabla table{width:100%;border-collapse:collapse;font-size:.9rem}
.jg-tabla th{text-align:left;padding:10px 14px;color:var(--suave);font-size:.75rem;text-transform:uppercase;letter-spacing:.06em;background:var(--superficie2)}
.jg-tabla td{padding:10px 14px;border-top:1px solid var(--linea);vertical-align:middle}
.jg-tabla td small{display:block;color:var(--suave);font-size:.78rem}
.jg-tabla .num{white-space:nowrap}
.jg-tabla .bts{white-space:nowrap}
.jg-b{display:inline-block;margin:2px 4px 2px 0;padding:4px 11px;border-radius:999px;border:1px solid #38bdf8;color:#38bdf8;font-size:.8rem;text-decoration:none!important}
.jg-b:hover{background:#38bdf822}
.ar-casos{margin:10px 0 0;padding-left:20px}
.ar-casos small{color:var(--suave)}

.est{display:inline-block;font-size:.68rem;font-weight:700;text-transform:uppercase;letter-spacing:.06em;padding:2px 9px;border-radius:999px;vertical-align:middle}
.est-disponible{background:#4ade8026;color:#4ade80;border:1px solid #4ade8066}
.est-desarrollo{background:#fbbf2426;color:#fbbf24;border:1px solid #fbbf2466}
.est-planificado{background:#9aa8bf1f;color:#9aa8bf;border:1px solid #9aa8bf55}
.ar-ley{font-size:.82rem;color:var(--suave);margin:0 0 6px}
.ar-lista{list-style:none;padding:0;margin:0;display:grid;gap:8px}
.ar-lista li{padding:12px 16px;border-radius:12px;background:var(--superficie);border:1px solid var(--linea)}
.ar-lista li .est{float:right}
.ar-rutas{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.ar-ruta{display:flex;flex-direction:column;gap:6px;padding:16px;border-radius:14px;background:var(--superficie);border:1px solid var(--linea);border-top:4px solid var(--c);color:var(--tinta);text-decoration:none!important;align-items:flex-start}
.ar-ruta small{color:var(--suave)}
.ar-pw{display:flex;flex-direction:column;gap:6px;align-items:stretch}.ar-pw>.est{align-self:flex-start}
.ar-vacio{padding:14px 16px;border-radius:12px;background:var(--superficie);border:1px dashed var(--linea);margin:0}
.ar-otras{display:flex;flex-wrap:wrap;gap:10px;margin:34px 0 6px;align-items:center}
.ar-otras span{color:var(--suave)}
.ar-otras a{padding:6px 14px;border-radius:999px;border:1px solid var(--c);color:var(--c)}
.ar-hero{min-height:300px}
@media(max-width:860px){.ar-rutas{grid-template-columns:1fr}}

.pt-areas{display:grid;grid-template-columns:repeat(5,1fr);gap:14px}
.pt-area{display:flex;flex-direction:column;border-radius:16px;overflow:hidden;background:var(--superficie);border:1px solid var(--linea);border-bottom:4px solid var(--c);color:var(--tinta);text-decoration:none!important;transition:transform .15s,border-color .15s}
.pt-area:hover{transform:translateY(-3px);border-color:var(--c)}
.pt-area-img{display:block;aspect-ratio:16/10;background:#0d1628 center/cover}
.pt-area-t{padding:12px 14px 14px}
.pt-area-t b{display:block;font-size:.98rem;line-height:1.2;margin-bottom:4px}
.pt-area-t small{color:var(--suave);font-size:.8rem;line-height:1.35;display:block}
.pt-mini svg{display:block;width:100%;height:auto}
.pt-desc-c{padding:16px 18px 18px;display:flex;flex-direction:column;flex:1}
.pt-desc{padding:0!important;overflow:hidden}
.pt-desc dl{margin:0 0 12px;flex:1}
.pt-desc dt{font-size:.68rem;text-transform:uppercase;letter-spacing:.1em;color:var(--c);font-weight:700;margin-top:8px}
.pt-desc dd{margin:1px 0 0;color:var(--suave);font-size:.88rem}
@media(max-width:1000px){.pt-areas{grid-template-columns:repeat(2,1fr)}}
@media(max-width:480px){.pt-areas{grid-template-columns:1fr}}

/* === PORTADA NUEVA === */
.pt-hero{position:relative;display:grid;grid-template-columns:1fr;align-items:center;min-height:380px;padding:48px 44px;margin:14px 0 26px;border-radius:22px;overflow:hidden;
 border:1px solid var(--linea);background:radial-gradient(620px 300px at 0% 0%,rgba(56,189,248,.22),transparent 70%),radial-gradient(520px 300px at 100% 100%,rgba(167,139,250,.20),transparent 70%),#0d1628}
.pt-hero.con-foto::before{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(11,18,32,.96) 0%,rgba(11,18,32,.80) 48%,rgba(11,18,32,.45) 100%),var(--foto) center/cover;z-index:0}
.pt-hero>*{position:relative;z-index:1}
.pt-eyebrow{display:inline-block;font-size:.74rem;letter-spacing:.14em;text-transform:uppercase;color:#38bdf8;font-weight:700}
.pt-h1{font-size:2.4rem;text-wrap:balance;line-height:1.12;margin:.3em 0 .35em;letter-spacing:-.025em;font-weight:800;border:0;padding:0}
.pt-h1 span{background:linear-gradient(90deg,#38bdf8,#4ade80);-webkit-background-clip:text;background-clip:text;color:transparent}
.pt-txt{max-width:760px}
.pt-areas-l{color:#e6edf7;font-weight:600;font-size:.98rem;margin:0 0 8px;letter-spacing:.01em}
.pt-sub{color:#b8c4d8;font-size:1.06rem;margin:0 0 6px;max-width:34em}
.pt-cta{display:flex;flex-wrap:wrap;gap:12px;margin:20px 0 6px}
.pt-btn{display:inline-block;padding:11px 22px;border-radius:999px;font-weight:800;font-size:.95rem;text-decoration:none!important;transition:transform .15s,box-shadow .15s}
.pt-btn:hover{transform:translateY(-2px)}
.pt-btn1{background:#4ade80;color:#04121f;box-shadow:0 6px 22px rgba(74,222,128,.25)}
.pt-btn2{border:1.5px solid #38bdf8;color:#38bdf8;background:rgba(56,189,248,.06)}
.pt-cifras{display:flex;flex-wrap:wrap;gap:6px 22px;list-style:none;padding:0;margin:18px 0 0;font-size:.84rem;color:var(--suave)}
.pt-cifras b{color:var(--tinta);font-size:1.15rem;margin-right:4px}
.pt-arte svg{width:100%;height:auto;display:block;border-radius:18px;box-shadow:0 18px 50px rgba(0,0,0,.45)}
.pt-h2{margin:64px 0 22px;font-size:1.85rem;font-weight:800;letter-spacing:-.015em;line-height:1.15;border:0;padding:0}
.pt-h2 small{display:block;font-size:.98rem;font-weight:400;letter-spacing:0;color:#b3bfd3;margin-top:8px;line-height:1.4}
.pt-h2::after{content:"";display:block;width:64px;height:3px;border-radius:3px;background:var(--c,#38bdf8);margin-top:14px}
.pt-como{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.pt-como article{padding:20px;border-radius:16px;background:var(--superficie);border:1px solid var(--linea)}
.pt-como i{display:block;width:44px;height:44px;color:#38bdf8;margin-bottom:10px}
.pt-como i svg{width:100%;height:100%}
.pt-como b{display:block;font-size:1.05rem;margin-bottom:4px}
.pt-como p{margin:0;color:var(--suave);font-size:.92rem}
.pt-ruta{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.pt-col{position:relative;padding:20px;border-radius:16px;background:var(--superficie);border:1px solid var(--linea);border-top:4px solid var(--c);overflow:hidden}
.pt-col h3{margin:0 0 2px;font-size:1.2rem}
.pt-col h3 a{color:var(--tinta)}
.pt-col>p{margin:0 0 14px;color:var(--suave);font-size:.9rem}
.pt-fotob{height:110px;margin:-20px -20px 14px;background-size:cover;background-position:center}
.pt-nvs{display:flex;flex-direction:column;gap:8px}
.pt-nv{display:flex;align-items:center;gap:10px;padding:10px 12px;border-radius:10px;background:var(--superficie2);color:var(--tinta);text-decoration:none!important;transition:background .15s,transform .15s}
.pt-nv:hover{background:#1b2a47;transform:translateX(3px)}
.pt-pto{width:10px;height:10px;border-radius:50%;background:var(--n)}
.pt-nv b{flex:1}
.pt-nv em{font-style:normal;font-size:.78rem;color:var(--suave)}
.pt-nv em.ok{color:#4ade80}
.pt-exp{margin:12px 0 0;text-align:center}
.pt-juego{display:grid;grid-template-columns:1.1fr 1fr;gap:26px;align-items:center;margin:40px 0 6px;padding:28px;border-radius:20px;border:1px solid #4ade8044;
 background:radial-gradient(400px 220px at 100% 0%,rgba(74,222,128,.14),transparent 70%),var(--superficie)}
.pt-juego h2{margin:.2em 0 .3em;font-size:1.8rem;border:0;padding:0}
.pt-juego p{color:#b8c4d8;margin:0 0 14px}
.pt-niveles{display:flex;flex-wrap:wrap;gap:10px}
.pt-juego-v{border-radius:16px;background-size:cover;background-position:center}
.pt-juego-v svg{width:100%;height:auto;display:block;border-radius:14px}
.pt-descs{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.pt-desc{display:flex;flex-direction:column;padding:20px;border-radius:16px;background:var(--superficie);border:1px solid var(--linea);border-bottom:4px solid var(--c);color:var(--tinta);text-decoration:none!important;transition:transform .15s,border-color .15s}
.pt-desc:hover{transform:translateY(-3px);border-color:var(--c)}
.pt-pie{font-size:.72rem;text-transform:uppercase;letter-spacing:.1em;color:var(--c);font-weight:700}
.pt-desc h3{margin:6px 0 8px;font-size:1.12rem;line-height:1.25}
.pt-desc p{margin:0 0 12px;color:var(--suave);font-size:.9rem;flex:1}
.pt-desc .mas{color:var(--c);font-weight:700;font-size:.9rem}
.pt-prin{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.pt-prin div{padding:18px;border-radius:14px;background:var(--superficie);border:1px solid var(--linea)}
.pt-prin i{font-style:normal;font-size:1.5rem;display:block;margin-bottom:6px}
.pt-prin b{display:block;margin-bottom:4px}
.pt-prin p{margin:0;color:var(--suave);font-size:.88rem}
.pt-autor{display:flex;flex-wrap:wrap;gap:18px;justify-content:space-between;align-items:center;margin:34px 0 8px;padding:22px 26px;border-radius:16px;background:var(--superficie2);border:1px solid var(--linea)}
.pt-autor p{margin:4px 0 0;color:var(--suave);max-width:40em;font-size:.92rem}
.pt-links{display:flex;flex-direction:column;gap:6px;font-weight:600}
.pt-cred{font-size:.74rem;color:var(--suave);text-align:right;margin:4px 0 0}
@media(max-width:860px){
 .pt-h2{margin-top:48px;font-size:1.5rem}
 .pt-hero{grid-template-columns:1fr;padding:22px}.pt-h1{font-size:1.9rem}
 .pt-como,.pt-ruta,.pt-descs{grid-template-columns:1fr}.pt-prin{grid-template-columns:1fr 1fr}.pt-juego{grid-template-columns:1fr}
}
@media(max-width:480px){.pt-prin{grid-template-columns:1fr}.pt-h1{font-size:1.6rem}}
"""

JUEGO_CSS = r"""
.jg{max-width:860px}
.jg-card{background:var(--superficie);border:1px solid var(--linea);border-radius:14px;padding:18px 20px;margin:16px 0}
.jg-card h2{margin:4px 0 8px;font-size:1.35rem}.jg-card h3{margin:0 0 12px;font-size:1.1rem}
.jg-etq{display:inline-block;font-size:.72rem;font-weight:700;padding:2px 10px;border-radius:999px;border:1px solid var(--acento);color:var(--acento)}
.jg-tarea{background:rgba(251,191,36,.09);border-left:3px solid #fbbf24;padding:8px 12px;border-radius:6px}
.jg-datos{color:var(--suave);font-size:.93rem}
.jg-cv{width:100%}.jg-cv canvas{display:block;width:100%;background:#0b1424;border:1px solid var(--linea);border-radius:10px}
.jg-leyenda{color:var(--suave);font-size:.85rem;margin:8px 0 0}
.jg-leyenda span{display:inline-block;width:12px;height:12px;border-radius:50%;vertical-align:middle;margin-right:3px}
.jg-leyenda .p1{background:rgba(56,189,248,.7)}.jg-leyenda .p2{background:#60a5fa;border-radius:2px}.jg-leyenda .p3{background:#4ade80;border-radius:2px}
.jg-q{margin:18px 0;padding-top:14px;border-top:1px solid var(--linea)}
.jg-ops{display:flex;flex-direction:column;gap:6px;margin-top:8px}
.jg-ops label{padding:8px 12px;border:1px solid var(--linea);border-radius:8px;cursor:pointer;background:var(--superficie2)}
.jg-ops label:hover{border-color:var(--acento)}
.jg-sl{display:grid;gap:12px;margin:12px 0}.jg-sl label{display:block;font-size:.92rem}
.jg-sl output{float:right;font-family:monospace;color:var(--acento)}.jg-sl input{width:100%}
.jg-kp{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.jg-kp div{background:var(--superficie2);border-radius:8px;padding:8px 10px;text-align:center}
.jg-kp small{display:block;color:var(--suave);font-size:.72rem;text-transform:uppercase}.jg-kp b{font-family:monospace;font-size:1.05rem}
.jg-pred{display:grid;gap:10px;margin-top:10px}.jg-pred label{display:flex;gap:10px;align-items:center;justify-content:space-between;flex-wrap:wrap}
.jg-det{margin-top:10px}.jg-det summary{cursor:pointer;color:var(--acento)}.jg-pred input{width:150px;padding:8px 10px;border-radius:8px;border:1px solid var(--linea);background:var(--superficie2);color:var(--tinta);font-size:1rem}
.jg-btn{padding:11px 22px;border-radius:999px;border:1px solid var(--acento);background:rgba(56,189,248,.16);color:var(--acento);font-weight:700;font-size:1rem;cursor:pointer}
.jg-btn:disabled{opacity:.4;cursor:not-allowed}
.jg-aviso{color:#fbbf24;font-size:.88rem;min-height:1.2em}
.jg-nota{display:flex;gap:20px;align-items:center;border-color:#4ade80}
.jg-n{min-width:110px;text-align:center}.jg-n b{font-size:3.2rem;line-height:1;color:#4ade80}.jg-n small{display:block;color:var(--suave)}
.jg-tb{width:100%;border-collapse:collapse;font-size:.9rem}.jg-tb th,.jg-tb td{padding:7px 9px;border-bottom:1px solid var(--linea);text-align:left;vertical-align:top}
.jg-tb th{color:var(--suave);font-size:.78rem;text-transform:uppercase}
.jg-sc{overflow-x:auto}.jg-ok{color:#4ade80;font-weight:700}.jg-ko{color:#fb7185;font-weight:700}
.jg-val{display:grid;grid-template-columns:1fr 1fr;gap:18px}.jg-val h4{margin:0 0 6px}.jg-val ul{margin:0;padding-left:18px}.jg-val li{margin:4px 0}
.jg-bcalc{display:block;color:var(--suave);font-size:.84rem}.jg-bcalc b{color:var(--acento);font-family:monospace}
.jg-nota-p,.jg-fuente,.jg-reparto{color:var(--suave);font-size:.88rem}
.jg-hub{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px;margin:16px 0}
.jg-nivel{display:flex;flex-direction:column;gap:6px;background:var(--superficie);border:1px solid var(--linea);border-radius:12px;padding:14px 16px}
.jg-nivel.on{border-color:var(--acento)}.jg-nivel.off{opacity:.55}.jg-nivel h3{margin:0;font-size:1.02rem}.jg-nivel p{margin:0;color:var(--suave);font-size:.88rem}
.jg-pasos{counter-reset:p;padding:0;list-style:none;display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:12px}
.jg-pasos li{counter-increment:p;background:var(--superficie);border:1px solid var(--linea);border-radius:10px;padding:12px 14px;font-size:.92rem}
.jg-pasos li:before{content:counter(p);display:inline-block;width:24px;height:24px;line-height:24px;text-align:center;border-radius:50%;background:rgba(56,189,248,.18);color:var(--acento);font-weight:700;margin-right:8px}
.cl-svg{width:100%;height:auto;display:block;touch-action:none;user-select:none}.cl-bts{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin-top:10px}
.jg-fila-yo td{background:rgba(56,189,248,.10)}.jg-tb td.num{text-align:right;font-family:monospace}
@media(max-width:640px){.jg-val{grid-template-columns:1fr}.jg-nota{flex-direction:column;text-align:center}}
"""

JUEGO_CLAS_JS = r"""
(function(){
'use strict';
var raiz=document.getElementById('jg'); if(!raiz) return;
var CASOS=__CASOS__, CLAVE='mm-juego:clasificacion', CJ=CLAVE+':jugados';
var W=600,H=400,ML=56,MR=14,MT=12,MB=48, S=null, cache={};
function $(s,c){return (c||document).querySelector(s);}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function fmt(v,d){if(Math.abs(v)<1e-9) v=0; return v.toLocaleString('es-ES',{minimumFractionDigits:d,maximumFractionDigits:d});}
function pc(v){return fmt(v*100,1)+' %';}
function shuffle(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t;}return a;}
function jugados(){try{return JSON.parse(localStorage.getItem(CJ)||'[]');}catch(e){return [];}}
function marca(id){var j=jugados(); if(j.indexOf(id)<0) j.push(id); try{localStorage.setItem(CJ,JSON.stringify(j));}catch(e){}}
function cargar(c){
  if(!cache[c.id]) cache[c.id]=new Promise(function(ok,fail){
    function porScript(){var s=document.createElement('script'); s.onload=function(){if(window.MMD&&window.MMD[c.id]) ok(window.MMD[c.id]); else fail(new Error('no'));}; s.onerror=function(){fail(new Error('no'));}; s.src=c.src.replace(/[.]json$/,'.js'); document.head.appendChild(s);}
    if(location.protocol==='file:'){porScript();return;}
    fetch(c.src).then(function(r){if(!r.ok) throw new Error('no'); return r.json();}).then(ok,porScript);
  });
  return cache[c.id];
}
function ticks(a,b,n){var paso=(b-a)/n,p=Math.pow(10,Math.floor(Math.log(paso)/Math.LN10)),f=paso/p,q=f<1.5?1:f<3?2:f<7?5:10; paso=q*p; var t=[],v=Math.ceil(a/paso)*paso; for(;v<=b+1e-9;v+=paso) t.push(v); return t;}
function tdec(t){var d=0; if(t.length>1){var p=Math.abs(t[1]-t[0]); while(d<4&&Math.abs(p*Math.pow(10,d)-Math.round(p*Math.pow(10,d)))>1e-6) d++;} return d;}

function nuevaRonda(){
  var jug=jugados(), libres=CASOS.filter(function(c){return jug.indexOf(c.id)<0;}), c=null;
  try{var qm=/[?&]caso=([^&]+)/.exec(location.search); if(qm){c=CASOS.filter(function(x){return x.id===decodeURIComponent(qm[1]);})[0]||null;}}catch(e){}
  if(!c){ c=libres.length?libres[Math.floor(Math.random()*libres.length)]:CASOS[Math.floor(Math.random()*CASOS.length)]; }
  c.libres=libres.length; raiz.innerHTML='<p class="jg-carga">Cargando el caso…</p>';
  cargar(c).then(function(D){ S=prepara(c,D); pinta(); }).catch(function(){ raiz.innerHTML='<p class="vacio">No se han podido cargar los datos de este caso. Recarga la página.</p>'; });
}
function prepara(c,D){
  var n=D.x.length, g=[[],[]], i;
  for(i=0;i<n;i++) g[D.c[i]].push(i);
  shuffle(g[0]); shuffle(g[1]);
  var NT=Math.min(80,Math.round(n*0.6)), k1=Math.max(Math.min(3,g[1].length-1),Math.round(NT*g[1].length/n)), k0=NT-k1;
  if(k0>g[0].length-1){k0=g[0].length-1;k1=NT-k0;}
  var tr=[],te=[];
  g[0].forEach(function(j,q){(q<k0?tr:te).push({x:D.x[j],y:D.y[j],c:0});});
  g[1].forEach(function(j,q){(q<k1?tr:te).push({x:D.x[j],y:D.y[j],c:1});});
  shuffle(tr); shuffle(te);
  var xs=D.x,ys=D.y, x0=Math.min.apply(null,xs),x1=Math.max.apply(null,xs),y0=Math.min.apply(null,ys),y1=Math.max.apply(null,ys);
  var px=(x1-x0)*0.04||1, py=(y1-y0)*0.04||1; x0-=px;x1+=px;y0-=py;y1+=py;
  var P={c:c,tr:tr,te:te,x0:x0,x1:x1,y0:y0,y1:y1,lado:1,fase:'jugar',ya:false};
  P.sx=function(x){return ML+(x-x0)/(x1-x0)*(W-ML-MR);}; P.sy=function(y){return H-MB-(y-y0)/(y1-y0)*(H-MT-MB);};
  var cx=(ML+W-MR)/2, cy=(MT+H-MB)/2, r=Math.min(W-ML-MR,H-MT-MB)*0.3;
  P.a={x:cx-r,y:cy+r}; P.b={x:cx+r,y:cy-r};
  return P;
}
function pred(p){var dx=S.b.x-S.a.x, dy=S.b.y-S.a.y, side=dx*(S.sy(p.y)-S.a.y)-dy*(S.sx(p.x)-S.a.x); return ((side>0)===(S.lado>0))?1:0;}
function medir(L,f){var ok=0,fp=0,fn=0; L.forEach(function(p){var q=f(p); if(q===p.c) ok++; else if(q===1) fp++; else fn++;}); return {acc:ok/L.length,fp:fp,fn:fn,n:L.length};}
// IA: regresión logística con las medidas estandarizadas
function logistica(tr){
  var n=tr.length,mx=0,my=0,sx=0,sy=0; tr.forEach(function(p){mx+=p.x;my+=p.y;}); mx/=n;my/=n;
  tr.forEach(function(p){sx+=(p.x-mx)*(p.x-mx);sy+=(p.y-my)*(p.y-my);}); sx=Math.sqrt(sx/n)||1; sy=Math.sqrt(sy/n)||1;
  var w1=0,w2=0,b=0,it,i; var Z=tr.map(function(p){return [(p.x-mx)/sx,(p.y-my)/sy,p.c];});
  for(it=0;it<800;it++){var g1=0,g2=0,gb=0; for(i=0;i<n;i++){var z=Z[i],s=1/(1+Math.exp(-(w1*z[0]+w2*z[1]+b))),e=s-z[2]; g1+=e*z[0];g2+=e*z[1];gb+=e;} w1-=0.3*(g1/n+0.01*w1); w2-=0.3*(g2/n+0.01*w2); b-=0.3*gb/n;}
  return {mx:mx,my:my,sx:sx,sy:sy,w1:w1,w2:w2,b:b,f:function(p){return (w1*(p.x-mx)/sx+w2*(p.y-my)/sy+b)>0?1:0;}};
}
function vecinos(tr,k,m){
  return function(p){var d=tr.map(function(q){var a=(q.x-p.x)/m.sx,b=(q.y-p.y)/m.sy; return [a*a+b*b,q.c];}).sort(function(u,v){return u[0]-v[0];}),s=0,i; for(i=0;i<k;i++) s+=d[i][1]; return s*2>k?1:0;};
}
function colors(){return ['#60a5fa','#fb923c'];}
function dibuja(){
  var c=S.c, col=colors(), o='<svg viewBox="0 0 '+W+' '+H+'" class="cl-svg" id="cl-svg" role="img" aria-label="Nube de puntos de dos clases">';
  o+='<defs><clipPath id="cl-rec"><rect x="'+ML+'" y="'+MT+'" width="'+(W-ML-MR)+'" height="'+(H-MT-MB)+'"/></clipPath></defs><rect x="'+ML+'" y="'+MT+'" width="'+(W-ML-MR)+'" height="'+(H-MT-MB)+'" fill="#0b1424" stroke="#22304a"/>';
  var tx=ticks(S.x0,S.x1,6), dx=tdec(tx), ty=ticks(S.y0,S.y1,5), dy=tdec(ty);
  tx.forEach(function(v){var x=S.sx(v); o+='<line x1="'+x+'" x2="'+x+'" y1="'+MT+'" y2="'+(H-MB)+'" stroke="#22304a" stroke-width=".5"/><text x="'+x+'" y="'+(H-MB+15)+'" text-anchor="middle" font-size="11" fill="#9aa8bf">'+fmt(v,dx)+'</text>';});
  ty.forEach(function(v){var y=S.sy(v); o+='<line x1="'+ML+'" x2="'+(W-MR)+'" y1="'+y+'" y2="'+y+'" stroke="#22304a" stroke-width=".5"/><text x="'+(ML-6)+'" y="'+(y+4)+'" text-anchor="end" font-size="11" fill="#9aa8bf">'+fmt(v,dy)+'</text>';});
  o+='<text x="'+((ML+W-MR)/2)+'" y="'+(H-8)+'" text-anchor="middle" font-size="12" fill="#e6edf7">'+esc(c.xn)+(c.xu?' ('+esc(c.xu)+')':'')+'</text>';
  o+='<text transform="rotate(-90)" x="'+(-(MT+H-MB)/2)+'" y="14" text-anchor="middle" font-size="12" fill="#e6edf7">'+esc(c.yn)+(c.yu?' ('+esc(c.yu)+')':'')+'</text>';
  // zona que tu recta da como clase 1
  var dxl=S.b.x-S.a.x, dyl=S.b.y-S.a.y, L=Math.sqrt(dxl*dxl+dyl*dyl)||1, ux=dxl/L, uy=dyl/L, K=3000, nx=-uy*S.lado, ny=ux*S.lado;
  var A={x:S.a.x-ux*K,y:S.a.y-uy*K}, B={x:S.a.x+ux*K,y:S.a.y+uy*K};
  o+='<g clip-path="url(#cl-rec)"><polygon points="'+A.x+','+A.y+' '+B.x+','+B.y+' '+(B.x+nx*K)+','+(B.y+ny*K)+' '+(A.x+nx*K)+','+(A.y+ny*K)+'" fill="'+col[1]+'" opacity=".14"/>';
  o+='<polygon points="'+A.x+','+A.y+' '+B.x+','+B.y+' '+(B.x-nx*K)+','+(B.y-ny*K)+' '+(A.x-nx*K)+','+(A.y-ny*K)+'" fill="'+col[0]+'" opacity=".14"/>';
  o+='<line x1="'+A.x+'" y1="'+A.y+'" x2="'+B.x+'" y2="'+B.y+'" stroke="#e6edf7" stroke-width="2"/>';
  if(S.fase==='resultado'&&S.ia){var m=S.ia.m; var q0=S.x0,q1=S.x1; function yy(x){return m.my+m.sy*(-(m.b+m.w1*(x-m.mx)/m.sx)/m.w2);}
    if(Math.abs(m.w2)>1e-6) o+='<line x1="'+S.sx(q0)+'" y1="'+S.sy(yy(q0))+'" x2="'+S.sx(q1)+'" y2="'+S.sy(yy(q1))+'" stroke="#4ade80" stroke-width="2" stroke-dasharray="7 5"/>';
    else {var xv=m.mx+m.sx*(-m.b/m.w1); o+='<line x1="'+S.sx(xv)+'" y1="'+MT+'" x2="'+S.sx(xv)+'" y2="'+(H-MB)+'" stroke="#4ade80" stroke-width="2" stroke-dasharray="7 5"/>';}}
  o+='</g>';
  S.tr.forEach(function(p){var bien=pred(p)===p.c; o+='<circle cx="'+S.sx(p.x)+'" cy="'+S.sy(p.y)+'" r="'+(p.c?4.2:4.2)+'" fill="'+col[p.c]+'" fill-opacity=".9" stroke="'+(bien?'#0b1424':'#fb7185')+'" stroke-width="'+(bien?1:2)+'"/>';});
  if(S.fase==='resultado') S.te.forEach(function(p){var bien=pred(p)===p.c; o+='<circle cx="'+S.sx(p.x)+'" cy="'+S.sy(p.y)+'" r="2.8" fill="'+col[p.c]+'" fill-opacity=".55" stroke="'+(bien?'none':'#fb7185')+'" stroke-width="1.5"/>';});
  if(S.fase==='jugar'){[S.a,S.b].forEach(function(h,i){o+='<circle class="cl-h" data-i="'+i+'" cx="'+h.x+'" cy="'+h.y+'" r="10" fill="#38bdf8" fill-opacity=".35" stroke="#38bdf8" stroke-width="2" style="cursor:grab"/>';});}
  return o+'</svg>';
}
function vivo(){
  var m=medir(S.tr,pred), c=S.c;
  $('#cl-vivo').innerHTML='Con los puntos que ves, tu recta acierta <b>'+pc(m.acc)+'</b> ('+(S.tr.length-m.fp-m.fn)+' de '+S.tr.length+'). Confunde <b>'+m.fp+'</b> de '+esc(c.c0)+' con '+esc(c.c1)+' y <b>'+m.fn+'</b> de '+esc(c.c1)+' con '+esc(c.c0)+'.';
}
function pinta(){
  var c=S.c, jug=jugados().length;
  var h='<p class="migas"><a href="../tu-contra-la-ia.html">← Tú contra la IA</a></p><h2>Clasificación <span class="estado publicado">Ronda de práctica</span></h2>';
  h+='<div class="jg-card"><span class="jg-etq">'+esc(c.sector)+'</span><h2>'+esc(c.titulo)+'</h2><p>'+esc(c.contexto)+'</p>';
  h+='<p class="jg-tarea"><b>Tu misión:</b> dibuja una recta que separe los <b style="color:#60a5fa">'+esc(c.c0)+'</b> de los <b style="color:#fb923c">'+esc(c.c1)+'</b>. Arrastra los dos círculos azules. La zona naranja es lo que tu recta daría por «'+esc(c.c1)+'».</p>';
  h+='<p class="jg-datos">Ves <b>'+S.tr.length+'</b> puntos para practicar y la IA se entrena con esos mismos. Después se comparan con <b>'+S.te.length+'</b> puntos que no has visto.</p>';
  h+='<div class="jg-cv" id="cl-cv"></div>';
  h+='<p class="jg-leyenda"><span style="background:#60a5fa"></span>'+esc(c.c0)+' &nbsp; <span style="background:#fb923c"></span>'+esc(c.c1)+' &nbsp; <b style="color:#fb7185">○ rojo</b> = punto que tu recta clasifica mal</p>';
  h+='<p id="cl-vivo" class="jg-datos"></p>';
  h+='<div class="cl-bts"><button class="jg-btn" id="cl-ok">Comparar con la IA</button> <button class="jg-chip" id="cl-inv" type="button">⇄ Cambiar el lado</button> <button class="jg-chip" id="cl-rei" type="button">↺ Recolocar la recta</button></div></div>';
  h+='<div id="cl-res"></div>';
  h+='<p class="jg-nota-p">'+esc(c.nota)+' Fuente: '+esc(c.fuente)+'. Licencia: '+esc(c.licencia)+'</p>';
  raiz.innerHTML=h; $('#cl-cv').innerHTML=dibuja(); vivo(); enlaza();
}
function enlaza(){
  var svg=$('#cl-svg'); if(!svg) return; var cur=null;
  function pos(e){var r=svg.getBoundingClientRect(); return {x:(e.clientX-r.left)*W/r.width,y:(e.clientY-r.top)*H/r.height};}
  svg.addEventListener('pointerdown',function(e){var t=e.target; if(t.classList&&t.classList.contains('cl-h')){cur=+t.getAttribute('data-i'); try{svg.setPointerCapture(e.pointerId);}catch(x){} e.preventDefault();}});
  svg.addEventListener('pointermove',function(e){if(cur===null) return; var p=pos(e); p.x=Math.max(ML,Math.min(W-MR,p.x)); p.y=Math.max(MT,Math.min(H-MB,p.y)); if(cur===0) S.a=p; else S.b=p; $('#cl-cv').innerHTML=dibuja(); vivo(); enlaza(); cur=cur;});
  var fin=function(){cur=null;}; svg.addEventListener('pointerup',fin); svg.addEventListener('pointercancel',fin);
  var ok=$('#cl-ok'); if(ok&&!ok.dataset.e){ok.dataset.e=1; ok.addEventListener('click',comparar);}
  var inv=$('#cl-inv'); if(inv&&!inv.dataset.e){inv.dataset.e=1; inv.addEventListener('click',function(){S.lado=-S.lado; $('#cl-cv').innerHTML=dibuja(); vivo(); enlaza();});}
  var rei=$('#cl-rei'); if(rei&&!rei.dataset.e){rei.dataset.e=1; rei.addEventListener('click',function(){var cx=(ML+W-MR)/2,cy=(MT+H-MB)/2,r=Math.min(W-ML-MR,H-MT-MB)*0.3; S.a={x:cx-r,y:cy+r}; S.b={x:cx+r,y:cy-r}; S.lado=1; $('#cl-cv').innerHTML=dibuja(); vivo(); enlaza();});}
}
function comparar(){
  var c=S.c, tr=S.tr, te=S.te; S.fase='resultado';
  var m=logistica(tr), kn=vecinos(tr,7,m);
  var mayor=tr.filter(function(p){return p.c===1;}).length*2>=tr.length?1:0;
  var rj=medir(te,pred), rt=medir(tr,pred), rl=medir(te,m.f), rk=medir(te,kn), rb=medir(te,function(){return mayor;});
  S.ia={m:m};
  var den=1-rb.acc, nota=den>0.0001?Math.round(100*Math.max(0,Math.min(1,(rj.acc-rb.acc)/den))):(rj.acc>=1?100:0);
  var dif=rj.acc-rl.acc, vere=dif>=0.005?'<b class="jg-ok">¡Has ganado a la IA!</b>':(dif>-0.005?'<b>Empate con la IA.</b>':'<b class="jg-ko">Gana la IA.</b>');
  var cn=[c.c0,c.c1];
  function fila(t,r,cl){return '<tr'+(cl?' class="'+cl+'"':'')+'><td>'+t+'</td><td class="num">'+pc(r.acc)+'</td><td class="num">'+r.fp+'</td><td class="num">'+r.fn+'</td></tr>';}
  var h='<div class="jg-card jg-nota"><div class="jg-n"><b>'+nota+'</b><small>nota sobre 100</small></div><div><h3 style="margin:0 0 6px">'+vere+'</h3><p style="margin:0">Tu recta acierta el <b>'+pc(rj.acc)+'</b> de los '+rj.n+' puntos que no habías visto; la IA, el <b>'+pc(rl.acc)+'</b>. La nota mide cuánto mejoras la referencia de decir siempre «'+esc(cn[mayor])+'» ('+pc(rb.acc)+').</p></div></div>';
  h+='<div class="jg-card"><h3>Marcador con los '+rj.n+' puntos de prueba</h3><div class="jg-sc"><table class="jg-tb"><thead><tr><th>Método</th><th>Acierto</th><th>'+esc(c.c0)+' tomados por '+esc(c.c1)+'</th><th>'+esc(c.c1)+' tomados por '+esc(c.c0)+'</th></tr></thead><tbody>'
    +fila('Referencia: decir siempre «'+esc(cn[mayor])+'»',rb)+fila('<b>Tu recta</b>',rj,'jg-fila-yo')+fila('IA · recta (regresión logística)',rl)+fila('IA · vecinos más cercanos (k = 7)',rk)+'</tbody></table></div>'
    +'<p class="jg-nota-p">La línea verde discontinua del gráfico es la recta de la IA. Los puntos pequeños son los de prueba; con borde rojo, los que tu recta clasifica mal.</p></div>';
  var v=[],q=[];
  v.push('Con los puntos que veías tu recta acertaba el '+pc(rt.acc)+' y con los que no veías, el '+pc(rj.acc)+(rj.acc<rt.acc-0.03?'. Esa caída es normal: una recta ajustada a unos puntos no siempre sirve igual con otros.':'.'));
  if(rb.acc>=0.9) q.push('La referencia de decir siempre «'+esc(cn[mayor])+'» ya acierta el '+pc(rb.acc)+' sin mirar nada: casi todos los puntos son de esa clase. Por eso el acierto solo no basta; mira cuántos «'+esc(c.c1)+'» tomas por «'+esc(c.c0)+'» ('+rj.fn+').');
  if(rl.acc-rb.acc<0.05) q.push('Con estas dos medidas casi no se puede separar nada: ni la IA mejora mucho la referencia. A veces los datos no alcanzan, y saberlo también es un resultado.');
  if(rk.acc>rl.acc+0.03) q.push('Los vecinos más cercanos ('+pc(rk.acc)+') mejoran a la recta ('+pc(rl.acc)+'): la frontera real no es recta. Una recta tiene un límite.');
  if(rj.fn>rj.fp*2&&rj.fn>3) q.push('Tu recta deja pasar muchos «'+esc(c.c1)+'» como «'+esc(c.c0)+'» ('+rj.fn+'). Si fallar en ese sentido es lo más grave, conviene mover la recta aunque suba el otro error.');
  if(rj.fp>rj.fn*2&&rj.fp>3) q.push('Tu recta da por «'+esc(c.c1)+'» muchos «'+esc(c.c0)+'» ('+rj.fp+'): son falsas alarmas.');
  if(dif>=0.005) v.push('Tu recta supera a la de la IA, pero con '+rj.n+' puntos de prueba una diferencia pequeña puede ser casualidad.');
  if(!q.length) q.push('Cuanto más se solapan las dos nubes, más errores son inevitables, sea quien sea el que trace la recta.');
  h+='<div class="jg-card"><div class="jg-val"><div><h4>Lo que ha pasado</h4><ul>'+v.map(function(t){return '<li>'+t+'</li>';}).join('')+'</ul></div><div><h4>Qué mirar</h4><ul>'+q.map(function(t){return '<li>'+t+'</li>';}).join('')+'</ul></div></div>'
    +'<p class="jg-nota-p">Repasa en los proyectos de clasificación: <a href="../proyectos/clasificacion-basico.html">básico</a> · <a href="../proyectos/clasificacion-medio.html">medio</a> · <a href="../proyectos/clasificacion-avanzado.html">avanzado</a>.</p>'
    +'<p><button class="jg-btn" id="cl-otro">Otro caso →</button></p></div>';
  $('#cl-res').innerHTML=h; $('#cl-cv').innerHTML=dibuja(); vivo(); marca(c.id);
  var b=$('#cl-ok'); if(b) b.disabled=true; var iv=$('#cl-inv'); if(iv) iv.disabled=true; var rr=$('#cl-rei'); if(rr) rr.disabled=true;
  $('#cl-otro').addEventListener('click',function(){ if(history.replaceState) history.replaceState(null,'',location.pathname); nuevaRonda(); window.scrollTo(0,0); });
  $('#cl-res').scrollIntoView({behavior:'smooth',block:'start'});
}
nuevaRonda();
})();
"""

JUEGO_JS = r"""
(function(){
'use strict';
var raiz=document.getElementById('jg'); if(!raiz) return;
var CASOS=__CASOS__, NIVEL='__NIVEL__', MEDIO=('__NIVEL__'==='regresion-medio'), AV=('__NIVEL__'==='regresion-avanzado'), TC=2.0244, CLAVE='mm-juego:'+NIVEL, NP=40, PROY='../proyectos/potencia-central-regresion-simple-paso-';
var ultimo=-1, S=null, cache={};
function $(s,c){return (c||document).querySelector(s);}
function $$(s,c){return Array.prototype.slice.call((c||document).querySelectorAll(s));}
function fmt(v,d){return v.toLocaleString('es-ES',{minimumFractionDigits:d,maximumFractionDigits:d});}
function fs(v){var a=Math.abs(v); if(a===0) return '0'; var d=Math.max(0,Math.min(6,3-Math.floor(Math.log(a)/Math.LN10))); return fmt(v,d);}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function un(u){return u?' ('+esc(u)+')':'';}
function sp(u){return u?' '+esc(u):'';}
function num(s){var v=parseFloat(String(s).replace(',','.')); return isFinite(v)?v:null;}
function shuffle(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t;}return a;}
function cargar(c){
  if(c.D) return Promise.resolve(c.D);
  if(!cache[c.id]) cache[c.id]=new Promise(function(ok,fail){
    function porScript(){var s=document.createElement('script'); s.onload=function(){if(window.MMD&&window.MMD[c.id]) ok(window.MMD[c.id]); else fail(new Error('no'));}; s.onerror=function(){fail(new Error('no'));}; s.src=c.src.replace(/[.]json$/,'.js'); document.head.appendChild(s);}
    if(location.protocol==='file:'){porScript();return;}
    fetch(c.src).then(function(r){if(!r.ok) throw new Error('no'); return r.json();}).then(ok,porScript);
  });
  return cache[c.id];
}
function ols(x,y){
  var n=x.length,mx=0,my=0,i; for(i=0;i<n;i++){mx+=x[i];my+=y[i];} mx/=n; my/=n;
  var sxx=0,sxy=0,syy=0; for(i=0;i<n;i++){sxx+=(x[i]-mx)*(x[i]-mx); sxy+=(x[i]-mx)*(y[i]-my); syy+=(y[i]-my)*(y[i]-my);}
  var m=sxy/sxx,b=my-m*mx,r=sxy/Math.sqrt(sxx*syy); return {m:m,b:b,r:r,r2:r*r,sst:syy,mx:mx,my:my};
}
function evalua(x,y,m,b){var sse=0,i; for(i=0;i<x.length;i++){var e=y[i]-(m*x[i]+b); sse+=e*e;} return {sse:sse,rmse:Math.sqrt(sse/x.length)};}
function ticks(a,b,n){var paso=(b-a)/n,p=Math.pow(10,Math.floor(Math.log(paso)/Math.LN10)),f=paso/p,q=f<1.5?1:f<3?2:f<7?5:10; paso=q*p; var t=[],v=Math.ceil(a/paso)*paso; for(;v<=b+1e-9;v+=paso) t.push(v); return t;}

var CJ=CLAVE+':jugados';
function jugados(){try{return JSON.parse(localStorage.getItem(CJ)||'[]');}catch(e){return [];}}
function marca(id){var j=jugados(); if(j.indexOf(id)<0) j.push(id); try{localStorage.setItem(CJ,JSON.stringify(j));}catch(e){}}
var PLANT=[
 {t:'Horas de estudio y nota del examen',ctx:'Eres profesor y quieres saber cuánto influye el tiempo de estudio en la nota de un examen tipo test.',mis:'estimar la nota de tres alumnos según las horas que estudiaron.',xn:'Horas de estudio',xq:'las horas de estudio',xu:'h',xd:1,yn:'Nota del examen',yq:'la nota del examen',yu:'puntos',yd:1,x0:0.5,x1:12,y0:25,y1:92,xl:'Horas de estudio (h)',yl:'Nota (sobre 100)'},
 {t:'Temperatura y venta de helados',ctx:'Gestionas un quiosco de helados en una playa y quieres prever cuántos venderás según el calor que haga.',mis:'estimar las ventas diarias de tres días según su temperatura máxima.',xn:'Temperatura máxima',xq:'la temperatura máxima',xu:'°C',xd:0,yn:'Helados vendidos',yq:'los helados vendidos',yu:'unidades',yd:0,x0:16,x1:38,y0:40,y1:420,xl:'Temperatura máxima (°C)',yl:'Helados vendidos al día'},
 {t:'Viento y potencia de un aerogenerador',ctx:'Trabajas en un parque eólico y quieres anticipar la potencia que entregará un aerogenerador según el viento.',mis:'estimar la potencia de tres momentos según la velocidad del viento.',xn:'Velocidad del viento',xq:'la velocidad del viento',xu:'m/s',xd:1,yn:'Potencia entregada',yq:'la potencia entregada',yu:'kW',yd:0,x0:3.5,x1:12.5,y0:60,y1:1150,xl:'Velocidad del viento (m/s)',yl:'Potencia (kW)'},
 {t:'Horas de motor y desgaste de un álabe',ctx:'Eres técnico de mantenimiento aeronáutico y mides el desgaste de los álabes de turbina en cada inspección boroscópica.',mis:'estimar el desgaste de tres álabes según las horas de funcionamiento del motor.',xn:'Horas de funcionamiento',xq:'las horas de funcionamiento',xu:'h',xd:0,yn:'Desgaste del borde del álabe',yq:'el desgaste del álabe',yu:'mm',yd:2,x0:300,x1:6000,y0:0.05,y1:0.9,xl:'Horas de funcionamiento (h)',yl:'Desgaste (mm)'},
 {t:'Kilómetros y precio de un coche usado',ctx:'Vendes coches de ocasión y quieres fijar un precio razonable según el kilometraje.',mis:'estimar el precio de tres coches según sus kilómetros.',xn:'Kilometraje',xq:'el kilometraje',xu:'km',xd:0,yn:'Precio',yq:'el precio',yu:'€',yd:0,x0:10000,x1:200000,y0:19000,y1:4500,xl:'Kilometraje (km)',yl:'Precio (€)'},
 {t:'Superficie y precio de una vivienda',ctx:'Trabajas en una inmobiliaria y quieres tasar pisos de un mismo barrio por su tamaño.',mis:'estimar el precio de tres pisos según su superficie.',xn:'Superficie',xq:'la superficie',xu:'m²',xd:0,yn:'Precio',yq:'el precio',yu:'miles de €',yd:0,x0:40,x1:200,y0:95,y1:430,xl:'Superficie (m²)',yl:'Precio (miles de €)'},
 {t:'Minutos de ejercicio y calorías',ctx:'Eres entrenador y registras cuántas calorías gasta un grupo de personas en sesiones de ejercicio moderado.',mis:'estimar las calorías gastadas en tres sesiones según su duración.',xn:'Duración de la sesión',xq:'la duración de la sesión',xu:'min',xd:0,yn:'Calorías gastadas',yq:'las calorías gastadas',yu:'kcal',yd:0,x0:10,x1:90,y0:70,y1:720,xl:'Duración (min)',yl:'Calorías (kcal)'},
 {t:'Días de cultivo y altura de una planta',ctx:'Cultivas tomates en un invernadero y quieres prever su altura según los días desde la siembra.',mis:'estimar la altura de tres plantas según los días de cultivo.',xn:'Días desde la siembra',xq:'los días desde la siembra',xu:'días',xd:0,yn:'Altura de la planta',yq:'la altura de la planta',yu:'cm',yd:0,x0:7,x1:70,y0:4,y1:95,xl:'Días desde la siembra',yl:'Altura (cm)'}
];
function gauss(){var u=1-Math.random(),v=Math.random(); return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v);}
function sintetico(){
  var P=PLANT[Math.floor(Math.random()*PLANT.length)], f=0.85+0.3*Math.random(), g=0.9+0.2*Math.random();
  var x0=P.x0*g, x1=P.x1*g, y0=P.y0*f, y1=P.y1*f, r=0.6+0.35*Math.random(), sd=Math.abs(y1-y0)*0.2887*Math.sqrt(1/(r*r)-1);
  var t=[],p=[],i; for(i=0;i<300;i++){var x=x0+(x1-x0)*Math.random(); t.push(Math.round(x*100)/100); p.push(Math.round((y0+(y1-y0)*(x-x0)/(x1-x0)+sd*gauss())*1000)/1000);}
  var c={}; for(var k in P) c[k]=P[k]; c.id='sint-'+Date.now(); c.sint=true; c.titulo=P.t; c.contexto=P.ctx; c.mision=P.mis;
  c.D={t:t,p:p}; c.nota='Datos sintéticos generados por el juego para este caso: sus valores son inventados, aunque verosímiles. Sirven para practicar cuando ya has resuelto todos los casos reales de este nivel.';
  c.fuente='Generador de Mente Máquina'; c.licencia='Datos sintéticos, sin licencia de terceros.'; return c;
}
function nuevaRonda(){
  var jug=jugados(), libres=CASOS.filter(function(c){return jug.indexOf(c.id)<0;}), c, pedido=null;
  try{var qm=/[?&]caso=([^&]+)/.exec(location.search); if(qm){pedido=CASOS.filter(function(x){return x.id===decodeURIComponent(qm[1]);})[0]||null;}}catch(e){}
  if(pedido){ raiz.innerHTML='<p class="jg-carga">Cargando el caso elegido…</p>'; c=pedido; c.libres=libres.length; c.elegido=true; }
  else if(libres.length){ raiz.innerHTML='<p class="jg-carga">Eligiendo un caso real que no hayas jugado…</p>'; c=libres[Math.floor(Math.random()*libres.length)]; c.libres=libres.length; }
  else { raiz.innerHTML='<p class="jg-carga">Has resuelto todos los casos reales de este nivel. Generando un caso nuevo…</p>'; c=sintetico(); }
  c.total=CASOS.length;
  cargar(c).then(function(D){ S=prepara(c,D); pinta_ronda(); }).catch(function(){
    raiz.innerHTML='<p class="vacio">No se han podido cargar los datos de este caso. Recarga la página.</p>';
  });
}
function prepara(c,D){
  var N=D.t.length, idx=[],i; for(i=0;i<N;i++) idx.push(i); shuffle(idx);
  var tr=idx.slice(0,NP), resto=idx.slice(NP);
  var x=tr.map(function(i){return D.t[i];}), y=tr.map(function(i){return D.p[i];});
  var xmn=Math.min.apply(null,x), xmx=Math.max.apply(null,x);
  var cand=resto.filter(function(i){return D.t[i]>xmn&&D.t[i]<xmx;}).sort(function(a,b){return D.t[a]-D.t[b];});
  var tercio=Math.floor(cand.length/3), pr=[];
  for(i=0;i<3;i++){var lo=i*tercio, hi=i===2?cand.length:(i+1)*tercio; pr.push(cand[lo+Math.floor(Math.random()*(hi-lo))]);}
  var ex=pr.map(function(i){return D.t[i];}), ey=pr.map(function(i){return D.p[i];});
  var ia=ols(x,y), ev=evalua(x,y,ia.m,ia.b);
  var rg=xmx-xmn;
  return {c:c,N:N,x:x,y:y,ex:ex,ey:ey,ia:ia,ev:ev,xout:xmx+0.3*rg,xmn:xmn,xmx:xmx,
          ymn:Math.min.apply(null,y),ymx:Math.max.apply(null,y),um:(MEDIO||AV)?null:0,yc:ia.my,ub:ia.my,reveal:false,ans:{},intento:0,nota1:null};
}
function pinta_ronda(){
  if(MEDIO) return pinta_medio();
  if(AV) return pinta_av();
  var c=S.c, ia=S.ia, mR=2.5*Math.abs(ia.m), yrg=0.75*(S.ymx-S.ymn), un_x=c.xu||c.xq;
  var L=['A','B','C'];
  raiz.innerHTML=
  '<section class="jg-card"><div class="jg-etq">'+(c.sint?'Caso sintético (inventado)':'Caso real '+(c.total-c.libres+1)+' de '+c.total)+(S.intento?' · repetición, no puntúa':'')+'</div>'+
  '<h2>'+esc(c.titulo)+'</h2><p>'+esc(c.contexto)+'</p>'+
  '<p class="jg-tarea"><b>Tu misión:</b> '+esc(c.mision)+'</p>'+
  '<p class="jg-datos">Tienes <b>'+NP+'</b> registros reales (de '+fmt(S.N,0)+' que tiene la tabla completa). <b>'+esc(c.xn)+'</b>'+un(c.xu)+' es la entrada (x) y <b>'+esc(c.yn)+'</b>'+un(c.yu)+', lo que hay que predecir (y).</p></section>'+
  '<section class="jg-card"><h3>Los datos</h3><div class="jg-cv"><canvas id="jg-cv"></canvas></div>'+
  '<p class="jg-leyenda"><span class="p1"></span> registros reales · <span class="p2"></span> tu recta · líneas ámbar: los tres valores de x que tendrás que predecir (A, B y C)</p>'+
  '<p><button class="jg-btn" id="jg-csv" type="button">⬇ Descargar los '+NP+' registros (CSV)</button></p>'+
  '<details class="jg-det"><summary>Ver la tabla de datos</summary><div class="jg-sc"><table class="jg-tb"><thead><tr><th>#</th><th>'+esc(c.xl)+'</th><th>'+esc(c.yl)+'</th></tr></thead><tbody>'+
  S.x.map(function(v,i){return '<tr><td>'+(i+1)+'</td><td>'+fmt(v,c.xd)+'</td><td>'+fmt(S.y[i],c.yd+1)+'</td></tr>';}).join('')+'</tbody></table></div></details></section>'+
  '<section class="jg-card"><h3>Las preguntas</h3>'+
  q_radio(1,'¿Qué tipo de relación ves entre '+esc(c.xq)+' y '+esc(c.yq)+'?',[['pos','Positiva: si x sube, y tiende a subir'],['neg','Negativa: si x sube, y tiende a bajar'],['nula','No hay relación clara']])+
  q_radio(2,'¿Qué fuerza tiene esa relación?',[['debil','Débil (la nube es casi redonda)'],['mod','Moderada (sube o baja, pero muy abierta)'],['fuerte','Fuerte (los puntos siguen una línea)']])+
  '<div class="jg-q"><b>3. Dibuja tu recta.</b> Mueve la pendiente y el intercepto hasta que la recta pase lo mejor posible por la nube. El error (SSE) debe bajar.'+
  '<div class="jg-sl"><label>Pendiente m ('+esc(c.yu)+' por cada '+esc(un_x)+') <output id="jg-mv"></output><input type="range" id="jg-m" min="'+(-mR)+'" max="'+mR+'" step="'+(mR/300)+'" value="0"></label>'+
  '<label>Altura de la recta en el centro de los datos (cuando x = '+fmt(ia.mx,c.xd)+') <output id="jg-bv"></output><input type="range" id="jg-b" min="'+(ia.my-yrg)+'" max="'+(ia.my+yrg)+'" step="'+(yrg/300)+'" value="'+ia.my+'"></label>'+
  '<small class="jg-bcalc">Con esa altura, el intercepto b (el valor en x = 0) sale solo: <b id="jg-b2"></b></small></div>'+
  '<div class="jg-kp"><div><small>Tu SSE</small><b id="jg-sse"></b></div><div><small>Tu R²</small><b id="jg-r2"></b></div><div><small>Tu RMSE</small><b id="jg-rm"></b></div></div></div>'+
  '<div class="jg-q"><b>4. Predice.</b> Con tu recta (o con tu ojo), ¿qué valor de '+esc(c.yq)+' esperas para cada caso?'+un(c.yu)+'<div class="jg-pred">'+
  S.ex.map(function(v,i){return '<label><span>'+L[i]+': '+esc(c.xn)+' = <b>'+fmt(v,c.xd)+'</b>'+sp(c.xu)+'</span><input type="text" inputmode="decimal" class="jg-p" data-i="'+i+'" placeholder="tu predicción"></label>';}).join('')+'</div></div>'+
  q_radio(5,'Te piden predecir para '+esc(c.xq)+' = '+fmt(S.xout,c.xd)+sp(c.xu)+', que está fuera del rango de tus datos ('+fmt(S.xmn,c.xd)+' a '+fmt(S.xmx,c.xd)+'). ¿Qué haces?',[['si','Me fío: la recta lo calcula igual'],['no','No me fío: no hay datos ahí, es extrapolar']])+
  q_radio(6,'¿Qué R² esperas de la mejor recta posible con estos '+NP+' registros?',[['bajo','Bajo (menos de 0,3)'],['medio','Medio (entre 0,3 y 0,7)'],['alto','Alto (más de 0,7)']])+
  '<p class="jg-aviso" id="jg-aviso"></p><button class="jg-btn" id="jg-comp" disabled>Comparar con la IA</button></section>'+
  '<div id="jg-res"></div>';
  $('#jg-m').addEventListener('input',actualiza); $('#jg-b').addEventListener('input',actualiza);
  $$('#jg input[type=radio]').forEach(function(e){e.addEventListener('change',valida);});
  $$('.jg-p').forEach(function(e){e.addEventListener('input',valida);});
  if($('#jg-csv')) $('#jg-csv').addEventListener('click',csvDescarga);
  $('#jg-comp').addEventListener('click',comparar);
  actualiza(); valida(); dibuja();
}
function q_radio(n,txt,ops){
  return '<div class="jg-q"><b>'+n+'. '+txt+'</b><div class="jg-ops">'+ops.map(function(o){return '<label><input type="radio" name="q'+n+'" value="'+o[0]+'"> '+o[1]+'</label>';}).join('')+'</div></div>';
}
function actualiza(){
  S.um=parseFloat($('#jg-m').value); S.yc=parseFloat($('#jg-b').value); S.ub=S.yc-S.um*S.ia.mx;
  var e=evalua(S.x,S.y,S.um,S.ub), r2=1-e.sse/S.ia.sst;
  $('#jg-mv').textContent=fs(S.um); $('#jg-bv').textContent=fs(S.yc); $('#jg-b2').textContent=fs(S.ub)+sp(S.c.yu);
  $('#jg-sse').textContent=fs(e.sse); $('#jg-r2').textContent=fmt(r2,3); $('#jg-rm').textContent=fs(e.rmse)+' '+S.c.yu;
  dibuja();
}
function valida(){
  if(MEDIO||AV) return valida_medio();
  var ok=true,f=[1,2,5,6]; f.forEach(function(n){ if(!$('input[name=q'+n+']:checked')) ok=false; });
  $$('.jg-p').forEach(function(e){ if(num(e.value)===null) ok=false; });
  $('#jg-comp').disabled=!ok; $('#jg-aviso').textContent=ok?'':'Responde todas las preguntas y escribe las tres predicciones para poder comparar.';
}
function dibuja(sel){
  var cv=$(sel||'#jg-cv'); if(!cv) return; var c=S.c;
  var W=cv.parentNode.clientWidth||640, H=Math.round(Math.min(380,Math.max(260,W*0.55))), dpr=window.devicePixelRatio||1;
  cv.width=W*dpr; cv.height=H*dpr; cv.style.width=W+'px'; cv.style.height=H+'px';
  var g=cv.getContext('2d'); g.setTransform(dpr,0,0,dpr,0,0); g.clearRect(0,0,W,H);
  var L=60,R=14,T=14,B=40, xa=Math.min(S.xmn,Math.min.apply(null,S.ex)), xb=Math.max(S.xmx,Math.max.apply(null,S.ex));
  var ya=S.ymn, yb=S.ymx;
  if(S.reveal){ S.ey.concat(S.pu,S.pa).forEach(function(v){ya=Math.min(ya,v);yb=Math.max(yb,v);}); }
  var px=(xb-xa)*0.05, py=(yb-ya)*0.08; xa-=px; xb+=px; ya-=py; yb+=py;
  function X(v){return L+(v-xa)/(xb-xa)*(W-L-R);} function Y(v){return H-B-(v-ya)/(yb-ya)*(H-T-B);}
  g.font='12px sans-serif'; g.strokeStyle='#22304a'; g.fillStyle='#9aa8bf'; g.lineWidth=1;
  ticks(ya,yb,5).forEach(function(v){g.beginPath();g.moveTo(L,Y(v));g.lineTo(W-R,Y(v));g.stroke();g.textAlign='right';g.fillText(fmt(v,v%1?1:0),L-6,Y(v)+4);});
  ticks(xa,xb,6).forEach(function(v){g.beginPath();g.moveTo(X(v),T);g.lineTo(X(v),H-B);g.stroke();g.textAlign='center';g.fillText(fmt(v,v%1?1:0),X(v),H-B+16);});
  g.fillStyle='#cbd5e1'; g.textAlign='center'; g.fillText(c.xl,L+(W-L-R)/2,H-6);
  g.save(); g.translate(14,T+(H-T-B)/2); g.rotate(-Math.PI/2); g.fillText(c.yl,0,0); g.restore();
  g.fillStyle='rgba(56,189,248,.7)'; S.x.forEach(function(v,i){g.beginPath();g.arc(X(v),Y(S.y[i]),3,0,6.3);g.fill();});
  g.save(); g.beginPath(); g.rect(L,T,W-L-R,H-T-B); g.clip();
  function recta(m,b,col,dash,w){g.strokeStyle=col;g.lineWidth=w;g.setLineDash(dash);g.beginPath();g.moveTo(X(xa),Y(m*xa+b));g.lineTo(X(xb),Y(m*xb+b));g.stroke();g.setLineDash([]);}
  if(S.um!==null&&isFinite(S.um)&&isFinite(S.ub)) recta(S.um,S.ub,'#60a5fa',[],2.5);
  if(S.reveal) recta(S.ia.m,S.ia.b,'#4ade80',[7,5],2.5);
  g.restore();
  ['A','B','C'].forEach(function(l,i){
    g.strokeStyle='#fbbf24'; g.setLineDash([4,4]); g.lineWidth=1.2; g.beginPath(); g.moveTo(X(S.ex[i]),T); g.lineTo(X(S.ex[i]),H-B); g.stroke(); g.setLineDash([]);
    g.fillStyle='#fbbf24'; g.textAlign='center'; g.fillText(l,X(S.ex[i]),T+11);
    if(S.reveal){
      g.fillStyle='#fff'; g.beginPath(); g.arc(X(S.ex[i]),Y(S.ey[i]),6,0,6.3); g.fill();
      g.fillStyle='#60a5fa'; g.fillRect(X(S.ex[i])-4,Y(S.pu[i])-4,8,8);
      g.fillStyle='#4ade80'; g.beginPath(); g.moveTo(X(S.ex[i]),Y(S.pa[i])-6); g.lineTo(X(S.ex[i])+6,Y(S.pa[i])); g.lineTo(X(S.ex[i]),Y(S.pa[i])+6); g.lineTo(X(S.ex[i])-6,Y(S.pa[i])); g.fill();
    }
  });
}
function comparar(){
  if(MEDIO) return comparar_medio();
  if(AV) return comparar_av();
  var c=S.c, ia=S.ia, L=['A','B','C'];
  S.reveal=true; S.pu=$$('.jg-p').map(function(e){return num(e.value);}); S.pa=S.ex.map(function(v){return ia.m*v+ia.b;});
  var ans={}; [1,2,5,6].forEach(function(n){ans[n]=$('input[name=q'+n+']:checked').value;});
  var eu=evalua(S.x,S.y,S.um,S.ub), ratio=Math.min(1,S.ev.sse/eu.sse), r2u=1-eu.sse/ia.sst;
  var ptsRecta=40*ratio, ptsPred=0, filas='';
  S.ex.forEach(function(v,i){
    var eU=Math.abs(S.pu[i]-S.ey[i]), eA=Math.abs(S.pa[i]-S.ey[i]), p=10*Math.max(0,1-eU/(3*S.ev.rmse)); ptsPred+=p;
    filas+='<tr><td>'+L[i]+'</td><td>'+fmt(v,c.xd)+'</td><td>'+fmt(S.pu[i],c.yd+1)+'</td><td>'+fmt(S.pa[i],c.yd+1)+'</td><td><b>'+fmt(S.ey[i],c.yd+1)+'</b></td><td>'+fmt(eU,c.yd+1)+'</td><td>'+fmt(eA,c.yd+1)+'</td><td>'+(eU<eA?'<span class="jg-ok">Tú</span>':(eU===eA?'Empate':'IA'))+'</td></tr>';
  });
  var rr=ia.r>0.1?'pos':(ia.r<-0.1?'neg':'nula'), af=Math.abs(ia.r), ff=af<0.3?'debil':(af<0.7?'mod':'fuerte'), r2c=ia.r2<0.3?'bajo':(ia.r2<0.7?'medio':'alto');
  var NOM={pos:'Positiva',neg:'Negativa',nula:'Sin relación clara',debil:'Débil',mod:'Moderada',fuerte:'Fuerte',si:'Me fío',no:'No me fío (extrapolar)',bajo:'Bajo (< 0,3)',medio:'Medio (0,3–0,7)',alto:'Alto (> 0,7)'};
  var conc=[
   {n:1,t:'Tipo de relación',cor:rr,exp:'En esta muestra r = '+fmt(ia.r,3)+'.',paso:4},
   {n:2,t:'Fuerza de la relación',cor:ff,exp:'|r| = '+fmt(af,3)+': por debajo de 0,3 es débil, hasta 0,7 moderada y por encima fuerte.',paso:4},
   {n:5,t:'Extrapolar',cor:'no',exp:'Fuera del rango de los datos la recta no tiene información: es una extrapolación y no hay que fiarse.',paso:9},
   {n:6,t:'R² esperado',cor:r2c,exp:'La mejor recta de esta muestra tiene R² = '+fmt(ia.r2,3)+'.',paso:7}];
  var ptsConc=0, tc='';
  conc.forEach(function(q){var ok=ans[q.n]===q.cor; if(ok) ptsConc+=7.5; q.ok=ok;
    tc+='<tr><td>'+esc(q.t)+'</td><td>'+NOM[ans[q.n]]+'</td><td>'+NOM[q.cor]+'</td><td>'+(ok?'<span class="jg-ok">✓</span>':'<span class="jg-ko">✗</span>')+'</td><td>'+esc(q.exp)+'</td></tr>';});
  var nota=Math.round(ptsRecta+ptsPred+ptsConc), cal=nota>=85?'Sobresaliente':nota>=70?'Notable':nota>=50?'Aprobado':'A repasar';
  var aciertos=[], fallos=[];
  if(ratio>=0.8) aciertos.push('Tu recta está muy cerca de la mejor posible (SSE solo un '+fmt((eu.sse/S.ev.sse-1)*100,0)+' % mayor).'); else fallos.push('Tu recta deja un SSE '+fmt(eu.sse/S.ev.sse,1)+' veces el de la IA. Ajusta primero la pendiente y luego el intercepto. <a href="'+PROY+'6.html">Repasa el paso 6</a>.');
  var gan=0; S.ex.forEach(function(v,i){ if(Math.abs(S.pu[i]-S.ey[i])<Math.abs(S.pa[i]-S.ey[i])) gan++; });
  if(gan>0) aciertos.push('En '+gan+' de 3 predicciones te acercaste más al valor real que la IA. Es posible: la recta de la IA es la mejor para los '+NP+' registros, no para los nuevos.');
  if(ptsPred<18) fallos.push('Tus predicciones se alejan bastante del valor real. Léelas sobre la recta, no a ojo. <a href="'+PROY+'7.html">Repasa el paso 7</a>.');
  conc.forEach(function(q){ if(q.ok) aciertos.push('Acertaste: '+q.t.toLowerCase()+'.'); else fallos.push('Fallaste: '+q.t.toLowerCase()+'. <a href="'+PROY+q.paso+'.html">Repasa el paso '+q.paso+'</a>.'); });
  var hist=[]; try{hist=JSON.parse(localStorage.getItem(CLAVE)||'[]');}catch(e){}
  if(!S.intento){ S.nota1=nota; hist.push({n:nota,c:c.id}); hist=hist.slice(-10); try{localStorage.setItem(CLAVE,JSON.stringify(hist));}catch(e){} if(!c.sint) marca(c.id); }
  var ult=hist.slice(-3), media=ult.reduce(function(a,b){return a+b.n;},0)/ult.length, consejo;
  if(ult.length>=3&&media>=80) consejo='Tu media de las últimas 3 rondas es '+fmt(media,0)+': estás listo para subir al nivel medio (lo abriremos pronto).';
  else if(nota<50) consejo='Conviene que te quedes en este nivel y repases los pasos indicados antes de otra ronda.';
  else consejo='Sigue en el nivel básico: con 3 rondas seguidas por encima de 80 de media te propondré subir'+(ult.length>=3?' (ahora llevas '+fmt(media,0)+')':'')+'.';
  if(S.intento) consejo='Repetición de práctica: no puntúa. Tu nota oficial en este caso fue '+S.nota1+'. Esta vez has sacado '+nota+(nota>S.nota1?' (has mejorado).':'.');
  $('#jg-res').innerHTML=
  '<section class="jg-card jg-nota"><div class="jg-n"><b>'+nota+'</b><small>/ 100</small></div><div><h2>'+cal+'</h2><p>'+consejo+'</p></div></section>'+
  '<section class="jg-card"><h3>Tu recta contra la de la IA</h3><div class="jg-cv"><canvas id="jg-cv2"></canvas></div>'+
  '<p class="jg-leyenda"><span class="p2"></span> tu recta · <span class="p3"></span> recta de la IA · ◯ valor real · ■ tu predicción · ◆ predicción de la IA</p>'+
  '<table class="jg-tb"><thead><tr><th></th><th>Pendiente m</th><th>Intercepto b</th><th>SSE</th><th>R²</th><th>RMSE</th></tr></thead><tbody>'+
  '<tr><td>Tú</td><td>'+fs(S.um)+'</td><td>'+fs(S.ub)+'</td><td>'+fs(eu.sse)+'</td><td>'+fmt(r2u,3)+'</td><td>'+fs(eu.rmse)+'</td></tr>'+
  '<tr><td>IA (mínimos cuadrados)</td><td>'+fs(ia.m)+'</td><td>'+fs(ia.b)+'</td><td>'+fs(S.ev.sse)+'</td><td>'+fmt(ia.r2,3)+'</td><td>'+fs(S.ev.rmse)+'</td></tr></tbody></table>'+
  '<p class="jg-nota-p">Sobre los '+NP+' registros que viste, la IA no puede perder en SSE: su recta es, matemáticamente, la de menor error. La partida de verdad está abajo, en datos que ninguno de los dos había visto.</p></section>'+
  '<section class="jg-card"><h3>Predicciones sobre datos nuevos</h3><div class="jg-sc"><table class="jg-tb"><thead><tr><th></th><th>'+esc(c.xn)+'</th><th>Tu predicción</th><th>IA</th><th>Valor real</th><th>Tu error</th><th>Error IA</th><th>Más cerca</th></tr></thead><tbody>'+filas+'</tbody></table></div></section>'+
  '<section class="jg-card"><h3>Preguntas de comprensión</h3><div class="jg-sc"><table class="jg-tb"><thead><tr><th>Pregunta</th><th>Tu respuesta</th><th>Correcta</th><th></th><th>Por qué</th></tr></thead><tbody>'+tc+'</tbody></table></div></section>'+
  '<section class="jg-card"><h3>Valoración</h3><div class="jg-val"><div><h4>En qué has acertado</h4><ul>'+(aciertos.length?aciertos.map(function(t){return '<li>'+t+'</li>';}).join(''):'<li>Esta vez nada: ¡a por la siguiente!</li>')+'</ul></div>'+
  '<div><h4>En qué has fallado</h4><ul>'+(fallos.length?fallos.map(function(t){return '<li>'+t+'</li>';}).join(''):'<li>Sin fallos en esta ronda.</li>')+'</ul></div></div>'+
  '<p class="jg-reparto">Puntuación: recta '+fmt(ptsRecta,0)+'/40 · predicciones '+fmt(ptsPred,0)+'/30 · preguntas '+fmt(ptsConc,0)+'/30.</p>'+
  '<p class="jg-fuente"><b>Sobre estos datos:</b> '+esc(c.nota)+'</p><p class="jg-fuente">Fuente: '+esc(c.fuente)+'. '+esc(c.licencia)+'</p>'+
  '<button class="jg-btn" id="jg-rep">Reintentar este caso (no puntúa)</button> <button class="jg-btn" id="jg-nueva">Nueva ronda con otro caso</button></section>';
  $('#jg-comp').disabled=true; $$('#jg input').forEach(function(e){e.disabled=true;});
  $('#jg-rep').addEventListener('click',function(){ S.um=(MEDIO||AV)?null:0; S.yc=S.ia.my; S.ub=S.ia.my; S.reveal=false; S.intento++; window.scrollTo(0,0); pinta_ronda(); });
  $('#jg-nueva').addEventListener('click',function(){window.scrollTo(0,0); nuevaRonda();});
  dibuja(); dibuja('#jg-cv2');
  $('#jg-res').scrollIntoView({behavior:'smooth',block:'start'});
}

function csvDescarga(){
  var t=S.c.xl.replace(/[;,]/g,' ')+','+S.c.yl.replace(/[;,]/g,' ')+'\n'; S.x.forEach(function(v,i){t+=v+','+S.y[i]+'\n';});
  var a=document.createElement('a'); a.href=URL.createObjectURL(new Blob([t],{type:'text/csv;charset=utf-8'})); a.download='registros-'+S.c.id+'.csv'; document.body.appendChild(a); a.click(); a.remove();
}
function opsPorc(r2){
  var c=Math.round(r2*100), v=[c,100-c,Math.round(c/2),Math.min(99,c+25),Math.max(1,c-25)], o=[],i;
  for(i=0;i<v.length&&o.length<3;i++){ if(o.indexOf(v[i])<0&&Math.abs(v[i]-c)+0===Math.abs(v[i]-c)&&(i===0||Math.abs(v[i]-c)>=8)) o.push(v[i]); }
  while(o.length<3) o.push(Math.max(1,Math.min(99,c+10*o.length+10)));
  return {ops:shuffle(o.map(function(x){return [String(x),'Alrededor del '+x+' %'];})),cor:String(c)};
}
function pinta_medio(){
  var c=S.c, ia=S.ia, L=['A','B','C'], po=opsPorc(ia.r2); S.po=po;
  var pen=shuffle([['ok','Lo que cambia '+esc(c.yq)+' por cada unidad que aumenta '+esc(c.xq)],['b','El valor de '+esc(c.yq)+' cuando '+esc(c.xq)+' vale 0'],['r2','Cuánto de bien se ajusta la recta a los puntos']]);
  var filas=S.x.map(function(v,i){return '<tr><td>'+(i+1)+'</td><td>'+fmt(v,c.xd)+'</td><td>'+fmt(S.y[i],c.yd+1)+'</td></tr>';}).join('');
  raiz.innerHTML=
  '<section class="jg-card"><div class="jg-etq">'+(c.sint?'Caso sintético (inventado)':'Caso real '+(c.total-c.libres+1)+' de '+c.total)+(S.intento?' · repetición, no puntúa':'')+' · Nivel medio: con cálculos</div>'+
  '<h2>'+esc(c.titulo)+'</h2><p>'+esc(c.contexto)+'</p><p class="jg-tarea"><b>Tu misión:</b> '+esc(c.mision)+'</p>'+
  '<p class="jg-datos">Tienes <b>'+NP+'</b> registros reales (de '+fmt(S.N,0)+' que tiene la tabla completa). <b>'+esc(c.xn)+'</b>'+un(c.xu)+' es x y <b>'+esc(c.yn)+'</b>'+un(c.yu)+' es y. En este nivel <b>calculas tú</b> la recta con cualquier herramienta (Excel, Colab, calculadora) y escribes los resultados.</p></section>'+
  '<section class="jg-card"><h3>Los datos</h3><div class="jg-cv"><canvas id="jg-cv"></canvas></div>'+
  '<p class="jg-leyenda"><span class="p1"></span> registros reales · <span class="p2"></span> tu recta (aparece cuando escribes m y b) · líneas ámbar: los tres valores de x que tendrás que predecir</p>'+
  '<p><button class="jg-btn" id="jg-csv" type="button">⬇ Descargar los '+NP+' registros (CSV)</button></p>'+
  '<details class="jg-det"><summary>Ver la tabla de datos</summary><div class="jg-sc"><table class="jg-tb"><thead><tr><th>#</th><th>'+esc(c.xl)+'</th><th>'+esc(c.yl)+'</th></tr></thead><tbody>'+filas+'</tbody></table></div></details></section>'+
  '<section class="jg-card"><h3>Tus cálculos</h3>'+
  '<div class="jg-q"><b>1. La recta de mínimos cuadrados.</b> Pendiente m e intercepto b de y = m·x + b. Usa punto como decimal o coma.<div class="jg-pred">'+
  '<label><span>Pendiente m ('+esc(c.yu||'y')+' por cada '+esc(c.xpor||c.xu||'unidad de x')+')</span><input type="text" inputmode="decimal" class="jg-in" id="jg-im" placeholder="m"></label>'+
  '<label><span>Intercepto b'+un(c.yu)+'</span><input type="text" inputmode="decimal" class="jg-in" id="jg-ib" placeholder="b"></label></div></div>'+
  '<div class="jg-q"><b>2. El error de tu recta sobre los '+NP+' registros.</b> SSE = suma de los errores al cuadrado, y R².<div class="jg-pred">'+
  '<label><span>SSE</span><input type="text" inputmode="decimal" class="jg-in" id="jg-isse" placeholder="SSE"></label>'+
  '<label><span>R² (entre 0 y 1)</span><input type="text" inputmode="decimal" class="jg-in" id="jg-ir2" placeholder="R²"></label></div></div>'+
  '<div class="jg-q"><b>3. Predice con tu recta</b> '+esc(c.yq)+un(c.yu)+' en cada caso:<div class="jg-pred">'+
  S.ex.map(function(v,i){return '<label><span>'+L[i]+': '+esc(c.xn)+' = <b>'+fmt(v,c.xd)+'</b>'+sp(c.xu)+'</span><input type="text" inputmode="decimal" class="jg-p" data-i="'+i+'" placeholder="predicción"></label>';}).join('')+'</div></div>'+
  q_radio(5,'Te piden predecir para '+esc(c.xq)+' = '+fmt(S.xout,c.xd)+sp(c.xu)+', fuera del rango de tus datos ('+fmt(S.xmn,c.xd)+' a '+fmt(S.xmx,c.xd)+'). ¿Qué haces?',[['si','Me fío: la recta lo calcula igual'],['no','No me fío: no hay datos ahí, es extrapolar']])+
  q_radio(6,'Con el R² de la mejor recta, ¿qué porcentaje de la variación de '+esc(c.yq)+' explica la recta?',po.ops)+
  q_radio(7,'¿Qué significa la pendiente m?',pen)+
  '<p class="jg-aviso" id="jg-aviso"></p><button class="jg-btn" id="jg-comp" disabled>Comparar con la IA</button></section>'+
  '<div id="jg-res"></div>';
  $('#jg-csv').addEventListener('click',csvDescarga);
  function ev(){ var m=num($('#jg-im').value), b=num($('#jg-ib').value); S.um=(m!==null&&b!==null)?m:null; S.ub=b; dibuja(); valida(); }
  $('#jg-im').addEventListener('input',ev); $('#jg-ib').addEventListener('input',ev);
  $$('#jg input[type=radio]').forEach(function(e){e.addEventListener('change',valida);});
  $$('.jg-p,.jg-in').forEach(function(e){e.addEventListener('input',valida);});
  $('#jg-comp').addEventListener('click',comparar); valida(); dibuja();
}
function valida_medio(){
  var ok=true; (AV?[5,6,7,8]:[5,6,7]).forEach(function(n){ if(!$('input[name=q'+n+']:checked')) ok=false; });
  $$('.jg-p,.jg-p2,.jg-in').forEach(function(e){ if(num(e.value)===null) ok=false; });
  $('#jg-comp').disabled=!ok; $('#jg-aviso').textContent=ok?'':'Escribe todos los cálculos y responde las preguntas para poder comparar.';
}
function tramo(err,t1,t2,pt){return err<=t1?pt:(err<=t2?pt/2:0);}
function comparar_medio(){
  var c=S.c, ia=S.ia, L=['A','B','C'];
  S.reveal=true; S.pu=$$('.jg-p').map(function(e){return num(e.value);}); S.pa=S.ex.map(function(v){return ia.m*v+ia.b;});
  var m=num($('#jg-im').value), b=num($('#jg-ib').value), sseU=num($('#jg-isse').value), r2U=num($('#jg-ir2').value);
  S.um=m; S.ub=b;
  var eu=evalua(S.x,S.y,m,b), yc=m*ia.mx+b, dy=Math.abs(yc-ia.my);
  var pM=tramo(Math.abs(m-ia.m)/Math.abs(ia.m),0.03,0.10,10), pB=tramo(dy,0.15*S.ev.rmse,0.5*S.ev.rmse,10);
  var pS=tramo(Math.abs(sseU-eu.sse)/eu.sse,0.05,0.15,8), r2Real=1-eu.sse/ia.sst, pR=tramo(Math.abs(r2U-r2Real),0.02,0.05,7);
  var ptsPred=0, filas='';
  S.ex.forEach(function(v,i){
    var eU=Math.abs(S.pu[i]-S.ey[i]), eA=Math.abs(S.pa[i]-S.ey[i]), p=10*Math.max(0,1-eU/(3*S.ev.rmse)); ptsPred+=p;
    filas+='<tr><td>'+L[i]+'</td><td>'+fmt(v,c.xd)+'</td><td>'+fmt(S.pu[i],c.yd+1)+'</td><td>'+fmt(S.pa[i],c.yd+1)+'</td><td><b>'+fmt(S.ey[i],c.yd+1)+'</b></td><td>'+fmt(eU,c.yd+1)+'</td><td>'+fmt(eA,c.yd+1)+'</td><td>'+(eU<eA?'<span class="jg-ok">Tú</span>':(eU===eA?'Empate':'IA'))+'</td></tr>';
  });
  var ans={}; [5,6,7].forEach(function(n){ans[n]=$('input[name=q'+n+']:checked').value;});
  var NOM={si:'Me fío',no:'No me fío (extrapolar)',ok:'Lo que cambia y por cada unidad de x',b:'El valor de y cuando x vale 0',r2:'Cuánto se ajusta la recta'};
  var conc=[{n:5,t:'Extrapolar',cor:'no',paso:9,exp:'Fuera del rango de los datos la recta no tiene información: es una extrapolación.',nom:NOM[ans[5]],cn:NOM.no,w:12},
            {n:6,t:'Qué explica el R²',cor:po_c(),paso:7,exp:'R² = '+fmt(ia.r2,3)+': la recta explica ≈ '+fmt(ia.r2*100,0)+' % de la variación de y.',nom:'Alrededor del '+ans[6]+' %',cn:'Alrededor del '+po_c()+' %',w:12},
            {n:7,t:'Significado de la pendiente',cor:'ok',paso:6,exp:'La pendiente es el cambio de y por cada unidad que aumenta x. El valor en x = 0 es b y el ajuste es R².',nom:NOM[ans[7]],cn:NOM.ok,w:11}];
  function po_c(){return S.po.cor;}
  var ptsConc=0, tc='';
  conc.forEach(function(q){var ok=ans[q.n]===q.cor; if(ok) ptsConc+=q.w; q.ok=ok;
    tc+='<tr><td>'+esc(q.t)+'</td><td>'+esc(q.nom)+'</td><td>'+esc(q.cn)+'</td><td>'+(ok?'<span class="jg-ok">✓</span>':'<span class="jg-ko">✗</span>')+'</td><td>'+esc(q.exp)+'</td></tr>';});
  var ptsCalc=pM+pB+pS+pR, nota=Math.round(ptsCalc+ptsPred+ptsConc), cal=nota>=85?'Sobresaliente':nota>=70?'Notable':nota>=50?'Aprobado':'A repasar';
  var aciertos=[],fallos=[];
  (pM===10?aciertos:fallos).push(pM===10?'Pendiente correcta.':'Tu pendiente ('+fs(m)+') se aparta de la de mínimos cuadrados ('+fs(ia.m)+'). <a href="'+PROY+'6.html">Repasa el paso 6</a>.');
  (pB===10?aciertos:fallos).push(pB===10?'Tu recta pasa por donde debe en el centro de los datos.':'Tu recta queda a '+fs(dy)+sp(c.yu)+' de la correcta en el centro de los datos. Revisa el intercepto.');
  (pS===8?aciertos:fallos).push(pS===8?'SSE coherente con tu recta.':'El SSE que escribes ('+fs(sseU)+') no corresponde a tu recta (sería '+fs(eu.sse)+'). <a href="'+PROY+'6.html">Repasa el paso 6</a>.');
  (pR===7?aciertos:fallos).push(pR===7?'R² coherente con tu recta.':'Tu R² ('+fmt(r2U,3)+') no corresponde a tu recta (sería '+fmt(r2Real,3)+'). <a href="'+PROY+'7.html">Repasa el paso 7</a>.');
  if(ptsPred<18) fallos.push('Tus predicciones se alejan del valor real. Compruébalas sustituyendo x en tu recta.');
  var gan=0; S.ex.forEach(function(v,i){ if(Math.abs(S.pu[i]-S.ey[i])<Math.abs(S.pa[i]-S.ey[i])) gan++; });
  if(gan>0) aciertos.push('En '+gan+' de 3 predicciones te acercaste más al valor real que la IA.');
  conc.forEach(function(q){ if(q.ok) aciertos.push('Acertaste: '+q.t.toLowerCase()+'.'); else fallos.push('Fallaste: '+q.t.toLowerCase()+'. <a href="'+PROY+q.paso+'.html">Repasa el paso '+q.paso+'</a>.'); });
  var hist=[]; try{hist=JSON.parse(localStorage.getItem(CLAVE)||'[]');}catch(e){}
  if(!S.intento){ S.nota1=nota; hist.push({n:nota,c:c.id}); hist=hist.slice(-10); try{localStorage.setItem(CLAVE,JSON.stringify(hist));}catch(e){} if(!c.sint) marca(c.id); }
  var ult=hist.slice(-3), media=ult.reduce(function(a,b2){return a+b2.n;},0)/ult.length, consejo;
  if(S.intento) consejo='Repetición de práctica: no puntúa. Tu nota oficial en este caso fue '+S.nota1+'. Esta vez has sacado '+nota+(nota>S.nota1?' (has mejorado).':'.');
  else if(ult.length>=3&&media>=80) consejo='Tu media de las últimas 3 rondas es '+fmt(media,0)+': estás listo para el nivel avanzado (lo abriremos pronto).';
  else if(nota<50) consejo='Conviene que repases los pasos indicados antes de otra ronda; si el cálculo te cuesta, practica antes en el nivel básico.';
  else consejo='Sigue en el nivel medio: con 3 rondas seguidas por encima de 80 de media te propondré subir'+(ult.length>=3?' (ahora llevas '+fmt(media,0)+')':'')+'.';
  $('#jg-res').innerHTML=
  '<section class="jg-card jg-nota"><div class="jg-n"><b>'+nota+'</b><small>/ 100</small></div><div><h2>'+cal+'</h2><p>'+consejo+'</p></div></section>'+
  '<section class="jg-card"><h3>Tu recta contra la de la IA</h3><div class="jg-cv"><canvas id="jg-cv2"></canvas></div>'+
  '<p class="jg-leyenda"><span class="p2"></span> tu recta · <span class="p3"></span> recta de la IA · ◯ valor real · ■ tu predicción · ◆ predicción de la IA</p>'+
  '<table class="jg-tb"><thead><tr><th></th><th>Pendiente m</th><th>Intercepto b</th><th>SSE</th><th>R²</th></tr></thead><tbody>'+
  '<tr><td>Tú (lo que escribiste)</td><td>'+fs(m)+'</td><td>'+fs(b)+'</td><td>'+fs(sseU)+'</td><td>'+fmt(r2U,3)+'</td></tr>'+
  '<tr><td>Tu recta, calculada</td><td>'+fs(m)+'</td><td>'+fs(b)+'</td><td>'+fs(eu.sse)+'</td><td>'+fmt(r2Real,3)+'</td></tr>'+
  '<tr><td>IA (mínimos cuadrados)</td><td>'+fs(ia.m)+'</td><td>'+fs(ia.b)+'</td><td>'+fs(S.ev.sse)+'</td><td>'+fmt(ia.r2,3)+'</td></tr></tbody></table>'+
  '<p class="jg-nota-p">Si calculas bien, tu recta coincide con la de la IA: es el mismo método, y es normal empatar en la recta. Aquí se puntúa que los cálculos sean correctos y coherentes, y lo que decides con ellos.</p></section>'+
  '<section class="jg-card"><h3>Predicciones sobre datos nuevos</h3><div class="jg-sc"><table class="jg-tb"><thead><tr><th></th><th>'+esc(c.xn)+'</th><th>Tu predicción</th><th>IA</th><th>Valor real</th><th>Tu error</th><th>Error IA</th><th>Más cerca</th></tr></thead><tbody>'+filas+'</tbody></table></div></section>'+
  '<section class="jg-card"><h3>Preguntas de comprensión</h3><div class="jg-sc"><table class="jg-tb"><thead><tr><th>Pregunta</th><th>Tu respuesta</th><th>Correcta</th><th></th><th>Por qué</th></tr></thead><tbody>'+tc+'</tbody></table></div></section>'+
  '<section class="jg-card"><h3>Valoración</h3><div class="jg-val"><div><h4>En qué has acertado</h4><ul>'+(aciertos.length?aciertos.map(function(t){return '<li>'+t+'</li>';}).join(''):'<li>Esta vez nada: ¡a por la siguiente!</li>')+'</ul></div>'+
  '<div><h4>En qué has fallado</h4><ul>'+(fallos.length?fallos.map(function(t){return '<li>'+t+'</li>';}).join(''):'<li>Sin fallos en esta ronda.</li>')+'</ul></div></div>'+
  '<p class="jg-reparto">Puntuación: cálculos '+fmt(ptsCalc,0)+'/35 · predicciones '+fmt(ptsPred,0)+'/30 · preguntas '+fmt(ptsConc,0)+'/35.</p>'+
  '<p class="jg-fuente"><b>Sobre estos datos:</b> '+esc(c.nota)+'</p><p class="jg-fuente">Fuente: '+esc(c.fuente)+'. '+esc(c.licencia)+'</p>'+
  '<button class="jg-btn" id="jg-rep">Reintentar este caso (no puntúa)</button> <button class="jg-btn" id="jg-nueva">Nueva ronda con otro caso</button></section>';
  $('#jg-comp').disabled=true; $$('#jg input').forEach(function(e){e.disabled=true;});
  $('#jg-rep').addEventListener('click',function(){ S.um=null; S.reveal=false; S.intento++; window.scrollTo(0,0); pinta_ronda(); });
  $('#jg-nueva').addEventListener('click',function(){window.scrollTo(0,0); nuevaRonda();});
  dibuja(); dibuja('#jg-cv2'); $('#jg-res').scrollIntoView({behavior:'smooth',block:'start'});
}

function diag(){
  var n=S.x.length,ia=S.ia,sxx=0,i; for(i=0;i<n;i++) sxx+=(S.x[i]-ia.mx)*(S.x[i]-ia.mx);
  var s2=S.ev.sse/(n-2), s=Math.sqrt(s2), sem=s/Math.sqrt(sxx), cook=[], lev=[], res=[];
  for(i=0;i<n;i++){ var h=1/n+(S.x[i]-ia.mx)*(S.x[i]-ia.mx)/sxx, e=S.y[i]-(ia.m*S.x[i]+ia.b); lev.push(h); res.push(e); cook.push(e*e/(2*s2)*h/((1-h)*(1-h))); }
  var imax=0, ilev=0; for(i=1;i<n;i++){ if(cook[i]>cook[imax]) imax=i; if(lev[i]>lev[ilev]) ilev=i; }
  var mx=0,ma=0,k; for(i=0;i<n;i++){mx+=S.x[i];ma+=Math.abs(res[i]);} mx/=n; ma/=n; var sxa=0,saa=0,sxx2=0;
  for(i=0;i<n;i++){ sxa+=(S.x[i]-mx)*(Math.abs(res[i])-ma); saa+=Math.pow(Math.abs(res[i])-ma,2); sxx2+=Math.pow(S.x[i]-mx,2); }
  var rh=sxa/Math.sqrt(saa*sxx2);
  function pi(x0){var h=Math.sqrt(1+1/n+(x0-ia.mx)*(x0-ia.mx)/sxx), c=ia.m*x0+ia.b; return {c:c,lo:c-TC*s*h,hi:c+TC*s*h};}
  return {s:s,sem:sem,sxx:sxx,imax:imax,ilev:ilev,rh:rh,pi:pi,cook:cook,icl:[ia.m-TC*sem,ia.m+TC*sem]};
}
function pinta_av(){
  var c=S.c, ia=S.ia, L=['A','B','C'], D=diag(); S.D=D;
  var cand=[D.imax]; if(D.ilev!==D.imax) cand.push(D.ilev); while(cand.length<3){var r=Math.floor(Math.random()*S.x.length); if(cand.indexOf(r)<0) cand.push(r);}
  var opI=shuffle(cand.map(function(i){return [String(i),'El registro nº '+(i+1)+' ('+fmt(S.x[i],c.xd)+sp(c.xu)+', '+fmt(S.y[i],c.yd+1)+sp(c.yu)+')'];}));
  var filas=S.x.map(function(v,i){return '<tr><td>'+(i+1)+'</td><td>'+fmt(v,c.xd)+'</td><td>'+fmt(S.y[i],c.yd+1)+'</td></tr>';}).join('');
  raiz.innerHTML=
  '<section class="jg-card"><div class="jg-etq">'+(c.sint?'Caso sintético (inventado)':'Caso real '+(c.total-c.libres+1)+' de '+c.total)+(S.intento?' · repetición, no puntúa':'')+' · Nivel avanzado: inferencia y diagnóstico</div>'+
  '<h2>'+esc(c.titulo)+'</h2><p>'+esc(c.contexto)+'</p><p class="jg-tarea"><b>Tu misión:</b> '+esc(c.mision)+' Esta vez no basta con un número: debes decir <b>cuánta confianza merece</b> y vigilar que el modelo no te engañe.</p>'+
  '<p class="jg-datos">Tienes <b>'+NP+'</b> registros reales (de '+fmt(S.N,0)+'). <b>'+esc(c.xn)+'</b>'+un(c.xu)+' es x y <b>'+esc(c.yn)+'</b>'+un(c.yu)+' es y. Calcula con Excel, Colab o calculadora. Para el 95 % usa <b>t = 2,024</b> (38 grados de libertad).</p></section>'+
  '<section class="jg-card"><h3>Los datos</h3><div class="jg-cv"><canvas id="jg-cv"></canvas></div>'+
  '<p class="jg-leyenda"><span class="p1"></span> registros reales · <span class="p2"></span> tu recta · líneas ámbar: los tres valores de x que debes predecir</p>'+
  '<p><button class="jg-btn" id="jg-csv" type="button">⬇ Descargar los '+NP+' registros (CSV)</button></p>'+
  '<details class="jg-det"><summary>Ver la tabla de datos</summary><div class="jg-sc"><table class="jg-tb"><thead><tr><th>#</th><th>'+esc(c.xl)+'</th><th>'+esc(c.yl)+'</th></tr></thead><tbody>'+filas+'</tbody></table></div></details></section>'+
  '<section class="jg-card"><h3>Tus cálculos</h3>'+
  '<div class="jg-q"><b>1. La recta.</b><div class="jg-pred"><label><span>Pendiente m</span><input type="text" inputmode="decimal" class="jg-in" id="jg-im" placeholder="m"></label><label><span>Intercepto b'+un(c.yu)+'</span><input type="text" inputmode="decimal" class="jg-in" id="jg-ib" placeholder="b"></label></div></div>'+
  '<div class="jg-q"><b>2. ¿Cuánta confianza merece la pendiente?</b> Error típico de los residuos s = √(SSE/(n−2)), error estándar de m, y el intervalo de confianza al 95 % de m (m ± t·SE).<div class="jg-pred">'+
  '<label><span>s (error típico residual)'+un(c.yu)+'</span><input type="text" inputmode="decimal" class="jg-in" id="jg-is" placeholder="s"></label>'+
  '<label><span>Error estándar de m</span><input type="text" inputmode="decimal" class="jg-in" id="jg-isem" placeholder="SE(m)"></label>'+
  '<label><span>IC 95 % de m: límite inferior</span><input type="text" inputmode="decimal" class="jg-in" id="jg-ilo" placeholder="inferior"></label>'+
  '<label><span>IC 95 % de m: límite superior</span><input type="text" inputmode="decimal" class="jg-in" id="jg-ihi" placeholder="superior"></label></div></div>'+
  '<div class="jg-q"><b>3. Intervalos de predicción al 95 %</b> para tres casos nuevos (donde caerá el 95 % de los valores reales):'+
  S.ex.map(function(v,i){return '<div class="jg-pred"><label><span>'+L[i]+': '+esc(c.xn)+' = <b>'+fmt(v,c.xd)+'</b>'+sp(c.xu)+' → desde</span><input type="text" inputmode="decimal" class="jg-p" data-i="'+i+'" placeholder="inferior"></label><label><span>hasta</span><input type="text" inputmode="decimal" class="jg-p2" data-i="'+i+'" placeholder="superior"></label></div>';}).join('')+'</div>'+
  q_radio(5,'Te piden predecir para '+esc(c.xq)+' = '+fmt(S.xout,c.xd)+sp(c.xu)+', fuera del rango de tus datos ('+fmt(S.xmn,c.xd)+' a '+fmt(S.xmx,c.xd)+'). ¿Qué haces con el intervalo de la fórmula?',[['no','No me fío: la fórmula supone que el modelo vale ahí y no lo sé'],['si','Me fío: el intervalo ya incluye la incertidumbre']])+
  q_radio(6,'¿Es significativa la pendiente (el IC 95 % de m deja fuera el 0)?',[['si','Sí: hay evidencia de relación'],['no','No: no se puede descartar pendiente 0']])+
  q_radio(7,'¿Qué registro es el más influyente (mayor distancia de Cook: lejos en x y con residuo grande)?',opI)+
  q_radio(8,'Mira los residuos: ¿cómo cambia su dispersión al aumentar x?',[['abre','Se abre: hay más dispersión con x grandes (heterocedasticidad)'],['cons','Se mantiene parecida (varianza constante)'],['cierra','Se cierra: menos dispersión con x grandes']])+
  '<p class="jg-aviso" id="jg-aviso"></p><button class="jg-btn" id="jg-comp" disabled>Comparar con la IA</button></section><div id="jg-res"></div>';
  $('#jg-csv').addEventListener('click',csvDescarga);
  function ev(){ var m=num($('#jg-im').value), b=num($('#jg-ib').value); S.um=(m!==null&&b!==null)?m:null; S.ub=b; dibuja(); valida(); }
  $('#jg-im').addEventListener('input',ev); $('#jg-ib').addEventListener('input',ev);
  $$('#jg input[type=radio]').forEach(function(e){e.addEventListener('change',valida);});
  $$('.jg-p,.jg-p2,.jg-in').forEach(function(e){e.addEventListener('input',valida);});
  $('#jg-comp').addEventListener('click',comparar); valida(); dibuja();
}
function comparar_av(){
  var c=S.c, ia=S.ia, D=S.D, L=['A','B','C'];
  var m=num($('#jg-im').value), b=num($('#jg-ib').value), sU=num($('#jg-is').value), semU=num($('#jg-isem').value), loU=num($('#jg-ilo').value), hiU=num($('#jg-ihi').value);
  var lo=$$('.jg-p').map(function(e){return num(e.value);}), hi=$$('.jg-p2').map(function(e){return num(e.value);});
  S.reveal=true; S.um=m; S.ub=b; S.pu=S.ex.map(function(v){return m*v+b;}); S.pa=S.ex.map(function(v){return ia.m*v+ia.b;});
  var yc=m*ia.mx+b, dy=Math.abs(yc-ia.my);
  var pM=tramo(Math.abs(m-ia.m)/Math.abs(ia.m),0.03,0.10,6), pB=tramo(dy,0.15*S.ev.rmse,0.5*S.ev.rmse,6);
  var pS=tramo(Math.abs(sU-D.s)/D.s,0.03,0.10,5), pE=tramo(Math.abs(semU-D.sem)/D.sem,0.03,0.10,5);
  var pI=tramo(Math.abs(loU-D.icl[0])/(2*TC*D.sem),0.03,0.10,4)+tramo(Math.abs(hiU-D.icl[1])/(2*TC*D.sem),0.03,0.10,4);
  var ptsPI=0, filas='';
  S.ex.forEach(function(v,i){
    var P=D.pi(v), l=Math.min(lo[i],hi[i]), h=Math.max(lo[i],hi[i]), dentro=S.ey[i]>=l&&S.ey[i]<=h, rat=(h-l)/(P.hi-P.lo);
    var p=(dentro?6:0)+(rat<=1.5?4:(rat<=2.5?2:0)); if(rat<0.5) p=Math.min(p,dentro?6:0); ptsPI+=p; if(!dentro) ; 
    filas+='<tr><td>'+L[i]+'</td><td>'+fmt(v,c.xd)+'</td><td>'+fmt(l,c.yd+1)+' a '+fmt(h,c.yd+1)+'</td><td>'+fmt(P.lo,c.yd+1)+' a '+fmt(P.hi,c.yd+1)+'</td><td><b>'+fmt(S.ey[i],c.yd+1)+'</b></td><td>'+(dentro?'<span class="jg-ok">dentro</span>':'<span class="jg-ko">fuera</span>')+'</td><td>'+fmt(rat,2)+'×</td></tr>';
  });
  var ans={}; [5,6,7,8].forEach(function(n){ans[n]=$('input[name=q'+n+']:checked').value;});
  var sig=(D.icl[0]>0||D.icl[1]<0)?'si':'no', het=D.rh>0.25?'abre':(D.rh<-0.25?'cierra':'cons');
  var NH={abre:'Se abre',cons:'Se mantiene',cierra:'Se cierra'}, NS={si:'Sí',no:'No'};
  var conc=[
   {t:'Extrapolar con el intervalo',cor:'no',nom:ans[5]==='no'?'No me fío':'Me fío',cn:'No me fío',paso:9,w:8,exp:'El intervalo supone que la recta sigue valiendo fuera del rango observado; eso no se puede comprobar con los datos.'},
   {t:'Significación de la pendiente',cor:sig,nom:NS[ans[6]],cn:NS[sig],paso:7,w:8,exp:'IC 95 % de m = ['+fs(D.icl[0])+'; '+fs(D.icl[1])+']: '+(sig==='si'?'no incluye el 0.':'incluye el 0.')},
   {t:'Registro más influyente',cor:String(D.imax),nom:'Registro nº '+(parseInt(ans[7],10)+1),cn:'Registro nº '+(D.imax+1),paso:8,w:12,exp:'Mayor distancia de Cook ('+fmt(D.cook[D.imax],2)+'): combina distancia al centro de x y tamaño del residuo.'},
   {t:'Dispersión de los residuos',cor:het,nom:NH[ans[8]],cn:NH[het],paso:10,w:12,exp:'Correlación entre x y |residuo| = '+fmt(D.rh,2)+': por encima de 0,25 se abre y por debajo de −0,25 se cierra.'}];
  var ptsConc=0, tc='';
  conc.forEach(function(q,k){var a=[ans[5],ans[6],ans[7],ans[8]][k], ok=(a===q.cor); if(ok) ptsConc+=q.w; q.ok=ok;
    tc+='<tr><td>'+esc(q.t)+'</td><td>'+esc(q.nom)+'</td><td>'+esc(q.cn)+'</td><td>'+(ok?'<span class="jg-ok">✓</span>':'<span class="jg-ko">✗</span>')+'</td><td>'+esc(q.exp)+'</td></tr>';});
  var ptsCalc=pM+pB+pS+pE+pI, nota=Math.round(ptsCalc+ptsPI+ptsConc), cal=nota>=85?'Sobresaliente':nota>=70?'Notable':nota>=50?'Aprobado':'A repasar';
  var aciertos=[],fallos=[];
  (pM+pB>=12?aciertos:fallos).push(pM+pB>=12?'Recta correcta.':'Tu recta se aparta de la de mínimos cuadrados (m = '+fs(ia.m)+', b = '+fs(ia.b)+').');
  (pS+pE+pI>=18?aciertos:fallos).push(pS+pE+pI>=18?'Inferencia sobre la pendiente bien calculada.':'Revisa la inferencia: s = '+fs(D.s)+', SE(m) = '+fs(D.sem)+', IC 95 % = ['+fs(D.icl[0])+'; '+fs(D.icl[1])+']. <a href="'+PROY+'7.html">Repasa el paso 7</a>.');
  (ptsPI>=24?aciertos:fallos).push(ptsPI>=24?'Tus intervalos de predicción son útiles: cubren el valor real sin ser demasiado anchos.':'Tus intervalos de predicción fallan al cubrir el valor real o son demasiado anchos/estrechos. Fórmula: ŷ ± t·s·√(1 + 1/n + (x₀−x̄)²/Sxx).');
  conc.forEach(function(q){ if(q.ok) aciertos.push('Acertaste: '+q.t.toLowerCase()+'.'); else fallos.push('Fallaste: '+q.t.toLowerCase()+'. <a href="'+PROY+q.paso+'.html">Repasa el paso '+q.paso+'</a>.'); });
  var hist=[]; try{hist=JSON.parse(localStorage.getItem(CLAVE)||'[]');}catch(e){}
  if(!S.intento){ S.nota1=nota; hist.push({n:nota,c:c.id}); hist=hist.slice(-10); try{localStorage.setItem(CLAVE,JSON.stringify(hist));}catch(e){} if(!c.sint) marca(c.id); }
  var ult=hist.slice(-3), media=ult.reduce(function(a,b2){return a+b2.n;},0)/ult.length, consejo;
  if(S.intento) consejo='Repetición de práctica: no puntúa. Tu nota oficial en este caso fue '+S.nota1+'. Esta vez has sacado '+nota+(nota>S.nota1?' (has mejorado).':'.');
  else if(ult.length>=3&&media>=80) consejo='Tu media de las últimas 3 rondas es '+fmt(media,0)+': dominas la regresión simple. Cuando abramos clasificación estarás listo para dar el salto.';
  else if(nota<50) consejo='Conviene que repases los pasos indicados; si la inferencia se te atraganta, vuelve un momento al nivel medio.';
  else consejo='Sigue en el nivel avanzado: con 3 rondas seguidas por encima de 80 de media estarás listo para el siguiente bloque'+(ult.length>=3?' (ahora llevas '+fmt(media,0)+')':'')+'.';
  $('#jg-res').innerHTML=
  '<section class="jg-card jg-nota"><div class="jg-n"><b>'+nota+'</b><small>/ 100</small></div><div><h2>'+cal+'</h2><p>'+consejo+'</p></div></section>'+
  '<section class="jg-card"><h3>Tu recta contra la de la IA</h3><div class="jg-cv"><canvas id="jg-cv2"></canvas></div>'+
  '<p class="jg-leyenda"><span class="p2"></span> tu recta · <span class="p3"></span> recta de la IA · ◯ valor real · ■ tu predicción central · ◆ predicción de la IA</p>'+
  '<table class="jg-tb"><thead><tr><th></th><th>m</th><th>b</th><th>s</th><th>SE(m)</th><th>IC 95 % de m</th></tr></thead><tbody>'+
  '<tr><td>Tú</td><td>'+fs(m)+'</td><td>'+fs(b)+'</td><td>'+fs(sU)+'</td><td>'+fs(semU)+'</td><td>'+fs(loU)+' a '+fs(hiU)+'</td></tr>'+
  '<tr><td>IA</td><td>'+fs(ia.m)+'</td><td>'+fs(ia.b)+'</td><td>'+fs(D.s)+'</td><td>'+fs(D.sem)+'</td><td>'+fs(D.icl[0])+' a '+fs(D.icl[1])+'</td></tr></tbody></table></section>'+
  '<section class="jg-card"><h3>Intervalos de predicción sobre datos nuevos</h3><div class="jg-sc"><table class="jg-tb"><thead><tr><th></th><th>'+esc(c.xn)+'</th><th>Tu intervalo</th><th>Intervalo de la IA</th><th>Valor real</th><th>¿Lo cubres?</th><th>Anchura vs IA</th></tr></thead><tbody>'+filas+'</tbody></table></div>'+
  '<p class="jg-nota-p">Un intervalo al 95 % bien calibrado cubre el valor real 19 de cada 20 veces. Aquí se premia cubrir el valor real sin dar un intervalo inútilmente ancho (hasta 1,5 veces el de la IA).</p></section>'+
  '<section class="jg-card"><h3>Diagnóstico</h3><div class="jg-sc"><table class="jg-tb"><thead><tr><th>Pregunta</th><th>Tu respuesta</th><th>Correcta</th><th></th><th>Por qué</th></tr></thead><tbody>'+tc+'</tbody></table></div></section>'+
  '<section class="jg-card"><h3>Valoración</h3><div class="jg-val"><div><h4>En qué has acertado</h4><ul>'+(aciertos.length?aciertos.map(function(t){return '<li>'+t+'</li>';}).join(''):'<li>Esta vez nada: ¡a por la siguiente!</li>')+'</ul></div>'+
  '<div><h4>En qué has fallado</h4><ul>'+(fallos.length?fallos.map(function(t){return '<li>'+t+'</li>';}).join(''):'<li>Sin fallos en esta ronda.</li>')+'</ul></div></div>'+
  '<p class="jg-reparto">Puntuación: recta e inferencia '+fmt(ptsCalc,0)+'/30 · intervalos de predicción '+fmt(ptsPI,0)+'/30 · diagnóstico '+fmt(ptsConc,0)+'/40.</p>'+
  '<p class="jg-fuente"><b>Sobre estos datos:</b> '+esc(c.nota)+'</p><p class="jg-fuente">Fuente: '+esc(c.fuente)+'. '+esc(c.licencia)+'</p>'+
  '<button class="jg-btn" id="jg-rep">Reintentar este caso (no puntúa)</button> <button class="jg-btn" id="jg-nueva">Nueva ronda con otro caso</button></section>';
  $('#jg-comp').disabled=true; $$('#jg input').forEach(function(e){e.disabled=true;});
  $('#jg-rep').addEventListener('click',function(){ S.um=null; S.reveal=false; S.intento++; window.scrollTo(0,0); pinta_ronda(); });
  $('#jg-nueva').addEventListener('click',function(){window.scrollTo(0,0); nuevaRonda();});
  dibuja(); dibuja('#jg-cv2'); $('#jg-res').scrollIntoView({behavior:'smooth',block:'start'});
}
window.addEventListener('resize',function(){ if(S&&$('#jg-cv')){ dibuja(); dibuja('#jg-cv2'); } });
nuevaRonda();
})();
"""

META_DEF = {
    "xl": "Temperatura ambiente (°C)", "yl": "Potencia (MW)", "xu": "°C", "yu": "MW",
    "xn": "Temperatura", "yn": "Potencia", "xv": "T",
    "md": 2, "bd": 1, "bst": 0.1, "mstep": 0.01, "mspan": 3, "bspan": 120,
    "xd": 1, "yd": 0, "yp": 1,
    "pista": "la pendiente debería ser negativa (más calor, menos potencia)",
    "bx": [0, 45], "by": [380, 520], "ax": [0, 40], "ay": [400, 505], "ax1": 15,
    "frase_dentro": "A {x} {xu} esperamos {h} {yu}; el 95 % de las veces el valor real quedará entre {lo} y {hi} {yu}.",
    "frase_fuera": "⚠ A {x} {xu} no hay datos reales (solo de {tmin} a {tmax} {xu}). La recta da {h} {yu}, pero es una extrapolación: no te fíes.",
    "frase_sube": "Si x sube {d} {xu}, el valor estimado cambia {c} {yu} (pendiente × {d}).",
}

META_DEF.update({"tol": [1, 15, 1, 5], "xs": [0, 45, 0.5, 25], "dmax": [1, 10, 1, 5]})


def meta_de(pid):
    """Metadatos del proyecto (etiquetas, unidades, rangos) = valores por defecto + 'meta' de su datos--<id>.json."""
    m = dict(META_DEF)
    f = RAIZ / f"datos--{pid}.json"
    try:
        m.update(json.loads(f.read_text(encoding="utf-8")).get("meta") or {})
    except Exception:
        pass
    return m


JS = """
(function(){
  var $=function(s,c){return (c||document).querySelector(s)};
  var $$=function(s,c){return Array.prototype.slice.call((c||document).querySelectorAll(s))};

  function hace(iso){
    var d=new Date(iso); if(isNaN(d)) return null;
    var s=(Date.now()-d.getTime())/1000;
    if(s<0) return null;
    if(s<3600) return 'hace '+Math.max(1,Math.round(s/60))+' min';
    if(s<86400) return 'hace '+Math.round(s/3600)+' h';
    var dias=Math.round(s/86400);
    if(dias<=6) return 'hace '+dias+(dias===1?' día':' días');
    return null;
  }
  $$('time[data-iso]').forEach(function(t){
    var h=hace(t.getAttribute('data-iso')); if(h) t.textContent=h;
  });

  var flujo=$('#flujo'), caja=$('#buscar');
  if(flujo){
    var items=$$('li.item',flujo), paso=15, visibles=paso, tema='todas', q='', horas=0;
    var mas=$('#mas'), vacio=$('#sin-resultados');
    var pintar=function(){
      var coinc=items.filter(function(li){
        var ts=parseInt(li.getAttribute('data-ts')||'0',10)*1000;
        return (tema==='todas'||li.getAttribute('data-tema')===tema) &&
               (!horas||(ts&&Date.now()-ts<=horas*3600000)) &&
               (!q||li.textContent.toLowerCase().indexOf(q)>-1);
      });
      items.forEach(function(li){li.classList.add('oculto');});
      coinc.slice(0,visibles).forEach(function(li){li.classList.remove('oculto');});
      if(mas) mas.classList.toggle('oculto',coinc.length<=visibles);
      if(vacio) vacio.classList.toggle('oculto',coinc.length>0);
    };
    $$('.chip-tema').forEach(function(b){
      b.addEventListener('click',function(){
        tema=b.getAttribute('data-tema'); visibles=paso;
        $$('.chip-tema').forEach(function(x){x.classList.toggle('activo',x===b);});
        pintar();
      });
    });
    $$('.chip-tiempo').forEach(function(b){
      b.addEventListener('click',function(){
        horas=parseInt(b.getAttribute('data-horas'),10)||0; visibles=paso;
        $$('.chip-tiempo').forEach(function(x){x.classList.toggle('activo',x===b);});
        pintar();
      });
    });
    if(caja) caja.addEventListener('input',function(){q=caja.value.toLowerCase().trim();visibles=paso;pintar();});
    if(mas) mas.addEventListener('click',function(){visibles+=paso;pintar();});
    pintar();
  } else if(caja){
    caja.addEventListener('input',function(){
      var q=caja.value.toLowerCase().trim();
      $$('li.item').forEach(function(li){
        li.classList.toggle('oculto', !!q && li.textContent.toLowerCase().indexOf(q)===-1);
      });
      $$('section.bloque').forEach(function(s){
        s.classList.toggle('oculto', !!q && !s.querySelector('li.item:not(.oculto)'));
      });
    });
  }

  document.addEventListener('keydown',function(e){
    var activo=document.activeElement, tag=activo?activo.tagName:'';
    if(e.key==='/' && !/INPUT|TEXTAREA/.test(tag) && caja){e.preventDefault();caja.focus();}
    if(e.key==='Escape' && caja && activo===caja){caja.blur();}
  });
  document.addEventListener('click',function(e){
    $$('details.desplegable').forEach(function(d){ if(!d.contains(e.target)) d.removeAttribute('open'); });
  });

  /* Visor de PDF dentro de la página */
  var visor=null;
  function crearVisor(){
    visor=document.createElement('dialog'); visor.className='visor';
    visor.innerHTML='<div class="visor-barra"><span class="visor-titulo"></span>'+
      '<a class="visor-nueva" target="_blank" rel="noopener noreferrer">Abrir en pestaña nueva</a>'+
      '<button type="button" class="visor-cerrar" aria-label="Cerrar">Cerrar ✕</button></div>'+
      '<div class="visor-marco"></div>';
    document.body.appendChild(visor);
    $('.visor-cerrar',visor).addEventListener('click',function(){visor.close();});
    visor.addEventListener('click',function(e){ if(e.target===visor) visor.close(); });
    visor.addEventListener('close',function(){ $('.visor-marco',visor).innerHTML=''; });
  }


  /* ---- laboratorio con datos reales: nube de puntos y recta ---- */
  function fmt(v,d){ return v.toLocaleString('es-ES',{minimumFractionDigits:d,maximumFractionDigits:d}); }
  var META_DEF=__METADEF__;
  function metaDe(D){ var d={}, k, M=D.meta||{}; for(k in META_DEF){ d[k]=META_DEF[k]; } for(k in M){ d[k]=M[k]; } return d; }
  function plantilla(t,v){ var k; for(k in v){ t=t.split('{'+k+'}').join(v[k]); } return t; }
  var cacheDatos={};
  function cargaDatos(src){
    if(!cacheDatos[src]) cacheDatos[src]=new Promise(function(ok,fail){
      function porScript(){
        var js=src.replace(/[.]json$/,'.js'), s=document.createElement('script'), id=src.split('/').pop().replace(/[.]json$/,'');
        s.onload=function(){ if(window.MMD&&window.MMD[id]) ok(window.MMD[id]); else fail(new Error('no')); };
        s.onerror=function(){ fail(new Error('no')); };
        s.src=js; document.head.appendChild(s);
      }
      if(location.protocol==='file:'){ porScript(); return; }
      fetch(src).then(function(r){ if(!r.ok) throw new Error('no'); return r.json(); }).then(ok,porScript);
    });
    return cacheDatos[src];
  }
  function iniciaLab(box){
    var src=box.getAttribute('data-src'), modo=box.getAttribute('data-modo')||'recta';
    var cuerpo=$('.labr-cuerpo',box);
    cargaDatos(src).then(function(D){
      var M=metaDe(D);
      var N=D.t.length, T=D.t, P=D.p, E=D.e;
      var tmin=Math.min.apply(null,T), tmax=Math.max.apply(null,T), pmin=Math.min.apply(null,P), pmax=Math.max.apply(null,P);
      var cv=$('canvas',box), cx=cv.getContext('2d');
      var sM=$('.m',box), sB=$('.b',box), vM=$('.mv',box), vB=$('.bv',box);
      var selG=$('select',box), chkPiv=$('.piv',box), chkRec=$('.rec',box);
      var mo=D.m, bo=D.b, msg=$('.labr-msg',box);
      var tr=0, xm=0, ym=0;
      for(var i=0;i<N;i++){ if(!E[i]){ tr++; xm+=T[i]; ym+=P[i]; } }
      xm/=tr; ym/=tr;
      if(modo==='recta'){
        sM.min=(mo-M.mspan).toFixed(4); sM.max=(mo+M.mspan).toFixed(4); sM.step=String(M.mstep);
        sB.min=(bo-M.bspan).toFixed(3); sB.max=(bo+M.bspan).toFixed(3); sB.step=String(M.bst);
        sM.value=0; sB.value=ym.toFixed(M.bd);
      }
      var cor=(function(){ var st=0,sp=0,stp=0,stt=0,spp=0,mt=0,mp=0,i; for(i=0;i<N;i++){mt+=T[i];mp+=P[i];} mt/=N; mp/=N;
        for(i=0;i<N;i++){ stp+=(T[i]-mt)*(P[i]-mp); stt+=(T[i]-mt)*(T[i]-mt); spp+=(P[i]-mp)*(P[i]-mp); } return stp/Math.sqrt(stt*spp); })();
      function sel(i){ var g=selG?selG.value:'todos'; return g==='todos' || (g==='train' && !E[i]) || (g==='test' && E[i]); }
      function calc(m,b){
        var n=0,sse=0,sae=0,sp=0,i,r;
        for(i=0;i<N;i++){ if(!sel(i)) continue; n++; sp+=P[i]; r=P[i]-(m*T[i]+b); sse+=r*r; sae+=Math.abs(r); }
        var pm=sp/n, sst=0; for(i=0;i<N;i++){ if(!sel(i)) continue; sst+=(P[i]-pm)*(P[i]-pm); }
        return {n:n,sse:sse,rmse:Math.sqrt(sse/n),mae:sae/n,r2:1-sse/sst};
      }
      var geo={};
      function dibuja(){
        var W=cv.clientWidth, H=Math.round(W*0.62), dpr=window.devicePixelRatio||1;
        cv.width=W*dpr; cv.height=H*dpr; cv.style.height=H+'px'; cx.setTransform(dpr,0,0,dpr,0,0);
        var L=54,Rr=12,Tt=12,Bb=40;
        var gx=(tmax-tmin)*0.03, gy=(pmax-pmin)*0.08, x0=tmin-gx,x1=tmax+gx,y0=pmin-gy,y1=pmax+gy;
        var X=function(x){ return L+(x-x0)*(W-L-Rr)/(x1-x0); }, Y=function(y){ return H-Bb-(y-y0)*(H-Tt-Bb)/(y1-y0); };
        cx.clearRect(0,0,W,H);
        cx.font='11px sans-serif'; cx.fillStyle='#8896ad'; cx.strokeStyle='#1d2b44'; cx.lineWidth=1;
        var k,v;
        for(k=0;k<=5;k++){ v=y0+(y1-y0)*k/5; cx.beginPath(); cx.moveTo(L,Y(v)); cx.lineTo(W-Rr,Y(v)); cx.stroke(); cx.textAlign='right'; cx.fillText(v.toFixed((y1-y0)<30?1:0),L-6,Y(v)+4); }
        for(k=0;k<=6;k++){ v=x0+(x1-x0)*k/6; cx.textAlign='center'; cx.fillText(Math.round(v),X(v),H-Bb+16); }
        cx.fillStyle='#cbd5e1'; cx.textAlign='center'; cx.fillText(M.xl,(L+W-Rr)/2,H-6);
        cx.save(); cx.translate(13,(Tt+H-Bb)/2); cx.rotate(-Math.PI/2); cx.fillText(M.yl,0,0); cx.restore();
        var i, g=selG?selG.value:'todos';
        for(i=0;i<N;i++){
          var on=sel(i); cx.globalAlpha=on?0.28:0.05;
          cx.fillStyle=(g==='todos' && E[i])?'#fbbf24':'#38bdf8';
          cx.beginPath(); cx.arc(X(T[i]),Y(P[i]),1.9,0,6.2832); cx.fill();
        }
        cx.globalAlpha=1;
        var m=sM?+sM.value:0, b=sB?+sB.value:0;
        if(modo==='recta'){
          var paso=Math.max(1,Math.floor(N/45)), c=0;
          cx.strokeStyle='#fb7185'; cx.lineWidth=1.4;
          for(i=0;i<N;i+=paso){ if(!sel(i)) continue; cx.beginPath(); cx.moveTo(X(T[i]),Y(P[i])); cx.lineTo(X(T[i]),Y(m*T[i]+b)); cx.stroke(); c++; }
          cx.setLineDash([7,5]); cx.strokeStyle='#4ade80'; cx.lineWidth=2;
          cx.beginPath(); cx.moveTo(X(tmin),Y(mo*tmin+bo)); cx.lineTo(X(tmax),Y(mo*tmax+bo)); cx.stroke(); cx.setLineDash([]);
          cx.fillStyle='#4ade80'; cx.textAlign='left'; cx.fillText('recta del programa',X(tmin)+6,Y(mo*tmin+bo)-8);
          cx.strokeStyle='#38bdf8'; cx.lineWidth=3;
          cx.beginPath(); cx.moveTo(X(x0),Y(m*x0+b)); cx.lineTo(X(x1),Y(m*x1+b)); cx.stroke();
        } else if(chkRec && chkRec.checked){
          cx.strokeStyle='#4ade80'; cx.lineWidth=3;
          cx.beginPath(); cx.moveTo(X(tmin),Y(mo*tmin+bo)); cx.lineTo(X(tmax),Y(mo*tmax+bo)); cx.stroke();
        }
      }
      function dibujaRes(){
        var W=cv.clientWidth, H=Math.round(W*0.5), dpr=window.devicePixelRatio||1;
        cv.width=W*dpr; cv.height=H*dpr; cv.style.height=H+'px'; cx.setTransform(dpr,0,0,dpr,0,0);
        var xs=[],rs=[],i,n=0,sr=0,sq=0,mx=0;
        for(i=0;i<N;i++){ if(!sel(i)) continue; var pr=mo*T[i]+bo, r=P[i]-pr; xs.push(pr); rs.push(r); n++; sr+=r; sq+=r*r; if(Math.abs(r)>mx) mx=Math.abs(r); }
        var media=sr/n, sd=Math.sqrt(sq/n-media*media);
        var rgx=Math.max.apply(null,xs)-Math.min.apply(null,xs), xa=Math.min.apply(null,xs)-rgx*0.05, xb=Math.max.apply(null,xs)+rgx*0.05, st=mx>40?10:(mx>16?5:(mx>7?2:(mx>3?1:0.5))), ya=-Math.ceil(mx/st)*st-st*0.4, yb=Math.ceil(mx/st)*st+st*0.4;
        var L=54,Rr=12,Tt=12,Bb=40;
        var X=function(x){ return L+(x-xa)*(W-L-Rr)/(xb-xa); }, Y=function(y){ return H-Bb-(y-ya)*(H-Tt-Bb)/(yb-ya); };
        cx.clearRect(0,0,W,H); cx.font='11px sans-serif'; cx.strokeStyle='#1d2b44'; cx.lineWidth=1; cx.fillStyle='#8896ad';
        var k,v;
        for(k=-8;k<=8;k++){ v=k*st; if(v<ya||v>yb) continue; cx.beginPath(); cx.moveTo(L,Y(v)); cx.lineTo(W-Rr,Y(v)); cx.stroke(); cx.textAlign='right'; cx.fillText(+v.toFixed(1),L-6,Y(v)+4); }
        for(k=0;k<=6;k++){ v=xa+(xb-xa)*k/6; cx.textAlign='center'; cx.fillText(Math.round(v),X(v),H-Bb+16); }
        cx.fillStyle='#cbd5e1'; cx.textAlign='center'; cx.fillText(M.yn+' predicha ('+M.yu+')',(L+W-Rr)/2,H-6);
        cx.save(); cx.translate(13,(Tt+H-Bb)/2); cx.rotate(-Math.PI/2); cx.fillText('Residuo = real − predicho ('+M.yu+')',0,0); cx.restore();
        cx.globalAlpha=0.3; cx.fillStyle='#38bdf8';
        for(i=0;i<xs.length;i++){ cx.beginPath(); cx.arc(X(xs[i]),Y(rs[i]),2,0,6.2832); cx.fill(); }
        cx.globalAlpha=1; cx.lineWidth=1.4; cx.setLineDash([5,4]); cx.strokeStyle='#fbbf24';
        [1.96*sd,-1.96*sd].forEach(function(y){ cx.beginPath(); cx.moveTo(L,Y(y)); cx.lineTo(W-Rr,Y(y)); cx.stroke(); });
        cx.fillStyle='#fbbf24'; cx.textAlign='left'; cx.fillText('±1,96·σ (≈95 % de los errores)',L+6,Y(1.96*sd)-5);
        cx.strokeStyle='#fb7185'; cx.lineWidth=2; cx.beginPath(); cx.moveTo(L,Y(0)); cx.lineTo(W-Rr,Y(0)); cx.stroke(); cx.setLineDash([]);
        cx.fillStyle='#fb7185'; cx.fillText('error cero',L+6,Y(0)-5);
        $('.k-n',box).textContent=fmt(n,0); $('.k-rm',box).textContent=fmt(media,2)+' '+M.yu;
        $('.k-rs',box).textContent=fmt(sd,2)+' '+M.yu; $('.k-rx',box).textContent=fmt(mx,1)+' '+M.yu;
      }
      function pinta(){ if(modo==='residuos') dibujaRes(); else dibuja(); }
      function refresca(){
        if(modo==='recta'){
          var m=+sM.value, b;
          if(chkPiv && chkPiv.checked){ b=ym-m*xm; sB.value=b.toFixed(M.bd+1); } else b=+sB.value;
          sB.disabled=!!(chkPiv && chkPiv.checked);
          vM.textContent=fmt(m,M.md); vB.textContent=fmt(b,M.bd);
          var c=calc(m,b), o=calc(mo,bo);
          $('.k-sse',box).textContent=fmt(c.sse,0); $('.k-rmse',box).textContent=fmt(c.rmse,2)+' '+M.yu;
          $('.k-mae',box).textContent=fmt(c.mae,2)+' '+M.yu; $('.k-r2',box).textContent=fmt(c.r2,3);
          $('.k-eq',box).textContent=M.yn+' = '+fmt(m,M.md)+' · '+M.xv+' '+(b<0?'− ':'+ ')+fmt(Math.abs(b),M.bd);
          var ratio=c.sse/o.sse, pct=Math.max(4,Math.min(100,100/ratio));
          var bar=$('.labr-barra i',box); bar.style.width=pct+'%'; bar.style.background=ratio<1.02?'#4ade80':(ratio<2?'#fbbf24':'#fb7185');
          $('.k-ratio',box).textContent='Tu error es ×'+fmt(ratio,2)+' el de la recta del programa';
          var cerca=Math.abs(m-mo)<M.mspan*0.01 && Math.abs(b-bo)<M.bspan*0.0067;
          msg.textContent= cerca ? '🏆 ¡Has encontrado la recta de mínimos cuadrados! Coincide con la del programa.' :
            (ratio>5 ? 'Muy lejos. Los segmentos rojos son los errores: busca que sean lo más cortos posibles. Pista: '+M.pista+'.' :
             'Cada segmento rojo es un error (residuo). El SSE suma todos al cuadrado. Intenta bajar la barra hasta que llegue al 100 %.');
        } else if(modo==='nube'){
          var cu=calc(mo,bo);
          $('.k-n',box).textContent=fmt(cu.n,0);
          $('.k-cor',box).textContent=fmt(cor,3);
          $('.k-rt',box).textContent=fmt(tmin,M.xd)+' a '+fmt(tmax,M.xd)+' '+M.xu;
          $('.k-rp',box).textContent=fmt(pmin,M.yd)+' a '+fmt(pmax,M.yd)+' '+M.yu;
        }
        pinta();
      }
      [sM,sB,selG,chkPiv,chkRec].forEach(function(el){ if(el){ el.addEventListener('input',refresca); el.addEventListener('change',refresca); } });
      var bs=$('.b-sol',box); if(bs) bs.addEventListener('click',function(){ if(chkPiv) chkPiv.checked=false; sM.value=mo.toFixed(M.md+2); sB.value=bo.toFixed(M.bd+1); refresca(); });
      var b0=$('.b-cero',box); if(b0) b0.addEventListener('click',function(){ sM.value=0; sB.value=ym.toFixed(M.bd); if(chkPiv) chkPiv.checked=false; refresca(); });
      window.addEventListener('resize',pinta);
      refresca();
    }, function(){
      cuerpo.innerHTML='<div class="labr-falta">Todavía no están los datos reales de este gráfico. Ejecuta el cuaderno de Colab y sube el archivo <b>datos--'+(box.getAttribute('data-id')||'')+'.json</b> a la raíz del repositorio.</div>';
    });
  }
  $$('.labr:not(.grx)').forEach(iniciaLab);
  /* ---- gráficos explicados con los datos reales (histograma, real vs predicho, banda, reparto, anatomía) ---- */
  function iniciaGraf(box){
    var modo=box.getAttribute('data-modo'), cuerpo=$('.labr-cuerpo',box);
    cargaDatos(box.getAttribute('data-src')).then(function(D){
      var M=metaDe(D);
      var N=D.t.length, T=D.t, P=D.p, E=D.e, mo=D.m, bo=D.b, cv=$('canvas',box), cx=cv.getContext('2d'), i, k;
      var msg=$('.labr-msg',box), sl=$('.s1',box), sv=$('.v1',box), selG=$('select',box);
      var tmin=Math.min.apply(null,T), tmax=Math.max.apply(null,T), pmin=Math.min.apply(null,P), pmax=Math.max.apply(null,P);
      function K(c,txt){ var e=$('.'+c,box); if(e) e.textContent=txt; }
      function lienzo(f){ var W=cv.clientWidth, H=Math.round(W*f), d=window.devicePixelRatio||1; cv.width=W*d; cv.height=H*d; cv.style.height=H+'px'; cx.setTransform(d,0,0,d,0,0); cx.clearRect(0,0,W,H); return {W:W,H:H}; }
      function ejes(L,x0,x1,y0,y1,xl,yl,dx){
        var W=L.W,H=L.H,l=54,r=12,t=12,b=40;
        var X=function(x){ return l+(x-x0)*(W-l-r)/(x1-x0); }, Y=function(y){ return H-b-(y-y0)*(H-t-b)/(y1-y0); };
        cx.font='11px sans-serif'; cx.strokeStyle='#1d2b44'; cx.lineWidth=1; cx.fillStyle='#8896ad'; cx.setLineDash([]);
        var v;
        for(k=0;k<=5;k++){ v=y0+(y1-y0)*k/5; cx.beginPath(); cx.moveTo(l,Y(v)); cx.lineTo(W-r,Y(v)); cx.stroke(); cx.textAlign='right'; cx.fillText((y1-y0)<30?v.toFixed(1):Math.round(v),l-6,Y(v)+4); }
        for(k=0;k<=6;k++){ v=x0+(x1-x0)*k/6; cx.textAlign='center'; cx.fillText(dx?v.toFixed(dx):Math.round(v),X(v),H-b+16); }
        cx.fillStyle='#cbd5e1'; cx.textAlign='center'; cx.fillText(xl,(l+W-r)/2,H-6);
        cx.save(); cx.translate(13,(t+H-b)/2); cx.rotate(-Math.PI/2); cx.fillText(yl,0,0); cx.restore();
        return {X:X,Y:Y,l:l,r:r,t:t,b:b,W:W,H:H};
      }
      function rotulo(txt,x,y,col,al){ cx.fillStyle=col; cx.textAlign=al||'left'; cx.font='12px sans-serif'; cx.fillText(txt,x,y); cx.font='11px sans-serif'; }
      var pinta=function(){};

      if(modo==='hist'){
        var vr=box.getAttribute('data-var'), vals=[], etx;
        if(vr==='t'){ vals=T.slice(); etx=M.xl; }
        else if(vr==='p'){ vals=P.slice(); etx=M.yl; }
        else { for(i=0;i<N;i++){ if(E[i]) vals.push(P[i]-(mo*T[i]+bo)); } etx='Residuo = real − predicho ('+M.yu+')'; }
        var n=vals.length, so=vals.slice().sort(function(a,b){ return a-b; }), mn=so[0], mx=so[n-1], me=0, sd=0;
        vals.forEach(function(v){ me+=v; }); me/=n; vals.forEach(function(v){ sd+=(v-me)*(v-me); }); sd=Math.sqrt(sd/n);
        var med=(n%2)?so[(n-1)/2]:(so[n/2-1]+so[n/2])/2, dec=(mx-mn)>60?0:((mx-mn)>6?1:2);
        K('k-n',fmt(n,0)); K('k-me',fmt(me,vr==='r'?2:2)); K('k-md',fmt(med,2)); K('k-sd',fmt(sd,2)); K('k-mn',fmt(mn,2)); K('k-mx',fmt(mx,2));
        pinta=function(){
          var nb=+sl.value; sv.textContent=nb;
          var L=lienzo(0.55), w=(mx-mn)/nb, cnt=[]; for(k=0;k<nb;k++) cnt.push(0);
          vals.forEach(function(v){ cnt[Math.min(nb-1,Math.floor((v-mn)/w))]++; });
          var cm=Math.max.apply(null,cnt), top=Math.ceil(cm/50)*50;
          var a=ejes(L,mn,mx,0,top,etx,'nº de registros',dec);
          cx.fillStyle='rgba(56,189,248,.38)'; cx.strokeStyle='#38bdf8'; cx.lineWidth=1;
          for(k=0;k<nb;k++){ var xa=a.X(mn+k*w), xb=a.X(mn+(k+1)*w), y=a.Y(cnt[k]); cx.fillRect(xa+1,y,xb-xa-2,a.Y(0)-y); cx.strokeRect(xa+1,y,xb-xa-2,a.Y(0)-y); }
          cx.lineWidth=2; cx.setLineDash([6,4]);
          cx.strokeStyle='#fbbf24'; cx.beginPath(); cx.moveTo(a.X(me),a.t); cx.lineTo(a.X(me),a.Y(0)); cx.stroke();
          cx.strokeStyle='#4ade80'; cx.beginPath(); cx.moveTo(a.X(med),a.t); cx.lineTo(a.X(med),a.Y(0)); cx.stroke(); cx.setLineDash([]);
          rotulo('media '+fmt(me,2),a.X(me)+(me>=med?6:-6),a.t+12,'#fbbf24',me>=med?'left':'right');
          rotulo('mediana '+fmt(med,2),a.X(med)+(me>=med?-6:6),a.t+28,'#4ade80',me>=med?'right':'left');
          msg.textContent='Con '+nb+' barras, la más alta reúne '+fmt(cm,0)+' registros ('+fmt(100*cm/n,1)+' % del total).';
        };
        sl.addEventListener('input',pinta);
      }

      else if(modo==='reparto'){
        var tt=0; for(i=0;i<N;i++) tt+=E[i];
        K('k-tr',fmt(N-tt,0)+' ('+fmt(100*(N-tt)/N,0)+' %)'); K('k-te',fmt(tt,0)+' ('+fmt(100*tt/N,0)+' %)');
        pinta=function(){
          var L=lienzo(0.46), cols=25, rows=8, W=L.W, H=L.H, pad=10, gap=3, cw=(W-2*pad-(cols-1)*gap)/cols, ch=Math.min(cw,(H-60-(rows-1)*gap)/rows);
          for(k=0;k<cols*rows;k++){
            var idx=Math.floor(k*N/(cols*rows)), c=k%cols, r=Math.floor(k/cols);
            cx.fillStyle=E[idx]?'#fbbf24':'#38bdf8'; cx.globalAlpha=.85;
            cx.fillRect(pad+c*(cw+gap),pad+r*(ch+gap),cw,ch);
          }
          cx.globalAlpha=1;
          var yb=pad+rows*(ch+gap)+14, wb=W-2*pad, w1=wb*(N-tt)/N;
          cx.fillStyle='#38bdf8'; cx.fillRect(pad,yb,w1,18); cx.fillStyle='#fbbf24'; cx.fillRect(pad+w1,yb,wb-w1,18);
          cx.fillStyle='#04121f'; cx.font='bold 12px sans-serif'; cx.textAlign='center';
          cx.fillText('Entrenamiento 80 %',pad+w1/2,yb+13); cx.fillText('Prueba 20 %',pad+w1+(wb-w1)/2,yb+13); cx.font='11px sans-serif';
          msg.textContent='Cada cuadradito es una muestra de 200 registros elegidos a lo largo de toda la tabla: los de prueba (ámbar) quedan mezclados al azar entre los de entrenamiento (azul).';
        };
      }

      else if(modo==='realpred'){
        pinta=function(){
          var g=selG.value, tol=+sl.value; sv.textContent=tol;
          var xs=[], ys=[], n=0, sse=0, sae=0, sp=0, dentro=0, pr, e;
          for(i=0;i<N;i++){ if((g==='train'&&E[i])||(g==='test'&&!E[i])) continue;
            pr=mo*T[i]+bo; e=P[i]-pr; xs.push(pr); ys.push(P[i]); n++; sse+=e*e; sae+=Math.abs(e); sp+=P[i]; if(Math.abs(e)<=tol) dentro++; }
          var pm=sp/n, sst=0; ys.forEach(function(y){ sst+=(y-pm)*(y-pm); });
          var gp=(pmax-pmin)*0.1, lo=pmin-gp, hi=pmax+gp, L=lienzo(0.66), a=ejes(L,lo,hi,lo,hi,M.yn+' predicha por la recta ('+M.yu+')',M.yn+' real medida ('+M.yu+')',(hi-lo)<30?1:0);
          for(i=0;i<xs.length;i++){ var ok=Math.abs(ys[i]-xs[i])<=tol; cx.globalAlpha=ok?0.25:0.7; cx.fillStyle=ok?'#38bdf8':'#fb7185';
            cx.beginPath(); cx.arc(a.X(xs[i]),a.Y(ys[i]),1.9,0,6.2832); cx.fill(); }
          cx.globalAlpha=1; cx.setLineDash([5,4]); cx.lineWidth=1.3; cx.strokeStyle='#fbbf24';
          [tol,-tol].forEach(function(d){ cx.beginPath(); cx.moveTo(a.X(lo),a.Y(lo+d)); cx.lineTo(a.X(hi),a.Y(hi+d)); cx.stroke(); });
          cx.setLineDash([8,5]); cx.lineWidth=2.4; cx.strokeStyle='#4ade80'; cx.beginPath(); cx.moveTo(a.X(lo),a.Y(lo)); cx.lineTo(a.X(hi),a.Y(hi)); cx.stroke(); cx.setLineDash([]);
          rotulo('predicción perfecta (real = predicho)',a.X(lo)+8,a.Y(lo+(hi-lo)*0.2)-4,'#4ade80');
          rotulo('rojo: error mayor que ±'+tol+' '+M.yu,a.X(hi)-8,a.Y(lo)-12,'#fb7185','right');
          K('k-r2',fmt(1-sse/sst,4)); K('k-rmse',fmt(Math.sqrt(sse/n),3)+' '+M.yu); K('k-mae',fmt(sae/n,3)+' '+M.yu); K('k-in',fmt(100*dentro/n,1)+' %');
          msg.textContent='El '+fmt(100*dentro/n,1)+' % de las predicciones queda a menos de '+tol+' '+M.yu+' del valor real.';
        };
        sl.addEventListener('input',pinta); selG.addEventListener('change',pinta);
      }

      else if(modo==='banda'){
        var tn=0, xb0=0, sx=0, sse0=0;
        for(i=0;i<N;i++){ if(!E[i]){ tn++; xb0+=T[i]; } } xb0/=tn;
        for(i=0;i<N;i++){ if(!E[i]){ sx+=(T[i]-xb0)*(T[i]-xb0); var rr=P[i]-(mo*T[i]+bo); sse0+=rr*rr; } }
        var s0=Math.sqrt(sse0/(tn-2));
        var t0=box.getAttribute('data-t'); if(t0) sl.value=t0;
        var inter=function(x){ var h=mo*x+bo, mg=1.9603*s0*Math.sqrt(1+1/tn+(x-xb0)*(x-xb0)/sx); return {h:h,lo:h-mg,hi:h+mg,mg:mg}; };
        pinta=function(){
          var x=+sl.value; sv.textContent=fmt(x,M.xd>0?1:0);
          var L=lienzo(0.62), xa=M.bx[0], xz=M.bx[1], ya=M.by[0], yz=M.by[1], NS=60, a=ejes(L,xa,xz,ya,yz,M.xl,M.yl);
          cx.fillStyle='rgba(251,113,133,.10)';
          cx.fillRect(a.X(xa),a.t,a.X(tmin)-a.X(xa),a.Y(ya)-a.t); cx.fillRect(a.X(tmax),a.t,a.X(xz)-a.X(tmax),a.Y(ya)-a.t);
          rotulo('sin datos',a.X(xa)+6,a.t+14,'#fb7185'); rotulo('sin datos',a.X(xz)-6,a.t+14,'#fb7185','right');
          cx.globalAlpha=.16; cx.fillStyle='#38bdf8';
          for(i=0;i<N;i++){ if(E[i]) continue; cx.beginPath(); cx.arc(a.X(T[i]),a.Y(P[i]),1.7,0,6.2832); cx.fill(); }
          cx.globalAlpha=1; cx.beginPath();
          for(k=0;k<=NS;k++){ var xk=xa+(xz-xa)*k/NS, q=inter(xk); if(k===0) cx.moveTo(a.X(xk),a.Y(q.hi)); else cx.lineTo(a.X(xk),a.Y(q.hi)); }
          for(k=NS;k>=0;k--){ var xj=xa+(xz-xa)*k/NS; cx.lineTo(a.X(xj),a.Y(inter(xj).lo)); }
          cx.closePath(); cx.fillStyle='rgba(74,222,128,.17)'; cx.fill(); cx.setLineDash([5,4]); cx.strokeStyle='#4ade80'; cx.lineWidth=1.3; cx.stroke(); cx.setLineDash([]);
          cx.strokeStyle='#38bdf8'; cx.lineWidth=2.6; cx.beginPath(); cx.moveTo(a.X(xa),a.Y(mo*xa+bo)); cx.lineTo(a.X(xz),a.Y(mo*xz+bo)); cx.stroke();
          var q2=inter(x);
          cx.strokeStyle='rgba(230,237,247,.55)'; cx.setLineDash([3,4]); cx.lineWidth=1; cx.beginPath(); cx.moveTo(a.X(x),a.t); cx.lineTo(a.X(x),a.Y(ya)); cx.stroke(); cx.setLineDash([]);
          cx.strokeStyle='#fbbf24'; cx.lineWidth=5; cx.lineCap='round'; cx.beginPath(); cx.moveTo(a.X(x),a.Y(q2.lo)); cx.lineTo(a.X(x),a.Y(q2.hi)); cx.stroke(); cx.lineCap='butt';
          cx.fillStyle='#fff'; cx.strokeStyle='#04121f'; cx.lineWidth=2; cx.beginPath(); cx.arc(a.X(x),a.Y(q2.h),6,0,6.2832); cx.fill(); cx.stroke();
          var dentro=(x>=tmin&&x<=tmax);
          K('k-h',fmt(q2.h,M.yp)+' '+M.yu); K('k-lo',fmt(q2.lo,M.yp)+' '+M.yu); K('k-hi',fmt(q2.hi,M.yp)+' '+M.yu); K('k-es',dentro?'Dentro ✓':'Fuera ⚠');
          var es=$('.k-es',box); if(es) es.style.color=dentro?'#4ade80':'#fb7185';
          var vv={x:fmt(x,M.xd),xu:M.xu,yu:M.yu,h:fmt(q2.h,M.yp),lo:fmt(q2.lo,M.yp),hi:fmt(q2.hi,M.yp),tmin:fmt(tmin,M.xd),tmax:fmt(tmax,M.xd)};
          msg.textContent=dentro?plantilla(M.frase_dentro,vv):plantilla(M.frase_fuera,vv);
        };
        sl.addEventListener('input',pinta);
      }

      else if(modo==='anatomia'){
        K('k-m',fmt(mo,M.md+2)+' '+M.yu+'/'+M.xu); K('k-b',fmt(bo,M.bd+1)+' '+M.yu);
        pinta=function(){
          var d=+sl.value; sv.textContent=d;
          var L=lienzo(0.62), a=ejes(L,M.ax[0],M.ax[1],M.ay[0],M.ay[1],M.xl,M.yl);
          cx.globalAlpha=.16; cx.fillStyle='#38bdf8';
          for(i=0;i<N;i++){ cx.beginPath(); cx.arc(a.X(T[i]),a.Y(P[i]),1.7,0,6.2832); cx.fill(); }
          cx.globalAlpha=1; cx.strokeStyle='#38bdf8'; cx.lineWidth=3; cx.beginPath(); cx.moveTo(a.X(M.ax[0]),a.Y(mo*M.ax[0]+bo)); cx.lineTo(a.X(M.ax[1]),a.Y(mo*M.ax[1]+bo)); cx.stroke();
          cx.fillStyle='#fb7185'; cx.beginPath(); cx.arc(a.X(0),a.Y(bo),6,0,6.2832); cx.fill();
          rotulo('b = '+fmt(bo,M.bd)+' '+M.yu+'  (la recta, cuando x = 0)',a.X(0)+10,a.Y(bo)-10,'#fb7185');
          var x1=M.ax1, y1=mo*x1+bo, x2=x1+d, y2=mo*x2+bo;
          cx.fillStyle='rgba(251,191,36,.18)'; cx.strokeStyle='#fbbf24'; cx.lineWidth=2; cx.setLineDash([5,4]);
          cx.beginPath(); cx.moveTo(a.X(x1),a.Y(y1)); cx.lineTo(a.X(x2),a.Y(y1)); cx.lineTo(a.X(x2),a.Y(y2)); cx.closePath(); cx.fill(); cx.stroke(); cx.setLineDash([]);
          rotulo('+'+d+' '+M.xu,(a.X(x1)+a.X(x2))/2,a.Y(y1)-8,'#fbbf24','center');
          rotulo(fmt(mo*d,M.yp)+' '+M.yu,a.X(x2)+8,(a.Y(y1)+a.Y(y2))/2+4,'#fbbf24');
          K('k-d',fmt(mo*d,M.yp+1)+' '+M.yu);
          msg.textContent=plantilla(M.frase_sube,{d:d,xu:M.xu,yu:M.yu,c:fmt(mo*d,M.yp+1)});
        };
        sl.addEventListener('input',pinta);
      }

      window.addEventListener('resize',pinta);
      pinta();
    }, function(){
      cuerpo.innerHTML='<div class="labr-falta">Todavía no están los datos reales de este gráfico. Sube el archivo <b>datos--'+(box.getAttribute('data-id')||'')+'.json</b> a la raíz del repositorio.</div>';
    });
  }
  $$('.grx').forEach(iniciaGraf);

  (function(){
    function lee(k){ try{ return localStorage.getItem(k); }catch(e){ return null; } }
    function pinta(){
      $$('.red[data-red]').forEach(function(r){
        var pid=r.getAttribute('data-red'), prev=true;
        $$('.rn',r).forEach(function(g){
          var i=g.getAttribute('data-i'), ok=lee('mm-ok:'+pid+':'+i)==='1', c=g.querySelector('circle');
          c.setAttribute('fill', ok?'#14532d':'#16213a'); c.setAttribute('stroke', ok?'#4ade80':(prev?'#38bdf8':'#22304a'));
          prev=ok;
          var ln=r.querySelector('.rl[data-i="'+(parseInt(i,10)-1)+'"]');
          if(ln){ ln.setAttribute('stroke', ok?'#38bdf8':'#22304a'); ln.setAttribute('stroke-width', ok?'2.4':'1.6'); }
        });
      });
    }
    pinta(); document.addEventListener('click',function(){ setTimeout(pinta,50); }); window.addEventListener('storage',pinta);
  })();

  /* ---- progreso por pasos y test (se guarda solo en este navegador) ---- */
  function lee(k){ try{ return window.localStorage.getItem(k); }catch(e){ return null; } }
  function guarda(k,v){ try{ window.localStorage.setItem(k,v); }catch(e){} }
  function pintaProgreso(){
    var lis=$$('li[data-paso]'); if(!lis.length) return;
    var hechos=0;
    lis.forEach(function(li){
      var ok=lee('mm-ok:'+li.getAttribute('data-paso'))==='1';
      li.classList.toggle('hecho',ok); if(ok) hechos++;
    });
    var p=$('.prog'); if(!p) return;
    $('.prog-n',p).textContent=hechos;
    $('.prog-barra i',p).style.width=Math.round(100*hechos/lis.length)+'%';
  }
  pintaProgreso();
  $$('button.copiar').forEach(function(b){
    b.addEventListener('click',function(){
      var pre=b.parentNode.querySelector('pre'); if(!pre||!navigator.clipboard) return;
      navigator.clipboard.writeText(pre.textContent).then(function(){ b.textContent='Copiado ✓'; setTimeout(function(){ b.textContent='Copiar'; },1500); });
    });
  });
  var marcar=$('#marcar-paso');
  if(marcar){
    var clave=marcar.getAttribute('data-clave');
    var pinta=function(){
      var ok=lee('mm-ok:'+clave)==='1';
      marcar.textContent= ok ? '✓ Paso completado (pulsa para desmarcar)' : 'Marcar este paso como completado';
      marcar.classList.toggle('verde',ok);
    };
    pinta();
    marcar.addEventListener('click',function(){ guarda('mm-ok:'+clave, lee('mm-ok:'+clave)==='1' ? '0' : '1'); pinta(); });
  }
  var test=$('#test');
  if(test){
    var datos=JSON.parse($('#test-datos').textContent);
    var cuerpo=$('#test-cuerpo');
    var mezcla=function(a){ a=a.slice(); for(var i=a.length-1;i>0;i--){ var j=Math.floor(Math.random()*(i+1)); var t=a[i]; a[i]=a[j]; a[j]=t; } return a; };
    var texto=function(s){ var d=document.createElement('span'); d.textContent=s; return d; };
    var nuevo=function(){
      var preg=mezcla(datos.preguntas).slice(0,datos.cuantas||8);
      cuerpo.innerHTML='';
      var form=document.createElement('form');
      preg.forEach(function(q,i){
        var opts=mezcla([{t:q.ok,ok:true}].concat(q.mal.map(function(m){ return {t:m,ok:false}; })));
        var div=document.createElement('div'); div.className='pregunta';
        var p=document.createElement('p'); p.textContent=(i+1)+'. '+q.q; div.appendChild(p);
        opts.forEach(function(o){
          var l=document.createElement('label'); var r=document.createElement('input');
          r.type='radio'; r.name='q'+i; r.setAttribute('data-ok',o.ok?'1':'0');
          l.appendChild(r); l.appendChild(texto(o.t)); div.appendChild(l);
        });
        var e=document.createElement('p'); e.className='exp'; e.hidden=true; e.textContent=q.exp; div.appendChild(e);
        form.appendChild(div);
      });
      var b=document.createElement('button'); b.type='button'; b.className='boton'; b.textContent='Corregir';
      form.appendChild(b); cuerpo.appendChild(form);
      var res=document.createElement('div'); cuerpo.appendChild(res);
      b.addEventListener('click',function(){
        var bien=0, sin=0;
        $$('.pregunta',form).forEach(function(div){
          var m=$('input:checked',div);
          div.classList.remove('ok','mal');
          $$('label',div).forEach(function(l){ l.classList.remove('marcada','correcta'); if($('input',l).getAttribute('data-ok')==='1') l.classList.add('correcta'); });
          if(!m){ sin++; return; }
          m.parentNode.classList.add('marcada');
          if(m.getAttribute('data-ok')==='1'){ bien++; div.classList.add('ok'); } else div.classList.add('mal');
          $('.exp',div).hidden=false;
        });
        if(sin){ res.className='resultado regular'; res.textContent='Te faltan '+sin+' pregunta(s) por contestar.'; return; }
        var pct=Math.round(100*bien/preg.length), apr=datos.aprobado||70;
        res.innerHTML='';
        res.className='resultado '+(pct>=apr?'bien':'regular');
        res.appendChild(texto(bien+' de '+preg.length+' ('+pct+' %). '+(pct>=apr?'¡Aprobado! Ya puedes marcar el paso como completado.':'Repasa la explicación de las falladas y vuelve a intentarlo con otras preguntas.')));
        if(pct>=apr && test.getAttribute('data-clave')){ guarda('mm-test:'+test.getAttribute('data-clave'),String(pct)); }
        var r=document.createElement('button'); r.type='button'; r.className='boton'; r.textContent='Repetir con otras preguntas';
        r.addEventListener('click',nuevo); res.appendChild(document.createElement('br')); res.appendChild(r);
        b.disabled=true;
      });
    };
    nuevo();
  }
  document.addEventListener('click',function(e){
    var a=e.target.closest ? e.target.closest('a.ver-pdf') : null;
    if(!a || e.ctrlKey || e.metaKey || e.shiftKey || e.button>0) return;
    if(typeof HTMLDialogElement==='undefined') return;
    e.preventDefault();
    if(!visor) crearVisor();
    $('.visor-titulo',visor).textContent=a.textContent;
    $('.visor-nueva',visor).setAttribute('href',a.getAttribute('href'));
    var marco=$('.visor-marco',visor); marco.innerHTML='';
    var f=document.createElement('iframe');
    f.setAttribute('title',a.textContent); f.setAttribute('src',a.getAttribute('href'));
    marco.appendChild(f);
    if(!visor.open) visor.showModal();
  });
})();
"""


# ----------------------------------------------------------------- utilidades
def limpiar_texto(s):
    s = html.unescape(s or "")
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def esc(s):
    return html.escape(s or "", quote=True)


def a_local(iso):
    return dt_iso(iso).astimezone(ZONA)


def fecha_corta(dt):
    return f"{dt.day} {MESES_CORTOS[dt.month - 1]} {dt.year}"


def fecha_larga(dt):
    return f"{DIAS[dt.weekday()].capitalize()} {dt.day} de {MESES[dt.month - 1]} de {dt.year}"


def id_articulo(enlace):
    return hashlib.sha1(enlace.encode("utf-8")).hexdigest()[:16]


def fecha_entrada(entrada, ahora):
    for clave in ("published_parsed", "updated_parsed", "created_parsed"):
        t = entrada.get(clave)
        if t:
            try:
                dt = datetime(*t[:6], tzinfo=timezone.utc)
                return ahora if dt > ahora + timedelta(days=1) else dt
            except Exception:
                continue
    return ahora


def enlace_seguro(u):
    """Solo http(s) o rutas relativas simples; evita enlaces tipo javascript:."""
    u = (u or "").strip()
    return u if re.match(r"^(https?://\S+|[\w./#-]+)$", u) else ""


# ----------------------------------------------------------------- relevancia y temas
def compilar(palabras):
    partes = []
    for p in palabras or []:
        p = p.strip().lower()
        if not p:
            continue
        fin = r"\b" if len(p) <= 3 else ""
        partes.append(r"\b" + re.escape(p) + fin)
    return re.compile("|".join(partes), re.IGNORECASE) if partes else None


def preparar_patrones(config):
    return {
        "relevancia": compilar(config.get("relevancia", [])),
        "reglas": [(r["tema"], compilar(r.get("palabras", [])))
                   for r in config.get("clasificacion", [])],
    }


def es_relevante(patrones, texto):
    p = patrones["relevancia"]
    return True if p is None else bool(p.search(texto))


def clasificar(texto, patrones, temas):
    for tema, pat in patrones["reglas"]:
        if tema in temas and pat and pat.search(texto):
            return tema
    return "ia" if "ia" in temas else next(iter(temas))


def dt_iso(iso):
    """Fecha ISO → datetime con zona horaria (si venía sin zona, se toma como UTC)."""
    d = datetime.fromisoformat(iso)
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


# ----------------------------------------------------------------- titulares repetidos
STOP_SIM = {"the", "and", "for", "with", "from", "that", "this", "into", "how", "new", "will",
            "una", "uno", "los", "las", "del", "que", "con", "para", "por", "sus", "como", "mas",
            "sobre", "este", "esta", "ante", "tras", "hay", "est", "are", "has", "have", "can"}


def _tokens(texto):
    t = unicodedata.normalize("NFKD", texto or "").encode("ascii", "ignore").decode().lower()
    return {w for w in re.findall(r"[a-z0-9]{3,}", t) if w not in STOP_SIM}


def agrupar_similares(articulos, umbral=0.5, horas=72):
    """Une titulares casi iguales de medios distintos. Recibe la lista ordenada de más
    nueva a más antigua; conserva el más reciente y anota en '_tambien' los otros medios."""
    kept, toks = [], []
    for a in articulos:
        t = _tokens(a.get("titulo_es") or a["titulo"]) | _tokens(a["titulo"])
        f = dt_iso(a["fecha"])
        dup = None
        if len(t) >= 3:
            for k, tk in zip(reversed(kept), reversed(toks)):
                if (dt_iso(k["fecha"]) - f).total_seconds() > horas * 3600:
                    break
                union = len(t | tk)
                if union and len(t & tk) / union >= umbral:
                    dup = k
                    break
        if dup is None:
            kept.append(a)
            toks.append(t)
        elif a["fuente"] != dup["fuente"]:
            otros = dup.setdefault("_tambien", [])
            if all(o["fuente"] != a["fuente"] for o in otros):
                otros.append({"fuente": a["fuente"], "enlace": a["enlace"]})
    return kept


def limitar_por_fuente_dia(items, maximo):
    cuenta, salida = defaultdict(int), []
    for a in items:
        clave = (a["fuente"], a["_dt"].date())
        if cuenta[clave] >= maximo:
            continue
        cuenta[clave] += 1
        salida.append(a)
    return salida


# ----------------------------------------------------------------- resúmenes semanales
def parsear_fecha(txt):
    return datetime.strptime(txt, "%Y-%m-%d")


def rango_semana(desde, hasta):
    d, h = parsear_fecha(desde), parsear_fecha(hasta)
    if d.year == h.year and d.month == h.month:
        return f"{d.day} al {h.day} de {MESES[h.month - 1]} de {h.year}"
    if d.year == h.year:
        return f"{d.day} de {MESES[d.month - 1]} al {h.day} de {MESES[h.month - 1]} de {h.year}"
    return (f"{d.day} de {MESES[d.month - 1]} de {d.year} al "
            f"{h.day} de {MESES[h.month - 1]} de {h.year}")


def cargar_resumenes(carpeta):
    """Lee data/resumenes/*.json (uno por semana). Ignora los mal formados."""
    resumenes = []
    if not carpeta.exists():
        return resumenes
    for f in sorted(carpeta.glob("*.json")):
        try:
            with open(f, encoding="utf-8") as fh:
                datos = json.load(fh)
            parsear_fecha(datos["desde"])
            parsear_fecha(datos["hasta"])
            if not isinstance(datos.get("temas"), dict):
                raise ValueError("falta el bloque 'temas'")
            resumenes.append(datos)
        except Exception as e:
            print(f"  [AVISO] Resumen {f.name} ignorado: {e}")
    resumenes.sort(key=lambda r: r["desde"], reverse=True)
    return resumenes


# ----------------------------------------------------------------- datos
def cargar_json(ruta, defecto):
    if ruta.exists():
        with open(ruta, encoding="utf-8") as f:
            return json.load(f)
    return defecto


def guardar_datos(ruta, articulos):
    ruta.parent.mkdir(parents=True, exist_ok=True)
    articulos = sorted(articulos, key=lambda a: a["fecha"], reverse=True)
    with open(ruta, "w", encoding="utf-8") as f:
        f.write("[\n")
        f.write(",\n".join(json.dumps(a, ensure_ascii=False, separators=(",", ":"))
                           for a in articulos))
        f.write("\n]\n")


def descargar(config, articulos, patrones):
    import feedparser  # solo hace falta para descargar; el resto del script no lo usa

    socket.setdefaulttimeout(25)
    ahora = datetime.now(timezone.utc)
    temas = config["temas"]
    conocidos = {a["id"] for a in articulos}
    nuevos_total = descartados_total = 0
    fallos = []

    for feed in config["feeds"]:
        nombre, url, tema_feed = feed["nombre"], feed["url"], feed["tema"]
        filtrar = bool(feed.get("filtrar"))
        maximo = feed.get("max", MAX_POR_FEED_DEFECTO)
        try:
            datos = feedparser.parse(url, agent=USER_AGENT)
        except Exception as e:
            fallos.append(nombre)
            print(f"  [ERROR] {nombre}: {e}")
            continue

        if not datos.entries:
            fallos.append(nombre)
            motivo = getattr(datos, "bozo_exception", "sin entradas")
            print(f"  [AVISO] {nombre}: sin entradas ({motivo})")
            continue

        nuevos = descartados = 0
        for e in datos.entries[:maximo]:
            enlace = (e.get("link") or "").strip()
            titulo = limpiar_texto(e.get("title"))
            if not enlace or not titulo:
                continue
            ident = id_articulo(enlace)
            if ident in conocidos:
                continue
            extracto = limpiar_texto(e.get("summary") or e.get("description"))[:RESUMEN_MAX]
            texto = f"{titulo} {extracto}"
            if filtrar and not es_relevante(patrones, texto):
                descartados += 1
                continue
            conocidos.add(ident)
            tema = tema_feed if tema_feed in temas else clasificar(texto, patrones, temas)
            art = {
                "id": ident,
                "titulo": titulo,
                "enlace": enlace,
                "fuente": nombre,
                "tema": tema,
                "fecha": fecha_entrada(e, ahora).isoformat(),
            }
            if filtrar:
                art["rel"] = True
            articulos.append(art)
            nuevos += 1
        nuevos_total += nuevos
        descartados_total += descartados
        print(f"  [OK] {nombre}: {nuevos} nuevos, {descartados} descartados por no ser relevantes")

    print(f"Total nuevos: {nuevos_total}. Descartados: {descartados_total}. "
          f"Feeds con problemas: {len(fallos)}")
    if fallos:
        print("  -> " + ", ".join(fallos))
    return articulos


def depurar(articulos, config, patrones):
    """Aplica las reglas actuales a lo ya guardado: quita lo irrelevante y recoloca
    lo que está en temas que ya no existen. Es idempotente."""
    temas = config["temas"]
    feeds = {f["nombre"]: f for f in config["feeds"]}
    limpios, quitados = [], 0
    for a in articulos:
        f = feeds.get(a["fuente"])
        filtrar = True if f is None else bool(f.get("filtrar"))
        tema_feed = f["tema"] if f and f["tema"] in temas else None
        if filtrar and not a.get("rel"):
            if not es_relevante(patrones, a["titulo"]):
                quitados += 1
                continue
            a["rel"] = True
            a["tema"] = tema_feed or clasificar(a["titulo"], patrones, temas)
        if f and f.get("tema") == "auto":
            a["tema"] = clasificar(a["titulo"], patrones, temas)
        elif a["tema"] not in temas:
            a["tema"] = tema_feed or clasificar(a["titulo"], patrones, temas)
        limpios.append(a)
    if quitados:
        print(f"Depuración: {quitados} titulares antiguos quitados por no ser relevantes.")
    return limpios


# ----------------------------------------------------------------- traducción
PALABRAS_ES = {"el", "la", "los", "las", "de", "del", "que", "en", "y", "con", "para", "por",
               "una", "un", "se", "su", "al", "lo", "más", "como", "es", "sobre", "este", "esta",
               "sus", "entre", "ya", "hay", "tras", "ante"}
MAX_TRADUCCIONES = 400  # por ejecución


def es_castellano(texto):
    palabras = re.findall(r"[a-záéíóúüñ]+", texto.lower())
    if not palabras:
        return False
    aciertos = sum(1 for p in palabras if p in PALABRAS_ES)
    return aciertos >= 2 and aciertos / len(palabras) >= 0.15


def _traduccion_en_es(traduccion):
    idiomas = traduccion.get_installed_languages()
    en = next((i for i in idiomas if i.code == "en"), None)
    es = next((i for i in idiomas if i.code == "es"), None)
    return en.get_translation(es) if en and es else None


def crear_traductor():
    """Traductor offline inglés→castellano con Argos Translate (gratuito).
    Devuelve una función texto→texto, o None si no está disponible."""
    try:
        import argostranslate.package as paquete
        import argostranslate.translate as traduccion

        tr = _traduccion_en_es(traduccion)
        if tr is None:
            print("  Descargando el modelo de traducción inglés→castellano…")
            paquete.update_package_index()
            pk = next((p for p in paquete.get_available_packages()
                       if p.from_code == "en" and p.to_code == "es"), None)
            if pk is None:
                raise RuntimeError("no hay paquete en→es en el índice")
            paquete.install_from_path(pk.download())
            tr = _traduccion_en_es(traduccion)
        if tr is None:
            raise RuntimeError("el modelo en→es no quedó disponible tras instalarlo")
        return tr.translate
    except Exception as e:
        print(f"  [AVISO] Traducción no disponible: {e}")
        return None


def necesita_traduccion(a, feeds):
    if a.get("titulo_es") or a.get("idioma") == "es":
        return False
    f = feeds.get(a["fuente"])
    if (f and f.get("idioma") == "es") or es_castellano(a["titulo"]):
        a["idioma"] = "es"
        return False
    return True


def traducir_titulares(articulos, config, traductor=None):
    """Añade 'titulo_es' a los titulares que no están en castellano. El original se conserva."""
    feeds = {f["nombre"]: f for f in config["feeds"]}
    pendientes = [a for a in articulos if necesita_traduccion(a, feeds)]
    if not pendientes:
        return 0
    pendientes.sort(key=lambda a: a["fecha"], reverse=True)
    pendientes = pendientes[:MAX_TRADUCCIONES]
    if traductor is None:
        traductor = crear_traductor()
    if traductor is None:
        print(f"  [AVISO] Sin traductor: {len(pendientes)} titulares quedan en su idioma original.")
        return 0
    hechos = errores = 0
    for a in pendientes:
        try:
            t = (traductor(a["titulo"]) or "").strip()
        except Exception as e:
            errores += 1
            print(f"  [AVISO] No se pudo traducir un titular: {e}")
            if errores >= 5:
                print("  [AVISO] Demasiados errores; se detiene la traducción en esta ejecución.")
                break
            continue
        if not t or t.lower() == a["titulo"].lower():
            a["idioma"] = "es"  # nombres propios u otro caso sin cambios: no reintentar
        else:
            a["titulo_es"] = t[:300]
        hechos += 1
    print(f"Titulares traducidos: {hechos}.")
    return hechos


# ----------------------------------------------------------------- borrador semanal
def escribir_borrador(articulos, config, ruta):
    """Escribe en 'ruta' (Markdown) los titulares de los últimos 7 días completos,
    agrupados por tema, listos para pegar en una conversación y redactar el resumen."""
    temas = config["temas"]
    hoy = datetime.now(ZONA).date()
    hasta = hoy - timedelta(days=1)
    desde = hasta - timedelta(days=6)
    d, h = desde.isoformat(), hasta.isoformat()
    semana = sorted((a for a in articulos if desde <= a_local(a["fecha"]).date() <= hasta),
                    key=lambda a: a["fecha"], reverse=True)
    dueno = os.environ.get("GITHUB_REPOSITORY_OWNER", "")
    repo = os.environ.get("GITHUB_REPOSITORY", "")
    aviso = f"@{dueno} " if dueno else ""
    enlace_subida = (f"https://github.com/{repo}/new/main?filename=data/resumenes/{d}.json"
                     if repo else f"data/resumenes/{d}.json")

    lineas = [
        f"{aviso}Borrador de la semana del {rango_semana(d, h)}: {len(semana)} titulares.",
        "",
        "**Cómo usarlo**",
        "1. Copia todo este mensaje en una conversación con Claude y escribe: "
        "«Redacta el resumen semanal por temas, en castellano y con enlaces a las fuentes».",
        "2. Revisa con calma lo que te devuelva.",
        f"3. Súbelo como `data/resumenes/{d}.json`: {enlace_subida}",
        "",
        "---",
    ]
    for clave, nombre in temas.items():
        propios = [a for a in semana if a["tema"] == clave]
        lineas += ["", f"## {nombre} ({len(propios)})"]
        if not propios:
            lineas.append("_Sin titulares esta semana._")
        for a in propios[:30]:
            titulo = (a.get("titulo_es") or a["titulo"]).replace("[", "(").replace("]", ")")
            lineas.append(f"- [{titulo}]({a['enlace']}) — {a['fuente']} · "
                          f"{a_local(a['fecha']).day} {MESES_CORTOS[a_local(a['fecha']).month - 1]}")
        if len(propios) > 30:
            lineas.append(f"- … y {len(propios) - 30} más.")
    plantilla = {"desde": d, "hasta": h,
                 "temas": {k: {"resumen": "", "fuentes": []} for k in temas}}
    lineas += ["", "---", "", "**Plantilla del archivo**", "```json",
               json.dumps(plantilla, ensure_ascii=False, indent=2), "```"]
    Path(ruta).write_text("\n".join(lineas) + "\n", encoding="utf-8")
    print(f"Borrador escrito en {ruta} con {len(semana)} titulares.")


# ----------------------------------------------------------------- sitio
class Sitio:
    def __init__(self, config, articulos, salida, resumenes=None):
        sitio = config["sitio"]
        self.cfg = config
        self.temas = config["temas"]
        self.descripciones = config.get("descripciones", {})
        self.titulo = sitio["titulo"]
        self.subtitulo = sitio.get("subtitulo", "")
        self.lema = sitio.get("lema", "")
        self.autor = sitio.get("autor", "")
        goat = (sitio.get("goatcounter") or "").strip().lower()
        self.goat = goat if re.fullmatch(r"[a-z0-9-]+", goat) else ""
        form = (sitio.get("formulario") or "").strip()
        self.formulario = form if form.startswith("https://") else ""
        self.articulos = sorted(articulos, key=lambda a: a["fecha"], reverse=True)
        for a in self.articulos:
            a.pop("_tambien", None)
        self.articulos = agrupar_similares(self.articulos)
        self.recursos = {}
        for r in config.get("recursos", []):
            if not re.fullmatch(r"[a-z0-9-]+", r.get("id", "")):
                continue
            ini, subs = 1, {}
            for sm in r.get("submodulos", []):
                subs[sm["n"]] = (ini, sm.get("paginas", 1))
                ini += sm.get("paginas", 1)
            for alt in [r.get("archivo", "")] + list(r.get("alternativos", [])):
                if self.localizar_recurso(alt):
                    r = dict(r, archivo=alt)
                    break
            if not self.localizar_recurso(r.get("archivo", "")):
                for carpeta in (RAIZ, RAIZ / "recursos"):
                    for f in sorted(carpeta.glob("*.pdf")) if carpeta.is_dir() else []:
                        norm = re.sub(r"[^a-z0-9]+", " ", unicodedata.normalize("NFKD", f.name.lower()).encode("ascii", "ignore").decode())
                        if r.get("palabra") and not re.search(r.get("palabra"), norm):
                            continue
                        if ("modulo" in norm and "nivel" in norm) or ("regresion" in norm and ("modulo" in norm or "nivel" in norm or "lineal" in norm)):
                            r = dict(r, archivo=f.name)
                            break
            r = dict(r, _subs=subs, _total=ini - 1, _existe=True, _copiado=self.localizar_recurso(r.get("archivo", "")) is not None)
            self.recursos[r["id"]] = r
        self.ayudas = cargar_json(RAIZ / "ayuda.json", {})
        if not isinstance(self.ayudas, dict):
            self.ayudas = {}
        self.proyectos = [p for p in config.get("proyectos", [])
                          if re.fullmatch(r"[a-z0-9-]+", p.get("id", ""))]
        self.resumenes = resumenes or []
        self.ultimo = self.resumenes[0] if self.resumenes else None
        self.salida = salida
        self.ahora = datetime.now(timezone.utc)
        for a in self.articulos:
            a["_dt"] = a_local(a["fecha"])

    # -- piezas comunes
    def color(self, tema):
        return COLORES.get(tema, "#94a3b8")

    def escribir(self, ruta_rel, contenido):
        ruta = self.salida / ruta_rel
        ruta.parent.mkdir(parents=True, exist_ok=True)
        ruta.write_text(contenido, encoding="utf-8")

    def pagina(self, titulo, cuerpo, raiz, activo="", buscador=False, descripcion=""):
        noticiero = activo in self.temas or activo in ("noticias", "tendencias", "resumenes", "archivo")
        def act(k):
            return ' class="activo"' if k == activo else ""

        temas_html = "".join(
            f'<a href="{raiz}tema/{k}.html" style="--c:{self.color(k)}">'
            f'<span class="punto"></span>{esc(n)}</a>' for k, n in self.temas.items())
        desplegable_act = " activo" if (activo in self.temas or activo in ("noticias", "tendencias", "resumenes", "archivo")) else ""
        enlaces = [
            f'<a href="{raiz}index.html"{act("portada")}>Portada</a>',
            f'<a href="{raiz}proyectos.html"{act("proyectos")}>Proyectos</a>',
            f'<a href="{raiz}retos.html"{act("retos")}>Retos de datos</a>',
            f'<a href="{raiz}tu-contra-la-ia.html"{act("juego")}>Tú contra la IA</a>',
            *([f'<a href="{raiz}biblioteca.html"{act("biblioteca")}>Biblioteca</a>'] if self.recursos else []),
            f'<details class="desplegable{desplegable_act}"><summary>Noticias</summary>'
            f'<div class="panel"><a href="{raiz}noticias.html">Todas las noticias</a>{temas_html}<span class="sep"></span>'
            f'<a href="{raiz}tendencias.html"{act("tendencias")}>Tendencias</a>'
            f'<a href="{raiz}resumenes.html"{act("resumenes")}>Resúmenes</a>'
            f'<a href="{raiz}archivo/index.html"{act("archivo")}>Archivo</a></div></details>',
            f'<a href="{raiz}sobre.html"{act("sobre")}>Sobre el proyecto</a>',
        ]
        if self.formulario:
            enlaces.append(f'<a href="{esc(self.formulario)}" target="_blank" '
                           f'rel="noopener noreferrer">Contacto</a>')
        menu = "".join(enlaces)

        caja = ('<div class="buscador"><input id="buscar" type="search" '
                'placeholder="Buscar en los titulares de esta página…" '
                'autocomplete="off"></div>') if buscador else ""
        partes = self.titulo.rsplit(" ", 1)
        marca = (f'{esc(partes[0])} <span>{esc(partes[1])}</span>'
                 if len(partes) == 2 else esc(self.titulo))
        n_guias = sum(1 for pp in self.proyectos if any(a.get("secciones") for a in (self.ayudas.get(pp["id"]) or {}).values() if isinstance(a, dict)))
        stats = ('<p class="stats-cab">'
                 f'<span><b>{len(self.proyectos)}</b> proyectos</span>'
                 f'<span><b>{n_guias}</b> con guía completa</span>'
                 f'<span><b>{(len(self.casos_juego()) + len(self.casos_clas())) if hasattr(self, "casos_juego") else 0}</b> casos reales en el juego</span></p>')
        lema = f'<p class="lema">{esc(self.lema)}</p>' if self.lema else ""
        sub = f'<p class="subtitulo">{esc(self.subtitulo)}</p>' if self.subtitulo else ""
        autor = f'<p class="autor">por <b>{esc(self.autor)}</b></p>' if self.autor else ""
        ahora_l = self.ahora.astimezone(ZONA)
        actualizado = fecha_corta(ahora_l) + ahora_l.strftime(", %H:%M")
        pie_txt = (f"Actualizado automáticamente: {actualizado}. Titulares y enlaces a las fuentes originales, cuyo "
                   "contenido pertenece a cada medio. Los titulares en inglés se traducen automáticamente (el original "
                   "aparece al pasar el cursor). Los resúmenes semanales son elaboración propia. "
                   "Contenido divulgativo: no sustituye el consejo médico ni profesional.") if noticiero else \
                  "Conocimiento técnico, experimentación y tecnología aplicada. Proyecto independiente, gratuito y en castellano."
        pie_txt += f' · <a href="{raiz}datos-y-licencias.html">Datos y licencias</a>'
        autor_pie = f' · <span class="nombre">{esc(self.autor)}</span>' if self.autor else ""
        contacto = (f' · <a href="{esc(self.formulario)}" target="_blank" '
                    f'rel="noopener noreferrer">Enviar comentario</a>') if self.formulario else ""
        contador = (f'<script data-goatcounter="https://{self.goat}.goatcounter.com/count" '
                    f'async src="//gc.zgo.at/count.js"></script>') if self.goat else ""
        desc_meta = esc(descripcion or self.subtitulo)
        return f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(titulo)} · {esc(self.titulo)}</title>
<meta name="description" content="{desc_meta}">
<meta name="theme-color" content="#0b1220">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(titulo)} · {esc(self.titulo)}">
<meta property="og:description" content="{desc_meta}">
<link rel="icon" href="{FAVICON}">
<link rel="stylesheet" href="{raiz}estilo.css">
</head><body>
<header class="sitio"><div class="contenedor"><div class="hero">
<a class="logo" href="{raiz}index.html" aria-label="{esc(self.titulo)}, inicio">{LOGO_SVG}</a>
<div><h1><a href="{raiz}index.html">{marca}</a></h1>{lema}{sub}{autor}{stats}</div>
</div></div></header>
<div class="barra"><div class="contenedor"><nav class="menu">{menu}</nav></div></div>
<main><div class="contenedor">
{caja}
{cuerpo}
</div></main>
<footer class="pie"><div class="contenedor">
{esc(self.titulo)}{autor_pie}{contacto}<br>
{pie_txt}
</div></footer>
<script src="{raiz}interactivo.js" defer></script>
{contador}
</body></html>"""

    def item(self, a, con_fecha=True, con_tema=False):
        nuevo = ""
        if self.ahora - dt_iso(a["fecha"]) < timedelta(hours=48):
            nuevo = '<span class="nuevo">nuevo</span>'
        partes = []
        if con_tema:
            partes.append(f'<span class="etiqueta" style="--c:{self.color(a["tema"])}">'
                          f'{esc(self.temas.get(a["tema"], a["tema"]))}</span>')
        partes.append(esc(a["fuente"]))
        if con_fecha:
            partes.append(f'<time datetime="{esc(a["fecha"])}" data-iso="{esc(a["fecha"])}">'
                          f'{fecha_corta(a["_dt"])}</time>')
        meta = " · ".join(partes)
        titulo_es = a.get("titulo_es")
        texto_titulo = titulo_es or a["titulo"]
        pista = f' title="Original: {esc(a["titulo"])}"' if titulo_es else ""
        tambien = ""
        otros = [o for o in a.get("_tambien", []) if o["enlace"].startswith(("http://", "https://"))]
        if otros:
            tambien = ('<span class="tambien">También en: ' + ", ".join(
                f'<a href="{esc(o["enlace"])}" target="_blank" rel="noopener noreferrer">'
                f'{esc(o["fuente"])}</a>' for o in otros[:3]) + "</span>")
        ts = int(dt_iso(a["fecha"]).timestamp())
        return (f'<li class="item" data-tema="{esc(a["tema"])}" data-ts="{ts}" '
                f'style="--c:{self.color(a["tema"])}">'
                f'<a class="titular" href="{esc(a["enlace"])}" target="_blank" '
                f'rel="noopener noreferrer"{pista}>{esc(texto_titulo)}</a>'
                f'<span class="meta">{meta}{nuevo}</span>{tambien}</li>')

    def lista_por_dias(self, items):
        por_dia = defaultdict(list)
        for a in items:
            por_dia[a["_dt"].date()].append(a)
        salida = []
        for dia in sorted(por_dia, reverse=True):
            dt = datetime(dia.year, dia.month, dia.day)
            salida.append(f"<h3>{fecha_larga(dt)}</h3><ul class=\"lista\">"
                          + "".join(self.item(a, con_fecha=False) for a in por_dia[dia])
                          + "</ul>")
        return "".join(salida) or '<p class="vacio">Sin noticias.</p>'

    def chips_fuentes(self, fuentes):
        chips = []
        for f in (fuentes or [])[:4]:
            enlace = (f.get("enlace") or "").strip()
            nombre = f.get("fuente") or f.get("titulo") or "Fuente"
            if enlace.startswith(("http://", "https://")):
                chips.append(f'<a href="{esc(enlace)}" target="_blank" '
                             f'rel="noopener noreferrer">{esc(nombre)} ↗</a>')
        if not chips:
            return ""
        return '<div class="fuentes"><span>Fuentes:</span>' + "".join(chips) + "</div>"

    def resumen_de(self, clave, resumen_semana=None):
        r = resumen_semana or self.ultimo or {}
        t = (r.get("temas") or {}).get(clave) or {}
        return (t.get("resumen") or "").strip(), t.get("fuentes") or []

    # -- portada
    def conteo_semana(self, clave, dias):
        limite = self.ahora - timedelta(days=dias)
        return sum(1 for a in self.articulos if a["tema"] == clave
                   and dt_iso(a["fecha"]) >= limite)

    def seleccion_portada(self, propios, dias, maximo, max_fuente):
        limite = self.ahora - timedelta(days=dias)
        elegidos, por_fuente = [], defaultdict(int)
        for a in propios:
            if dt_iso(a["fecha"]) < limite:
                break
            if por_fuente[a["fuente"]] >= max_fuente:
                continue
            elegidos.append(a)
            por_fuente[a["fuente"]] += 1
            if len(elegidos) >= maximo:
                break
        if len(elegidos) < 3:
            for a in propios:
                if a not in elegidos:
                    elegidos.append(a)
                if len(elegidos) >= 3:
                    break
        return elegidos

    def tarjeta_tema(self, clave, nombre, dias):
        n = self.conteo_semana(clave, dias)
        texto, fuentes = self.resumen_de(clave)
        if texto:
            cuerpo = f'<p class="resumen">{esc(texto)}</p>' + self.chips_fuentes(fuentes)
        else:
            cuerpo = ('<p class="nota">Resumen semanal en preparación. '
                      'Pulsa para ver los titulares de este tema.</p>')
        return (f'<section class="tema-card bloque" id="{clave}" style="--c:{self.color(clave)}">'
                f'<a class="enlace-tema" href="tema/{clave}.html" '
                f'aria-label="Todas las noticias de {esc(nombre)}"></a>'
                f'<header><span class="punto"></span><h2>{esc(nombre)}</h2>'
                f'<span class="cuenta">{n} esta semana</span></header>'
                f'{cuerpo}<span class="mas">Ver las noticias →</span></section>')

    NIVEL_TXT = {"basico": "básico", "medio": "medio", "avanzado": "avanzado", "experto": "experto"}
    BLOQUES = (("regresion", "#38bdf8", "Regresión", "predecir un número"),
               ("clasificacion", "#fbbf24", "Clasificación", "decidir a qué grupo pertenece algo"),
               ("redes", "#c084fc", "Redes neuronales", "aprendizaje profundo"))

    NIVEL_DESC = {"basico": "Para empezar desde cero.",
                  "medio": "Un paso más: más variables y más modelos.",
                  "avanzado": "Técnicas más potentes y datos más difíciles."}
    NIVEL_COLOR = {"basico": "#4ade80", "medio": "#fbbf24", "avanzado": "#fb7185"}

    def categorias(self):
        return list(self.BLOQUES) + [("experto", "#fb7185", "Experto",
                                      "proyectos de toda índole, para cuando domines lo anterior")]

    def de_bloque(self, b, nv=None):
        return [p for p in self.proyectos if p.get("bloque") == b and (nv is None or p.get("nivel") == nv)]

    def cat_card(self, href, color, titulo, sub, n, items=None):
        lista = ('<ul class="mini">' + "".join(f"<li>{esc(t)}</li>" for t in items) + "</ul>") if items else ""
        return (f'<section class="tema-card" style="--c:{color}">'
                f'<a class="enlace-tema" href="{href}" aria-label="{esc(titulo)}"></a>'
                f'<header><span class="punto"></span><h2>{esc(titulo)}</h2>'
                f'<span class="cuenta">{n} proyectos</span></header>'
                f'<p class="resumen">{esc(sub[:1].upper() + sub[1:])}</p>{lista}'
                f'<span class="mas">Ver →</span></section>')

    def caja_ayuda_pdf(self, clave_nivel):
        rs = [r for r in self.recursos.values() if r.get("ayuda_nivel") == clave_nivel]
        rs += [r for r in self.recursos.values() if clave_nivel in r.get("ayuda_tambien", []) and r not in rs]
        out = []
        for r in rs:
            if r["_existe"]:
                href = "../recursos/" + quote(r["archivo"])
                txt = "Descargar PDF ↓"
                extra = ' download'
            else:
                href = "../biblioteca.html"
                txt = "Ver en la Biblioteca →"
                extra = ""
            out.append(f'<div class="btn-ayuda"><span style="font-size:1.6rem">📘</span><div><b>Ayuda: {esc(r["titulo"])}</b>'
                       f'<small>{esc(r.get("nota_boton") or "Apuntes en PDF para estudiar y consultar mientras haces los proyectos de este nivel.")}</small></div>'
                       f'<a href="{href}"{extra}>{txt}</a></div>')
        return "".join(out)

    def categorias_html(self, carpeta):
        out = []
        for clave, color, nombre, sub in self.categorias():
            ps = self.de_bloque(clave)
            if ps:
                out.append(self.cat_card(f"{carpeta}{clave}.html", color, nombre, sub, len(ps)))
        return f'<div class="cats">{"".join(out)}</div>'

    def paginas_bloques(self):
        for clave, color, nombre, sub in self.categorias():
            ps = self.de_bloque(clave)
            if not ps:
                continue
            if clave == "experto":
                cuerpo = ('<p class="migas"><a href="../proyectos.html">← Proyectos</a></p>'
                          f'<h2 style="--c:{color}">{esc(nombre)}<small>{esc(sub)}</small></h2>'
                          + f'<p class="intro-bloque">{esc(self.cfg.get("intros", {}).get(clave, ""))}</p>'
                          + '<div class="tarjetas">'
                          + "".join(self.tarjeta_proyecto(p, "") for p in ps) + "</div>")
                self.escribir(f"proyectos/{clave}.html", self.pagina(nombre, cuerpo, "../", "proyectos"))
                continue
            cards = []
            for nv in ("basico", "medio", "avanzado"):
                pn = self.de_bloque(clave, nv)
                if not pn:
                    continue
                cards.append(self.cat_card(f"{clave}-{nv}.html", self.NIVEL_COLOR[nv],
                                           f"Nivel {self.NIVEL_TXT[nv]}", self.NIVEL_DESC[nv],
                                           len(pn), [self.DIF.get(p.get("dificultad"), ("",))[0] + " " + p["titulo"] + (" · ⏱ " + p["tiempo"] if p.get("tiempo") else "") for p in pn]))
                cuerpo = ('<p class="migas"><a href="' + f'{clave}.html">← {esc(nombre)}</a></p>'
                          f'<h2 style="--c:{self.NIVEL_COLOR[nv]}">{esc(nombre)} · nivel {self.NIVEL_TXT[nv]}'
                          f'<small>{esc(self.NIVEL_DESC[nv])}</small></h2>'
                          + f'<p class="intro-bloque">{esc(self.cfg.get("intros_nivel", {}).get(f"{clave}-{nv}") or self.cfg.get("intros", {}).get(clave, ""))}</p>'
                          + '<p class="leyenda-dif">Dificultad dentro de este nivel: 🟢 Fácil · 🟡 Medio · 🔴 Avanzado. Todos los proyectos de un nivel son asequibles; la marca solo ayuda a elegir por dónde empezar.</p>'
                          + self.caja_ayuda_pdf(f"{clave}-{nv}")
                          + self.caja_aprenderas(self.cfg.get("aprenderas", {}).get(f"{clave}-{nv}"), "nivel")
                          + '<div class="tarjetas">'
                          + "".join(self.tarjeta_proyecto(p, "") for p in sorted(pn, key=lambda q: q.get("dificultad", 9))) + "</div>")
                self.escribir(f"proyectos/{clave}-{nv}.html",
                              self.pagina(f"{nombre}, nivel {self.NIVEL_TXT[nv]}", cuerpo, "../", "proyectos"))
            cuerpo = ('<p class="migas"><a href="../proyectos.html">← Proyectos</a></p>'
                      f'<h2 style="--c:{color}">{esc(nombre)}<small>{esc(sub)}</small></h2>'
                      f'<p class="intro-bloque">{esc(self.cfg.get("intros", {}).get(clave, ""))}</p>'
                      '<p class="desc">Elige un nivel.</p>'
                      f'<div class="cats">{"".join(cards)}</div>')
            self.escribir(f"proyectos/{clave}.html", self.pagina(nombre, cuerpo, "../", "proyectos"))

    def editorial(self):
        f = RAIZ / "editorial.json"
        if f.is_file():
            try:
                return json.loads(f.read_text(encoding="utf-8"))
            except ValueError:
                print("  [AVISO] editorial.json mal formado: se ignora.")
        return {}

    @staticmethod
    def _texto_art(a):
        return (str(a.get("titulo", "")) + " " + str(a.get("titulo_es", ""))).lower()

    def calcular_tendencias(self):
        """Cuenta en cuántos titulares aparece cada empresa, modelo o tecnología (7 y 30 días, y 7 días previos)."""
        ent = self.cfg.get("entidades", {})
        res = {}
        ahora = self.ahora
        grupos = {"s7": (ahora - timedelta(days=7), ahora + timedelta(days=1)),
                  "p7": (ahora - timedelta(days=14), ahora - timedelta(days=7)),
                  "m30": (ahora - timedelta(days=30), ahora + timedelta(days=1))}
        textos = [(dt_iso(a["fecha"]), self._texto_art(a)) for a in self.articulos]
        for cat, items in ent.items():
            filas = []
            for nombre, alias in items.items():
                pats = [re.compile(r"(?<![a-z0-9])" + re.escape(x.strip().lower()) + (r"" if x.endswith(" ") else r"")) for x in alias]
                cuenta = {k: 0 for k in grupos}
                for fecha, t in textos:
                    if any(p.search(t) for p in pats):
                        for k, (d0, d1) in grupos.items():
                            if d0 <= fecha < d1:
                                cuenta[k] += 1
                filas.append((nombre, cuenta))
            res[cat] = sorted(filas, key=lambda x: (-x[1]["s7"], -x[1]["m30"], x[0]))
        return res

    @staticmethod
    def flecha(c):
        if c["s7"] > c["p7"]:
            return '<span class="flecha-s" title="Más que la semana anterior">▲</span>'
        if c["s7"] < c["p7"]:
            return '<span class="flecha-b" title="Menos que la semana anterior">▼</span>'
        return '<span class="flecha-i" title="Igual que la semana anterior">＝</span>'

    def franja_revista(self):
        ed = self.editorial()
        nota = ed.get("nota_taller") or {}
        if nota.get("publicar"):
            lineas = "".join(f"<li>{esc(x)}</li>" for x in nota.get("lineas", []))
            enlace = (f'<p><a class="lnk" href="{esc(nota["enlace"])}">{esc(nota.get("enlace_texto", "Leer más →"))}</a></p>'
                      if nota.get("enlace") else "")
            principal = (f'<article class="rev-c"><span class="etq">{esc(nota.get("etiqueta", "La nota del taller"))}</span>'
                         f'<h3>{esc(nota.get("titulo", ""))}</h3><ul>{lineas}</ul>{enlace}</article>')
        else:
            cand = [a for a in self.articulos if a["tema"] == "aeronautica"] or self.articulos
            if cand:
                a = cand[0]
                titulo = a.get("titulo_es") or a["titulo"]
                principal = (f'<article class="rev-c"><span class="etq">Noticia destacada</span>'
                             f'<h3><a href="{esc(a["enlace"])}" target="_blank" rel="noopener noreferrer">{esc(titulo)}</a></h3>'
                             f'<p class="peq">{esc(a["fuente"])} · {esc(self.color_tema_nombre(a["tema"]))}</p></article>')
            else:
                principal = ('<article class="rev-c"><span class="etq">La nota del taller</span>'
                             '<h3>Próximamente</h3><p class="peq">Cada semana, un comentario sobre por qué importa una noticia o una técnica.</p></article>')
        # proyecto destacado
        pid = ed.get("proyecto_destacado") or ""
        pd = next((p for p in self.proyectos if p["id"] == pid), None)
        if pd is None:
            pd = next((p for p in self.proyectos if any(a.get("secciones") for a in (self.ayudas.get(p["id"]) or {}).values() if isinstance(a, dict))),
                      self.proyectos[0] if self.proyectos else None)
        proy = ""
        if pd:
            d = self.DIF.get(pd.get("dificultad"))
            proy = (f'<article class="rev-c"><span class="etq">Proyecto destacado</span><h3>{esc(pd["titulo"])}</h3>'
                    f'<p class="peq">{esc(pd.get("descripcion", ""))}</p>'
                    f'<p class="peq">{(d[0] + " " + d[1] + " · ") if d else ""}⏱ {esc(pd.get("tiempo", ""))}</p>'
                    f'<a class="lnk" href="proyectos/{esc(pd["id"])}.html">Abrir proyecto →</a></article>')
        # tendencias
        tr = self.calcular_tendencias()
        todas = [(n, c, cat) for cat, filas in tr.items() for n, c in filas if c["s7"] > 0]
        todas.sort(key=lambda x: (-x[1]["s7"], x[0]))
        if todas:
            li = "".join(f'<li><span>{esc(n)}</span><span>{c["s7"]} {self.flecha(c)}</span></li>' for n, c, _ in todas[:5])
        else:
            li = '<li><span class="peq">Aún sin datos suficientes.</span></li>'
        tend = (f'<article class="rev-c tend-mini"><span class="etq">Tendencias de la semana</span><ul>{li}</ul>'
                '<a class="lnk" href="tendencias.html">Ver todas las tendencias →</a></article>')
        return (f'<section class="revista">{principal}<div class="rev-col">{proy}{tend}</div></section>')

    def color_tema_nombre(self, tema):
        return self.temas.get(tema, tema)

    def sectores_html(self):
        dias = self.cfg["sitio"].get("dias_portada", 7)
        out = []
        for sct in self.cfg.get("sectores", []):
            t = sct["tema"]
            n = self.conteo_semana(t, dias)
            areas = {x.lower() for x in sct.get("areas", [])}
            npro = sum(1 for p in self.proyectos if (p.get("area") or "").strip().lower() in areas)
            partes = [f"{n} noticia" + ("s" if n != 1 else "") + " esta semana"]
            if npro:
                partes.append(f"{npro} proyecto" + ("s" if npro != 1 else ""))
            out.append(f'<a class="sector{" principal" if sct.get("principal") else ""}" href="tema/{esc(t)}.html" style="--c:{self.color(t)}">'
                       f'<i>{sct.get("icono", "")}</i><h3>{esc(sct["titulo"])}</h3><p>{esc(sct.get("texto", ""))}</p>'
                       f'<small>{" · ".join(partes)}</small></a>')
        return ('<h2 id="sectores" style="--c:#38bdf8">Sectores que seguimos<small>donde la IA se encuentra con el taller y la industria</small></h2>'
                f'<div class="sectores">{"".join(out)}</div>')

    def pagina_tendencias(self):
        tr = self.calcular_tendencias()
        partes = ['<h2 style="--c:#a78bfa">Tendencias<small>qué empresas, modelos y tecnologías aparecen más en los titulares</small></h2>',
                  '<p class="desc">Se calcula automáticamente contando en cuántos titulares aparece cada nombre. '
                  'Es un termómetro de lo que se está hablando, no una medida de su calidad ni de su importancia real. '
                  'La flecha compara los últimos 7 días con los 7 anteriores.</p>']
        for cat, filas in tr.items():
            mx = max([c["s7"] for _, c in filas] + [1])
            mx30 = max([c["m30"] for _, c in filas] + [1])
            semana = "".join(f'<div class="barra-t"><span>{esc(n)}</span><div class="b"><span style="width:{100 * c["s7"] / mx:.0f}%"></span></div>'
                             f'<span>{c["s7"]} {self.flecha(c)}</span></div>' for n, c in filas if c["s7"] > 0) or '<p class="vacio">Sin menciones esta semana.</p>'
            mes = sorted(filas, key=lambda x: (-x[1]["m30"], x[0]))
            ranking = "".join(f'<div class="barra-t"><span>{i + 1}. {esc(n)}</span><div class="b"><span style="width:{100 * c["m30"] / mx30:.0f}%"></span></div>'
                              f'<span>{c["m30"]}</span></div>' for i, (n, c) in enumerate(mes[:8]) if c["m30"] > 0) or '<p class="vacio">Sin menciones este mes.</p>'
            partes.append(f'<section class="bloque"><h3>{esc(cat)}</h3><h4>Últimos 7 días</h4>{semana}<h4>Ranking de los últimos 30 días</h4>{ranking}</section>')
        self.escribir("tendencias.html", self.pagina("Tendencias", "".join(partes), "", "tendencias",
                      descripcion="Empresas, modelos y tecnologías más mencionados en los titulares de IA, robótica y aeronáutica."))

    # -- portada nueva: plataforma de conocimiento
    @staticmethod
    def _tiene_guia(ayuda):
        return any(a.get("secciones") for a in (ayuda or {}).values() if isinstance(a, dict))

    def foto(self, base):
        """Foto opcional de la portada: portada-<base>.jpg/.webp/.png en la raíz del repositorio."""
        cand = [RAIZ / f"portada-{base}.{e}" for e in ("jpg", "jpeg", "webp", "png")]
        if base == "hero":
            cand += sorted(RAIZ.glob("mente-maquina-portada*.[jpw]*"))
        for f in cand:
            if f.is_file():
                (self.salida / "img").mkdir(parents=True, exist_ok=True)
                destino = f"portada-{base}{f.suffix.lower()}"
                shutil.copyfile(f, self.salida / "img" / destino)
                return "img/" + destino
        return None

    def svg_hero_arte(self):
        """Ilustración de la portada hecha con datos reales de los proyectos (sin fotos de terceros)."""
        W, H = 640, 440
        pts, curva = [], []
        f1 = RAIZ / "datos--ruido-perfil-aerodinamico.json"
        f2 = RAIZ / "datos--bateria-nasa.json"
        try:
            d1 = json.loads(f1.read_text(encoding="utf-8"))
            pts = [(d1["t"][i], d1["p"][i]) for i in range(len(d1["t"])) if d1["e"][i] == 1]
        except (OSError, ValueError, KeyError):
            pass
        try:
            d2 = json.loads(f2.read_text(encoding="utf-8"))
            paso_c = max(1, len(d2["p"]) // 70)
            curva = d2["p"][::paso_c]
        except (OSError, ValueError, KeyError):
            pass
        o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Ilustración con datos reales: nube de puntos de real frente a predicho, '
             f'una red neuronal y la curva de degradación de una batería" xmlns="http://www.w3.org/2000/svg">',
             '<defs><radialGradient id="pg1" cx="62%" cy="42%" r="65%"><stop offset="0" stop-color="#38bdf8" stop-opacity=".30"/>'
             '<stop offset="1" stop-color="#38bdf8" stop-opacity="0"/></radialGradient>'
             '<linearGradient id="pg2" x1="0" x2="1"><stop offset="0" stop-color="#a78bfa"/><stop offset="1" stop-color="#4ade80"/></linearGradient>'
             '<filter id="pgl" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.2"/></filter></defs>',
             f'<rect width="{W}" height="{H}" rx="18" fill="#0d1628"/><rect width="{W}" height="{H}" rx="18" fill="url(#pg1)"/>']
        for g in range(1, 12):
            o.append(f'<line x1="{g * 54}" y1="0" x2="{g * 54}" y2="{H}" stroke="#22304a" stroke-opacity=".45"/>')
        for g in range(1, 9):
            o.append(f'<line x1="0" y1="{g * 50}" x2="{W}" y2="{g * 50}" stroke="#22304a" stroke-opacity=".45"/>')
        # nube de puntos real frente a predicho
        x0, y0, x1, y1 = 262, 44, 604, 340
        if pts:
            lo = min(min(a for a, _ in pts), min(b for _, b in pts))
            hi = max(max(a for a, _ in pts), max(b for _, b in pts))
            esc_ = (hi - lo) or 1
            o.append(f'<line x1="{x0}" y1="{y1}" x2="{x1}" y2="{y0}" stroke="#4ade80" stroke-opacity=".55" stroke-dasharray="5 6"/>')
            for i, (a, b) in enumerate(pts):
                cx = x0 + (a - lo) / esc_ * (x1 - x0)
                cy = y1 - (b - lo) / esc_ * (y1 - y0)
                err = min(abs(a - b) / 6.0, 1.0)
                col = "#4ade80" if err < .33 else ("#38bdf8" if err < .66 else "#a78bfa")
                anim = (f'<animate attributeName="opacity" values=".45;1;.45" dur="{3 + (i % 5)}s" begin="-{(i * 37) % 9}s" repeatCount="indefinite"/>'
                        if i % 4 == 0 else "")
                o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="3" fill="{col}" fill-opacity=".85">{anim}</circle>')
        # red neuronal (capas 2-4-4-1)
        capas = [(52, [150, 230]), (112, [110, 170, 230, 290]), (172, [110, 170, 230, 290]), (232, [190])]
        for (xa, ya), (xb, yb) in zip(capas, capas[1:]):
            for a in ya:
                for b in yb:
                    o.append(f'<line x1="{xa}" y1="{a}" x2="{xb}" y2="{b}" stroke="#38bdf8" stroke-opacity=".28"/>')
        o.append(f'<line x1="232" y1="190" x2="{x0 + 20}" y2="{(y0 + y1) // 2}" stroke="#4ade80" stroke-opacity=".6" stroke-width="1.6"/>')
        for k, (xx, ys) in enumerate(capas):
            for j, yy in enumerate(ys):
                col = "#4ade80" if k == len(capas) - 1 else "#38bdf8"
                o.append(f'<circle cx="{xx}" cy="{yy}" r="7" fill="#0d1628" stroke="{col}" stroke-width="2">'
                         f'<animate attributeName="r" values="7;8.6;7" dur="{3 + (j + k) % 3}s" begin="-{(j * 5 + k) % 4}s" repeatCount="indefinite"/></circle>')
        # curva de degradación de una batería
        if curva:
            lo, hi = min(curva), max(curva)
            rng = (hi - lo) or 1
            cx0, cx1, cy0, cy1 = 44, 600, 372, 424
            ps = " ".join(f"{cx0 + i * (cx1 - cx0) / (len(curva) - 1):.1f},{cy0 + (hi - v) / rng * (cy1 - cy0):.1f}" for i, v in enumerate(curva))
            o.append(f'<polyline points="{ps}" fill="none" stroke="#a78bfa" stroke-width="5" opacity=".45" filter="url(#pgl)"/>')
            o.append(f'<polyline points="{ps}" fill="none" stroke="url(#pg2)" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>')
        o.append('<g font-family="Inter,Segoe UI,sans-serif" font-size="11" fill="#9aa8bf">'
                 f'<text x="{x0}" y="{y0 - 12}">Real frente a predicho · {len(pts)} casos reales (NASA)</text>'
                 '<text x="44" y="364">Degradación de una batería · 821 ciclos reales</text>'
                 '<text x="44" y="104">Red neuronal</text></g></svg>')
        return "".join(o)

    # -- páginas de área (índices inteligentes)
    AREAS = {
        "inteligencia-artificial": dict(
            nombre="Inteligencia artificial", color="#c084fc",
            lema="Comprende cómo aprenden las máquinas, experimenta con modelos y desarrolla aplicaciones reales.",
            bloques=["redes"], extra=["ruido-perfil-aerodinamico", "motor-nasa", "asistente-manuales-rag", "vision-en-el-borde", "refuerzo-control", "gemelo-hibrido-motor"],
            fundamentos=[("Estadística y regresión: de la recta al error", "regresion-basico", "disp"),
                         ("Programación en Python con Colab", "", "plan"), ("Álgebra y cálculo para redes neuronales", "", "plan")],
            rutas=[("Aprendizaje automático", "regresion"), ("Clasificación", "clasificacion"), ("Redes neuronales", "redes")],
            lab=True, proximos=["Fundamentos de modelos y aprendizaje profundo", "Redes recurrentes y convolucionales paso a paso", "Asistentes con documentación técnica (RAG)"]),
        "ciencia-de-datos": dict(
            nombre="Ciencia de datos", color="#38bdf8",
            lema="Analiza, visualiza y predice con datos reales y abiertos, de la regresión simple a la clasificación.",
            bloques=["regresion", "clasificacion"], extra=["temperatura-series-jena"],
            fundamentos=[("Qué es una regresión y cómo se mide el error", "regresion-basico", "disp"),
                         ("Separar entrenamiento y examen sin hacer trampas", "regresion-medio", "disp"),
                         ("Evaluar por tiempo, no solo al azar", "regresion-avanzado", "disp")],
            rutas=[("Regresión", "regresion"), ("Clasificación", "clasificacion"), ("Series temporales y redes", "redes")],
            lab=True, proximos=["Agrupamiento (clustering)", "Detección de anomalías en producción", "Proyectos integradores con sensores propios"]),
        "robotica": dict(
            nombre="Robótica", color="#fbbf24",
            lema="Cómo perciben, deciden y se mueven las máquinas: de los sensores al control.",
            bloques=[], extra=["refuerzo-control", "vision-en-el-borde"],
            fundamentos=[("Sensores y señales", "", "plan"), ("Cinemática de un brazo", "", "plan"), ("Control: del PID al aprendizaje por refuerzo", "", "plan")],
            rutas=[("Percepción", ""), ("Cinemática y control", ""), ("Navegación", "")],
            lab=False, proximos=["Cinemática directa e inversa", "Control PID con simulación", "Navegación y planificación de rutas"]),
        "ingenieria-electronica": dict(
            nombre="Ingeniería y automatización", color="#4ade80",
            lema="Sensores, microcontroladores y sistemas embebidos para llevar los datos al mundo físico.",
            bloques=[], extra=["sensor-propio-esp32", "vision-en-el-borde"],
            fundamentos=[("Electrónica básica y medidas", "", "plan"), ("Microcontroladores: ESP32", "", "plan"), ("Sensores y adquisición de datos", "", "plan")],
            rutas=[("Electrónica básica", ""), ("Microcontroladores", ""), ("IA en el borde", "")],
            lab=False, proximos=["Sensor propio con ESP32", "Adquisición de datos y filtrado", "Modelos pequeños en microcontroladores"]),
        "aeronautica-mantenimiento": dict(
            nombre="Aeronáutica y mantenimiento inteligente", color="#fb7185",
            lema="Motores, baterías y fallos hidráulicos: la IA aplicada a la fiabilidad y al diagnóstico.",
            bloques=[], extra=["bateria-nasa", "motor-nasa", "ruido-perfil-aerodinamico", "emisiones-turbina-gas", "estado-circuito-hidraulico",
                               "enfriador-hidraulico-binario", "lstm-vida-util", "autoencoder-hidraulico", "linea-base-anomalias",
                               "cnn-espectrogramas-rodamientos", "gemelo-hibrido-motor"],
            fundamentos=[("Datos de mantenimiento: qué miden los sensores", "", "plan"), ("Vida útil restante (RUL)", "motor-nasa", "proy"),
                         ("Fiabilidad y estadística de fallos", "", "plan")],
            rutas=[("Vida útil y degradación", "bateria-nasa"), ("Diagnóstico de fallos", "estado-circuito-hidraulico"), ("Mantenimiento predictivo integrado", "gemelo-hibrido-motor")],
            lab=False, proximos=["Fiabilidad: Weibull y curvas de fallo", "Diagnóstico hidráulico con clasificación", "Gemelo híbrido de un motor"]),
    }
    ESTADO_TXT = {"disponible": "Disponible", "desarrollo": "En desarrollo", "planificado": "Planificado"}

    def estado_proyecto(self, p):
        if self._tiene_guia(self.ayudas.get(p["id"])):
            return "disponible"
        return "planificado"

    def insignia(self, est):
        return f'<span class="est est-{est}">{self.ESTADO_TXT[est]}</span>'

    def proyectos_area(self, a):
        ids, vistos, res = [], set(), []
        for b in a["bloques"]:
            ids += [p["id"] for p in self.de_bloque(b)]
        ids += a["extra"]
        for i in ids:
            p = next((q for q in self.proyectos if q["id"] == i), None)
            if p and i not in vistos:
                vistos.add(i); res.append(p)
        return res

    def escribir_leeme(self, pid, nom_csv):
        """README.txt de procedencia y licencia junto a cada CSV descargable (datos en licencias.json)."""
        try:
            lic = json.loads((RAIZ / "licencias.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return ""
        e = lic.get(pid) or {}
        if not e.get("autores"):
            return ""
        clara = bool(e.get("licencia_url"))
        t = ["INFORMACIÓN DEL DATASET", f"Nombre: {e['nombre']}", f"Autor: {e['autores']}", f"Año: {e['anio']}", "",
             "FUENTE ORIGINAL", e["fuente_origen"], e["url"], "",
             "REFERENCIA BIBLIOGRÁFICA", e["referencia"], *([f"DOI: {e['doi']}"] if e["doi"] else []), "",
             "LICENCIA", e["licencia"]]
        if clara:
            t.append(e["licencia_url"])
        t += ["", "DESCRIPCIÓN", e["descripcion"], "",
              "MODIFICACIONES DEL CONJUNTO ORIGINAL", e.get("modificaciones_origen") or "Ninguna conocida.", "",
              "USO EN MENTE MÁQUINA", e["uso"], "",
              "MODIFICACIONES REALIZADAS EN ESTE PROYECTO", e["modificaciones"], "",
              "ATRIBUCIÓN", f"Se reconoce la autoría de {e['autores']} y la procedencia de los datos de {e['fuente_origen']}."]
        if clara:
            t.append("El conjunto se utiliza y redistribuye bajo las condiciones de la licencia indicada arriba.")
        else:
            t.append("La ficha de origen no indica licencia: el conjunto se usa aquí con fines educativos y con atribución completa, a la espera de aclararlo con la fuente.")
        t += ["", f"Datos de licencia comprobados en la ficha de origen el {e.get('fecha','')}.", "Mente Máquina · https://pj1967.github.io/vida_util/"]
        nombre = re.sub(r"-parte1$", "", Path(nom_csv).stem) + "-LEEME.txt"
        (self.salida / "datos").mkdir(parents=True, exist_ok=True)
        (self.salida / "datos" / nombre).write_text("\n".join(t) + "\n", encoding="utf-8")
        return nombre

    def pagina_licencias(self):
        """Datos y licencias: tabla de todas las fuentes de datos, con el estado de verificación (licencias.json)."""
        try:
            lic = json.loads((RAIZ / "licencias.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            lic = {}
        def fila(clave, nombre, uso, url, texto_lic):
            e = lic.get(clave, {}) if isinstance(lic.get(clave, {}), dict) else {}
            licencia = e.get("licencia") or texto_lic or "Por determinar"
            ok = bool(e.get("comprobada"))
            fecha = f' <small>({esc(e["fecha"])})</small>' if ok and e.get("fecha") else ""
            est = (f'<span class="est est-disponible">Comprobada</span>{fecha}' if ok else '<span class="est est-planificado">Por comprobar</span>')
            u = enlace_seguro(url)
            fu = f'<a href="{esc(u)}" target="_blank" rel="noopener noreferrer">ficha de la fuente ↗</a>' if u.startswith("http") else "—"
            return (f'<tr><td><b>{esc(nombre)}</b></td><td>{uso}</td><td>{fu}</td><td>{esc(licencia)}</td><td>{est}</td></tr>')
        fp = []
        vistos = {}
        for p in self.proyectos:
            ds = p.get("dataset") or {}
            if not ds.get("nombre"):
                continue
            vistos.setdefault(ds["nombre"], {"url": ds.get("url"), "ids": [], "tit": [], "clave": p["id"]})
            vistos[ds["nombre"]]["ids"].append(p["id"]); vistos[ds["nombre"]]["tit"].append(p)
        for nombre, d in vistos.items():
            uso = "<br>".join(f'<a href="proyectos/{esc(p["id"])}.html">{esc(p["titulo"])}</a>' for p in d["tit"][:3]) + (f'<br><small>y {len(d["tit"]) - 3} más</small>' if len(d["tit"]) > 3 else "")
            fp.append(fila(d["clave"], nombre, uso, d["url"], ""))
        fc = []
        for c in sorted(self.casos_juego(), key=lambda c: c["titulo"]):
            fc.append(fila(c["id"], c["fuente"], f'<a href="tu-contra-la-ia.html#catalogo">{esc(c["titulo"])}</a>', "", c.get("licencia", "")))
        for c in sorted(self.casos_clas(), key=lambda c: c["titulo"]):
            fc.append(fila("clas-" + c["id"], c["fuente"], f'<a href="tu-contra-la-ia.html#catalogo">{esc(c["titulo"])}</a>', "", c.get("licencia", "")))
        cab = "<thead><tr><th>Conjunto de datos</th><th>Se usa en</th><th>Fuente</th><th>Licencia</th><th>Estado</th></tr></thead>"
        n_ok = sum(1 for k, v in lic.items() if isinstance(v, dict) and v.get("comprobada"))
        total = len(fp) + len(fc)
        cuerpo = ('<h1>Datos y licencias</h1>'
                  '<p class="desc">Mente Máquina solo usa datos reales y abiertos. Aquí está cada fuente, quién la publica, con qué licencia y si esa licencia ya está comprobada '
                  'en la ficha original. Donde pone <b>Por comprobar</b>, la licencia indicada es la que anuncia la fuente y aún no está confirmada a mano.</p>'
                  f'<p class="desc"><b>{n_ok}</b> licencias comprobadas de {total} filas.</p>'
                  '<h2 style="--c:#38bdf8">Proyectos del curso</h2><div class="jg-tabla"><table>' + cab + f'<tbody>{"".join(fp)}</tbody></table></div>'
                  '<h2 style="--c:#4ade80">Casos de «Tú contra la IA»</h2><div class="jg-tabla"><table>' + cab + f'<tbody>{"".join(fc)}</tbody></table></div>'
                  '<p class="desc">Si encuentras un error o un dato mal atribuido, escríbeme desde la página «Sobre el proyecto».</p>')
        self.escribir("datos-y-licencias.html", self.pagina("Datos y licencias", cuerpo, "", "sobre",
                      descripcion="Fuentes, licencias y verificación de todos los conjuntos de datos usados en Mente Máquina."))

    def paginas_areas(self):
        orden = ["disponible", "desarrollo", "planificado"]
        for clave, a in self.AREAS.items():
            pr = self.proyectos_area(a)
            estados = [self.estado_proyecto(p) for p in pr]
            nd = estados.count("disponible")
            img = self.foto_area(clave)
            fondo = f' style="--foto:url({img})"' if img else ""
            hero = (f'<section class="pt-hero ar-hero{" con-foto" if img else ""}"{fondo}>'
                    f'<div class="pt-txt"><span class="pt-eyebrow" style="color:{a["color"]}">Área de conocimiento</span>'
                    f'<h1 class="pt-h1">{esc(a["nombre"])}</h1><p class="pt-sub">{esc(a["lema"])}</p>'
                    f'<ul class="pt-cifras"><li><b>{nd}</b> proyectos disponibles</li><li><b>{len(pr) - nd}</b> en el plan</li></ul></div></section>')
            leyenda = ('<p class="ar-ley"><span class="est est-disponible">Disponible</span> el contenido existe y se puede utilizar · '
                       '<span class="est est-desarrollo">En desarrollo</span> hay material parcial · '
                       '<span class="est est-planificado">Planificado</span> está previsto, aún no existe</p>')
            fl = []
            for tit, ref, tipo in a["fundamentos"]:
                if tipo == "plan" or not ref:
                    fl.append(f'<li>{esc(tit)} {self.insignia("planificado")}</li>')
                else:
                    href = f"../proyectos/{ref}.html"
                    fl.append(f'<li><a href="{href}">{esc(tit)}</a> {self.insignia("disponible")}</li>')
            sec1 = f'<h2 class="pt-h2" style="--c:{a["color"]}">01 · Fundamentos<small>lo esencial antes de empezar</small></h2><ul class="ar-lista">{"".join(fl)}</ul>'
            rl = []
            for tit, ref in a["rutas"]:
                if ref in ("regresion", "clasificacion", "redes"):
                    pn = self.de_bloque(ref)
                    ng = sum(1 for p in pn if self._tiene_guia(self.ayudas.get(p["id"])))
                    est = "disponible" if ng == len(pn) and pn else ("desarrollo" if ng else "planificado")
                    rl.append(f'<a class="ar-ruta" href="../proyectos/{ref}.html" style="--c:{a["color"]}"><b>{esc(tit)}</b>'
                              f'<small>{ng} de {len(pn)} proyectos con guía</small>{self.insignia(est)}</a>')
                else:
                    pj = next((q for q in self.proyectos if q["id"] == ref), None) if ref else None
                    if pj:
                        est = self.estado_proyecto(pj)
                        rl.append(f'<a class="ar-ruta" href="../proyectos/{pj["id"]}.html" style="--c:{a["color"]}"><b>{esc(tit)}</b>'
                                  f'<small>empieza por: {esc(pj["titulo"])}</small>{self.insignia(est)}</a>')
                    else:
                        rl.append(f'<div class="ar-ruta" style="--c:{a["color"]}"><b>{esc(tit)}</b><small>ruta prevista</small>{self.insignia("planificado")}</div>')
            sec2 = f'<h2 class="pt-h2" style="--c:{a["color"]}">02 · Rutas de aprendizaje<small>el orden recomendado</small></h2><div class="ar-rutas">{"".join(rl)}</div>'
            if pr:
                prs = sorted(pr, key=lambda p: (orden.index(self.estado_proyecto(p)), p.get("dificultad", 9)))
                tarj = "".join(f'<div class="ar-pw">{self.insignia(self.estado_proyecto(p))}{self.tarjeta_proyecto(p, "../")}</div>' for p in prs)
                sec3 = f'<h2 class="pt-h2" style="--c:{a["color"]}">03 · Proyectos prácticos<small>con nivel, duración, código y resultados</small></h2><div class="rejilla">{tarj}</div>'
            else:
                sec3 = (f'<h2 class="pt-h2" style="--c:{a["color"]}">03 · Proyectos prácticos</h2><p class="ar-vacio">{self.insignia("planificado")} '
                        'Aún no hay proyectos propios en esta área.</p>')
            cj = [c for c in self.casos_juego() if clave in c.get("areas", "").split(",")]
            if cj:
                lis = "".join(f'<li><a href="../tu-contra-la-ia/regresion-basico.html?caso={esc(c["id"])}">{esc(c["titulo"])}</a> <small>· {esc(c.get("sector", ""))}</small></li>' for c in cj)
                sec4 = (f'<h2 class="pt-h2" style="--c:{a["color"]}">04 · Laboratorio<small>retos y experimentos interactivos</small></h2>'
                        f'<p class="ar-vacio">{self.insignia("disponible")} <a href="../tu-contra-la-ia.html#catalogo">Tú contra la IA</a>: {len(cj)} casos reales de esta área.</p>'
                        f'<ul class="ar-casos">{lis}</ul>')
            elif a["lab"]:
                sec4 = (f'<h2 class="pt-h2" style="--c:{a["color"]}">04 · Laboratorio<small>retos y experimentos interactivos</small></h2>'
                        f'<p class="ar-vacio">{self.insignia("disponible")} <a href="../tu-contra-la-ia.html">Tú contra la IA</a> y <a href="../retos.html">Retos de datos</a>.</p>')
            else:
                sec4 = (f'<h2 class="pt-h2" style="--c:{a["color"]}">04 · Laboratorio<small>retos y experimentos interactivos</small></h2>'
                        f'<p class="ar-vacio">{self.insignia("planificado")} Experimentos interactivos de esta área, aún por construir.</p>')
            sec5 = (f'<h2 class="pt-h2" style="--c:{a["color"]}">05 · Biblioteca<small>documentación, apuntes, ejercicios y referencias</small></h2>'
                    + (f'<p class="ar-vacio">{self.insignia("disponible")} <a href="../biblioteca.html">Ir a la biblioteca</a></p>' if self.recursos else
                       f'<p class="ar-vacio">{self.insignia("planificado")} Biblioteca en preparación.</p>'))
            sec6 = (f'<h2 class="pt-h2" style="--c:{a["color"]}">06 · Próximos desarrollos<small>contenidos previstos, claramente identificados</small></h2><ul class="ar-lista">'
                    + "".join(f"<li>{esc(t)} {self.insignia('planificado')}</li>" for t in a["proximos"]) + "</ul>")
            otras = "".join(f'<a href="{k}.html" style="--c:{v["color"]}">{esc(v["nombre"])}</a>' for k, v in self.AREAS.items() if k != clave)
            nav = f'<nav class="ar-otras"><span>Otras áreas:</span>{otras}</nav>'
            self.escribir(f"areas/{clave}.html", self.pagina(a["nombre"], hero + leyenda + sec1 + sec2 + sec3 + sec4 + sec5 + sec6 + nav, "../", "areas",
                          descripcion=a["lema"]))

    def foto_area(self, clave):
        for ext in ("jpg", "jpeg", "png", "webp"):
            f = RAIZ / f"{clave}.{ext}"
            if f.is_file():
                (self.salida / "img").mkdir(parents=True, exist_ok=True)
                shutil.copyfile(f, self.salida / "img" / f.name)
                return "img/" + f.name
        return None

    DESCUBRIMIENTOS = [
        ("demanda-electrica", "#fbbf24", "La temperatura «no influye»… hasta que la miras bien",
         "Predecir la demanda eléctrica de España", "Regresión con grados de frío y calor, calendario y festivos",
         "Error de 75 a 29 GWh · R² de −0,29 a 0,81"),
        ("emisiones-turbina-gas", "#fb7185", "El modelo más sofisticado perdió el examen final",
         "Estimar las emisiones de una turbina de gas", "Boosting frente a Ridge y regresión lineal, evaluados por años",
         "Al azar 4,2 mg/m³; en un año nuevo 11,1, peor que la lineal (9,6)"),
        ("ruido-perfil-aerodinamico", "#38bdf8", "Un buen resultado depende de cómo se mida",
         "Predecir el ruido de un perfil de ala (NASA)", "Random Forest con validación por configuración",
         "1,8 dB al azar; 2,7 dB con perfiles que no ha visto"),
    ]

    def mini_dispersion(self, pid, color):
        try:
            d = json.loads((RAIZ / f"datos--{pid}.json").read_text(encoding="utf-8"))
            pts = [(d["t"][i], d["p"][i]) for i in range(len(d["t"])) if d["e"][i] == 1][:160]
        except (OSError, ValueError, KeyError):
            return ""
        if not pts:
            return ""
        lo = min(min(a for a, _ in pts), min(b for _, b in pts)); hi = max(max(a for a, _ in pts), max(b for _, b in pts)); r = (hi - lo) or 1
        o = ['<svg viewBox="0 0 240 90" aria-hidden="true"><rect width="240" height="90" fill="#0d1628"/>'
             f'<line x1="8" y1="82" x2="232" y2="8" stroke="{color}" stroke-opacity=".5" stroke-dasharray="4 4"/>']
        for a_, b_ in pts:
            o.append(f'<circle cx="{8 + (a_ - lo) / r * 224:.1f}" cy="{82 - (b_ - lo) / r * 74:.1f}" r="2" fill="{color}" fill-opacity=".8"/>')
        o.append("</svg>")
        return "".join(o)

    def portada(self):
        proyectos = self.proyectos
        n_total = len(proyectos)
        n_guias = sum(1 for p in proyectos if self._tiene_guia(self.ayudas.get(p["id"])))
        n_pasos = sum(len(p.get("pasos", [])) for p in proyectos if self._tiene_guia(self.ayudas.get(p["id"])))
        try:
            n_casos = len(self.casos_juego()) + len(self.casos_clas())
        except Exception:
            n_casos = 0
        primero = next((p for p in proyectos if self._tiene_guia(self.ayudas.get(p["id"]))), proyectos[0] if proyectos else None)
        foto = self.foto("hero")
        cls = "pt-hero con-foto" if foto else "pt-hero"
        estilo = f' style="--foto:url({foto})"' if foto else ""
        cta1 = (f'<a class="pt-btn pt-btn1" href="proyectos/{esc(primero["id"])}.html">Empezar el curso</a>' if primero else "")
        hero = (f'<section class="{cls}"{estilo}><div class="pt-txt"><span class="pt-eyebrow">Mente Máquina · Comprender. Experimentar. Construir.</span>'
                '<h1 class="pt-h1">Tecnología e ingeniería, desde los fundamentos hasta la <span>aplicación real</span></h1>'
                '<p class="pt-areas-l">Inteligencia artificial · Ciencia de datos · Robótica · Automatización · Aeronáutica</p>'
                '<p class="pt-sub">Aprende, experimenta y desarrolla soluciones tecnológicas mediante conocimientos científicos, '
                'proyectos prácticos y datos reales.</p>'
                f'<div class="pt-cta">{cta1}<a class="pt-btn pt-btn2" href="tu-contra-la-ia.html">Probar contra la IA</a></div>'
                f'<ul class="pt-cifras"><li><b>{n_guias}</b> proyectos con guía completa</li>'
                f'<li><b>{n_pasos}</b> pasos explicados</li>'
                f'<li><b>{n_casos}</b> casos reales en el juego</li>'
                '<li><b>100 %</b> gratis y en castellano</li></ul></div></section>')
        iconos = {
            "libro": '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M8 10c5-2 11-2 16 2v26c-5-4-11-4-16-2z"/><path d="M40 10c-5-2-11-2-16 2v26c5-4 11-4 16-2z"/></svg>',
            "codigo": '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="8" width="38" height="32" rx="5"/><path d="M17 20l-6 5 6 5M31 20l6 5-6 5M26 17l-4 16"/></svg>',
            "duelo": '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="14" cy="16" r="6"/><path d="M4 38c0-6 4-10 10-10s10 4 10 10"/><rect x="28" y="12" width="14" height="14" rx="3"/><path d="M32 18h2M36 18h2M31 31h8M35 26v5"/></svg>',
        }
        como = ('<h2 class="pt-h2" style="--c:#38bdf8">Cómo se aprende aquí<small>tres movimientos en cada proyecto</small></h2><div class="pt-como">'
                f'<article><i>{iconos["libro"]}</i><b>1 · Comprende</b><p>Cada paso empieza con una explicación sencilla, sin jerga, y con un gráfico para tocar.</p></article>'
                f'<article><i>{iconos["codigo"]}</i><b>2 · Experimenta</b><p>El código está comentado línea a línea y se ejecuta en Google Colab, con datos reales. Comprueba que tu resultado coincide.</p></article>'
                f'<article><i>{iconos["duelo"]}</i><b>3 · Compárate</b><p>Un test por paso y un juego, «Tú contra la IA», donde apuestas tu predicción y la comparas con el modelo.</p></article></div>')
        areas_def = [("inteligencia-artificial", "Inteligencia artificial", "Redes neuronales y aprendizaje automático, desde cero.", "areas/inteligencia-artificial.html", "#c084fc"),
                     ("ciencia-de-datos", "Ciencia de datos", "Analizar, visualizar y predecir con datos reales.", "areas/ciencia-de-datos.html", "#38bdf8"),
                     ("robotica", "Robótica", "Cómo perciben y se mueven las máquinas.", "areas/robotica.html", "#fbbf24"),
                     ("ingenieria-electronica", "Ingeniería y automatización", "Sensores, microcontroladores y sistemas embebidos.", "areas/ingenieria-electronica.html", "#4ade80"),
                     ("aeronautica-mantenimiento", "Aeronáutica y mantenimiento inteligente", "Motores, baterías y fallos: IA aplicada al mantenimiento.", "areas/aeronautica-mantenimiento.html", "#fb7185")]
        tar_a = []
        for k, (base, nom, txt, href, col) in enumerate(areas_def):
            ruta_img = self.foto_area(base)
            fondo = f' style="background-image:url({ruta_img})"' if ruta_img else ""
            tar_a.append(f'<a class="pt-area" href="{href}" style="--c:{col}"><span class="pt-area-img"{fondo}></span>'
                         f'<span class="pt-area-t"><b>{esc(nom)}</b><small>{esc(txt)}</small></span></a>')
        areas = ('<h2 class="pt-h2" style="--c:#c084fc">Áreas de conocimiento<small>una plataforma técnica, no solo ciencia de datos</small></h2>'
                 f'<div class="pt-areas">{"".join(tar_a)}</div>')
        # la ruta
        cols = []
        for clave, color, nombre, sub in self.BLOQUES:
            filas = []
            for nv in ("basico", "medio", "avanzado"):
                pn = self.de_bloque(clave, nv)
                if not pn:
                    continue
                ng = sum(1 for p in pn if self._tiene_guia(self.ayudas.get(p["id"])))
                est = (f'<em class="ok">{ng} de {len(pn)} con guía</em>' if ng else '<em>próximamente</em>')
                filas.append(f'<a class="pt-nv" href="proyectos/{clave}-{nv}.html" style="--n:{self.NIVEL_COLOR[nv]}">'
                             f'<span class="pt-pto"></span><b>{self.NIVEL_TXT[nv].capitalize()}</b>{est}</a>')
            img = self.foto(clave)
            cab = f'<div class="pt-fotob" style="background-image:url({img})"></div>' if img else ""
            cols.append(f'<section class="pt-col" style="--c:{color}">{cab}<h3><a href="proyectos/{clave}.html">{esc(nombre)}</a></h3>'
                        f'<p>{esc(sub[:1].upper() + sub[1:])}</p><div class="pt-nvs">{"".join(filas)}</div></section>')
        n_exp = len(self.de_bloque("experto"))
        ruta = ('<h2 class="pt-h2" style="--c:#4ade80">La ruta<small>de la regresión simple a las redes neuronales: tres familias, tres niveles</small></h2>'
                f'<div class="pt-ruta">{"".join(cols)}</div>'
                f'<p class="pt-exp"><a href="proyectos/experto.html">Nivel experto · {n_exp} proyectos de toda índole, para cuando domines lo anterior →</a></p>')
        # juego
        img_j = self.foto("juego")
        juego = ('<section class="pt-juego"><div><span class="pt-eyebrow">Laboratorio</span><h2>Tú contra la IA</h2>'
                 '<p>Recibe un caso real, traza tu recta o calcula tus coeficientes y compáralos con los del modelo. '
                 'Cada visita te da un caso distinto, con datos abiertos de la NASA, UCI y otras fuentes, y puedes rectificar y volver a intentarlo.</p>'
                 '<div class="pt-niveles"><a class="pt-btn pt-btn1" href="tu-contra-la-ia/regresion-basico.html">Básico</a>'
                 '<a class="pt-btn pt-btn2" href="tu-contra-la-ia/regresion-medio.html">Medio</a>'
                 '<a class="pt-btn pt-btn2" href="tu-contra-la-ia/regresion-avanzado.html">Avanzado</a></div></div>'
                 '<div class="pt-juego-v"' + (f' style="background-image:url({img_j})"' if img_j else "") + '>'
                 '<svg viewBox="0 0 320 200" role="img" aria-label="Ejemplo de recta ajustable sobre una nube de puntos"><rect width="320" height="200" rx="14" fill="#0d1628"/>'
                 + "".join(f'<circle cx="{30 + i * 13}" cy="{150 - i * 5 - ((i * 37) % 23) + 8}" r="3.4" fill="#38bdf8" fill-opacity=".85"/>' for i in range(21))
                 + '<line x1="24" y1="160" x2="300" y2="38" stroke="#4ade80" stroke-width="2.6" stroke-linecap="round"/>'
                 '<line x1="24" y1="150" x2="300" y2="70" stroke="#fbbf24" stroke-width="2" stroke-dasharray="6 5" stroke-linecap="round"/>'
                 '<text x="30" y="26" font-size="12" fill="#9aa8bf" font-family="Inter,sans-serif">tu recta · la de la IA</text></svg></div></section>')
        # descubrimientos
        tarj = []
        for pid, color, tit, prob, tec, res in self.DESCUBRIMIENTOS:
            if not any(p["id"] == pid for p in proyectos):
                continue
            tarj.append(f'<a class="pt-desc" href="proyectos/{esc(pid)}.html" style="--c:{color}"><div class="pt-mini">{self.mini_dispersion(pid, color)}</div>'
                        f'<div class="pt-desc-c"><h3>{esc(tit)}</h3>'
                        f'<dl><dt>Problema</dt><dd>{esc(prob)}</dd><dt>Técnica</dt><dd>{esc(tec)}</dd><dt>Resultado</dt><dd>{esc(res)}</dd></dl>'
                        '<span class="mas">Estudiar el proyecto →</span></div></a>')
        desc = ('<h2 class="pt-h2" style="--c:#fbbf24">Proyectos con resultados reales<small>con sus aciertos y sus tropiezos</small></h2>'
                f'<div class="pt-descs">{"".join(tarj)}</div>')
        # cómo trabajamos
        princ = [("🔎", "Datos reales y abiertos", "Siempre indicamos de dónde salen y qué licencia tienen. Nada de datos inventados."),
                 ("⚖️", "Resultados con sus límites", "Cada proyecto termina con lo que el modelo no sabe hacer y una conclusión honesta."),
                 ("🧪", "Código que se ejecuta", "Todo está en cuadernos de Colab: ejecutas, compruebas y cambias."),
                 ("🌍", "Gratis y en castellano", "Una afición compartida, sin suscripciones ni publicidad.")]
        trab = ('<h2 class="pt-h2" style="--c:#a78bfa">Cómo trabajamos<small>rigor técnico, sin humo</small></h2><div class="pt-prin">'
                + "".join(f'<div><i>{a}</i><b>{esc(b)}</b><p>{esc(c)}</p></div>' for a, b, c in princ) + '</div>')
        autor = (f'<section class="pt-autor"><div><b>{esc(self.autor)}</b><p>Técnico aeronáutico. Aprendo y comparto, en castellano, '
                 'cómo se aplican los datos y la inteligencia artificial a la ingeniería y al mantenimiento.</p></div>'
                 '<div class="pt-links"><a href="sobre.html">Sobre el proyecto →</a>'
                 '<a href="noticias.html">Noticias de IA, robótica y automatización →</a></div></section>') if self.autor else ""
        cred = ""
        f = RAIZ / "portada-creditos.txt"
        if f.is_file():
            cred = f'<p class="pt-cred">{esc(f.read_text(encoding="utf-8").strip())}</p>'
        cuerpo = hero + areas + como + ruta + juego + desc + trab + autor + cred
        self.escribir("index.html", self.pagina(
            "Portada", cuerpo, "", "portada",
            descripcion="Aprende ciencia de datos aplicada: proyectos paso a paso con datos reales, código en Colab y un juego para compararte con la IA."))

    def pagina_noticias(self):
        sitio = self.cfg["sitio"]
        max_flujo = sitio.get("max_flujo_noticias", 150)
        chips = ('<button class="chip-tema activo" data-tema="todas" type="button">Todas</button>'
                 + "".join(f'<button class="chip-tema" data-tema="{k}" type="button" '
                           f'style="--c:{self.color(k)}">{esc(n)}</button>'
                           for k, n in self.temas.items()))
        tiempo = ('<div class="chips tiempo"><button class="chip-tiempo activo" data-horas="0" type="button">Todo</button>'
                  '<button class="chip-tiempo" data-horas="24" type="button">Últimas 24 horas</button>'
                  '<button class="chip-tiempo" data-horas="168" type="button">Esta semana</button>'
                  '<button class="chip-tiempo" data-horas="720" type="button">Este mes</button></div>')
        flujo = limitar_por_fuente_dia(self.articulos, sitio.get("max_por_fuente_dia", 4))[:max_flujo]
        if flujo:
            lista = ('<ul class="lista flujo" id="flujo">'
                     + "".join(self.item(a, con_tema=True) for a in flujo) + "</ul>")
        else:
            lista = '<p class="vacio">Aún no hay noticias. Aparecerán tras la primera actualización.</p>'
        dias = sitio.get("dias_portada", 7)
        tarjetas = "".join(self.tarjeta_tema(k, n, dias) for k, n in self.temas.items())
        semana = (f'Semana del {rango_semana(self.ultimo["desde"], self.ultimo["hasta"])}' if self.ultimo else "Resumen semanal")
        previo = (self.franja_revista() + self.sectores_html()
                  + f'<h2 id="resumen" style="--c:#818cf8">Noticias de la semana<small>{esc(semana)}. Pulsa un tema para ver sus noticias</small></h2>'
                  f'<div class="rejilla">{tarjetas}</div>')
        cuerpo = (previo + '<h2 id="ultimas" style="--c:#38bdf8">Últimas noticias<small>de todos los temas, de más nueva a más antigua</small></h2>'
                  '<div class="buscador"><input id="buscar" type="search" autocomplete="off" '
                  'placeholder="Buscar en las noticias… (pulsa / para buscar)"></div>'
                  f'<div class="chips">{chips}</div>{tiempo}{lista}'
                  '<p id="sin-resultados" class="vacio oculto">No hay noticias con ese filtro.</p>'
                  '<button id="mas" class="boton-mas oculto" type="button">Cargar más noticias</button>')
        self.escribir("noticias.html", self.pagina(
            "Noticias", cuerpo, "", "noticias",
            descripcion="Noticias de inteligencia artificial, robótica y automatización."))

    # -- temas
    def paginas_tema(self):
        for clave, nombre in self.temas.items():
            propios = [a for a in self.articulos if a["tema"] == clave]
            por_mes = defaultdict(list)
            for a in propios:
                por_mes[(a["_dt"].year, a["_dt"].month)].append(a)
            partes = [f'<h2 style="--c:{self.color(clave)}">{esc(nombre)}'
                      f'<small>{len(propios)} titulares</small></h2>']
            if self.descripciones.get(clave):
                partes.append(f'<p class="desc">{esc(self.descripciones[clave])}</p>')
            texto, fuentes = self.resumen_de(clave)
            if texto:
                partes.append(
                    f'<section class="bloque-resumen" style="--c:{self.color(clave)}">'
                    f'<h4>Resumen · semana del '
                    f'{rango_semana(self.ultimo["desde"], self.ultimo["hasta"])}</h4>'
                    f'<p>{esc(texto)}</p>{self.chips_fuentes(fuentes)}</section>')
            if not propios:
                partes.append('<p class="vacio">Aún no hay noticias de este tema.</p>')
            for (y, m) in sorted(por_mes, reverse=True):
                items = por_mes[(y, m)]
                partes.append(
                    f'<section class="bloque"><h3>{MESES[m - 1].capitalize()} {y} '
                    f'· <a href="../archivo/{y}/{m:02d}/{clave}.html">ver mes completo</a></h3>'
                    '<ul class="lista">' + "".join(self.item(a) for a in items[:30]) + "</ul>"
                    + (f'<p class="vacio">… y {len(items) - 30} más en el mes completo.</p>'
                       if len(items) > 30 else "") + "</section>")
            self.escribir(f"tema/{clave}.html",
                          self.pagina(nombre, "".join(partes), "../", clave, buscador=True,
                                      descripcion=self.descripciones.get(clave, "")))

    # -- resúmenes, proyectos, retos, acerca
    def pagina_resumenes(self):
        partes = ['<h2>Resúmenes semanales</h2>'
                  '<p class="desc">Cada semana, lo más importante de cada tema, en castellano y con enlaces '
                  'a las fuentes originales.</p>']
        if not self.resumenes:
            partes.append('<p class="vacio">Los resúmenes semanales aparecerán aquí, '
                          'del más nuevo al más antiguo.</p>')
        for r in self.resumenes:
            partes.append(f'<h3 class="semana">Semana del {rango_semana(r["desde"], r["hasta"])}</h3>')
            for clave, nombre in self.temas.items():
                texto, fuentes = self.resumen_de(clave, r)
                if not texto:
                    continue
                partes.append(
                    f'<section class="bloque-resumen" style="--c:{self.color(clave)}">'
                    f'<h4>{esc(nombre)}</h4><p>{esc(texto)}</p>{self.chips_fuentes(fuentes)}</section>')
        self.escribir("resumenes.html", self.pagina(
            "Resúmenes semanales", "".join(partes), "", "resumenes",
            descripcion="Resumen semanal por temas de inteligencia artificial, robótica y automatización."))

    ESTADOS = {"proximo": "Próximo", "idea": "Idea", "curso": "En curso", "publicado": "Publicado"}

    def etiquetas(self, p, compacta=False):
        nivel = (p.get("nivel") or "").strip().lower()
        area = (p.get("area") or "").strip()
        t = []
        if compacta:
            return (f'<div class="etiquetas"><span class="tag">{esc(p["tecnica"])}</span></div>'
                    if p.get("tecnica") else "")
        if nivel:
            t.append(f'<span class="tag nivel-{esc(nivel)}">Nivel: {esc(self.NIVEL_TXT.get(nivel, nivel))}</span>')
        if area:
            t.append(f'<span class="tag area">Área: {esc(area)}</span>')
        if p.get("tipo"):
            t.append(f'<span class="tag">Tipo: {esc(p["tipo"])}</span>')
        if p.get("tecnica"):
            t.append(f'<span class="tag">Técnica: {esc(p["tecnica"])}</span>')
        return f'<div class="etiquetas">{"".join(t)}</div>' if t else ""

    ICONO_AREA = {"energía": "⚡", "aeronáutica": "✈️", "ingeniería": "⚙️", "mantenimiento": "🔧", "robótica": "🤖",
                  "visión artificial": "👁️", "ia": "🧠"}

    DIF = {1: ("🟢", "Fácil", "#4ade80"), 2: ("🟡", "Medio", "#fbbf24"), 3: ("🔴", "Avanzado", "#fb7185")}

    def dif_badge(self, p):
        d = self.DIF.get(p.get("dificultad"))
        return (f'<span class="dif" style="color:{d[2]};border-color:{d[2]}88" title="Dificultad dentro de este nivel">'
                f'{d[0]} {d[1]}</span>') if d else ""

    def tarjeta_proyecto(self, p, base, compacta=False):
        est = p.get("estado", "idea")
        n = self.proyectos.index(p) + 1
        clase = " compacta" if compacta else ""
        nivel = (p.get("nivel") or "").strip().lower()
        col = self.NIVEL_COLOR.get(nivel, "#38bdf8")
        icono = self.ICONO_AREA.get((p.get("area") or "").strip().lower(), "🧠")
        tiempo = (f'<span class="tiempo" title="Tiempo estimado">⏱ {esc(p["tiempo"])}</span>' if p.get("tiempo") else "")
        return (f'<article class="proyecto{clase}" style="--nv:{col}"><div class="cabecera-card">'
                f'<span class="icono-card">{icono}</span><span class="num">Proyecto {n}</span>{self.dif_badge(p)}'
                f'<span class="estado {esc(est)}">{esc(self.ESTADOS.get(est, est))}</span></div>'
                f'<h3>{esc(p.get("titulo", ""))}</h3>'
                f'{self.etiquetas(p, compacta)}<p>{esc(p.get("descripcion", ""))}</p>'
                f'<div class="pie-card">{tiempo}<a class="ir" href="{base}{esc(p["id"])}.html">Abrir proyecto →</a></div></article>')

    def pagina_proyectos(self):
        tarjetas = self.categorias_html("proyectos/")
        cuerpo = ('<h2 style="--c:#4ade80">Proyectos<small>aprende haciendo</small></h2>'
                  '<p class="desc">Programas útiles explicados paso a paso, con datos reales y abiertos. '
                  'Elige una familia y después un nivel. Cada proyecto tiene su ficha técnica y explica cada paso desde '
                  'cero (cómo, por qué y para qué) y recoge siempre las fuentes de los datos y los límites '
                  'del resultado.</p>'
                  + tarjetas)
        self.escribir("proyectos.html", self.pagina(
            "Proyectos", cuerpo, "", "proyectos",
            descripcion="Programas explicados paso a paso con datos reales y abiertos."))
        self.paginas_bloques()
        for p in self.proyectos:
            self.ficha_proyecto(p)

    def noticias_relacionadas(self, p, maximo=6):
        pat = compilar(p.get("noticias_palabras", []))
        if not pat:
            return []
        out = []
        for a in self.articulos:
            if pat.search((a.get("titulo_es") or "") + " " + a["titulo"]):
                out.append(a)
                if len(out) >= maximo:
                    break
        return out

    ESTADO_VAL = {"cumple": "Cumple", "parcial": "Parcial", "pendiente": "Pendiente", "na": "No aplica"}
    CRIT_VAL = {"problema": "Problema", "datos": "Datos", "preparacion": "Preparación de los datos", "metodo": "Método",
                "referencia": "Referencia inicial (línea base)", "separacion": "Entrenamiento y prueba",
                "fugas": "Validación y fugas de información", "metricas": "Métricas", "comparacion": "Comparación con otros métodos",
                "interpretacion": "Interpretación de errores", "limitaciones": "Limitaciones",
                "reproducibilidad": "Reproducibilidad", "aplicacion": "Aplicación real"}

    @staticmethod
    def fecha_larga(iso):
        meses = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
        try:
            a, m, d = (int(x) for x in iso.split("-"))
            return f"{d} de {meses[m - 1]} de {a}"
        except (ValueError, IndexError):
            return iso

    def validacion_html(self, p):
        v = p.get("validacion")
        if not v:
            return ('<h2 style="--c:#a78bfa">Validación y rigor técnico</h2>'
                    '<p class="desc">Pendiente de auditoría: este proyecto aún no tiene guía completa, así que todavía no se ha '
                    'comprobado su metodología (separación de datos, línea base, fugas de información, métricas y límites).</p>')
        pts = v.get("puntos", [])
        cuenta = {e: sum(1 for x in pts if x.get("e") == e) for e in self.ESTADO_VAL}
        aplican = len(pts) - cuenta["na"]
        filas = "".join(
            f'<tr><td>{esc(self.CRIT_VAL.get(x["k"], x["k"]))}</td>'
            f'<td><span class="val-e val-{esc(x["e"])}">{esc(self.ESTADO_VAL.get(x["e"], x["e"]))}</span></td>'
            f'<td>{esc(x.get("n", ""))}</td></tr>' for x in pts)
        resumen = (f'<p class="val-res"><b>{cuenta["cumple"]} de {aplican}</b> puntos comprobados y documentados'
                   f'{(", " + str(cuenta["parcial"]) + (" parcial" if cuenta["parcial"] == 1 else " parciales")) if cuenta["parcial"] else ""}'
                   f'{(", " + str(cuenta["pendiente"]) + " pendientes") if cuenta["pendiente"] else ""}'
                   f'{(", " + str(cuenta["na"]) + (" no aplica" if cuenta["na"] == 1 else " no aplican")) if cuenta["na"] else ""}. '
                   f'Revisión del {esc(self.fecha_larga(v.get("revisado", "")))}.</p>')
        return ('<h2 style="--c:#a78bfa">Validación y rigor técnico<small>qué se ha comprobado y qué falta</small></h2>'
                + resumen + '<div class="tabla-scroll"><table class="val-tabla"><thead><tr><th>Punto</th><th>Estado</th><th>Nota</th></tr></thead>'
                f'<tbody>{filas}</tbody></table></div>')

    def ficha_proyecto(self, p):
        def fila(k, v):
            return f"<dt>{esc(k)}</dt><dd>{v}</dd>" if v else ""

        ds = p.get("dataset") or {}
        url = enlace_seguro(ds.get("url"))
        dataset = ""
        if ds.get("nombre"):
            dataset = esc(ds["nombre"])
            if url.startswith("http"):
                dataset += (f' · <a href="{esc(url)}" target="_blank" rel="noopener noreferrer">'
                            f'enlace oficial ↗</a>')
            if ds.get("verificado") is False:
                dataset += ' <span class="nota-dato">(conjunto y enlace por confirmar antes de empezar)</span>'
            for nom in (p.get("csv") or f"{p['id']}.csv", f"{p['id']}-capacidad.csv"):
                f = RAIZ / nom
                if f.is_file():
                    (self.salida / "datos").mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(f, self.salida / "datos" / nom)
                    tipo_f = "CSV" if nom.lower().endswith(".csv") else nom.rsplit(".", 1)[-1].upper()
                    extra = p.get("csv_extra") or []
                    if extra:
                        tipo_f += f", parte 1 de {len(extra) + 1}"
                    dataset += f' · <a href="../datos/{esc(nom)}" download>⬇ descargar los datos ({tipo_f})</a>'
                    for n_extra, nom_x in enumerate(extra, 2):
                        fx = RAIZ / nom_x
                        if fx.is_file():
                            shutil.copyfile(fx, self.salida / "datos" / nom_x)
                            dataset += f' · <a href="../datos/{esc(nom_x)}" download>⬇ parte {n_extra} de {len(extra) + 1}</a>'
                    leeme = self.escribir_leeme(p["id"], nom)
                    if leeme:
                        dataset += f' · <a href="../datos/{esc(leeme)}" download>ℹ procedencia y licencia (TXT)</a>'
                    break
        herr = "".join(f'<span class="tag">{esc(h)}</span> ' for h in p.get("herramientas", []))
        est = p.get("estado", "idea")
        ficha = ('<dl class="ficha-tec">'
                 + fila("Nivel", esc(self.NIVEL_TXT.get((p.get("nivel") or "").lower(), p.get("nivel", ""))).capitalize())
                 + fila("Área", esc(p.get("area", "")).capitalize())
                 + fila("Tipo de problema", esc(p.get("tipo", "")))
                 + fila("Técnica", esc(p.get("tecnica", "")))
                 + fila("Dataset", dataset)
                 + fila("Objetivo", esc(p.get("objetivo", "")))
                 + fila("Datos usados", esc(p.get("datos", "")))
                 + fila("Herramientas", herr)
                 + fila("Método", esc(p.get("metodo", "")))
                 + fila("Métrica", esc(p.get("metrica", "")))
                 + "</dl>")
        pasos = []
        for num, st in enumerate(p.get("pasos", []), 1):
            partes = [f'<h4>{esc(st.get("titulo", ""))}<span class="hecho-marca">✓ completado</span></h4>']
            for clave, etiqueta in (("que", "Qué hacemos"), ("como", "Cómo"),
                                    ("porque", "Por qué"), ("para", "Para qué")):
                if st.get(clave):
                    partes.append(f"<p><b>{etiqueta}:</b> {esc(st[clave])}</p>")
            if self.ayuda_paso(p["id"], num):
                etiqueta = ("Abrir el paso: explicación, código, resultado y test →"
                            if self.ayuda_paso(p["id"], num).get("secciones")
                            else "Abrir el paso: ayuda del libro, test y entrega →")
                partes.append(f'<a class="enlace-paso" href="{esc(p["id"])}-paso-{num}.html">{etiqueta}</a>')
            else:
                partes.append(self.ayuda_html(st.get("ayuda"), "../"))
            pasos.append(f'<li id="paso-{num}" data-paso="{esc(p["id"])}:{num}">' + "".join(partes) + "</li>")
        if p.get("esquema") and not pasos:
            esquema = ('<p class="desc">Esquema previsto. Los pasos se explicarán uno a uno, desde cero, '
                       'cuando hagamos el proyecto.</p><ol class="esquema">'
                       + "".join(f"<li>{esc(t)}</li>" for t in p["esquema"]) + "</ol>")
        else:
            esquema = ""
        cod = enlace_seguro(p.get("codigo"))
        codigo = (f'<a class="btn-descarga" href="{esc(cod)}" target="_blank" rel="noopener noreferrer">▶ Abrir el código en Colab</a>'
                  if cod.startswith("http") else '<span class="vacio">Se publicará con el proyecto.</span>')
        entrega_items = []
        ent = p.get("entrega") or {}
        for clave, nombre in (("notebook", "Notebook"), ("repositorio", "Repositorio"),
                              ("demo", "Demo"), ("articulo", "Artículo")):
            u = enlace_seguro(ent.get(clave))
            if u.startswith("http"):
                entrega_items.append(f'<li><a href="{esc(u)}" target="_blank" '
                                     f'rel="noopener noreferrer">{nombre} ↗</a></li>')
            else:
                entrega_items.append(f'<li>{nombre}<span>pendiente</span></li>')
        contacto = (f' <a href="{esc(self.formulario)}" target="_blank" rel="noopener noreferrer">'
                    f'Escríbeme</a>.') if self.formulario else ""
        if p.get("bloque") in ("regresion", "clasificacion", "redes"):
            nom = {c: n for c, _, n, _ in self.BLOQUES}[p["bloque"]]
            migas = (f'<p class="migas"><a href="{p["bloque"]}-{p["nivel"]}.html">← {esc(nom)} · '
                     f'nivel {self.NIVEL_TXT.get(p["nivel"], p["nivel"])}</a></p>')
        elif p.get("bloque") == "experto":
            migas = '<p class="migas"><a href="experto.html">← Experto</a></p>'
        else:
            migas = '<p class="migas"><a href="../proyectos.html">← Todos los proyectos</a></p>'
        rel = self.noticias_relacionadas(p)
        noticias = ""
        if rel:
            noticias = ('<h2 style="--c:#38bdf8">Noticias relacionadas</h2><ul class="lista">'
                        + "".join(self.item(a, con_tema=True) for a in rel) + "</ul>")
        cuerpo = (
            migas +
            self.hero_proyecto(p, len(p.get("pasos", [])))
            + self.resultado_final(p)
            + (f'<p class="paper-btn"><a class="boton" href="../paper/{esc(p["id"])}.html?imprimir" target="_blank" rel="noopener">'
               '📄 Descargar el informe en PDF</a><small> Informe completo del proyecto, listo para imprimir o guardar como PDF (A4, fondo blanco).</small></p>'
               if pasos else "")
            + self.caja_aprenderas(p.get("aprenderas") or self.cfg.get("aprenderas", {}).get(
                f'{p.get("bloque")}-{p.get("nivel")}'))
            + '<h2 style="--c:#38bdf8">Ficha técnica</h2>' + ficha
            + '<h2 style="--c:#fbbf24">Métrica y pasos del proyecto'
              '<small>explicados desde cero</small></h2>'
            + (f'<p class="desc">Medimos el resultado con: {esc(p.get("metrica", ""))}</p>'
               if p.get("metrica") else "")
            + ('<p class="prog"><span class="prog-barra"><i></i></span>'
               f'<span><b class="prog-n">0</b> de {len(pasos)} pasos completados (se guarda en este navegador)</span></p>'
               if pasos else "")
            + self.red_progreso(p["id"], [st.get("titulo", "") for st in p.get("pasos", [])])
            + (f'<ol class="pasos">{"".join(pasos)}</ol>' if pasos else esquema)
            + '<h2 style="--c:#4ade80">Resultados</h2>'
            + self.resultado_final(p, "El resultado final de este proyecto", "Resultado final")
            + self.graficos_resultado(p)
            + f'<p>{esc(p.get("resultados") or "Este proyecto aún no está completado: aquí aparecerán la gráfica final, la ecuación, el R² y la conclusión.")}</p>'
            + '<h2 style="--c:#fb7185">Limitaciones</h2>'
            + f'<p>{esc(p.get("limitaciones") or "Se explicarán al completar el proyecto: qué no cubre el modelo y en qué casos no conviene fiarse de él.")}</p>'
            + self.validacion_html(p)
            + '<h2 style="--c:#818cf8">Código</h2>' + f"<p>{codigo}</p>"
            + f'<p class="desc">¿Has encontrado un error o tienes una mejora? Será bienvenida.{contacto}</p>'
            + noticias)
        self.escribir(f"proyectos/{p['id']}.html", self.pagina(
            p.get("titulo", ""), cuerpo, "../", "proyectos", descripcion=p.get("descripcion", "")))

    def pagina_retos(self):
        tarjetas = []
        for r in self.cfg.get("retos", []):
            url = (r.get("url") or "").strip()
            if not url.startswith("https://"):
                continue
            marca = '<span class="estado">Para empezar</span>' if r.get("destacado") else ""
            tarjetas.append(
                f'<article class="proyecto">{marca}<h3>{esc(r.get("nombre", ""))}</h3>'
                f'<p>{esc(r.get("descripcion", ""))}</p>'
                f'<a class="ir" href="{esc(url)}" target="_blank" rel="noopener noreferrer">'
                f'Visitar ↗</a></article>')
        cuerpo = ('<h2>Retos de datos</h2>'
                  '<p class="desc">Plataformas con retos reales para practicar. Más adelante publicaré aquí '
                  'fichas de retos concretos: qué se pide, qué enfoques funcionaron y qué se aprende. '
                  'Siempre respetando las normas de cada plataforma y citando a sus autores.</p>'
                  f'<div class="tarjetas">{"".join(tarjetas)}</div>')
        self.escribir("retos.html", self.pagina(
            "Retos de datos", cuerpo, "", "retos",
            descripcion="Plataformas de retos de datos para aprender inteligencia artificial."))

    CASOS_JUEGO = [
        {"id": "pinguinos-aleta-masa", "sector": "Biología", "areas": "ciencia-de-datos", "dif": 1, "titulo": "Pesar pingüinos sin pesarlos",
         "contexto": "Eres biólogo en la Estación Palmer, en la Antártida. Capturar y pesar a cada pingüino los estresa, así que quieres estimar su masa a partir de una medida fácil: la longitud de la aleta.",
         "mision": "estimar la masa corporal de tres pingüinos a partir de la longitud de su aleta.",
         "xn": "Longitud de la aleta", "xq": "la longitud de la aleta", "xu": "mm", "xd": 0,
         "yn": "Masa corporal", "yq": "la masa corporal", "yu": "g", "yd": 0,
         "xl": "Longitud de la aleta (mm)", "yl": "Masa corporal (g)",
         "nota": "Son 342 pingüinos de tres especies mezcladas (Adelia, Barbijo y Papúa); la especie también influye en la masa, por eso la nube es más ancha de lo que cabría esperar.",
         "fuente": "Palmer Penguins, Gorman, Williams y Fraser (2014), Palmer Station LTER, paquete palmerpenguins", "licencia": "Dominio público (CC0)."},
        {"id": "co2-mauna-loa", "sector": "Medio ambiente", "areas": "ciencia-de-datos", "dif": 1, "titulo": "El CO₂ del observatorio de Mauna Loa",
         "contexto": "Trabajas con la serie de dióxido de carbono atmosférico medida desde 1958 en el observatorio de Mauna Loa (Hawái), la más larga del mundo. Quieres saber a qué ritmo sube y qué valor tenía o tendrá en cada fecha.",
         "mision": "estimar la concentración de CO₂ para tres fechas distintas.",
         "xn": "Fecha (año)", "xq": "la fecha (en años)", "xu": "", "xpor": "año", "xd": 1,
         "yn": "CO₂ atmosférico", "yq": "el CO₂", "yu": "ppm", "yd": 1,
         "xl": "Fecha (año)", "yl": "CO₂ medio mensual (ppm)",
         "nota": "Son medias mensuales, 1958 a 2026. Los puntos oscilan un poco alrededor de la tendencia por el ciclo anual de la vegetación. En un pronóstico real no se repartirían los meses al azar entre entrenamiento y prueba; aquí lo hacemos para practicar.",
         "fuente": "NOAA Global Monitoring Laboratory, Mauna Loa; copia en Datahub (datasets/co2-ppm)", "licencia": "Dominio público (ODC-PDDL)."},
        {"id": "temperatura-global-nasa", "sector": "Medio ambiente", "areas": "ciencia-de-datos", "dif": 1, "titulo": "¿Cuánto se calienta la Tierra?",
         "contexto": "Eres analista climático. La NASA publica cada año la anomalía de la temperatura media global: cuántos grados por encima o por debajo está respecto al promedio de 1951 a 1980. Quieres estimar el calentamiento por década.",
         "mision": "estimar la anomalía de temperatura de tres años distintos.",
         "xn": "Año", "xq": "el año", "xu": "", "xpor": "año", "xd": 0,
         "yn": "Anomalía de temperatura", "yq": "la anomalía de temperatura", "yu": "°C", "yd": 2,
         "xl": "Año", "yl": "Anomalía de temperatura global (°C)",
         "nota": "Un dato por año (1880 a 2025). La temperatura varía de un año a otro por causas naturales, por eso los puntos se separan de la tendencia. Con series temporales, el paso del tiempo importa más de lo que enseña una recta simple.",
         "fuente": "NASA GISS, GISTEMP v4 (anomalía anual), copia en Datahub (datasets/global-temp)", "licencia": "Datos públicos de la NASA (ODC-PDDL en la copia)."},
        {"id": "viviendas-distancia-metro-precio", "sector": "Economía y vivienda", "areas": "ciencia-de-datos", "dif": 3, "titulo": "El precio de una vivienda y el metro",
         "contexto": "Trabajas en una inmobiliaria de Nueva Taipéi, en Taiwán. Los clientes preguntan cuánto se paga por vivir cerca del metro y quieres darles una cifra apoyada en ventas reales.",
         "mision": "estimar el precio por unidad de superficie de tres viviendas a partir de su distancia a la estación de metro más cercana.",
         "xn": "Distancia a la estación de metro", "xq": "la distancia a la estación de metro", "xu": "m", "xd": 0,
         "yn": "Precio por unidad de superficie", "yq": "el precio por unidad de superficie", "yu": "10.000 NT$ por ping", "yd": 1,
         "xl": "Distancia a la estación de metro (m)", "yl": "Precio (10.000 dólares taiwaneses por ping, 1 ping ≈ 3,3 m²)",
         "nota": "414 compraventas reales. La relación es clara pero no es una recta: el precio baja deprisa en los primeros cientos de metros y se aplana después, así que una recta se equivoca en los extremos. Hay además alguna venta con un precio muy alto que se aparta de todas.",
         "fuente": "UCI Machine Learning Repository, Real Estate Valuation (nº 477), I-Cheng Yeh y Tzu-Hsuan Hsu (2018)", "licencia": "Licencia CC BY 4.0, según la ficha de UCI."},
        {"id": "estudiantes-nota-g1-g3", "sector": "Educación", "areas": "ciencia-de-datos", "dif": 3, "titulo": "La nota final de un estudiante",
         "contexto": "Eres tutor en un instituto de Portugal. Tras la primera evaluación quieres saber si la nota de ese primer periodo permite anticipar la nota final de la asignatura de Portugués, para avisar a tiempo a quien vaya mal.",
         "mision": "estimar la nota final de tres estudiantes a partir de su nota de la primera evaluación.",
         "xn": "Nota de la 1.ª evaluación", "xq": "la nota de la 1.ª evaluación", "xu": "puntos", "xd": 0,
         "yn": "Nota final", "yq": "la nota final", "yu": "puntos", "yd": 0,
         "xl": "Nota de la 1.ª evaluación (0 a 20)", "yl": "Nota final (0 a 20)",
         "nota": "649 estudiantes de dos institutos portugueses, con notas de 0 a 20. La relación es fuerte, pero hay estudiantes con un 0 en la nota final (abandonos) que la recta no puede anticipar. Y la escala tiene tope en 20: una predicción por encima de 20 no tiene sentido, aunque la recta la calcule.",
         "fuente": "UCI Machine Learning Repository, Student Performance (nº 320), P. Cortez y A. Silva (2008)", "licencia": "Licencia CC BY 4.0, según la ficha de UCI."},
        {"id": "abulon-diametro-anillos", "sector": "Biología", "areas": "ciencia-de-datos", "dif": 2, "titulo": "La edad de un abulón",
         "contexto": "Trabajas en una piscifactoría de abulones, unos moluscos marinos. Para saber la edad de uno hay que cortar la concha y contar los anillos al microscopio: lento y caro. Te preguntas si bastaría con medir su diámetro.",
         "mision": "estimar el número de anillos (edad aproximada) de tres abulones a partir de su diámetro.",
         "xn": "Diámetro de la concha", "xq": "el diámetro de la concha", "xu": "mm", "xd": 0,
         "yn": "Anillos de la concha", "yq": "los anillos de la concha", "yu": "anillos", "yd": 0,
         "xl": "Diámetro de la concha (mm)", "yl": "Anillos de la concha (edad ≈ anillos + 1,5 años)",
         "nota": "4.177 abulones medidos en Tasmania. La relación es moderada y la dispersión crece con el tamaño: los abulones grandes pueden tener muy distintas edades. Con un solo dato, la predicción tiene un error amplio.",
         "fuente": "UCI Machine Learning Repository, Abalone (nº 1), Nash, Sellers, Talbot, Cawthorn y Ford, DOI 10.24432/C55C7W", "licencia": "Licencia CC BY 4.0."},
        {"id": "bicicletas-temperatura-alquileres", "sector": "Transporte", "areas": "ciencia-de-datos", "dif": 4, "titulo": "Bicicletas compartidas y temperatura",
         "contexto": "Gestionas un sistema de bicicletas compartidas en Washington D. C. Quieres saber cuántas bicicletas se alquilan cada hora según la temperatura, para decidir cuántas poner en cada estación.",
         "mision": "estimar cuántas bicicletas se alquilan en una hora para tres temperaturas distintas.",
         "xn": "Temperatura", "xq": "la temperatura", "xu": "°C", "xd": 1,
         "yn": "Alquileres por hora", "yq": "los alquileres por hora", "yu": "bicicletas", "yd": 0,
         "xl": "Temperatura (°C)", "yl": "Alquileres en una hora (bicicletas)",
         "nota": "Muestra de 3.000 horas reales de 2011 y 2012 (de 17.379). Hace falta algo de calor para que se alquile más, pero la nube es muy ancha: a la misma temperatura hay horas con 5 alquileres y horas con 500, porque pesan más la hora del día y si es laborable. Con una sola variable, la recta explica poco y el error es grande.",
         "fuente": "UCI Machine Learning Repository, Bike Sharing Dataset (nº 275), Fanaee-T y Gama (2013), Capital Bikeshare", "licencia": "Licencia CC BY 4.0, según la ficha de UCI."},
        {"id": "superconductores-elementos-temperatura", "sector": "Materiales e ingeniería", "areas": "ciencia-de-datos,ingenieria-electronica", "dif": 2, "titulo": "Superconductores: ¿más elementos, más temperatura?",
         "contexto": "Eres investigador de materiales. Un superconductor deja pasar la corriente sin resistencia por debajo de una temperatura crítica, y encontrar materiales con una temperatura alta cambiaría la energía. Te preguntas si los materiales con más elementos químicos en su fórmula tienen una temperatura crítica más alta.",
         "mision": "estimar la temperatura crítica de tres materiales a partir del número de elementos de su fórmula.",
         "xn": "Número de elementos", "xq": "el número de elementos", "xu": "", "xpor": "elemento", "xd": 0,
         "yn": "Temperatura crítica", "yq": "la temperatura crítica", "yu": "K", "yd": 0,
         "xl": "Número de elementos de la fórmula", "yl": "Temperatura crítica (kelvin)",
         "nota": "Muestra de 3.000 materiales reales de una base de datos de 21.263. El número de elementos solo toma valores del 1 al 9, así que los puntos forman columnas. Más elementos suele ir con temperaturas más altas, pero cada columna es muy ancha: materiales con los mismos elementos tienen temperaturas críticas muy distintas.",
         "fuente": "UCI Machine Learning Repository, Superconductivty Data (nº 464), Hamidieh (2018), base de datos SuperCon", "licencia": "Licencia CC BY 4.0, según la ficha de UCI (comprobada en la ficha antes de publicar)."},
        {"id": "viviendas-california-ingresos-valor", "sector": "Economía y vivienda", "areas": "ciencia-de-datos", "dif": 3, "titulo": "Ingresos y valor de las viviendas en California",
         "contexto": "Eres analista de un banco en California. Quieres saber si en un barrio con rentas más altas las viviendas valen más, para calcular qué hipoteca es razonable en cada zona.",
         "mision": "estimar el valor medio de las viviendas de tres barrios a partir del ingreso medio de sus hogares.",
         "xn": "Ingreso medio del barrio", "xq": "el ingreso medio del barrio", "xu": "decenas de miles de $", "xd": 1,
         "yn": "Valor medio de la vivienda", "yq": "el valor medio de la vivienda", "yu": "$", "yd": 0,
         "xl": "Ingreso medio del hogar (decenas de miles de $)", "yl": "Valor medio de la vivienda ($)",
         "nota": "Muestra de 3.000 barrios del censo de 1990 (de 20.640). Cada punto es un barrio, no una vivienda. Los valores están recortados en 500.000 $, así que hay una fila de puntos arriba a la misma altura. La recta se equivoca en esa zona: nunca estima por encima del tope aunque el ingreso sea muy alto.",
         "fuente": "Censo de EE. UU. de 1990, Pace y Barry (1997), California Housing, copia incluida en scikit-learn", "licencia": "Datos del censo de EE. UU. (de uso público); la licencia de redistribución de la copia no está especificada, por verificar."},
        {"id": "diabetes-imc-progresion", "sector": "Salud", "areas": "ciencia-de-datos,inteligencia-artificial", "dif": 2, "titulo": "Índice de masa corporal y evolución de la diabetes",
         "contexto": "Trabajas en una unidad de endocrinología. Quieres saber si el índice de masa corporal de un paciente permite anticipar cómo evolucionará su diabetes durante el año siguiente.",
         "mision": "estimar la progresión de la enfermedad de tres pacientes a partir de su índice de masa corporal.",
         "xn": "Índice de masa corporal", "xq": "el índice de masa corporal", "xu": "kg/m²", "xd": 1,
         "yn": "Progresión de la enfermedad", "yq": "la progresión de la enfermedad", "yu": "puntos", "yd": 0,
         "xl": "Índice de masa corporal (kg/m²)", "yl": "Progresión de la enfermedad a un año (puntos)",
         "nota": "442 pacientes con diabetes. La progresión es una medida cuantitativa de cómo avanzó la enfermedad un año después de la primera consulta. A mayor IMC suele haber más progresión, pero la dispersión es muy grande: con un solo dato la predicción tiene un error amplio. Es un ejemplo de lo poco que puede decir una variable sola.",
         "fuente": "Efron, Hastie, Johnstone y Tibshirani (2004), Least Angle Regression, Annals of Statistics; copia incluida en scikit-learn", "licencia": "Origen académico; la licencia de redistribución de la copia no está especificada, por verificar."},
        {"id": "sensor-gas-benceno-respuesta", "sector": "Electrónica y sensores", "areas": "ciencia-de-datos,ingenieria-electronica", "dif": 2, "titulo": "Calibrar un sensor de gas", "contexto": "Eres ingeniero de instrumentación. Un sensor de óxido metálico instalado en una calle de una ciudad italiana no mide directamente la concentración de benceno: da una señal eléctrica. Para calibrarlo comparas su señal con las medidas de un analizador de referencia.", "mision": "estimar la señal del sensor para tres concentraciones de benceno.", "xn": "Benceno (analizador de referencia)", "xq": "el benceno medido por el analizador", "xu": "µg/m³", "xd": 1, "yn": "Señal del sensor", "yq": "la señal del sensor", "yu": "unidades del sensor", "yd": 0, "xl": "Benceno medido por el analizador de referencia (µg/m³)", "yl": "Señal del sensor de óxido metálico (unidades del sensor)", "nota": "Muestra de 3.000 horas reales de 2004 y 2005 (de unas 9.000 válidas), con el sensor junto a una carretera. La relación es muy fuerte, pero no exactamente recta: la señal se curva y sube más despacio con concentraciones altas, así que la recta falla un poco en los extremos. Se han quitado las horas sin medida.", "fuente": "UCI Machine Learning Repository, Air Quality (nº 360), S. De Vito y otros (2008)", "licencia": "Licencia CC BY 4.0, según la ficha de UCI (por confirmar)."},
        {"id": "procesadores-memoria-rendimiento", "sector": "Electrónica y sensores", "areas": "ciencia-de-datos,ingenieria-electronica", "dif": 3, "titulo": "Memoria y rendimiento de un procesador", "contexto": "Eres analista de hardware a finales de los años 80. Los fabricantes publican el rendimiento relativo de cada procesador, y quieres saber si basta con mirar su memoria principal máxima para anticipar cuánto rinde.", "mision": "estimar el rendimiento publicado de tres procesadores a partir de su memoria principal máxima.", "xn": "Memoria principal máxima", "xq": "la memoria principal máxima", "xu": "KB", "xd": 0, "yn": "Rendimiento relativo publicado", "yq": "el rendimiento relativo", "yu": "puntos", "yd": 0, "xl": "Memoria principal máxima (KB)", "yl": "Rendimiento relativo publicado (puntos)", "nota": "209 procesadores reales de los años 70 y 80. La mayoría tiene poca memoria y unos pocos tienen muchísima, así que los puntos se amontonan a la izquierda y alguno se aleja mucho. Esos casos extremos tiran de la recta, que se equivoca en los procesadores más modestos.", "fuente": "UCI Machine Learning Repository, Computer Hardware (nº 29), P. Ein-Dor y J. Feldmesser (1987)", "licencia": "Licencia CC BY 4.0, según la ficha de UCI (por confirmar)."},
        {"id": "acerera-reactiva-consumo", "sector": "Industria y energía", "areas": "ciencia-de-datos,ingenieria-electronica", "dif": 3, "titulo": "El consumo eléctrico de una acería", "contexto": "Trabajas en el departamento de energía de una pequeña acería de Corea del Sur. La compañía eléctrica factura por la energía consumida, pero también penaliza la energía reactiva. Quieres saber cómo se relacionan.", "mision": "estimar el consumo de energía en tres tramos de 15 minutos a partir de su energía reactiva.", "xn": "Energía reactiva inductiva", "xq": "la energía reactiva", "xu": "kVArh", "xd": 1, "yn": "Consumo de energía", "yq": "el consumo de energía", "yu": "kWh", "yd": 1, "xl": "Energía reactiva inductiva (kVArh)", "yl": "Energía consumida en 15 minutos (kWh)", "nota": "Muestra de 3.000 lecturas reales, de 15 minutos cada una, de 35.040 en total (un año). La relación general es fuerte, pero hay dos regímenes: muchas lecturas con la fábrica casi parada y otras a pleno funcionamiento, y entre ambos la recta no sirve igual de bien.", "fuente": "UCI Machine Learning Repository, Steel Industry Energy Consumption (nº 851), V. E. Sathishkumar y otros (2020)", "licencia": "Licencia CC BY 4.0, según la ficha de UCI (por confirmar)."},
        {"id": "paises-pib-esperanza-vida", "sector": "Salud", "areas": "ciencia-de-datos,inteligencia-artificial", "dif": 3, "titulo": "¿Vive más quien vive en un país más rico?", "contexto": "Trabajas en un organismo de salud pública. Quieres saber si la riqueza de un país permite anticipar cuántos años vive de media su población.", "mision": "estimar la esperanza de vida de tres países a partir de su PIB por habitante.", "xn": "PIB por habitante", "xq": "el PIB por habitante", "xu": "$", "xd": 0, "yn": "Esperanza de vida", "yq": "la esperanza de vida", "yu": "años", "yd": 1, "xl": "PIB por habitante (dólares)", "yl": "Esperanza de vida al nacer (años)", "nota": "142 países, datos de 2007. La relación no es una recta: la esperanza de vida sube muy deprisa en los países pobres cuando mejoran un poco y casi se detiene en los ricos. Con una recta, los países más pobres y los más ricos quedan mal estimados.", "fuente": "Gapminder (datos de 2007, copia incluida en plotly)", "licencia": "Licencia CC BY 4.0 de Gapminder (por confirmar)."},
        {"id": "propinas-cuenta-propina", "sector": "Economía y vivienda", "areas": "ciencia-de-datos", "dif": 2, "titulo": "¿Cuánta propina dejan?", "contexto": "Eres camarero en un restaurante de Estados Unidos y quieres anticipar cuánta propina recibirás según el importe de la cuenta.", "mision": "estimar la propina de tres mesas a partir del importe de su cuenta.", "xn": "Importe de la cuenta", "xq": "el importe de la cuenta", "xu": "$", "xd": 2, "yn": "Propina", "yq": "la propina", "yu": "$", "yd": 2, "xl": "Importe de la cuenta ($)", "yl": "Propina ($)", "nota": "244 mesas atendidas por un mismo camarero durante unos meses. La propina sube con la cuenta, pero cada cliente decide la suya: a la misma cuenta hay propinas muy distintas, y la dispersión crece con el importe.", "fuente": "Bryant y Smith (1995), Practical Data Analysis: Case Studies in Business Statistics; copia incluida en plotly", "licencia": "Origen académico; licencia de redistribución no especificada, por verificar."},
        {"id": "hogares-engel-ingreso-alimentacion", "sector": "Economía y vivienda", "areas": "ciencia-de-datos", "dif": 2, "titulo": "Lo que gastan en comer los hogares, según lo que ingresan", "contexto": "Eres estadístico en 1857 y estudias los presupuestos de familias obreras belgas. Quieres saber qué parte del dinero se va en comida cuando la familia gana más.", "mision": "estimar el gasto anual en alimentación de tres hogares a partir de su ingreso anual.", "xn": "Ingreso anual del hogar", "xq": "el ingreso anual", "xu": "francos belgas", "xd": 0, "yn": "Gasto en alimentación", "yq": "el gasto en alimentación", "yu": "francos belgas", "yd": 0, "xl": "Ingreso anual del hogar (francos belgas)", "yl": "Gasto anual en alimentación (francos belgas)", "nota": "235 hogares reales del siglo XIX, los datos con los que Ernst Engel formuló su ley: a más ingresos, se gasta más en comida, pero la proporción baja. La dispersión crece con el ingreso: los hogares ricos gastan en comida cantidades muy variadas.", "fuente": "Ernst Engel (1857), datos históricos incluidos en el paquete statsmodels", "licencia": "Datos históricos de dominio público; el paquete statsmodels usa licencia BSD."},
        {"id": "pasajeros-aereos-tiempo", "sector": "Transporte", "areas": "ciencia-de-datos,aeronautica-mantenimiento", "dif": 3, "titulo": "Pasajeros de líneas aéreas, mes a mes", "contexto": "Trabajas en una aerolínea a comienzos de los años 60. Quieres saber cómo ha crecido el número de pasajeros internacionales desde 1949 para planificar cuántos aviones harán falta.", "mision": "estimar los pasajeros de tres fechas distintas.", "xn": "Fecha (año)", "xq": "la fecha (en años)", "xu": "", "xpor": "año", "xd": 1, "yn": "Pasajeros internacionales", "yq": "los pasajeros internacionales", "yu": "miles", "yd": 0, "xl": "Fecha (año)", "yl": "Pasajeros internacionales al mes (miles)", "nota": "144 meses reales, de 1949 a 1960. La tendencia sube, pero no en línea recta: crece cada vez más deprisa, y encima hay un ciclo anual (más pasajeros en verano). Una recta se queda corta al final y estima de más al principio. Pasa lo mismo si se extrapola al futuro.", "fuente": "Box, Jenkins y Reinsel (1976), serie AirPassengers, incluida en R (paquete datasets)", "licencia": "Conjunto clásico incluido en R; licencia por verificar."},
        {"id": "geiser-espera-erupcion", "sector": "Medio ambiente", "areas": "ciencia-de-datos", "dif": 2, "titulo": "El géiser Old Faithful", "contexto": "Eres guía del parque de Yellowstone. Los turistas esperan junto al géiser Old Faithful y preguntan cuánto durará la próxima erupción según lo que se ha tardado en llegar.", "mision": "estimar la duración de tres erupciones a partir del tiempo de espera desde la anterior.", "xn": "Tiempo de espera", "xq": "el tiempo de espera", "xu": "min", "xd": 0, "yn": "Duración de la erupción", "yq": "la duración de la erupción", "yu": "min", "yd": 1, "xl": "Tiempo de espera hasta la erupción (min)", "yl": "Duración de la erupción (min)", "nota": "272 erupciones reales. Los puntos forman dos nubes: erupciones cortas y erupciones largas, con poco en medio. La recta pasa entre las dos y acierta menos en cada una por separado que si las conocieras.", "fuente": "A. Azzalini y A. W. Bowman (1990), datos del géiser Old Faithful, incluidos en R (paquete datasets)", "licencia": "Conjunto clásico incluido en R; licencia por verificar."},
        {"id": "ozono-temperatura-nueva-york", "sector": "Medio ambiente", "areas": "ciencia-de-datos", "dif": 3, "titulo": "El ozono y el calor en Nueva York", "contexto": "Trabajas en la agencia ambiental de Nueva York. El ozono a nivel del suelo es un contaminante que se forma con el calor y el sol, y quieres saber cuánto sube con la temperatura.", "mision": "estimar el ozono de tres días a partir de su temperatura máxima.", "xn": "Temperatura máxima", "xq": "la temperatura máxima", "xu": "°F", "xd": 0, "yn": "Ozono", "yq": "el ozono", "yu": "ppb", "yd": 0, "xl": "Temperatura máxima (°F)", "yl": "Ozono medio (partes por mil millones)", "nota": "116 días reales, de mayo a septiembre de 1973 (se han quitado los días sin medida). La temperatura está en grados Fahrenheit. El ozono sube más deprisa a partir de cierto calor, así que la relación se curva, y la dispersión crece con la temperatura.", "fuente": "Departamento de Conservación del Estado de Nueva York y Servicio Meteorológico Nacional (1973), airquality, incluido en R (paquete datasets)", "licencia": "Conjunto clásico incluido en R; licencia por verificar."},
        {"id": "frenado-velocidad-distancia", "sector": "Transporte", "areas": "ciencia-de-datos", "dif": 3, "titulo": "Cuánto cuesta frenar", "contexto": "Trabajas en seguridad vial. Quieres saber cuánto espacio necesita un coche para detenerse según la velocidad a la que circulaba.", "mision": "estimar la distancia de frenado de tres coches a partir de su velocidad.", "xn": "Velocidad", "xq": "la velocidad", "xu": "mph", "xd": 0, "yn": "Distancia de frenado", "yq": "la distancia de frenado", "yu": "pies", "yd": 0, "xl": "Velocidad (millas por hora)", "yl": "Distancia de frenado (pies)", "nota": "50 pruebas reales de los años 20, con coches de la época. La distancia no crece en línea recta, sino más deprisa (con el cuadrado de la velocidad, por la física del frenado), así que la recta falla a velocidades bajas y altas. Es un caso pequeño: hay pocos datos.", "fuente": "M. Ezekiel (1930), datos de frenado, incluidos en R (paquete datasets, conjunto cars)", "licencia": "Conjunto clásico incluido en R; licencia por verificar."},
        {"id": "diamantes-quilates-precio", "sector": "Economía y vivienda", "areas": "ciencia-de-datos", "dif": 3, "titulo": "Cuánto vale un diamante", "contexto": "Eres tasador en una joyería. Quieres una primera estimación del precio de un diamante a partir de su peso, antes de mirar el color o la pureza.", "mision": "estimar el precio de tres diamantes a partir de su peso en quilates.", "xn": "Peso", "xq": "el peso", "xu": "quilates", "xd": 2, "yn": "Precio", "yq": "el precio", "yu": "$", "yd": 0, "xl": "Peso (quilates)", "yl": "Precio ($)", "nota": "Muestra de 3.000 diamantes (de 53.940). El precio crece con el peso, pero cada vez más deprisa, y la dispersión aumenta: dos diamantes del mismo peso pueden costar muy distinto según su calidad. La recta se equivoca por debajo en los pequeños y se dispersa en los grandes.", "fuente": "Conjunto diamonds, paquete ggplot2 de R (datos de la web de diamantes)", "licencia": "Datos distribuidos con ggplot2; licencia de los datos por verificar."},
        {"id": "rio-nilo-anio-caudal", "sector": "Medio ambiente", "areas": "ciencia-de-datos", "dif": 4, "titulo": "El caudal del Nilo, año a año", "contexto": "Eres hidrólogo y estudias el caudal anual del río Nilo en Asuán desde 1871. Quieres saber si el río lleva cada vez menos agua.", "mision": "estimar el caudal del Nilo para tres años distintos.", "xn": "Año", "xq": "el año", "xu": "", "xpor": "año", "xd": 0, "yn": "Caudal anual", "yq": "el caudal anual", "yu": "10⁸ m³", "yd": 0, "xl": "Año", "yl": "Caudal anual del Nilo en Asuán (10⁸ m³)", "nota": "100 años reales, de 1871 a 1970. En conjunto el caudal baja, pero lo hace de golpe: hay un salto de nivel hacia 1898, que suele atribuirse a las obras de la primera presa de Asuán. Una recta mezcla dos épocas distintas y explica poco.", "fuente": "Cobb (1978), serie del Nilo, incluida en el paquete statsmodels", "licencia": "Datos históricos; el paquete statsmodels usa licencia BSD (por verificar el origen de los datos)."},
    ]

    def casos_juego(self):
        out = []
        for c in self.CASOS_JUEGO:
            f = RAIZ / f"juego--{c['id']}.json"
            if f.exists():
                d = json.loads(f.read_text(encoding="utf-8"))
                t, pp = d["t"], d["p"]
                n = len(t); mt = sum(t) / n; mp = sum(pp) / n
                sxy = sum((a - mt) * (b - mp) for a, b in zip(t, pp)); sxx = sum((a - mt) ** 2 for a in t); syy = sum((b - mp) ** 2 for b in pp)
                r = sxy / (sxx * syy) ** .5 if sxx and syy else 0.0
                out.append(dict(c, src=f"../juego/{c['id']}.json", n=n, r=round(r, 2)))
        return out

    DIF_TXT = {1: "Para empezar", 2: "Intermedio", 3: "Con trampa", 4: "Difícil"}

    def catalogo_juego(self):
        casos = self.casos_juego()
        sectores = sorted({c.get("sector", "Otros") for c in casos})
        def fuerza(r):
            a = abs(r)
            return "fuerte" if a >= .8 else ("moderada" if a >= .5 else "débil")
        filas = []
        for c in sorted(casos, key=lambda c: (c.get("dif", 2), -abs(c["r"]), c["titulo"])):
            bt = "".join(f'<a class="jg-b" data-niv="{nv}" data-id="{esc(c["id"])}" href="tu-contra-la-ia/regresion-{nv}.html?caso={esc(c["id"])}">{txt}</a>'
                         for nv, txt in (("basico", "Básico"), ("medio", "Medio"), ("avanzado", "Avanzado")))
            d = c.get("dif", 2)
            filas.append(f'<tr data-sector="{esc(c.get("sector", "Otros"))}"><td><b>{esc(c["titulo"])}</b><small>{esc(c["xn"])} → {esc(c["yn"])}</small></td>'
                         f'<td><span class="jg-dif jgd{d}">{self.DIF_TXT[d]}</span></td><td>{esc(c.get("sector", "Otros"))}</td><td class="num">' + f'{c["n"]:,}'.replace(",", ".") + '</td>'
                         f'<td class="num">{c["r"]:+.2f}<small>{fuerza(c["r"])}</small></td><td class="bts">{bt}</td></tr>')
        chips = ('<button type="button" class="jg-chip on" data-s="">Todos</button>'
                 + "".join(f'<button type="button" class="jg-chip" data-s="{esc(x)}">{esc(x)}</button>' for x in sectores))
        pend = ("".join(f'<li><b>{n}</b> <span class="est est-planificado">Planificado</span></li>' for n in (("Redes neuronales", "Experto") if self.casos_clas() else ("Clasificación", "Redes neuronales", "Experto"))))
        js = ('<script>(function(){var N=' + str(len(casos)) + ';var c=document.querySelectorAll(".jg-chip"),f=document.querySelectorAll(".jg-tabla tbody tr");'
              'c.forEach(function(b){b.addEventListener("click",function(){c.forEach(function(x){x.classList.remove("on")});b.classList.add("on");'
              'var s=b.getAttribute("data-s");f.forEach(function(r){r.style.display=(!s||r.getAttribute("data-sector")===s)?"":"none"})})});'
              'var NV=["basico","medio","avanzado"];function leer(n){try{return JSON.parse(localStorage.getItem("mm-juego:regresion-"+n+":jugados")||"[]")}catch(e){return[]}}'
              'function pinta(){var tot=[];NV.forEach(function(n){var j=leer(n);tot.push(j.length);'
              'document.querySelectorAll(\'.jg-b[data-niv="\'+n+\'"]\').forEach(function(a){var h=j.indexOf(a.getAttribute("data-id"))>=0;a.classList.toggle("hecho",h);'
              'a.textContent=(h?"✓ ":"")+({basico:"Básico",medio:"Medio",avanzado:"Avanzado"})[n]})});'
              'var e=document.getElementById("jg-prog");if(e)e.innerHTML="Has jugado <b>"+tot[0]+"</b> de "+N+" en Básico · <b>"+tot[1]+"</b> en Medio · <b>"+tot[2]+"</b> en Avanzado"}'
              'pinta();var r=document.getElementById("jg-reset");if(r)r.addEventListener("click",function(){'
              'if(!confirm("¿Borrar tu progreso en este navegador y volver a jugar todos los casos?"))return;'
              'NV.forEach(function(n){try{localStorage.removeItem("mm-juego:regresion-"+n+":jugados");localStorage.removeItem("mm-juego:regresion-"+n)}catch(e){}});pinta()})})();</script>')
        return ('<h2 id="catalogo" style="margin-top:34px">Catálogo de casos</h2>'
                '<p class="desc">Todos los casos reales disponibles, de más fácil a más difícil. Elige uno y el nivel con el que quieres jugarlo, o deja que el juego elija al azar con los botones de arriba. '
                'Los niveles son formas de jugar el mismo caso: en el básico trazas la recta, en el medio calculas y en el avanzado diagnosticas.</p>'
                '<div class="jg-ley-fila">'
                + "".join(f'<div class="jg-ley"><b class="jg-dif jgd{k}">{self.DIF_TXT[k]}</b><i>{t}</i></div>' for k, t in
                          ((1, "relación clara"), (2, "mucha dispersión"), (3, "topes, curvas o valores raros"), (4, "la recta explica poco"))) + '</div>'
                f'<h3 class="jg-h3">Regresión <span class="est est-disponible">{len(casos)} casos</span></h3>'
                '<div class="jg-prog"><span id="jg-prog"></span><button type="button" id="jg-reset" class="jg-chip">↺ Empezar de nuevo</button></div>'
                f'<div class="jg-chips">{chips}</div>'
                '<div class="jg-tabla"><table><thead><tr><th>Caso</th><th>Dificultad</th><th>Sector</th><th>Datos</th><th>Relación (r)</th><th>Jugar en</th></tr></thead>'
                f'<tbody>{"".join(filas)}</tbody></table></div>'
                + self.catalogo_clas() +
                f'<h3 class="jg-h3">Otras familias</h3><ul class="ar-lista">{pend}</ul>' + js)

    def casos_clas(self):
        f = RAIZ / "casos_clasificacion.json"
        if not f.exists():
            return []
        out = []
        for c in json.loads(f.read_text(encoding="utf-8")):
            d = RAIZ / f"clas--{c['id']}.json"
            if d.exists():
                D = json.loads(d.read_text(encoding="utf-8"))
                n = len(D["c"]); pos = sum(D["c"]) / n
                out.append(dict(c, src=f"../juego/clas-{c['id']}.json", n=n, base=round(max(pos, 1 - pos), 3)))
        return out

    def catalogo_clas(self):
        casos = self.casos_clas()
        if not casos:
            return ""
        sectores = sorted({c["sector"] for c in casos})
        filas = []
        for c in sorted(casos, key=lambda c: (c.get("dif", 2), c["titulo"])):
            d = c.get("dif", 2)
            filas.append(f'<tr data-sector="{esc(c["sector"])}"><td><b>{esc(c["titulo"])}</b><small>{esc(c["xn"])} · {esc(c["yn"])}</small></td>'
                         f'<td><span class="jg-dif jgd{d}">{self.DIF_TXT[d]}</span></td><td>{esc(c["sector"])}</td><td class="num">' + f'{c["n"]:,}'.replace(",", ".") + '</td>'
                         f'<td class="num">{c["base"] * 100:.0f} %</td><td class="bts"><a class="jg-b jg-bc" data-id="{esc(c["id"])}" href="tu-contra-la-ia/clasificacion.html?caso={esc(c["id"])}">Jugar</a></td></tr>')
        chips = ('<button type="button" class="jg-chip on" data-s="">Todos</button>'
                 + "".join(f'<button type="button" class="jg-chip" data-s="{esc(x)}">{esc(x)}</button>' for x in sectores))
        js = ('<script>(function(){var N=' + str(len(casos)) + ';var c=document.querySelectorAll("#cl-chips .jg-chip"),f=document.querySelectorAll("#cl-tabla tbody tr");'
              'c.forEach(function(b){b.addEventListener("click",function(){c.forEach(function(x){x.classList.remove("on")});b.classList.add("on");'
              'var s=b.getAttribute("data-s");f.forEach(function(r){r.style.display=(!s||r.getAttribute("data-sector")===s)?"":"none"})})});'
              'function leer(){try{return JSON.parse(localStorage.getItem("mm-juego:clasificacion:jugados")||"[]")}catch(e){return[]}}'
              'function pinta(){var j=leer();document.querySelectorAll(".jg-bc").forEach(function(a){var h=j.indexOf(a.getAttribute("data-id"))>=0;a.classList.toggle("hecho",h);a.textContent=h?"✓ Jugar otra vez":"Jugar"});'
              'var e=document.getElementById("cl-prog");if(e)e.innerHTML="Has jugado <b>"+j.length+"</b> de "+N+" casos"}'
              'pinta();var r=document.getElementById("cl-reset");if(r)r.addEventListener("click",function(){if(!confirm("¿Borrar tu progreso en clasificación y volver a jugar todos los casos?"))return;'
              'try{localStorage.removeItem("mm-juego:clasificacion:jugados")}catch(e){}pinta()})})();</script>')
        return (f'<h3 class="jg-h3">Clasificación <span class="est est-disponible">{len(casos)} casos</span></h3>'
                '<p class="desc">En cada caso dibujas una recta que separa dos clases con dos medidas, y la IA hace la suya. Se comparan con puntos que no has visto. '
                'La columna «Referencia» es el acierto de decir siempre la clase más frecuente: si ya es muy alta, el acierto solo engaña.</p>'
                '<div class="jg-prog"><span id="cl-prog"></span><button type="button" id="cl-reset" class="jg-chip">↺ Empezar de nuevo</button></div>'
                f'<div class="jg-chips" id="cl-chips">{chips}</div>'
                '<div class="jg-tabla"><table id="cl-tabla"><thead><tr><th>Caso</th><th>Dificultad</th><th>Sector</th><th>Datos</th><th>Referencia</th><th>Jugar</th></tr></thead>'
                f'<tbody>{"".join(filas)}</tbody></table></div>' + js)

    def paginas_juego(self):
        niveles = [("Regresión", "regresion", "Predecir un número con datos reales: la recta, el error y el rango.", True),
                   ("Clasificación", "clasificacion", "Decidir entre categorías: umbral, matriz de confusión, falsos positivos.", False),
                   ("Redes neuronales", "redes", "Cuándo una red supera a un modelo sencillo y cuándo no.", False),
                   ("Experto", "experto", "Casos mixtos de cualquier ámbito, sin pistas.", False)]
        tarj = []
        for nombre, clave, desc, activo in niveles:
            subs = [("Básico", "🟢"), ("Medio", "🟡"), ("Avanzado", "🔴")] if clave != "experto" else [("Experto", "⚫")]
            for sub, ico in subs:
                on = activo and sub in ("Básico", "Medio", "Avanzado")
                if clave == "clasificacion":
                    on = bool(self.casos_clas()) and sub == "Básico"
                titulo = f"{ico} {nombre} · {sub}" if clave != "experto" else f"{ico} Experto"
                if on:
                    dest = "clasificacion" if clave == "clasificacion" else "regresion-" + sub.lower().replace(chr(225), chr(97))
                    tarj.append(f'<a class="jg-nivel on" href="tu-contra-la-ia/{dest}.html"><h3>{titulo}</h3><p>{esc(desc)}</p>'
                                f'<span class="estado publicado">Disponible · juega ahora</span></a>')
                else:
                    tarj.append(f'<div class="jg-nivel off"><h3>{titulo}</h3><p>{esc(desc)}</p><span class="estado idea">Próximamente</span></div>')
        cuerpo = ('<h2>Tú contra la IA</h2>'
                  '<p class="desc">Aquí no lees: decides. Te damos un caso real, un enunciado y unas preguntas; tú propones tu respuesta, '
                  'la IA propone la suya y después se comparan con el valor real. Al final recibes una nota y una valoración de en qué has acertado y en qué has fallado.</p>'
                  '<ol class="jg-pasos"><li><b>Caso real</b>: cada ronda elige al azar uno, con datos de verdad.</li>'
                  '<li><b>Tu respuesta</b>: lees la nube de puntos, dibujas tu recta y predices.</li>'
                  '<li><b>La IA responde</b>: la recta de mínimos cuadrados, el mismo método de los proyectos.</li>'
                  '<li><b>Valoración</b>: nota sobre 100, aciertos, fallos y qué paso del curso repasar.</li></ol>'
                  f'<div class="jg-hub">{"".join(tarj)}</div>'
                  + self.catalogo_juego() +
                  '<p class="desc">De momento juegas en solitario y sin premios: tu progreso se guarda solo en este navegador.</p>')
        self.escribir("tu-contra-la-ia.html", self.pagina("Tú contra la IA", cuerpo, "", "juego",
                      descripcion="Compite contra un modelo de IA con datos reales y recibe una valoración."))
        casos = self.casos_juego()
        for sub, niv in (("Básico", "basico"), ("Medio", "medio"), ("Avanzado", "avanzado")):
            cuerpo2 = ('<p class="migas"><a href="../tu-contra-la-ia.html">← Tú contra la IA</a></p>'
                       f'<h2>Regresión · {sub} <span class="estado publicado">Ronda de práctica</span></h2>'
                       '<div id="jg" class="jg"><noscript><p class="vacio">Este juego necesita JavaScript.</p></noscript></div>'
                       f'<script src="../juego-regresion-{niv}.js" defer></script>')
            self.escribir(f"tu-contra-la-ia/regresion-{niv}.html", self.pagina(f"Tú contra la IA · Regresión {niv}", cuerpo2, "../", "juego",
                          descripcion=f"Ronda de regresión ({niv}) contra la IA con datos reales."))
        cc = self.casos_clas()
        if cc:
            cuerpo3 = ('<div id="jg" class="jg"><noscript><p class="vacio">Este juego necesita JavaScript.</p></noscript></div>'
                       '<script src="../juego-clasificacion.js" defer></script>')
            self.escribir("tu-contra-la-ia/clasificacion.html", self.pagina("Tú contra la IA · Clasificación", cuerpo3, "../", "juego",
                          descripcion="Dibuja una recta que separe dos clases y compárala con la de una IA, con datos reales."))
            self.escribir("juego-clasificacion.js", JUEGO_CLAS_JS.replace("__CASOS__", json.dumps(cc, ensure_ascii=False)))
            for c in cc:
                origen = RAIZ / f"clas--{c['id']}.json"
                self.copiar(origen, f"juego/clas-{c['id']}.json")
                self.escribir(f"juego/clas-{c['id']}.js", "window.MMD=window.MMD||{};window.MMD[" + json.dumps(c["id"]) + "]=" + origen.read_text(encoding="utf-8") + ";")
        for c in casos:
            origen = RAIZ / f"juego--{c['id']}.json"
            self.copiar(origen, f"juego/{c['id']}.json")
            self.escribir(f"juego/{c['id']}.js", "window.MMD=window.MMD||{};window.MMD[" + json.dumps(c["id"]) + "]=" + origen.read_text(encoding="utf-8") + ";")
        for niv in ("regresion-basico", "regresion-medio", "regresion-avanzado"):
            self.escribir(f"juego-{niv}.js", JUEGO_JS.replace("__CASOS__", json.dumps(casos, ensure_ascii=False)).replace("__NIVEL__", niv))

    def sobre(self):
        sitio = self.cfg["sitio"]
        info = sitio.get("sobre") or {}
        textos = "".join(f"<p>{esc(t)}</p>" for t in (sitio.get("acerca") or []))
        fuentes = sorted({f["nombre"] for f in self.cfg.get("feeds", [])})
        reglas = "".join(f"<li><b>{esc(self.temas.get(r['tema'], r['tema']))}</b>: "
                         f"{esc(', '.join(r.get('palabras', [])[:6]))}…</li>"
                         for r in self.cfg.get("clasificacion", []) if r["tema"] in self.temas)
        no_hace = "".join(f"<li>{esc(t)}</li>" for t in info.get("no_hace", []))
        contacto = (f'<p>Puedes escribirme desde <a href="{esc(self.formulario)}" target="_blank" '
                    f'rel="noopener noreferrer">este formulario</a>; no se muestra ningún correo.</p>'
                    if self.formulario else
                    "<p>Próximamente habrá un formulario de contacto privado.</p>")
        cuerpo = (
            '<div class="sobre"><h2>Sobre el proyecto</h2>' + textos
            + (f"<h3>Qué es esta web</h3><p>{esc(info['que_es'])}</p>" if info.get("que_es") else "")
            + "<h3>Cómo se seleccionan las noticias</h3>"
              "<p>Cada día un programa lee los canales RSS de las fuentes y se queda solo con los "
              "titulares que tienen que ver con inteligencia artificial, robótica y automatización "
              "(según una lista de palabras clave). Las fuentes muy generales pasan además este filtro; "
              "las especializadas entran enteras. Los titulares casi idénticos de medios distintos se "
              "agrupan en uno, y en la portada se limita cuántos entran de cada medio al día.</p>"
              "<h3>Cómo se clasifican</h3><p>Por reglas de prioridad: se comprueba cada tema en este "
              "orden y gana el primero que encaja (si ninguno, va a Inteligencia artificial).</p>"
              f"<ul>{reglas}</ul>"
            + "<h3>Fuentes</h3><p>" + esc(" · ".join(fuentes)) + "</p>"
              "<p>Los titulares en inglés se traducen automáticamente al castellano; el original "
              "aparece al pasar el cursor. De cada noticia solo se muestra título, fuente, fecha y "
              "enlace: el contenido pertenece a cada medio.</p>"
              "<h3>Resúmenes semanales</h3><p>Los escribo y reviso yo cada semana, con enlaces a las "
              "fuentes.</p>"
            + (f"<h3>Qué no hace esta web</h3><ul>{no_hace}</ul>" if no_hace else "")
            + "<h3>Contacto</h3>" + contacto + "</div>")
        self.escribir("sobre.html", self.pagina(
            "Sobre el proyecto", cuerpo, "", "sobre",
            descripcion="Qué es esta web, cómo se eligen y clasifican las noticias y qué no hace."))

    # -- archivo
    def archivo(self):
        por_mes = defaultdict(list)
        for a in self.articulos:
            por_mes[(a["_dt"].year, a["_dt"].month)].append(a)

        años = sorted({y for y, _ in por_mes}, reverse=True)
        partes = ['<h2>Archivo por año y mes</h2>']
        if not años:
            partes.append('<p class="vacio">El archivo se irá llenando con el tiempo.</p>')
        for y in años:
            partes.append(f"<h3>{y}</h3><div class=\"fichas\">")
            for m in sorted((mm for yy, mm in por_mes if yy == y), reverse=True):
                partes.append(
                    f'<a class="ficha" href="{y}/{m:02d}/index.html">'
                    f'<b>{MESES[m - 1].capitalize()}</b>'
                    f'<span>{len(por_mes[(y, m)])} titulares</span></a>')
            partes.append("</div>")
        self.escribir("archivo/index.html",
                      self.pagina("Archivo", "".join(partes), "../", "archivo"))

        for (y, m), items in por_mes.items():
            carpeta = f"archivo/{y}/{m:02d}"
            raiz = "../../../"
            fichas = []
            for clave, nombre in self.temas.items():
                propios = [a for a in items if a["tema"] == clave]
                if not propios:
                    continue
                fichas.append(
                    f'<a class="ficha" style="--c:{self.color(clave)}" '
                    f'href="{clave}.html"><b>{esc(nombre)}</b>'
                    f'<span>{len(propios)} titulares</span></a>')
                cuerpo = (f'<h2 style="--c:{self.color(clave)}">{esc(nombre)} · '
                          f'{MESES[m - 1]} {y}</h2>'
                          f'<p><a href="index.html">← {MESES[m - 1].capitalize()} {y}</a></p>'
                          + self.lista_por_dias(propios))
                self.escribir(f"{carpeta}/{clave}.html",
                              self.pagina(f"{nombre} — {MESES[m - 1]} {y}", cuerpo,
                                          raiz, "archivo", buscador=True))
            cuerpo = (f'<h2>{MESES[m - 1].capitalize()} {y}'
                      f'<small>{len(items)} titulares</small></h2>'
                      f'<p><a href="../../index.html">← Todo el archivo</a></p>'
                      f'<div class="fichas">{"".join(fichas)}</div>'
                      '<h3>Todo el mes, por fecha</h3>'
                      + self.lista_por_dias(items))
            self.escribir(f"{carpeta}/index.html",
                          self.pagina(f"{MESES[m - 1].capitalize()} {y}", cuerpo, raiz,
                                      "archivo", buscador=True))

    @staticmethod
    def localizar_recurso(nombre):
        if not nombre or "/" in nombre or "\\" in nombre or not nombre.lower().endswith(".pdf"):
            return None
        for carpeta in (RAIZ, RAIZ / "recursos"):
            f = carpeta / nombre
            if f.is_file():
                return f
        return None

    def ayuda_html(self, ayudas, raiz):
        trozos = []
        for a in ayudas or []:
            r = self.recursos.get(a.get("r"))
            if not r:
                continue
            ini, _ = r["_subs"].get(a.get("s"), (1, 1))
            pag = ini + int(a.get("p", 1)) - 1
            texto = f'{esc(a.get("s", ""))} · {esc(a.get("t", ""))} (pág. {int(a.get("p", 1))})'
            if r["_existe"]:
                trozos.append(f'<a class="ver-pdf" href="{raiz}recursos/{quote(r["archivo"])}#page={pag}" target="_blank" '
                              f'rel="noopener noreferrer">{texto}</a>')
            else:
                trozos.append(texto)
        if not trozos:
            return ""
        return '<p class="ayuda"><b>Ayuda en el libro:</b> ' + '<span class="sep">·</span>'.join(trozos) + "</p>"

    def ayuda_paso(self, pid, n):
        d = (self.ayudas.get(pid) or {}).get(str(n))
        return d if isinstance(d, dict) and (d.get("bloques") or d.get("secciones")) else None

    @staticmethod
    def caja_aprenderas(lista, que="proyecto"):
        if not lista:
            return ""
        ico = ["📈", "📐", "🎯", "📏", "✅", "🗣️", "🔍", "🧪", "🧭", "💡"]
        col = ["#38bdf8", "#fbbf24", "#4ade80", "#fb7185", "#a78bfa", "#38bdf8"]
        return (f'<h3 class="ap-t">Al terminar este {que} sabrás:</h3><div class="ap">'
                + "".join(f'<div style="--c:{col[i % len(col)]}"><i>{ico[i % len(ico)]}</i>{esc(x)}</div>'
                          for i, x in enumerate(lista)) + "</div>")

    @staticmethod
    def svg_flujo_hero(f):
        f = f or {"entrada": ["📥", "Datos", "entrada (x)"], "modelo": ["⚙️", "Modelo", "aprende de los datos"],
                  "salida": ["🎯", "Resultado", "salida (y)"]}
        import textwrap
        def caja(x, w, cy, d, col, grande=False):
            n1 = max(6, int((w - 14) / 7.6)); n2 = max(8, int((w - 14) / 6.0))
            l1 = textwrap.wrap(d[1], n1, break_long_words=False) or [""]; l2 = textwrap.wrap(d[2], n2, break_long_words=False) or [""]
            f1 = max(9, min(13, int((w - 10) / (0.62 * max(len(x) for x in l1)))))
            h = 46 + 17 * len(l1) + 14 * len(l2) + 8
            y = cy - h // 2
            relleno = "#0f2747" if grande else "#16213a"
            grosor = ' stroke-width="2"' if grande else ""
            cx = x + w // 2
            o = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{relleno}" stroke="{col}"{grosor}/>'
                 f'<text x="{cx}" y="{y + 30}" text-anchor="middle" font-size="24">{esc(d[0])}</text>')
            yy = y + 50
            for ln in l1:
                o += f'<text x="{cx}" y="{yy}" text-anchor="middle" fill="#e6edf7" font-size="{f1}" font-weight="700">{esc(ln)}</text>'; yy += 17
            yy -= 3
            for ln in l2:
                o += f'<text x="{cx}" y="{yy + 3}" text-anchor="middle" fill="#9aa8bf" font-size="11">{esc(ln)}</text>'; yy += 14
            return o
        return ('<svg viewBox="0 0 400 220" role="img" aria-label="Entrada, modelo, salida"><defs>'
                '<marker id="fh" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0 0L8 4L0 8Z" fill="#38bdf8"/></marker></defs>'
                + caja(6, 104, 110, f["entrada"], "#fbbf24")
                + '<line x1="112" y1="110" x2="150" y2="110" stroke="#38bdf8" stroke-width="2" marker-end="url(#fh)"/>'
                + caja(152, 96, 110, f["modelo"], "#38bdf8", True)
                + '<line x1="250" y1="110" x2="288" y2="110" stroke="#38bdf8" stroke-width="2" marker-end="url(#fh)"/>'
                + caja(290, 104, 110, f["salida"], "#4ade80") + '</svg>')

    def resultado_final(self, p, titulo="Si completas este proyecto llegarás a esto", tag="Resultado esperado"):
        f = RAIZ / f"datos--{p['id']}.json"
        if not f.is_file():
            return ""
        try:
            D = json.loads(f.read_text(encoding="utf-8"))
            T, P, E = D["t"], D["p"], D["e"]
            m, b, r2, rmse, mae = D["m"], D["b"], D["r2"], D["rmse"], D["mae"]
        except (ValueError, KeyError, OSError):
            return ""
        M = meta_de(p["id"])

        def ticks(lo, hi, n=5):
            paso = (hi - lo) / n
            mag = 10 ** math.floor(math.log10(paso))
            paso = min((c * mag for c in (1, 2, 2.5, 5, 10) if c * mag >= paso), default=paso)
            v, out = math.ceil(lo / paso) * paso, []
            while v <= hi + 1e-9:
                out.append(round(v, 6))
                v += paso
            return out

        gx, gy = (max(T) - min(T)) * 0.05, (max(P) - min(P)) * 0.08
        x0, x1, y0, y1 = min(T) - gx, max(T) + gx, min(P) - gy, max(P) + gy
        W, H, ml, mb = 720, 380, 56, 44
        X = lambda v: ml + (v - x0) / (x1 - x0) * (W - ml - 12)
        Y = lambda v: 12 + (y1 - v) / (y1 - y0) * (H - mb - 12)
        fx = lambda v: f"{v:g}"
        pts = "".join(f'<circle cx="{X(T[i]):.1f}" cy="{Y(P[i]):.1f}" r="2.3" fill="{"#fbbf24" if E[i] else "#38bdf8"}" fill-opacity=".45"/>'
                      for i in range(0, len(T), max(1, len(T) // 1000)))
        ejes = "".join(f'<line x1="{X(v):.0f}" y1="12" x2="{X(v):.0f}" y2="{H - mb}" stroke="#22304a"/>'
                       f'<text x="{X(v):.0f}" y="{H - mb + 18}" text-anchor="middle" fill="#9aa8bf" font-size="12">{fx(v)}</text>'
                       for v in ticks(x0, x1))
        ejes += "".join(f'<line x1="{ml}" y1="{Y(v):.0f}" x2="{W - 12}" y2="{Y(v):.0f}" stroke="#22304a"/>'
                        f'<text x="{ml - 8}" y="{Y(v) + 4:.0f}" text-anchor="end" fill="#9aa8bf" font-size="12">{fx(v)}</text>'
                        for v in ticks(y0, y1))
        xa, xb = min(T), max(T)
        recta = f'<line x1="{X(xa):.1f}" y1="{Y(m * xa + b):.1f}" x2="{X(xb):.1f}" y2="{Y(m * xb + b):.1f}" stroke="#4ade80" stroke-width="3.5"/>'
        dm, db = M["md"] + 1, M["bd"] + 1
        ecu = f'y = {m:.{dm}f}·x {"−" if b < 0 else "+"} {abs(b):.{db}f}'.replace(".", ",").replace("-", "−")
        ancho = 9 * len(ecu) + 24
        rx = X(x1) - ancho - 12 if m < 0 else X(x0) + 12
        ry = 14
        svg = (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Nube de puntos y recta de regresión">{ejes}{pts}{recta}'
               f'<rect x="{rx:.0f}" y="{ry}" width="{ancho}" height="30" rx="8" fill="#0f2747" stroke="#4ade80"/>'
               f'<text x="{rx + ancho / 2:.0f}" y="{ry + 20}" text-anchor="middle" fill="#e6edf7" font-size="15" font-weight="700" font-family="monospace">{esc(ecu)}</text>'
               f'<text x="{(W + ml) / 2}" y="{H - 6}" text-anchor="middle" fill="#9aa8bf" font-size="12">{esc(M["xl"])}</text>'
               f'<text x="14" y="{H / 2 - 20}" fill="#9aa8bf" font-size="12" transform="rotate(-90 14 {H / 2 - 20})">{esc(M["yl"])}</text></svg>')
        num = lambda v, d=2: f"{v:.{d}f}".replace(".", ",")
        kg = ('<div class="kg">'
              f'<div><small>Ecuación</small><strong style="color:#4ade80;font-size:1rem">{esc(ecu)}</strong></div>'
              f'<div><small>R² (prueba)</small><strong style="color:#38bdf8">{num(r2)}</strong></div>'
              f'<div><small>RMSE</small><strong style="color:#fbbf24">{num(rmse)} {esc(M["yu"])}</strong></div>'
              f'<div><small>MAE</small><strong style="color:#fb7185">{num(mae)} {esc(M["yu"])}</strong></div></div>')
        concl = f'<div class="concl"><b>Conclusión:</b> {esc(p.get("conclusion") or p.get("resultados", ""))}</div>'
        return (f'<section class="esperado-g"><span class="etq" style="color:#4ade80;font-size:.72rem;letter-spacing:.1em;text-transform:uppercase;font-weight:700">{esc(tag)}</span>'
                f'<h2 style="--c:#4ade80">{esc(titulo)}</h2>'
                '<p class="sub" style="color:var(--suave);margin:0">Puntos azules: datos de entrenamiento · puntos ámbar: datos de prueba · línea verde: la recta que calcularás.</p>'
                f'{svg}{kg}{concl}</section>')

    def graficos_resultado(self, p):
        if (RAIZ / f"img--{p['id']}--cuaderno.png").is_file():
            self.copiar(RAIZ / f"img--{p['id']}--cuaderno.png", f"img/{p['id']}--cuaderno.png")
            ex = p.get("graficos_texto") or [("1 · Nube de puntos", "Cada punto es una hora de funcionamiento. La nube baja casi en línea recta: una recta tiene sentido."),
                  ("2 · Recta de regresión", "La línea es la recta calculada con los datos de entrenamiento y dibujada sobre los de prueba. Cuanto más pegados, mejor predice."),
                  ("3 · Análisis de residuos", "El error de cada predicción (real − predicho). Repartido al azar alrededor del cero indica que la recta es suficiente.")]
            return ('<h3 class="sec-g">Las gráficas que genera el código del proyecto</h3>'
                    f'<figure class="fig-cuaderno"><img src="../img/{esc(p["id"])}--cuaderno.png" alt="Gráficas generadas por el código: nube de puntos, recta de regresión y residuos" loading="lazy">'
                    '<figcaption>Salida real del código ejecutado en Colab.</figcaption></figure>'
                    '<div class="grafs-res">' + "".join(f'<figure><h4>{esc(t)}</h4><figcaption>{esc(c)}</figcaption></figure>' for t, c in ex) + '</div>')
        reales = []
        for nombre, titulo, texto in (
                ("cuaderno-dispersion.png", "1 · Nube de puntos (plt.scatter)",
                 "Salida real del código en Colab. Cada punto es una hora de funcionamiento: la nube baja casi en línea recta, así que una recta tiene sentido."),
                ("cuaderno-recta.png", "2 · Recta de regresión",
                 "Salida real del código: los datos de prueba (puntos) y la recta calculada con los datos de entrenamiento. Cuanto más pegados a la línea, mejor predice."),
                ("cuaderno-residuos.png", "3 · Análisis de residuos",
                 "Salida real del código: el error de cada predicción (real − predicho). Si se reparten al azar alrededor del cero, la recta es suficiente; una curva o un abanico indicarían que falta algo.")):
            if (RAIZ / f"img--{p['id']}--{nombre}").is_file():
                self.copiar(RAIZ / f"img--{p['id']}--{nombre}", f"img/{p['id']}--{nombre}")
                reales.append(f'<figure><h4>{esc(titulo)}</h4><img src="../img/{esc(p["id"])}--{esc(nombre)}" alt="{esc(titulo)}" loading="lazy">'
                              f'<figcaption>{esc(texto)}</figcaption></figure>')
        if reales:
            return ('<h3 class="sec-g">Las gráficas que genera el código del proyecto</h3><div class="grafs-res">' + "".join(reales) + '</div>')
        if p["id"] != "potencia-central-regresion-simple":
            return ""
        f = RAIZ / f"datos--{p['id']}.json"
        if not f.is_file():
            return ""
        try:
            D = json.loads(f.read_text(encoding="utf-8"))
            T, P, E = D["t"], D["p"], D["e"]
            m, b = D["m"], D["b"]
        except (ValueError, KeyError, OSError):
            return ""
        W, H, ml, mb = 520, 320, 52, 40

        def panel(xmin, xmax, ymin, ymax, xt, yt, xl, yl, cuerpo_fn):
            X = lambda v: ml + (v - xmin) / (xmax - xmin) * (W - ml - 10)
            Y = lambda v: 10 + (ymax - v) / (ymax - ymin) * (H - mb - 10)
            g = "".join(f'<line x1="{X(v):.0f}" y1="10" x2="{X(v):.0f}" y2="{H - mb}" stroke="#22304a"/>'
                        f'<text x="{X(v):.0f}" y="{H - mb + 16}" text-anchor="middle" fill="#9aa8bf" font-size="11">{v}</text>' for v in xt)
            g += "".join(f'<line x1="{ml}" y1="{Y(v):.0f}" x2="{W - 10}" y2="{Y(v):.0f}" stroke="#22304a"/>'
                         f'<text x="{ml - 6}" y="{Y(v) + 4:.0f}" text-anchor="end" fill="#9aa8bf" font-size="11">{v}</text>' for v in yt)
            return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(xl)} frente a {esc(yl)}">{g}{cuerpo_fn(X, Y)}'
                    f'<text x="{(W + ml) / 2}" y="{H - 6}" text-anchor="middle" fill="#9aa8bf" font-size="11">{esc(xl)}</text>'
                    f'<text x="12" y="{H / 2 - 20}" fill="#9aa8bf" font-size="11" transform="rotate(-90 12 {H / 2 - 20})">{esc(yl)}</text></svg>')

        def nube(X, Y):
            return "".join(f'<circle cx="{X(T[i]):.1f}" cy="{Y(P[i]):.1f}" r="2.2" fill="#38bdf8" fill-opacity=".45"/>'
                           for i in range(0, len(T), 8))

        def recta(X, Y):
            l = (f'<line x1="{X(1.8):.1f}" y1="{Y(m * 1.8 + b):.1f}" x2="{X(37.1):.1f}" y2="{Y(m * 37.1 + b):.1f}" '
                 'stroke="#4ade80" stroke-width="3.5"/>')
            return "".join(f'<circle cx="{X(T[i]):.1f}" cy="{Y(P[i]):.1f}" r="2.2" fill="#fbbf24" fill-opacity=".35"/>'
                           for i in range(0, len(T), 8) if E[i]) + l

        idx = [i for i in range(len(T)) if E[i]]
        res = [(m * T[i] + b, P[i] - (m * T[i] + b)) for i in idx]

        def resid(X, Y):
            c = "".join(f'<circle cx="{X(a):.1f}" cy="{Y(r):.1f}" r="2.2" fill="#a78bfa" fill-opacity=".5"/>' for a, r in res[::2])
            return (c + f'<line x1="{X(425)}" y1="{Y(0):.1f}" x2="{X(495)}" y2="{Y(0):.1f}" stroke="#fb7185" stroke-width="2.5"/>'
                    + "".join(f'<line x1="{X(425)}" y1="{Y(v):.1f}" x2="{X(495)}" y2="{Y(v):.1f}" stroke="#fbbf24" stroke-dasharray="5 4"/>' for v in (-10.5, 10.5)))

        tarjetas = [
            ("1 · Nube de puntos", panel(0, 40, 415, 500, (0, 10, 20, 30, 40), (420, 440, 460, 480, 500), "Temperatura (°C)", "Potencia (MW)", nube),
             "Cada punto es una hora de funcionamiento. La nube baja casi en línea recta: a más calor, menos potencia. Así sabemos, antes de calcular nada, que una recta tiene sentido."),
            ("2 · Recta de regresión", panel(0, 40, 415, 500, (0, 10, 20, 30, 40), (420, 440, 460, 480, 500), "Temperatura (°C)", "Potencia (MW)", recta),
             "La línea verde es la recta que calculas con el código (y = −2,177·x + 497,15) sobre los datos de prueba, que el modelo no vio al aprender. Cuanto más pegados a la línea, mejor predice."),
            ("3 · Análisis de residuos", panel(425, 495, -32, 32, (430, 450, 470, 490), (-30, -20, -10, 0, 10, 20, 30), "Potencia predicha (MW)", "Error (MW)", resid),
             "Cada punto es el error de una predicción. Si se reparten al azar alrededor de la línea roja (error 0) y casi todos caen entre las amarillas (±10,5 MW), el modelo no tiene sesgo y la recta es suficiente."),
        ]
        return ('<div class="grafs-res">' + "".join(
            f'<figure><h4>{t}</h4>{svg}<figcaption>{esc(c)}</figcaption></figure>' for t, svg, c in tarjetas) + '</div>')

    def hero_proyecto(self, p, npasos):
        est = p.get("estado", "idea")
        nivel = (p.get("nivel") or "").strip().lower()
        chips = [("c1", f'Nivel {self.NIVEL_TXT.get(nivel, nivel)}', "#4ade80")]
        if p.get("area"):
            chips.append(("c2", str(p["area"]).capitalize(), "#38bdf8"))
        if p.get("tecnica"):
            chips.append(("c3", p["tecnica"], "#fbbf24"))
        if p.get("registros"):
            chips.append(("c4", p["registros"], "#a78bfa"))
        ch = "".join(f'<span class="chip2" style="color:{c};border-color:{c}77">{esc(t)}</span>' for _, t, c in chips)
        meta = []
        if p.get("tiempo"):
            meta.append(f'⏱ ≈ {esc(p["tiempo"])}')
        if npasos:
            meta.append(f'{npasos} pasos')
        if p.get("herramientas"):
            meta.append(esc(", ".join(p["herramientas"])))
        return (f'<section class="hero"><div><span class="etq">{esc(self.BLOQUES_TXT.get(p.get("bloque"), "Proyecto"))} · '
                f'{esc(self.NIVEL_TXT.get(nivel, nivel))} · {esc(self.ESTADOS.get(est, est))}</span>'
                f'<h1>{esc(p.get("titulo", ""))}</h1><p class="sub">{esc(p.get("descripcion", ""))}</p>'
                f'<div class="chips2">{ch}</div><p class="sub">{" · ".join(meta)}</p></div>'
                f'<div class="flujo-h">{self.svg_flujo_hero(p.get("flujo"))}</div></section>')

    BLOQUES_TXT = {"regresion": "Regresión", "clasificacion": "Clasificación", "redes": "Redes neuronales", "experto": "Experto"}

    @staticmethod
    def red_progreso(pid, titulos):
        n = len(titulos)
        if n < 2:
            return ""
        ys = [75, 40, 105, 55, 95, 40, 110, 60, 90, 75]
        X = lambda i: 60 + i * (840 / (n - 1))
        Y = lambda i: ys[i % len(ys)]
        lin = "".join(f'<line class="rl" data-i="{i}" x1="{X(i):.0f}" y1="{Y(i)}" x2="{X(i + 1):.0f}" y2="{Y(i + 1)}" stroke="#22304a" stroke-width="1.6"/>'
                      for i in range(n - 1))
        nod = "".join(f'<a href="#paso-{i + 1}"><g class="rn" data-i="{i + 1}"><title>{esc(t)}</title>'
                      f'<circle cx="{X(i):.0f}" cy="{Y(i)}" r="16" fill="#16213a" stroke="#22304a" stroke-width="2"/>'
                      f'<text x="{X(i):.0f}" y="{Y(i) + 5}" text-anchor="middle" fill="#e6edf7" font-size="13" font-weight="700">{i + 1}</text></g></a>'
                      for i, t in enumerate(titulos))
        return (f'<div class="red" data-red="{esc(pid)}"><h3 style="margin:0 0 6px;font-size:1.05rem">Tu recorrido: una red neuronal que se ilumina</h3>'
                f'<svg viewBox="0 0 960 150" role="img" aria-label="Progreso por pasos">{lin}{nod}</svg>'
                '<p>Cada nodo es un paso. Al marcarlo como completado se enciende en verde y se conecta con el siguiente. Pulsa un nodo para ir a él.</p></div>')

    def bloques_html(self, bloques, pid=""):
        out = []
        for b in bloques:
            t = b.get("t")
            if t == "sec":
                out.append(f'<h3 class="sec">{esc(b.get("x", ""))}<span class="pag">{esc(b.get("pag", ""))}</span></h3>')
            elif t == "h":
                out.append(f'<h4>{esc(b.get("x", ""))}</h4>')
            elif t == "p":
                out.append(f'<p>{esc(b.get("x", ""))}</p>')
            elif t == "ul":
                out.append("<ul>" + "".join(f"<li>{esc(x)}</li>" for x in b.get("x", [])) + "</ul>")
            elif t == "etq":
                k = b.get("k", "sencilla")
                k = k if k in ("sencilla", "atencion", "nota", "regla") else "sencilla"
                out.append(f'<div class="callout {k}"><b>{esc(b.get("titulo", ""))}</b>{esc(b.get("x", ""))}</div>')
            elif t == "tabla":
                cab = "".join(f"<th>{esc(c)}</th>" for c in b.get("cab", []))
                filas = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in f) + "</tr>" for f in b.get("filas", []))
                pie = b.get("pie")
                if isinstance(pie, str):
                    tf = f'<tfoot><tr><td colspan="{max(1, len(b.get("cab", [])))}">{esc(pie)}</td></tr></tfoot>' if pie else ""
                else:
                    tf = ("<tfoot><tr>" + "".join(f"<td>{esc(c)}</td>" for c in pie) + "</tr></tfoot>") if pie else ""
                out.append(f'<div class="tabla-scroll"><table class="tabla-libro"><thead><tr>{cab}</tr></thead>'
                           f'<tbody>{filas}</tbody>{tf}</table></div>')
                if b.get("nota"):
                    out.append(f'<p class="tabla-nota">{esc(b["nota"])}</p>')
            elif t == "code":
                x = b.get("x", "")
                abierto = " open" if x.count("\n") < 24 else ""
                out.append(f'<details class="codigo"{abierto}><summary>{esc(b.get("titulo", "Código"))}</summary>'
                           f'<button class="copiar" type="button">Copiar</button><pre class="cod"><code>{esc(x)}</code></pre></details>')
            elif t == "salida":
                out.append(f'<p class="etiqueta-salida">Salida real del programa</p><pre class="salida">{esc(b.get("x", ""))}</pre>')
            elif t == "lab":
                out.append(self.lab_html(pid, b))
            elif t == "graf":
                out.append(self.graf_html(pid, b))
            elif t == "leer":
                filas = [("👀 Qué ves", b.get("ver"), "#38bdf8"), ("🧭 Cómo se lee", b.get("leer"), "#a78bfa"),
                         ("💡 Qué nos dice aquí", b.get("dice"), "#4ade80")]
                cuerpo = "".join(f'<div style="--c:{c}"><b>{e}</b><span>{esc(x)}</span></div>' for e, x, c in filas if x)
                if b.get("ojo"):
                    cuerpo += f'<div class="ojo"><span>⚠️ <b style="display:inline;color:#fbbf24">Ojo:</b> {esc(b["ojo"])}</span></div>'
                out.append(f'<div class="leer">{cuerpo}</div>')
            elif t in ("nubes3", "patrones"):
                out.append(self.svg_estaticos(t))
            elif t == "flujo":
                out.append(self.svg_flujo())
            elif t == "gauge":
                try:
                    v = max(0.0, min(1.0, float(b.get("valor", 0))))
                except (TypeError, ValueError):
                    v = 0.0
                out.append('<div class="gauge-b"><svg viewBox="0 0 120 78"><path d="M10 68 A50 50 0 0 1 110 68" fill="none" stroke="#22304a" '
                           'stroke-width="12" stroke-linecap="round"/><path d="M10 68 A50 50 0 0 1 110 68" fill="none" stroke="#38bdf8" '
                           f'stroke-width="12" stroke-linecap="round" stroke-dasharray="157" stroke-dashoffset="{157 * (1 - v):.1f}"/>'
                           f'<text x="60" y="64" text-anchor="middle" fill="#e6edf7" font-size="22" font-weight="800" font-family="monospace">'
                           f'{str(round(v, 2)).replace(".", ",")}</text></svg><small>{esc(b.get("etq", ""))}</small></div>')
            elif t == "kpis":
                out.append('<div class="kpis-g">' + "".join(
                    f'<div class="kpi-g" style="--c:{esc(k.get("c", "#38bdf8"))}"><strong>{esc(k.get("v", ""))}</strong>'
                    f'<small>{esc(k.get("x", ""))}</small></div>' for k in b.get("items", [])) + "</div>")
            elif t == "glosa":
                out.append('<table class="glosa"><tbody>' + "".join(
                    f'<tr><td>{esc(a)}</td><td>{esc(c)}</td></tr>' for a, c in b.get("filas", [])) + "</tbody></table>")
            elif t == "desp":
                ab = " open" if b.get("abierto") else ""
                if not any("desp-todos" in o for o in out):
                    out.append('<p class="desp-todos"><button type="button" class="boton" onclick="var d=document.querySelectorAll(\'details.desp-diag\'),a=[].some.call(d,function(x){return!x.open});d.forEach(function(x){x.open=a});this.textContent=a?\'Cerrar todos los diagnósticos\':\'Abrir todos los diagnósticos\'">Abrir todos los diagnósticos</button></p>')
                dentro = b.get("bloques", [])
                nombres = [re.sub(r"^[^\w¿¡]+", "", x.get("x", "")).replace(" (entrenamiento y prueba)", "") for x in dentro if x.get("t") == "h"]
                nimg = sum(1 for x in dentro if x.get("t") == "img")
                resumen = f"{nimg} gráficos: " + ", ".join(nombres[:4]) + ("…" if len(nombres) > 4 else "") if nimg else b.get("sub", "")
                out.append(f'<details class="desp-diag"{ab}><summary>{esc(b.get("titulo",""))} <small>· {esc(resumen)}</small></summary>' + self.bloques_html(dentro, pid) + '</details>')
            elif t == "img":
                nombre = b.get("archivo", "")
                origen = RAIZ / f"img--{pid}--{nombre}"
                if not origen.is_file() and nombre.startswith("cuaderno-") and (RAIZ / f"img--{pid}--cuaderno.png").is_file():
                    nombre = "cuaderno.png"
                    origen = RAIZ / f"img--{pid}--{nombre}"
                if origen.is_file():
                    self.copiar(origen, f"img/{pid}--{nombre}")
                    out.append(f'<figure class="fig" style="max-width:720px"><img class="pasos-img" loading="lazy" '
                               f'src="../img/{esc(pid)}--{esc(nombre)}" alt="{esc(b.get("x", ""))}">'
                               f'<figcaption>{esc(b.get("x", ""))}</figcaption></figure>')
                else:
                    out.append(f'<div class="labr-falta">Falta la imagen <b>img--{esc(pid)}--{esc(nombre)}</b> en la raíz del repositorio.</div>')
            elif t == "cards":
                cols = ("#38bdf8", "#fbbf24", "#4ade80", "#fb7185")
                out.append('<div class="cards4">' + "".join(
                    f'<div style="--c:{cols[i % 4]}"><b>{esc(c.get("t", ""))}</b>{esc(c.get("x", ""))}</div>'
                    for i, c in enumerate(b.get("items", []))) + "</div>")
            elif t == "lineas":
                filas = "".join(f"<tr><td>{esc(a)}</td><td>{esc(q)}</td></tr>" for a, q in b.get("filas", []))
                out.append('<div class="tabla-scroll"><table class="tabla-libro lineas"><thead><tr><th>En el código</th>'
                           f'<th>Qué hace</th></tr></thead><tbody>{filas}</tbody></table></div>')
            elif t == "colab":
                u = enlace_seguro(b.get("url"))
                pasos_c = "".join(f"<li>{esc(x)}</li>" for x in b.get("pasos", []))
                boton = (f'<a class="boton verde" href="{esc(u)}" target="_blank" rel="noopener noreferrer">▶ Abrir en Google Colab</a>'
                         if u.startswith("https://") else "")
                out.append(f'<div class="colab">{boton}<ol>{pasos_c}</ol></div>')
            elif t == "esperado":
                out.append('<div class="esperado">' + "".join(
                    f'<div class="esp"><small>{esc(a)}</small><strong>✓ {esc(v)}</strong></div>' for a, v in b.get("items", [])) + "</div>")
            elif t == "kpis":
                out.append('<div class="res4">' + "".join(
                    f'<div style="--c:{esc(c.get("c", "#38bdf8"))}"><strong>{esc(c.get("v", ""))}</strong><small>{esc(c.get("x", ""))}</small></div>'
                    for c in b.get("items", [])) + "</div>")
            elif t == "fig":
                out.append(f'<figure class="fig">{b.get("svg", "")}<figcaption>{esc(b.get("x", ""))}</figcaption></figure>')
        return "".join(out)

    @staticmethod
    def evidencias_de(pid, n):
        patron = re.compile(rf"^{re.escape(pid)}--p{n}--(.+)\.([A-Za-z0-9]+)$")
        hallados = []
        for carpeta in (RAIZ, RAIZ / "evidencias"):
            if not carpeta.is_dir():
                continue
            for f in sorted(carpeta.iterdir()):
                m = patron.match(f.name)
                if f.is_file() and m and m.group(2).lower() in ("png", "jpg", "jpeg", "gif", "webp", "svg",
                                                                 "py", "txt", "ipynb", "pdf", "csv"):
                    hallados.append((f, m.group(1).replace("-", " ").strip(), m.group(2).lower()))
        return hallados

    def evidencias_html(self, pid, n, d):
        items = self.evidencias_de(pid, n)
        cab = f'<p>{esc(d.get("evidencias", ""))}</p>' if d.get("evidencias") else ""
        if not items:
            ejemplo = f"{pid}--p{n}--grafico-dispersion.png"
            return (cab + '<div class="evid-vacia">Todavía no hay nada subido en este paso.<br>'
                    'Para añadir una imagen, un código (.py, .txt) o un cuaderno (.ipynb), sube el archivo a la raíz '
                    f'del repositorio con este nombre: <code class="nombre">{esc(ejemplo)}</code><br>'
                    f'Lo que va entre <code class="nombre">--p{n}--</code> y la extensión es el título que se mostrará.</div>')
        cuerpo = []
        for f, titulo, ext in items:
            destino = f"evidencias/{f.name}"
            self.copiar(f, destino)
            if ext in ("png", "jpg", "jpeg", "gif", "webp", "svg"):
                cuerpo.append(f'<figure><a href="../{esc(destino)}" target="_blank" rel="noopener noreferrer">'
                              f'<img src="../{esc(destino)}" alt="{esc(titulo)}" loading="lazy"></a>'
                              f'<figcaption>{esc(titulo)}</figcaption></figure>')
            elif ext in ("py", "txt") and f.stat().st_size < 80000:
                txt = f.read_text(encoding="utf-8", errors="replace")
                cuerpo.append(f'<figure style="grid-column:1/-1"><figcaption>{esc(titulo)} · <a href="../{esc(destino)}" '
                              f'download>descargar</a></figcaption><details class="codigo" open><summary>Código</summary>'
                              f'<button class="copiar" type="button">Copiar</button><pre class="cod"><code>{esc(txt)}</code></pre></details></figure>')
            else:
                cuerpo.append(f'<figure><a href="../{esc(destino)}" target="_blank" rel="noopener noreferrer">{esc(titulo)}'
                              f' ({esc(ext)}) ↗</a></figure>')
        return cab + '<div class="evid">' + "".join(cuerpo) + "</div>"

    def copiar(self, origen, destino_rel):
        d = self.salida / destino_rel
        d.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(origen, d)

    def lab_html(self, pid, b):
        modo = b.get("modo") if b.get("modo") in ("nube", "residuos") else "recta"
        M = meta_de(pid)
        titulo = esc(b.get("titulo") or {"nube": "La nube de puntos real", "residuos": "Los errores de la recta (residuos)"}.get(modo, "Laboratorio: mueve la recta"))
        sub = esc(b.get("x") or "")
        sel = ('<label style="display:block">Datos que se miden<select><option value="train">Entrenamiento (80 %)</option>'
               '<option value="test">Prueba (20 %)</option><option value="todos">Todos</option></select></label>')
        if modo == "residuos":
            ctl = ('<label style="display:block">Datos que se ven<select><option value="test">Prueba (20 %)</option>'
                   '<option value="train">Entrenamiento (80 %)</option><option value="todos">Todos</option></select></label>'
                   '<div class="labr-kpis"><div class="labr-kpi"><small>Puntos</small><strong class="k-n">–</strong></div>'
                   '<div class="labr-kpi"><small>Error medio</small><strong class="k-rm" style="font-size:.95rem">–</strong></div>'
                   '<div class="labr-kpi"><small>Desviación σ</small><strong class="k-rs" style="font-size:.95rem">–</strong></div>'
                   '<div class="labr-kpi"><small>Mayor error absoluto</small><strong class="k-rx" style="font-size:.95rem">–</strong></div></div>')
        elif modo == "nube":
            ctl = ('<label style="display:block">Datos que se ven<select><option value="todos">Todos</option>'
                   '<option value="train">Entrenamiento (80 %)</option><option value="test">Prueba (20 %)</option></select></label>'
                   + '<div class="chk"><input class="rec" type="checkbox"' + (' checked' if b.get("rec") else '') + ' id="rec-' + esc(pid) + '"><label for="rec-' + esc(pid) + '" style="display:inline;margin:0">Dibujar la recta que calculará el programa</label></div>'
                   '<div class="labr-kpis"><div class="labr-kpi"><small>Registros</small><strong class="k-n">–</strong></div>'
                   '<div class="labr-kpi"><small>Correlación</small><strong class="k-cor">–</strong></div>'
                   f'<div class="labr-kpi"><small>{esc(M["xn"])}</small><strong class="k-rt" style="font-size:.85rem">–</strong></div>'
                   f'<div class="labr-kpi"><small>{esc(M["yn"])}</small><strong class="k-rp" style="font-size:.85rem">–</strong></div></div>')
        else:
            ctl = (f'<label>Pendiente m ({esc(M["yu"])} por {esc(M["xu"])}) <b class="mv">–</b></label><input class="m" type="range" min="-5" max="1" step="0.01" value="0">'
                   f'<label>Intercepto b ({esc(M["yu"])}) <b class="bv">–</b></label><input class="b" type="range" min="300" max="700" step="0.1" value="450">'
                   '<div class="chk"><input class="piv" type="checkbox" id="piv-' + esc(pid) + '"><label for="piv-' + esc(pid) + '" style="display:inline;margin:0">'
                   'Que la recta gire alrededor del centro de los datos (siempre pasa por la media)</label></div>'
                   + sel +
                   '<div class="labr-eq k-eq">–</div>'
                   '<div class="labr-kpis"><div class="labr-kpi"><small>SSE</small><strong class="k-sse">–</strong></div>'
                   '<div class="labr-kpi"><small>R²</small><strong class="k-r2">–</strong></div>'
                   '<div class="labr-kpi"><small>RMSE</small><strong class="k-rmse">–</strong></div>'
                   '<div class="labr-kpi"><small>MAE</small><strong class="k-mae">–</strong></div></div>'
                   '<div class="labr-barra"><i></i></div><div class="k-ratio" style="font-size:.8rem;color:var(--suave);margin-top:4px"></div>'
                   '<button class="boton verde b-sol" type="button">✨ Ir a la solución del programa</button>'
                   '<button class="boton b-cero" type="button">↺ Empezar con una recta plana</button>')
        return (f'<div class="labr" data-src="../datos/{esc(pid)}.json" data-modo="{modo}" data-id="{esc(pid)}">'
                f'<h3>{"📊" if modo == "nube" else "🧪"} {titulo}</h3>'
                + (f'<p class="labr-sub">{sub}</p>' if sub else "")
                + f'<div class="labr-cuerpo"><canvas role="img" aria-label="Gráfico con los datos reales: {esc(M["xn"].lower())} y {esc(M["yn"].lower())}"></canvas>'
                  f'<div class="labr-ctl">{ctl}<div class="labr-msg"></div></div></div></div>')

    def graf_html(self, pid, b):
        modo = b.get("modo", "hist")
        M = meta_de(pid)
        titulos = {"hist": "Histograma", "reparto": "El reparto 80 / 20", "realpred": "Real frente a predicho",
                   "banda": "La predicción con su rango del 95 %", "anatomia": "Las dos piezas de la recta"}
        iconos = {"hist": "📊", "reparto": "🧩", "realpred": "🎯", "banda": "🔮", "anatomia": "📐"}
        titulo = esc(b.get("titulo") or titulos.get(modo, "Gráfico"))
        sub = esc(b.get("x") or "")
        kp = lambda lista: '<div class="labr-kpis">' + "".join(
            f'<div class="labr-kpi"><small>{esc(n)}</small><strong class="{c}" style="font-size:.95rem">–</strong></div>' for n, c in lista) + "</div>"
        sld = lambda etq, mn, mx, st, v: (f'<label>{etq} <b class="v1">{v}</b></label>'
                                          f'<input class="s1" type="range" min="{mn}" max="{mx}" step="{st}" value="{v}">')
        sel = ('<label style="display:block">Datos que se ven<select><option value="test">Prueba (20 %)</option>'
               '<option value="train">Entrenamiento (80 %)</option><option value="todos">Todos</option></select></label>')
        if modo == "hist":
            ctl = sld("Número de barras", 8, 50, 1, 24) + kp([("Registros", "k-n"), ("Media", "k-me"), ("Mediana", "k-md"),
                                                               ("Desviación σ", "k-sd"), ("Mínimo", "k-mn"), ("Máximo", "k-mx")])
        elif modo == "reparto":
            ctl = kp([("Entrenamiento", "k-tr"), ("Prueba", "k-te")])
        elif modo == "realpred":
            ctl = sel + sld(f"Tolerancia ± ({M['yu']})", *M["tol"]) + kp([("R²", "k-r2"), ("RMSE", "k-rmse"), ("MAE", "k-mae"), ("Dentro de ±tolerancia", "k-in")])
        elif modo == "banda":
            ctl = sld(f"{M['xn']} ({M['xu']})", *M["xs"]) + kp([("Predicción", "k-h"), ("Estado", "k-es"),
                                                                 ("Límite inferior", "k-lo"), ("Límite superior", "k-hi")])
        else:
            modo = "anatomia"
            ctl = sld(f"Subida de {M['xn'].lower()} ({M['xu']})", *M["dmax"]) + kp([("Pendiente m", "k-m"), ("Intercepto b", "k-b"), (f"Cambio de {M['yn'].lower()}", "k-d")])
        extra = ""
        if b.get("var"):
            extra += f' data-var="{esc(b["var"])}"'
        if b.get("temp") is not None and modo == "banda":
            extra += f' data-t="{esc(str(b["temp"]))}"'
        return (f'<div class="labr grx" data-src="../datos/{esc(pid)}.json" data-modo="{modo}" data-id="{esc(pid)}"{extra}>'
                f'<h3>{iconos.get(modo, "📈")} {titulo}</h3>'
                + (f'<p class="labr-sub">{sub}</p>' if sub else "")
                + '<div class="labr-cuerpo"><canvas role="img" aria-label="Gráfico con los datos reales del proyecto"></canvas>'
                  f'<div class="labr-ctl">{ctl}<div class="labr-msg"></div></div></div></div>')

    @staticmethod
    def svg_estaticos(tipo):
        import random
        rnd = random.Random(11)
        W, H = 200, 140
        def marco(extra):
            return (f'<svg viewBox="0 0 {W} {H}" class="fig-svg" aria-hidden="true">'
                    f'<line x1="14" y1="{H-14}" x2="{W-8}" y2="{H-14}" stroke="#64748b"/><line x1="14" y1="8" x2="14" y2="{H-14}" stroke="#64748b"/>'
                    + extra + '</svg>')
        def pts(fn, n=46, col="#fbbf24"):
            o = []
            for _ in range(n):
                x = rnd.uniform(0.04, 0.96); y = fn(x)
                o.append(f'<circle cx="{14 + x*(W-26):.1f}" cy="{(H-14) - max(0.03, min(0.97, y))*(H-26):.1f}" r="2.6" fill="{col}" opacity=".85"/>')
            return "".join(o)
        if tipo == "nubes3":
            a = marco(pts(lambda x: 0.12 + 0.76*x + rnd.gauss(0, 0.07)) + f'<line x1="22" y1="{H-30}" x2="{W-14}" y2="22" stroke="#38bdf8" stroke-width="2"/>')
            b = marco(pts(lambda x: 0.5 + rnd.gauss(0, 0.2)))
            c = marco(pts(lambda x: 0.88 - 0.76*x + rnd.gauss(0, 0.07), col="#38bdf8") + f'<line x1="22" y1="22" x2="{W-14}" y2="{H-30}" stroke="#4ade80" stroke-width="2"/>')
            fig = [("", a, "<b>Relación positiva</b>: más X, más Y. Ejemplo: horas de estudio → nota."),
                   ("", b, "<b>Sin relación</b>: la nube es redonda y la recta no sirve de nada."),
                   ("este", c, "<b>Relación negativa</b>: más X, menos Y. <b>Es la nuestra</b>: más temperatura, menos potencia.")]
        else:
            a = marco(pts(lambda x: 0.5 + rnd.gauss(0, 0.09), col="#38bdf8") + f'<line x1="14" y1="{(H-14)-0.5*(H-26):.0f}" x2="{W-8}" y2="{(H-14)-0.5*(H-26):.0f}" stroke="#fb7185" stroke-dasharray="4 3" stroke-width="1.6"/>')
            b = marco(pts(lambda x: 0.28 + 1.9*(x-0.5)**2 + rnd.gauss(0, 0.04), col="#fbbf24") + f'<line x1="14" y1="{(H-14)-0.5*(H-26):.0f}" x2="{W-8}" y2="{(H-14)-0.5*(H-26):.0f}" stroke="#fb7185" stroke-dasharray="4 3" stroke-width="1.6"/>')
            c = marco(pts(lambda x: 0.5 + rnd.gauss(0, 0.02 + 0.16*x), col="#fbbf24") + f'<line x1="14" y1="{(H-14)-0.5*(H-26):.0f}" x2="{W-8}" y2="{(H-14)-0.5*(H-26):.0f}" stroke="#fb7185" stroke-dasharray="4 3" stroke-width="1.6"/>')
            fig = [("este", a, "<b>👍 Aleatorio</b>: los errores se reparten sin forma alrededor del cero. La recta es suficiente."),
                   ("", b, "<b>⚠️ Curva</b>: la recta se deja una relación que no es recta. Hace falta otro modelo."),
                   ("", c, "<b>⚠️ Abanico</b>: el error crece hacia un lado. El modelo falla más en un extremo.")]
        return '<div class="estaticos">' + "".join(
            f'<figure class="{c}">{svg}<figcaption>{cap}</figcaption></figure>' for c, svg, cap in fig) + "</div>"

    @staticmethod
    def svg_flujo():
        def caja(x, w, tit, l1, l2, col):
            return (f'<rect x="{x}" y="14" width="{w}" height="92" rx="14" fill="#16213a" stroke="{col}" stroke-width="1.6"/>'
                    f'<text x="{x + w/2}" y="40" text-anchor="middle" fill="#e6edf7" font-size="13" font-weight="700">{tit}</text>'
                    f'<text x="{x + w/2}" y="62" text-anchor="middle" fill="#9aa8bf" font-size="11">{l1}</text>'
                    f'<text x="{x + w/2}" y="80" text-anchor="middle" fill="{col}" font-size="12" font-weight="700">{l2}</text>')
        flecha = lambda x: (f'<line x1="{x}" y1="60" x2="{x + 38}" y2="60" stroke="#38bdf8" stroke-width="2" marker-end="url(#fl)"/>')
        return ('<svg viewBox="0 0 760 120" class="flujo-svg fig-svg" role="img" aria-label="De la tabla de UCI a nuestra tabla df">'
                '<defs><marker id="fl" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0 0L8 4L0 8Z" fill="#38bdf8"/></marker></defs>'
                + caja(6, 220, "Repositorio UCI nº 294", "9.568 filas × 5 columnas", "AT · V · AP · RH · PE", "#a78bfa")
                + flecha(232) + caja(272, 220, "Nos quedamos con 2", "AT → Temperatura (x)", "PE → Potencia (y)", "#fbbf24")
                + flecha(498) + caja(538, 216, "Nuestra tabla «df»", "9.568 filas × 2 columnas", "lista para trabajar", "#4ade80")
                + '</svg>')

    def copiar_datos(self, pid):
        origen = RAIZ / f"datos--{pid}.json"
        if origen.is_file():
            self.copiar(origen, f"datos/{pid}.json")
            self.escribir(f"datos/{pid}.js", "window.MMD=window.MMD||{};window.MMD["+json.dumps(pid)+"]="+origen.read_text(encoding="utf-8")+";")
        else:
            print(f"  [AVISO] Falta datos--{pid}.json (súbelo a la raíz del repositorio) para los gráficos con datos reales.")

    def paginas_pasos(self):
        repo = (self.cfg.get("sitio", {}) or {}).get("repo", "pj1967/vida_util")
        for p in self.proyectos:
            pasos = p.get("pasos") or []
            if any(self.ayuda_paso(p["id"], n) for n in range(1, len(pasos) + 1)):
                self.copiar_datos(p["id"])
            for n in range(1, len(pasos) + 1):
                d = self.ayuda_paso(p["id"], n)
                if not d:
                    continue
                pid = p["id"]
                clave = f"{pid}:{n}"
                prev = (f'<a class="enlace-paso" href="{pid}-paso-{n - 1}.html">← Paso anterior</a>'
                        if n > 1 and self.ayuda_paso(pid, n - 1) else "")
                sig = (f'<a class="enlace-paso" href="{pid}-paso-{n + 1}.html">Siguiente paso →</a>'
                       if self.ayuda_paso(pid, n + 1) else
                       (f'<a class="enlace-paso" href="{pid}.html#paso-{n + 1}">Volver al proyecto: paso {n + 1} →</a>'
                        if n < len(pasos) else f'<a class="enlace-paso" href="{pid}.html">Volver al proyecto →</a>'))
                test = d.get("test") or {}
                if test.get("preguntas"):
                    datos = json.dumps(test, ensure_ascii=False).replace("</", "<\\/")
                    caja_test = (f'<script type="application/json" id="test-datos">{datos}</script>'
                                 '<p class="sub-test">Test de '
                                 f'{int(test.get("cuantas", 8))} preguntas al azar; las respuestas cambian de orden cada vez. '
                                 f'Se aprueba con un {int(test.get("aprobado", 70))} %.</p>'
                                 '<div id="test-cuerpo"></div>')
                else:
                    caja_test = ""
                nuevo = bool(d.get("codigo"))
                partes = [f'<p class="migas"><a href="{esc(pid)}.html#paso-{n}">← {esc(p.get("titulo", ""))}</a></p>',
                          f'<div class="paso-pag"><h2 style="--c:#4ade80">Paso {n} de {len(pasos)} · '
                          f'{esc(d.get("titulo") or pasos[n - 1].get("titulo", ""))}</h2>',
                          f'<p class="fuente">{esc(d.get("fuente", ""))}</p>']
                if d.get("intro"):
                    partes.append(f'<p>{esc(d["intro"])}</p>')
                if d.get("secciones"):
                    partes.append(self.ayuda_html(pasos[n - 1].get("ayuda"), "../"))
                cpp = d.get("cpp")
                if cpp:
                    partes.append('<div class="cpp">'
                                  f'<div style="--c:#38bdf8"><b>🎯 Qué hacemos</b>{esc(cpp.get("que", ""))}</div>'
                                  f'<div style="--c:#a78bfa"><b>🔧 Cómo</b>{esc(cpp.get("como", ""))}</div>'
                                  f'<div style="--c:#fbbf24"><b>💡 Por qué</b>{esc(cpp.get("porque", ""))}</div>'
                                  f'<div style="--c:#4ade80"><b>🚀 Para qué</b>{esc(cpp.get("para", ""))}</div></div>')
                if d.get("secciones"):
                    for sc in d["secciones"]:
                        partes.append(f'<section><h2 style="--c:{esc(sc.get("c", "#38bdf8"))}">{esc(sc.get("icono", ""))} '
                                      f'{esc(sc.get("titulo", ""))}<small>{esc(sc.get("sub", ""))}</small></h2>'
                                      + self.bloques_html(sc.get("bloques", []), pid) + '</section>')
                    partes.append('<section class="caja-paso" id="test" data-clave="' + esc(clave) + '">'
                                  '<h2 style="--c:#fb7185">🧠 Interpreta el resultado</h2>' + caja_test + '</section>')
                elif nuevo:
                    if d.get("explicacion"):
                        partes.append('<section><h2 style="--c:#38bdf8">📖 Explicación<small>antes de ejecutar nada</small></h2>'
                                      + self.bloques_html(d["explicacion"], pid) + '</section>')
                    gl = d.get("glosa")
                    codigo = d["codigo"]
                    partes.append('<section><h2 style="--c:#a78bfa">💻 Código<small>el mismo que hay en el cuaderno</small></h2>'
                                  f'<details class="codigo" open><summary>Python</summary><button class="copiar" type="button">Copiar</button>'
                                  f'<pre class="cod"><code>{esc(codigo)}</code></pre></details>'
                                  + (('<h4>Qué hace cada parte</h4>' + self.bloques_html([{"t": "glosa", "filas": gl}], pid)) if gl else "")
                                  + '</section>')
                    colab = f"https://colab.research.google.com/github/{repo}/blob/main/{pid}.ipynb"
                    partes.append('<section><h2 style="--c:#fbbf24">▶ Ejecutar<small>en Google Colab, gratis</small></h2>'
                                  f'<p>Abre el cuaderno y ejecuta la celda <b>{esc(d.get("celda", "Paso " + str(n)))}</b> con el botón ▶ '
                                  '(necesitas una cuenta de Google). Las celdas anteriores tienen que estar ejecutadas.</p>'
                                  f'<a class="btn-colab" href="{esc(colab)}" target="_blank" rel="noopener noreferrer">▶ Abrir el cuaderno en Colab</a></section>')
                    if d.get("resultado"):
                        partes.append('<section><h2 style="--c:#4ade80">📊 Resultado<small>lo que debe salir al ejecutar</small></h2>'
                                      + self.bloques_html(d["resultado"], pid) + '</section>')
                    partes.append('<section class="caja-paso" id="test" data-clave="' + esc(clave) + '">'
                                  '<h2 style="--c:#fb7185">🧠 Interpreta el resultado</h2>'
                                  + (self.bloques_html(d["interpreta"], pid) if d.get("interpreta") else "")
                                  + caja_test + '</section>')
                else:
                    partes.append('<section><h2 style="--c:#38bdf8">1 · Lee la ayuda<small>extraída del libro, en su mismo orden</small></h2>'
                                  + self.bloques_html(d.get("bloques", []), pid) + '</section>')
                    if caja_test:
                        partes.append('<section class="caja-paso" id="test" data-clave="' + esc(clave) + '">'
                                      '<h2 style="--c:#fbbf24">2 · Comprueba lo aprendido</h2>' + caja_test + '</section>')
                partes.append('<section class="caja-paso"><h2 style="--c:#4ade80">✓ Cierra el paso</h2>'
                              '<p>Cuando hayas leído, ejecutado y aprobado el test, márcalo. '
                              'La marca se guarda en este navegador y se refleja en la página del proyecto.</p>'
                              f'<button id="marcar-paso" class="boton verde" type="button" data-clave="{esc(clave)}">'
                              'Marcar este paso como completado</button></section>')
                partes.append(f'<div class="nav-pasos"><span>{prev}</span><span>{sig}</span></div></div>')
                self.escribir(f"proyectos/{pid}-paso-{n}.html", self.pagina(
                    f"Paso {n}: {d.get('titulo') or pasos[n - 1].get('titulo', '')}", "".join(partes), "../", "proyectos"))

    def paginas_paper(self):
        import paper
        try:
            lic = json.loads((RAIZ / "licencias.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            lic = {}
        paper.generar(self, RAIZ, lic, self.fecha_larga(datetime.now(ZONA).date().isoformat()))

    def pagina_biblioteca(self):
        if not self.recursos:
            return
        bloques = []
        for r in self.recursos.values():
            filas = []
            for sm in r.get("submodulos", []):
                ini, n = r["_subs"][sm["n"]]
                t = esc(sm["titulo"])
                if r["_existe"]:
                    t = f'<a class="ver-pdf" href="recursos/{quote(r["archivo"])}#page={ini}" target="_blank" rel="noopener noreferrer">{t}</a>'
                if sm.get("sub"):
                    t += f'<br><small class="sub-sm">{esc(sm["sub"])}</small>'
                if sm.get("secciones"):
                    li = []
                    for sn, st, sp in sm["secciones"]:
                        tx = f'{esc(sn)}. {esc(st)}'
                        if r["_existe"]:
                            tx = f'<a class="ver-pdf" href="recursos/{quote(r["archivo"])}#page={ini + int(sp) - 1}" target="_blank" rel="noopener noreferrer">{tx}</a>'
                        li.append(f'<li>{tx} <span class="pg">pág. {sp}</span></li>')
                    t += f'<details class="idx-sm"><summary>Índice de este submódulo</summary><ol class="idx-lista">{"".join(li)}</ol></details>'
                filas.append(f'<tr><td>{esc(sm["n"])}</td><td>{t}</td><td>{esc(sm.get("nivel", ""))}</td>'
                             f'<td>{n} págs.</td></tr>')
            u = "recursos/" + quote(r["archivo"]) if r["_existe"] else ""
            dl = (f'<p class="botones-pdf"><a class="btn-descarga" href="{u}" download="{esc(r["archivo"])}">⬇ Descargar PDF · {esc(r["titulo"])}</a> '
                  f'<a class="ver-pdf" href="{u}" target="_blank" rel="noopener noreferrer">Abrir en el navegador ↗</a></p>') if r["_existe"] else \
                 '<p class="vacio">El PDF aún no está publicado.</p>'
            bloques.append(f'<h3>{esc(r["titulo"])}</h3><p class="desc">{esc(r.get("autor", ""))}. '
                           f'{esc(r.get("descripcion", ""))}</p>{dl}'
                           '<table class="tabla-libro"><tr><th>Nº</th><th>Submódulo</th><th>Nivel</th><th>Extensión</th></tr>'
                           + "".join(filas) + "</table>")
        cuerpo = ('<h2 style="--c:#38bdf8">Biblioteca<small>apuntes de apoyo a los proyectos</small></h2>'
                  + "".join(bloques))
        self.escribir("biblioteca.html", self.pagina(
            "Biblioteca", cuerpo, "", "biblioteca", descripcion="Apuntes de apoyo a los proyectos."))

    def copiar_recursos(self):
        for r in self.recursos.values():
            f = self.localizar_recurso(r.get("archivo", ""))
            if f:
                (self.salida / "recursos").mkdir(exist_ok=True)
                shutil.copy(f, self.salida / "recursos" / f.name)
            else:
                print(f"  [AVISO] Falta el PDF {r.get('archivo')} (súbelo a la raíz del repositorio).")

    def generar(self):
        if self.salida.exists():
            shutil.rmtree(self.salida)
        self.salida.mkdir(parents=True)
        self.escribir("estilo.css", CSS + PORTADA_CSS + JUEGO_CSS)
        self.escribir("interactivo.js", JS.replace("__METADEF__", json.dumps(META_DEF, ensure_ascii=False)))
        self.escribir(".nojekyll", "")
        self.portada()
        self.paginas_areas()
        self.pagina_licencias()
        self.pagina_noticias()
        self.paginas_tema()
        self.pagina_resumenes()
        self.pagina_tendencias()
        self.pagina_proyectos()
        self.paginas_pasos()
        self.paginas_paper()
        self.pagina_retos()
        self.paginas_juego()
        self.sobre()
        self.copiar_recursos()
        self.pagina_biblioteca()
        self.archivo()


# ----------------------------------------------------------------- principal
def main():
    p = argparse.ArgumentParser(description="Genera la web de noticias.")
    p.add_argument("--config", default=str(RAIZ / "feeds.json"))
    p.add_argument("--datos", default=str(RAIZ / "data" / "articulos.json"))
    p.add_argument("--resumenes", default=str(RAIZ / "data" / "resumenes"))
    p.add_argument("--salida", default=str(RAIZ / "docs"))
    p.add_argument("--sin-descarga", action="store_true",
                   help="No consulta los feeds; solo regenera la web.")
    p.add_argument("--sin-traduccion", action="store_true",
                   help="No traduce titulares.")
    p.add_argument("--borrador-semanal", action="store_true",
                   help="Escribe el borrador del resumen semanal y termina (no genera la web).")
    p.add_argument("--borrador", default="borrador_semanal.md",
                   help="Archivo de salida del borrador semanal.")
    args = p.parse_args()

    config = cargar_json(Path(args.config), None)
    if not config:
        sys.exit(f"No se encuentra la configuración: {args.config}")
    patrones = preparar_patrones(config)
    ruta_datos = Path(args.datos)
    articulos = cargar_json(ruta_datos, [])

    if not args.sin_descarga:
        print("Descargando feeds…")
        articulos = descargar(config, articulos, patrones)
    articulos = depurar(articulos, config, patrones)
    if args.borrador_semanal:
        escribir_borrador(articulos, config, args.borrador)
        return
    if not args.sin_descarga and not args.sin_traduccion:
        try:
            traducir_titulares(articulos, config)
        except Exception as e:  # la traducción nunca debe impedir que la web se actualice
            print(f"  [AVISO] La traducción falló ({type(e).__name__}: {e}); se sigue sin traducir.")
    if not args.sin_descarga or ruta_datos.exists():
        guardar_datos(ruta_datos, articulos)

    resumenes = cargar_resumenes(Path(args.resumenes))
    Sitio(config, articulos, Path(args.salida), resumenes).generar()
    print(f"Web generada en {args.salida} con {len(articulos)} titulares "
          f"y {len(resumenes)} resúmenes semanales.")


if __name__ == "__main__":
    main()
