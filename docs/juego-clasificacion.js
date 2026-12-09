
(function(){
'use strict';
var raiz=document.getElementById('jg'); if(!raiz) return;
var CASOS=[{"id": "rodamientos-sano-averiado", "sector": "Mantenimiento", "dif": 1, "titulo": "Rodamiento sano o averiado", "contexto": "Eres técnico de mantenimiento y escuchas la vibración de un motor con un acelerómetro. Quieres avisar cuando un rodamiento está dañado, y para eso solo miras dos medidas de la señal.", "xn": "Intensidad de la vibración (RMS)", "xu": "g", "xd": 3, "yn": "Energía entre 2 y 4 kHz", "yu": "fracción", "yd": 3, "c0": "rodamientos sanos", "c1": "rodamientos averiados", "nota": "Son ventanas de 0,17 segundos de un banco de pruebas de laboratorio, con fallos grandes. Casi todas las ventanas son averiadas, así que decir siempre «averiado» ya acierta bastante.", "fuente": "Case Western Reserve University Bearing Data Center (Mente Máquina, proyecto de rodamientos)", "licencia": "No indicada en la web de origen; uso educativo con atribución.", "src": "../juego/clas-rodamientos-sano-averiado.json", "n": 600, "base": 0.885}, {"id": "fallo-maquina-par-velocidad", "sector": "Industria", "dif": 3, "titulo": "¿Fallará la máquina? Par y velocidad", "contexto": "Controlas una máquina de fresado y registras el par y la velocidad de giro de cada pieza. Quieres adelantarte a los fallos de la máquina.", "xn": "Velocidad de giro", "xu": "rpm", "xd": 0, "yn": "Par", "yu": "N·m", "yd": 1, "c0": "piezas sin fallo", "c1": "piezas con fallo", "nota": "Los datos son sintéticos (AI4I 2020). Solo el 3,4 % de las piezas falla, así que decir siempre «sin fallo» acierta casi todo: lo importante es cuántos fallos detectas.", "fuente": "AI4I 2020 Predictive Maintenance Dataset, Matzka (2020), UCI", "licencia": "Creative Commons Attribution 4.0 International (CC BY 4.0).", "src": "../juego/clas-fallo-maquina-par-velocidad.json", "n": 600, "base": 0.962}, {"id": "planchas-abolladura-aranazo", "sector": "Industria", "dif": 2, "titulo": "Abolladura o arañazo en una plancha de acero", "contexto": "Inspeccionas planchas de acero en una acería y clasificas el defecto según el espesor y un índice de los bordes del defecto.", "xn": "Espesor de la plancha", "xu": "mm", "xd": 0, "yn": "Índice de bordes en Y", "yu": "", "yd": 2, "c0": "abolladuras", "c1": "arañazos", "nota": "Son 891 defectos de dos tipos de una acería; se muestran 500.", "fuente": "Faulty Steel Plates, Buscema y otros, UCI (Mente Máquina, proyecto de planchas)", "licencia": "No indicada en la ficha de UCI; uso educativo con atribución.", "src": "../juego/clas-planchas-abolladura-aranazo.json", "n": 500, "base": 0.516}, {"id": "movil-sentado-de-pie", "sector": "Salud y deporte", "dif": 3, "titulo": "¿Sentado o de pie? Un móvil en la cintura", "contexto": "Un móvil en la cintura mide cómo se inclina y cómo gira. Quieres saber si su dueño está sentado o de pie, dos posturas que se parecen mucho.", "xn": "Inclinación del móvil (gravedad en Y)", "xu": "", "xd": 3, "yn": "Variación del giro en X", "yu": "", "yd": 3, "c0": "personas sentadas", "c1": "personas de pie", "nota": "Son ventanas de 2,56 segundos de 30 voluntarios. Las dos posturas se confunden con facilidad.", "fuente": "Human Activity Recognition Using Smartphones, UCI (Mente Máquina, proyecto de actividad)", "licencia": "Licencia en conflicto (CC BY 4.0 en la ficha, uso no comercial en el README); uso educativo.", "src": "../juego/clas-movil-sentado-de-pie.json", "n": 500, "base": 0.52}, {"id": "movil-caminar-subir", "sector": "Salud y deporte", "dif": 3, "titulo": "¿Camina o sube escaleras?", "contexto": "Con los sensores de un móvil quieres distinguir si alguien camina por el llano o sube escaleras.", "xn": "Inclinación del móvil (gravedad en X)", "xu": "", "xd": 3, "yn": "Variación de la gravedad en Z", "yu": "", "yd": 3, "c0": "personas caminando", "c1": "personas subiendo escaleras", "nota": "Son ventanas de 2,56 segundos de 30 voluntarios. Subir escaleras y caminar se parecen mucho.", "fuente": "Human Activity Recognition Using Smartphones, UCI (Mente Máquina, proyecto de actividad)", "licencia": "Licencia en conflicto (CC BY 4.0 en la ficha, uso no comercial en el README); uso educativo.", "src": "../juego/clas-movil-caminar-subir.json", "n": 500, "base": 0.516}, {"id": "pinguinos-adelia-barbijo", "sector": "Biología", "dif": 1, "titulo": "Pingüino Adelia o pingüino barbijo", "contexto": "Eres biólogo y quieres distinguir dos especies de pingüinos de la Antártida solo con el pico.", "xn": "Longitud del pico", "xu": "mm", "xd": 1, "yn": "Profundidad del pico", "yu": "mm", "yd": 1, "c0": "pingüinos Adelia", "c1": "pingüinos barbijo", "nota": "Son 219 pingüinos de la Estación Palmer, dos de las tres especies.", "fuente": "Palmer Penguins, Gorman, Williams y Fraser (2014), paquete palmerpenguins", "licencia": "Dominio público (CC0).", "src": "../juego/clas-pinguinos-adelia-barbijo.json", "n": 219, "base": 0.689}, {"id": "iris-versicolor-virginica", "sector": "Biología", "dif": 2, "titulo": "Dos especies de iris por el tamaño del pétalo", "contexto": "Clasificas dos especies de iris por el largo y el ancho de sus pétalos, el ejemplo clásico de Fisher.", "xn": "Largo del pétalo", "xu": "cm", "xd": 1, "yn": "Ancho del pétalo", "yu": "cm", "yd": 1, "c0": "Iris versicolor", "c1": "Iris virginica", "nota": "Son 100 flores del conjunto Iris de Fisher (1936); se dejan fuera las setosa, que son fáciles de separar.", "fuente": "Iris, Fisher (1936), UCI nº 53", "licencia": "Pendiente de comprobar en la ficha de UCI; uso educativo con atribución.", "src": "../juego/clas-iris-versicolor-virginica.json", "n": 100, "base": 0.5}, {"id": "vino-cultivares", "sector": "Alimentación", "dif": 2, "titulo": "Dos cultivares de vino por su química", "contexto": "Un laboratorio analiza vinos de una misma región italiana y quiere saber de qué cultivar proceden según su alcohol y sus flavonoides.", "xn": "Alcohol", "xu": "% vol", "xd": 1, "yn": "Flavonoides", "yu": "mg/L", "yd": 2, "c0": "vinos del cultivar 0", "c1": "vinos del cultivar 1", "nota": "Son 130 vinos de dos de los tres cultivares del conjunto Wine.", "fuente": "Wine, Aeberhard y Forina, UCI nº 109", "licencia": "Pendiente de comprobar en la ficha de UCI; uso educativo con atribución.", "src": "../juego/clas-vino-cultivares.json", "n": 130, "base": 0.546}, {"id": "cancer-mama-wisconsin", "sector": "Salud y deporte", "dif": 2, "titulo": "Tumor benigno o maligno", "contexto": "En un estudio con imágenes de biopsias se mide el tamaño y la concavidad de los núcleos celulares. Quieres decidir si el tumor es benigno o maligno.", "xn": "Radio medio del núcleo", "xu": "", "xd": 1, "yn": "Concavidad media", "yu": "", "yd": 3, "c0": "tumores benignos", "c1": "tumores malignos", "nota": "Se muestran 500 de las 569 biopsias del conjunto de Wisconsin. Es un caso de laboratorio: en clínica, un falso negativo es mucho más grave que un falso positivo.", "fuente": "Breast Cancer Wisconsin (Diagnostic), Wolberg y otros, UCI nº 17", "licencia": "Pendiente de comprobar en la ficha de UCI; uso educativo con atribución.", "src": "../juego/clas-cancer-mama-wisconsin.json", "n": 500, "base": 0.63}, {"id": "cangrejos-azul-naranja", "sector": "Biología", "dif": 4, "titulo": "Cangrejo azul o naranja", "contexto": "Estudias dos formas de color del cangrejo Leptograpsus y mides el lóbulo frontal y la anchura trasera de su caparazón.", "xn": "Lóbulo frontal", "xu": "mm", "xd": 1, "yn": "Anchura trasera", "yu": "mm", "yd": 1, "c0": "cangrejos azules", "c1": "cangrejos naranjas", "nota": "Son 200 cangrejos, machos y hembras mezclados. Con solo estas dos medidas las formas se solapan casi del todo: es un caso donde la IA tampoco lo ve claro.", "fuente": "Leptograpsus crabs, Campbell y Mahon (1974), paquete MASS de R", "licencia": "Datos del paquete MASS (GPL); procedencia de los datos original por comprobar.", "src": "../juego/clas-cangrejos-azul-naranja.json", "n": 200, "base": 0.5}, {"id": "diabetes-pima", "sector": "Salud y deporte", "dif": 3, "titulo": "Diabetes en mujeres pima", "contexto": "Se estudia un grupo de mujeres pima y se mide su glucosa y su índice de masa corporal. Quieres detectar quién tiene diabetes.", "xn": "Glucosa", "xu": "mg/dL", "xd": 0, "yn": "Índice de masa corporal", "yu": "kg/m²", "yd": 1, "c0": "mujeres sin diabetes", "c1": "mujeres con diabetes", "nota": "Son 532 mujeres del estudio del NIDDK. Los falsos negativos (diabetes sin detectar) son lo más preocupante.", "fuente": "Pima Indians Diabetes, NIDDK, paquete MASS de R", "licencia": "Datos del paquete MASS (GPL); procedencia de los datos original por comprobar.", "src": "../juego/clas-diabetes-pima.json", "n": 500, "base": 0.674}, {"id": "pasas-kecimen-besni", "sector": "Alimentación", "dif": 3, "titulo": "Pasas Kecimen o Besni", "contexto": "Una planta clasificadora de pasas mide el área y la excentricidad de cada una para separar las variedades.", "xn": "Área", "xu": "píxeles", "xd": 0, "yn": "Excentricidad", "yu": "", "yd": 2, "c0": "pasas Kecimen", "c1": "pasas Besni", "nota": "Son 900 pasas medidas con imágenes; se muestran 500.", "fuente": "Raisin, Çinar, Koklu y Tasdemir (2020), UCI nº 850", "licencia": "Creative Commons Attribution 4.0 International (CC BY 4.0). DOI 10.24432/C5660T.", "src": "../juego/clas-pasas-kecimen-besni.json", "n": 500, "base": 0.502}, {"id": "arroz-cammeo-osmancik", "sector": "Alimentación", "dif": 2, "titulo": "Arroz Cammeo o Osmancik", "contexto": "Una cooperativa arrocera separa dos variedades midiendo el área y el eje mayor de cada grano en una imagen.", "xn": "Área", "xu": "píxeles", "xd": 0, "yn": "Eje mayor", "yu": "píxeles", "yd": 1, "c0": "arroz Cammeo", "c1": "arroz Osmancik", "nota": "Son 3.810 granos; se muestran 500.", "fuente": "Rice (Cammeo and Osmancik), Cinar y Koklu (2019), UCI nº 545", "licencia": "Creative Commons Attribution 4.0 International (CC BY 4.0). DOI 10.24432/C5MW4Z.", "src": "../juego/clas-arroz-cammeo-osmancik.json", "n": 500, "base": 0.562}, {"id": "judias-dermason-sira", "sector": "Alimentación", "dif": 3, "titulo": "Judías Dermason o Sira", "contexto": "Una envasadora clasifica judías por imagen y usa su proporción largo/ancho y su redondez.", "xn": "Proporción largo/ancho", "xu": "", "xd": 2, "yn": "Redondez", "yu": "", "yd": 2, "c0": "judías Dermason", "c1": "judías Sira", "nota": "Son dos de las siete variedades del conjunto Dry Bean; se parecen mucho.", "fuente": "Dry Bean Dataset, Koklu y Özkan (2020), UCI nº 602", "licencia": "Creative Commons Attribution 4.0 International (CC BY 4.0). DOI 10.24432/C50S4B.", "src": "../juego/clas-judias-dermason-sira.json", "n": 500, "base": 0.58}, {"id": "insuficiencia-cardiaca", "sector": "Salud y deporte", "dif": 4, "titulo": "Supervivencia con insuficiencia cardíaca", "contexto": "Un hospital sigue a pacientes con insuficiencia cardíaca y mide la fracción de eyección y la creatinina en sangre.", "xn": "Fracción de eyección", "xu": "%", "xd": 0, "yn": "Creatinina sérica", "yu": "mg/dL", "yd": 1, "c0": "pacientes que sobreviven", "c1": "pacientes que fallecen", "nota": "Son solo 299 pacientes. Es un caso para pensar, no para decidir nada clínico: los falsos negativos son muy graves.", "fuente": "Heart Failure Clinical Records, Chicco y Jurman (2020), UCI nº 519", "licencia": "Creative Commons Attribution 4.0 International (CC BY 4.0). DOI 10.24432/C5Z89R.", "src": "../juego/clas-insuficiencia-cardiaca.json", "n": 299, "base": 0.679}, {"id": "cirugia-mama-haberman", "sector": "Salud y deporte", "dif": 4, "titulo": "Supervivencia tras una cirugía de mama", "contexto": "Con datos de pacientes operadas se estudia si la edad y el número de ganglios afectados indican la supervivencia a cinco años.", "xn": "Edad", "xu": "años", "xd": 0, "yn": "Ganglios afectados", "yu": "", "yd": 0, "c0": "pacientes que sobreviven 5 años", "c1": "pacientes que mueren antes de 5 años", "nota": "Son 306 pacientes de un hospital de Chicago, operadas entre 1958 y 1970.", "fuente": "Haberman's Survival, Haberman (1976), UCI nº 43", "licencia": "Creative Commons Attribution 4.0 International (CC BY 4.0). DOI 10.24432/C5XK51.", "src": "../juego/clas-cirugia-mama-haberman.json", "n": 306, "base": 0.735}, {"id": "donaciones-de-sangre", "sector": "Salud y deporte", "dif": 4, "titulo": "¿Volverá a donar sangre?", "contexto": "Un centro de transfusión usa el tiempo desde la última donación y el número de donaciones para prever quién donará de nuevo.", "xn": "Meses desde la última donación", "xu": "meses", "xd": 0, "yn": "Número de donaciones", "yu": "", "yd": 0, "c0": "donantes que no vuelven", "c1": "donantes que vuelven", "nota": "Son 748 donantes de Taiwán.", "fuente": "Blood Transfusion Service Center, Yeh (2008), UCI nº 176", "licencia": "Creative Commons Attribution 4.0 International (CC BY 4.0). DOI 10.24432/C5GS39.", "src": "../juego/clas-donaciones-de-sangre.json", "n": 500, "base": 0.77}, {"id": "vidrio-flotado", "sector": "Industria", "dif": 4, "titulo": "Vidrio flotado o no flotado", "contexto": "Un laboratorio forense mide el índice de refracción y el magnesio de fragmentos de vidrio de ventanas para saber cómo se fabricó.", "xn": "Índice de refracción", "xu": "", "xd": 4, "yn": "Magnesio", "yu": "%", "yd": 2, "c0": "vidrio flotado", "c1": "vidrio no flotado", "nota": "Son 146 fragmentos de dos tipos de vidrio de ventana.", "fuente": "Glass Identification, German (1987), UCI nº 42", "licencia": "Creative Commons Attribution 4.0 International (CC BY 4.0). DOI 10.24432/C5WW2P.", "src": "../juego/clas-vidrio-flotado.json", "n": 146, "base": 0.521}], CLAVE='mm-juego:clasificacion', CJ=CLAVE+':jugados';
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
