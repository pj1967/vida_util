# -*- coding: utf-8 -*-
"""Paper imprimible (PDF desde el navegador) de cada proyecto: portada, índice, capítulos, figuras y tablas numeradas.
Fondo blanco (pensado para imprimir). Se genera en docs/paper/<id>.html y se enlaza desde la ficha del proyecto."""
import html, re

def esc(s):
    return html.escape(str(s if s is not None else ""), quote=True)

ACENTO = "#1f3a5f"
CSS = """
@page{size:A4;margin:22mm 18mm 22mm 18mm;@bottom-center{content:counter(page);font:9pt Georgia,serif;color:#555}
 @top-left{content:"__TITULO__";font:8pt 'Segoe UI',Arial,sans-serif;color:#777}
 @top-right{content:"Mente Máquina";font:8pt 'Segoe UI',Arial,sans-serif;color:#777}}
@page:first{margin:0;@bottom-center{content:none}@top-left{content:none}@top-right{content:none}}
*{box-sizing:border-box}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{margin:0;background:#fff;color:#1b1b1b;font:10.5pt/1.5 Georgia,'Times New Roman',serif;counter-reset:fig tab cap}
h1,h2,h3,h4,.sans{font-family:'Segoe UI',Helvetica,Arial,sans-serif}
.portada{height:297mm;padding:30mm 24mm;display:flex;flex-direction:column;justify-content:space-between;page-break-after:always;
 background:linear-gradient(180deg,#fff 0,#fff 62%,#eef3f9 62%)}
.portada .marca{font:700 11pt 'Segoe UI',Arial,sans-serif;letter-spacing:.18em;text-transform:uppercase;color:__AC__}
.portada .tipo{font:600 10pt 'Segoe UI',Arial,sans-serif;color:#555;margin-top:6px}
.portada h1{font-size:30pt;line-height:1.15;color:__AC__;margin:60mm 0 8mm;border-left:6px solid __AC__;padding-left:12px}
.portada .sub{font:12.5pt/1.45 'Segoe UI',Arial,sans-serif;color:#333;max-width:150mm}
.portada .meta{font:9.5pt/1.7 'Segoe UI',Arial,sans-serif;color:#333}
.portada .meta b{color:__AC__}
.cuerpo{padding:0}
h2.cap{counter-increment:cap;counter-reset:sec;font-size:17pt;color:__AC__;border-bottom:2px solid __AC__;padding-bottom:4px;margin:0 0 10px;page-break-before:always;break-after:avoid}
h2.cap::before{content:counter(cap) ". "}
h2.pre{font-size:17pt;color:__AC__;border-bottom:2px solid __AC__;padding-bottom:4px;margin:0 0 10px;page-break-before:always}
h3.sec{counter-increment:sec;font-size:12.5pt;color:__AC__;margin:18px 0 6px;break-after:avoid}
h3.sec::before{content:counter(cap) "." counter(sec) "  "}
h4{font-size:10.5pt;color:#222;margin:12px 0 4px;break-after:avoid}
p{margin:0 0 8px;text-align:justify;hyphens:auto}
ul{margin:0 0 8px;padding-left:20px}
.res{background:#f4f7fb;border:1px solid #d5deea;border-left:4px solid __AC__;padding:8px 12px;margin:8px 0;font:10pt/1.5 'Segoe UI',Arial,sans-serif;break-inside:avoid}
.res b{color:__AC__}
.indice{font:10.5pt/1.9 'Segoe UI',Arial,sans-serif;columns:1}
.indice li{list-style:none}
.indice ol{padding:0}
.indice .n{display:inline-block;width:2em;color:__AC__;font-weight:700}
.indice small{color:#666;display:block;margin:-6px 0 4px 2em;font-size:9pt;line-height:1.35}
.ficha{display:grid;grid-template-columns:34mm 1fr;gap:4px 10px;font:9.8pt/1.45 'Segoe UI',Arial,sans-serif;margin:8px 0 14px}
.ficha dt{font-weight:700;color:__AC__}.ficha dd{margin:0}
.callout{border:1px solid #d5deea;border-left:4px solid #5b7fa8;background:#f7f9fc;padding:7px 11px;margin:8px 0;font:9.8pt/1.45 'Segoe UI',Arial,sans-serif;break-inside:avoid}
.callout b{display:block;color:__AC__;margin-bottom:2px}
.callout.atencion{border-left-color:#b7791f;background:#fffaf0}.callout.atencion b{color:#8a5a00}
.callout.regla{border-left-color:#2f855a;background:#f3faf6}.callout.regla b{color:#276749}
.callout.nota{border-left-color:#718096;background:#f7f7f8}
figure{margin:10px auto;text-align:center;break-inside:avoid;counter-increment:fig}
figure img{max-width:100%;max-height:112mm;border:1px solid #e1e6ee}
figure svg{max-width:100%;height:auto}
figcaption{font:9pt/1.4 'Segoe UI',Arial,sans-serif;color:#444;margin-top:4px;text-align:left}
figcaption::before{content:"Figura " counter(fig) ". ";font-weight:700;color:__AC__}
table{border-collapse:collapse;width:100%;margin:6px 0 10px;font:9pt/1.4 'Segoe UI',Arial,sans-serif;break-inside:auto}
tr{break-inside:avoid}
th{background:__AC__;color:#fff;text-align:left;padding:4px 7px;font-weight:600}
td{border-bottom:1px solid #d9dee6;padding:4px 7px;vertical-align:top}
tbody tr:nth-child(even) td{background:#f7f9fc}
.tcap{font:9pt/1.4 'Segoe UI',Arial,sans-serif;color:#444;margin:10px 0 2px;counter-increment:tab;break-after:avoid}
.tcap::before{content:"Tabla " counter(tab) ". ";font-weight:700;color:__AC__}
table.leer td:first-child{width:27mm;font-weight:700;color:__AC__;white-space:nowrap}
.kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:10px 0;break-inside:avoid}
.kpis div{border:1px solid #d5deea;border-top:3px solid __AC__;padding:6px 8px;font:8.5pt/1.3 'Segoe UI',Arial,sans-serif;background:#f7f9fc}
.kpis strong{display:block;font-size:14pt;color:__AC__}
pre{font:8pt/1.35 Consolas,'Courier New',monospace;background:#f6f6f6;border:1px solid #ddd;padding:6px 8px;white-space:pre-wrap;word-break:break-word;margin:6px 0;break-inside:avoid}
.lbl{break-after:avoid;font:700 8.5pt 'Segoe UI',Arial,sans-serif;color:#555;margin:8px 0 0}
.pie{font:8.5pt/1.5 'Segoe UI',Arial,sans-serif;color:#444}
.pie li{margin-bottom:3px}
.legal{font:8.5pt/1.5 'Segoe UI',Arial,sans-serif;color:#555;border-top:1px solid #ccc;margin-top:18px;padding-top:6px}
.barra{position:fixed;top:0;left:0;right:0;background:__AC__;color:#fff;font:600 10pt 'Segoe UI',Arial,sans-serif;padding:8px 16px;display:flex;justify-content:space-between;gap:10px;z-index:9}
.barra button{background:#fff;color:__AC__;border:0;border-radius:6px;padding:6px 12px;font-weight:700;cursor:pointer}
@media print{.barra{display:none}}
@media screen{body{max-width:210mm;margin:0 auto;padding-top:42px;box-shadow:0 0 12px #bbb}.portada{height:297mm}}
"""
def _limpia(t):
    return re.sub(r"^\s*\d+\s*[.·):\-]\s*", "", re.sub(r"^[^\w¿¡]+", "", t or "")).strip()

