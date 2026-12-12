import sys; sys.path.insert(0,"/home/claude/noticias-web/p3")
import mknn1, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
sal,ns=mknn1.ejecuta()
R="/home/claude/noticias-web/img--mlp-potencia-central--"
df=ns["df"]
med=df.mean()
plt.figure(figsize=(7,3.6)); plt.barh(list(med.index)[::-1],list(med.values)[::-1],color="#38bdf8")
for i,v in enumerate(list(med.values)[::-1]): plt.text(v+8,i,f"{v:.1f}",va="center")
plt.xlabel("Valor típico (media)"); plt.title("Cada columna vive en una escala distinta"); plt.xlim(0,1200); plt.tight_layout(); plt.savefig(R+"escalas.png",dpi=130); plt.close()
h=ns["hist"].history; mejor=int(np.argmin(h["val_loss"]))
plt.figure(figsize=(7,4)); plt.plot(h["loss"],label="entrenamiento"); plt.plot(h["val_loss"],label="validación")
plt.axvline(mejor,color="gray",ls=":",label=f"mejor época ({mejor+1})"); plt.yscale("log"); plt.xlabel("Época"); plt.ylabel("Error (escala log)")
plt.title("Curva de aprendizaje"); plt.legend(); plt.tight_layout(); plt.savefig(R+"curva-aprendizaje.png",dpi=130); plt.close()
yp=ns["y_prueba"].values; pc=ns["pred_c"]
plt.figure(figsize=(5.2,5)); plt.scatter(yp,pc,s=5,alpha=.35,color="#38bdf8"); lo,hi=yp.min(),yp.max(); plt.plot([lo,hi],[lo,hi],color="#f87171",lw=1.2)
plt.xlabel("Potencia real (MW)"); plt.ylabel("Potencia predicha (MW)"); plt.title("Real frente a predicho (prueba)"); plt.tight_layout(); plt.savefig(R+"real-predicho.png",dpi=130); plt.close()
res=ns["resultados"]; items=sorted(res.items(),key=lambda t:t[1][1])
plt.figure(figsize=(7.5,3.8)); nombres=[k for k,_ in items][::-1]; vals=[v[1] for _,v in items][::-1]
plt.barh(nombres,vals,color="#a78bfa")
for i,v in enumerate(vals): plt.text(v+.05,i,f"{v:.2f}",va="center")
plt.xlabel("RMSE en prueba (MW, menos es mejor)"); plt.title("Comparación final"); plt.tight_layout(); plt.savefig(R+"comparacion.png",dpi=130); plt.close()
print("figs ok")
