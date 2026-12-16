import sys,json,os; os.environ["TF_CPP_MIN_LOG_LEVEL"]="3"
sys.path.insert(0,"/home/claude/noticias-web/p3")
import mknn2, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
sal,ns=mknn2.ejecuta()
R="/home/claude/noticias-web/img--mlp-digitos--"
dg=ns["digitos"]; y=ns["y"]; X=ns["X"]
fig,ej=plt.subplots(2,5,figsize=(8,3.6))
for i,e in enumerate(ej.ravel()): e.imshow(dg.images[i],cmap="gray_r"); e.set_title(f"es un {y[i]}"); e.axis("off")
plt.suptitle("Diez imágenes de ejemplo (8 × 8 píxeles)"); plt.tight_layout(); plt.savefig(R+"ejemplos.png",dpi=130,facecolor="white"); plt.close()
fig,(a,b)=plt.subplots(1,2,figsize=(10,3.8))
im=a.imshow(X.mean(axis=0).reshape(8,8),cmap="gray_r"); plt.colorbar(im,ax=a,label="Valor medio del píxel"); a.set_title("Dónde suele haber tinta")
c=np.bincount(y); b.bar(range(10),c,color="#38bdf8")
for i,v in enumerate(c): b.text(i,v+2,str(v),ha="center",fontsize=9)
b.set_xticks(range(10)); b.set_xlabel("Dígito"); b.set_ylabel("Imágenes"); b.set_ylim(0,215); b.set_title("Imágenes de cada dígito")
plt.tight_layout(); plt.savefig(R+"tinta.png",dpi=130,facecolor="white"); plt.close()
h=ns["hist"].history; mejor=int(np.argmin(h["val_loss"]))
fig,(a1,a2)=plt.subplots(1,2,figsize=(10,4))
a1.plot(h["loss"],label="entrenamiento"); a1.plot(h["val_loss"],label="validación"); a1.axvline(mejor,color="gray",ls=":",label=f"mejor época ({mejor+1})")
a1.set_yscale("log"); a1.set_xlabel("Época"); a1.set_ylabel("Error (escala log)"); a1.set_title("Error"); a1.legend()
a2.plot(h["accuracy"],label="entrenamiento"); a2.plot(h["val_accuracy"],label="validación"); a2.set_xlabel("Época"); a2.set_ylabel("Exactitud"); a2.set_title("Exactitud"); a2.legend()
plt.suptitle("Curva de aprendizaje"); plt.tight_layout(); plt.savefig(R+"curva-aprendizaje.png",dpi=130,facecolor="white"); plt.close()
m=ns["matriz"]; plt.figure(figsize=(6,5.2)); plt.imshow(m,cmap="Blues"); plt.colorbar(label="Imágenes")
for i in range(10):
    for j in range(10):
        if m[i,j]: plt.text(j,i,str(m[i,j]),ha="center",va="center",color="white" if m[i,j]>m.max()/2 else "black",fontsize=9)
plt.xticks(range(10)); plt.yticks(range(10)); plt.xlabel("Lo que dice la red"); plt.ylabel("Dígito real"); plt.title("Matriz de confusión (prueba)")
plt.tight_layout(); plt.savefig(R+"matriz-confusion.png",dpi=130,facecolor="white"); plt.close()
mal=np.where(ns["pred_c"]!=ns["y_prueba"])[0]
f,ej=plt.subplots(2,4,figsize=(8,4.2))
for e in ej.ravel(): e.axis("off")
for e,i in zip(ej.ravel(),mal[:8]):
    e.imshow(ns["X_prueba"][i].reshape(8,8),cmap="gray_r"); e.set_title(f"real {ns['y_prueba'][i]} → red {ns['pred_c'][i]}",fontsize=10)
plt.suptitle(f"Las {len(mal)} imágenes de prueba que la red falla"); plt.tight_layout(); plt.savefig(R+"errores.png",dpi=130,facecolor="white"); plt.close()
D=[json.load(open(f"/tmp/nn2_sem{s}.json")) for s in range(6)]
filas=[("Decir siempre el más frecuente",[10.0]),("Regresión logística",[95.8]),("Random Forest",[96.7])]
for k in ("Red sin escalar","Red, píxeles entre 0 y 1","Red, estandarizada","Red (64) con parada temprana"):
    filas.append((k,[d["res"][k]*100 for d in D]))
plt.figure(figsize=(8,3.8))
for i,(k,v) in enumerate(filas[::-1]):
    plt.plot([min(v),max(v)],[i,i],color="#a78bfa",lw=5,alpha=.5,solid_capstyle="round"); plt.scatter(v,[i]*len(v),color="#6d28d9",s=18,zorder=3)
    plt.text(max(v)+.35 if max(v)<90 else max(v)+.35,i,f"{min(v):.1f}–{max(v):.1f} %" if len(v)>1 else f"{v[0]:.1f} %",va="center",fontsize=9)
plt.yticks(range(len(filas)),[k for k,_ in filas[::-1]]); plt.xlim(0,106); plt.xlabel("Exactitud en prueba (%): cada punto es una semilla")
plt.title("Comparación final (6 ejecuciones de cada red)"); plt.tight_layout(); plt.savefig(R+"comparacion.png",dpi=130,facecolor="white"); plt.close()
print("figs ok")