def _p(x): return f"<p>{esc(x)}</p>"

def _tabla(b, cap=True):
    cab = "".join(f"<th>{esc(c)}</th>" for c in b.get("cab", []))
    filas = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in f) + "</tr>" for f in b.get("filas", []))
    return f'<table><thead><tr>{cab}</tr></thead><tbody>{filas}</tbody></table>'

def _leer(b, solo_dice=False):
    f = []
    if not solo_dice:
        if b.get("ver"): f.append(("Qué se ve", b["ver"]))
        if b.get("leer"): f.append(("Cómo se lee", b["leer"]))
    if b.get("dice"): f.append(("Qué nos dice aquí", b["dice"]))
    if b.get("ojo"): f.append(("Ojo", b["ojo"]))
    return '<table class="leer"><tbody>' + "".join(f"<tr><td>{esc(a)}</td><td>{esc(c)}</td></tr>" for a, c in f) + "</tbody></table>" if f else ""

class Paper:
    def __init__(self, sitio, p, raiz, lic, hoy):
        self.s, self.p, self.pid, self.raiz, self.lic, self.hoy = sitio, p, p["id"], raiz, lic, hoy
        self.notas = []; self.ultimo_h = ""; self.sec_actual = ""

    def bloques(self, bl, nivel_desp=False):
        out = []; salto_leer = False; esperando_tabla = None
        for b in bl:
            t = b.get("t")
            if t == "sec": out.append(f'<h3 class="sec">{esc(_limpia(b.get("x")))}</h3>')
            elif t == "h": self.ultimo_h = _limpia(b.get("x")); out.append(f'<h4>{esc(self.ultimo_h)}</h4>')
            elif t == "p": out.append(_p(b.get("x")))
            elif t == "ul": out.append("<ul>" + "".join(f"<li>{esc(x)}</li>" for x in b.get("x", [])) + "</ul>")
            elif t == "etq":
                k = b.get("k", "sencilla"); k = k if k in ("sencilla", "atencion", "nota", "regla") else "sencilla"
                out.append(f'<div class="callout {k}"><b>{esc(b.get("titulo"))}</b>{esc(b.get("x"))}</div>')
            elif t == "tabla":
                titulo = b.get("titulo") or self.ultimo_h or self.sec_actual
                out.append(f'<p class="tcap">{esc(titulo)}</p>' + _tabla(b)); self.ultimo_h = ""
                if b.get("nota"): out.append(f'<p class="pie">{esc(b["nota"])}</p>')
                if isinstance(b.get("pie"), str) and b["pie"]: out.append(f'<p class="pie">{esc(b["pie"])}</p>')
            elif t == "img":
                nombre = b.get("archivo", ""); origen = self.raiz / f"img--{self.pid}--{nombre}"
                if origen.is_file():
                    self.s.copiar(origen, f"img/{self.pid}--{nombre}")
                    out.append(f'<figure><img src="../img/{esc(self.pid)}--{esc(nombre)}" alt=""><figcaption>{esc(b.get("x"))}</figcaption></figure>')
            elif t == "fig":
                out.append(f'<figure>{b.get("svg", "")}<figcaption>{esc(b.get("x"))}</figcaption></figure>')
            elif t == "leer":
                out.append(_leer(b, solo_dice=salto_leer)); salto_leer = False
            elif t in ("lab", "graf", "nubes3", "patrones", "flujo"):
                salto_leer = True       # interactivo: en el paper solo queda lo que nos dice
            elif t == "kpis":
                out.append('<div class="kpis">' + "".join(f'<div><strong>{esc(c.get("v"))}</strong>{esc(c.get("x"))}</div>' for c in b.get("items", [])) + "</div>")
            elif t == "cards":
                out.append('<table><tbody>' + "".join(f'<tr><td style="width:38mm;font-weight:700;color:{ACENTO}">{esc(c.get("t"))}</td><td>{esc(c.get("x"))}</td></tr>' for c in b.get("items", [])) + "</tbody></table>")
            elif t == "lineas":
                out.append('<table><thead><tr><th>En el código</th><th>Qué hace</th></tr></thead><tbody>' + "".join(f"<tr><td><code>{esc(a)}</code></td><td>{esc(q)}</td></tr>" for a, q in b.get("filas", [])) + "</tbody></table>")
            elif t == "esperado":
                out.append('<p class="tcap">Valores que debe dar el programa</p><table><thead><tr><th>Medida</th><th>Valor esperado</th></tr></thead><tbody>' + "".join(f"<tr><td>{esc(a)}</td><td><b>{esc(v)}</b></td></tr>" for a, v in b.get("items", [])) + "</tbody></table>")
            elif t == "salida":
                x = (b.get("x") or "").strip().split("\n")
                if len(x) > 40: x = x[:40] + ["… (salida recortada)"]
                out.append('<p class="lbl">Salida real del programa</p><pre>' + esc("\n".join(x)) + "</pre>")
            elif t == "desp":
                out.append(f'<h3 class="sec">{esc(b.get("titulo"))} <small style="font-weight:400;color:#666">{esc(b.get("sub"))}</small></h3>' + self.bloques(b.get("bloques", []), True))
            # code, colab, glosa, gauge, flujo, nubes3, patrones: no van al paper (el código está en el cuaderno)
        return "".join(out)

    def capitulo(self, n, d, titulo_paso):
        cuerpo = [f'<h2 class="cap">{esc(_limpia(d.get("titulo") or titulo_paso))}</h2>']
        if d.get("intro") and not d["intro"].startswith("Sigue las"): cuerpo.append(f'<div class="res"><b>En este capítulo.</b> {esc(d["intro"])}</div>')
        for sc in d.get("secciones") or []:
            t = sc.get("titulo", "")
            if t.startswith(("🧠", "✓")) or "Interpreta" in t: continue
            tl = _limpia(t); self.sec_actual = tl
            c = self.bloques(sc.get("bloques", []))
            if c.strip(): cuerpo.append('<h3 class="sec">' + esc(tl) + "</h3>" + c)
        for key in ("explicacion", "resultado", "interpreta", "bloques"):
            if isinstance(d.get(key), list): cuerpo.append(self.bloques(d[key]))
        return "".join(cuerpo)

    def portada(self):
        p = self.p
        meta = [("Tipo", p.get("tipo")), ("Técnica", p.get("tecnica")), ("Nivel", {"basico": "Básico", "medio": "Medio", "avanzado": "Avanzado"}.get(p.get("nivel"), p.get("nivel"))),
                ("Datos", (p.get("dataset") or {}).get("nombre")), ("Autor", "Pedro José de la Rosa Martín")]
        return ('<section class="portada"><div><div class="marca">Mente Máquina</div><div class="tipo">Inteligencia artificial aplicada a la industria · Informe técnico divulgativo</div></div>'
                f'<div><h1>{esc(p.get("titulo"))}</h1><div class="sub">{esc(p.get("descripcion"))}</div></div>'
                '<div class="meta">' + "<br>".join(f"<b>{esc(k)}:</b> {esc(v)}" for k, v in meta if v) +
                f'<br><b>Edición:</b> {esc(self.hoy)}<br><b>Web:</b> https://pj1967.github.io/vida_util/</div></section>')

    def resumen(self):
        p = self.p; f = []
        for k, lab in (("objetivo", "Objetivo"), ("datos", "Datos"), ("metodo", "Método"), ("metrica", "Métricas"), ("resultados", "Resultados"), ("limitaciones", "Limitaciones"), ("conclusion", "Conclusión")):
            if p.get(k): f.append(f"<dt>{lab}</dt><dd>{esc(p[k])}</dd>")
        if p.get("herramientas"): f.append(f"<dt>Herramientas</dt><dd>{esc(', '.join(p['herramientas']))}</dd>")
        return '<h2 class="pre">Resumen ejecutivo</h2><dl class="ficha">' + "".join(f) + "</dl>"

    def indice(self, caps):
        li = "".join(f'<li><span class="n">{i}.</span>{esc(_limpia(t))}' + (f"<small>{esc(q)}</small>" if q else "") + "</li>" for i, (t, q) in enumerate(caps, 1))
        return f'<h2 class="pre" style="page-break-before:avoid;margin-top:14mm">Índice</h2><ol class="indice">{li}</ol>'

    def referencias(self):
        l = self.lic.get(self.pid) or {}
        items = []
        if l.get("referencia"): items.append(esc(l["referencia"]) + (f' DOI: {esc(l["doi"])}' if l.get("doi") else ""))
        elif (self.p.get("dataset") or {}).get("nombre"): items.append(esc(self.p["dataset"]["nombre"]) + (f' · {esc(self.p["dataset"].get("url"))}' if self.p["dataset"].get("url") else ""))
        if l.get("licencia"): items.append(f'Licencia de los datos: {esc(l["licencia"])}' + (f' ({esc(l["licencia_url"])})' if l.get("licencia_url") else "") + ("." if l.get("comprobada") else ". Pendiente de comprobar."))
        if l.get("modificaciones_origen"): items.append("Modificaciones respecto al original: " + esc(l.get("modificaciones_proyecto") or l["modificaciones_origen"]))
        items.append("Código y cuaderno ejecutable (Google Colab): " + esc(self.p.get("codigo") or "ver la página del proyecto"))
        return ('<h2 class="pre">Notas, referencias y procedencia de los datos</h2><ol class="pie">' + "".join(f"<li>{x}</li>" for x in items) + "</ol>"
                '<p class="legal">Material con fines educativos. Los resultados dependen de los datos y de la validación descritos; no sustituyen una evaluación en condiciones reales. '
                '© Mente Máquina · Pedro José de la Rosa Martín.</p>')

    def html(self):
        p = self.p; pasos = p.get("pasos") or []; caps = []; cuerpos = []
        for n in range(1, len(pasos) + 1):
            d = self.s.ayuda_paso(self.pid, n)
            if not d: continue
            caps.append((d.get("titulo") or pasos[n - 1].get("titulo", ""), pasos[n - 1].get("que", "")))
            cuerpos.append(self.capitulo(n, d, pasos[n - 1].get("titulo", "")))
        css = CSS.replace("__AC__", ACENTO).replace("__TITULO__", (p.get("titulo") or "").replace('"', "'"))
        barra = ('<div class="barra"><span>Informe listo para imprimir · A4</span>'
                 '<button onclick="window.print()">Guardar como PDF / Imprimir</button></div>')
        return ('<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
                f'<title>{esc(p.get("titulo"))} · Mente Máquina</title><meta name="robots" content="noindex"><style>{css}</style></head><body>{barra}'
                + self.portada() + '<div class="cuerpo">' + self.resumen() + self.indice(caps) + "".join(cuerpos) + self.referencias() +
                '</div><script>if(location.search.indexOf("imprimir")>-1)addEventListener("load",function(){setTimeout(function(){print()},600)})</script></body></html>')

def generar(sitio, raiz, lic, hoy):
    n = 0
    for p in sitio.proyectos:
        if not any(sitio.ayuda_paso(p["id"], i) for i in range(1, len(p.get("pasos") or []) + 1)): continue
        sitio.escribir(f"paper/{p['id']}.html", Paper(sitio, p, raiz, lic, hoy).html()); n += 1
    print(f"  paper: {n} informes imprimibles")
