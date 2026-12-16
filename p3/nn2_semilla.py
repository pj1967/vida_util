import sys,json,io,contextlib,os
os.environ["TF_CPP_MIN_LOG_LEVEL"]="3"
sys.path.insert(0,"/home/claude/noticias-web/p3")
import matplotlib; matplotlib.use("Agg")
import mknn2, numpy as np
s=int(sys.argv[1]); ns={}
for k in mknn2.ORDEN:
    c=mknn2.CODE[k].replace("set_random_seed(0)",f"set_random_seed({s})")
    with contextlib.redirect_stdout(io.StringIO()): exec(compile(c,"nn2_"+k,"exec"),ns)
    import matplotlib.pyplot as plt; plt.close("all")
r=ns["resultados"]
out={"semilla":s,"res":{k:float(v) for k,v in r.items()},"epocas":int(ns["n_epocas"]),"mejor":int(ns["mejor"]),
     "tam":[[n,int(p),int(e),float(x)] for n,p,e,x in ns["filas"]],
     "conf_ruido":float(ns["prob_r"].max()),"dig_ruido":int(ns["prob_r"].argmax()),
     "err_ent":float(ns["hist"].history["loss"][-1]),"err_val":float(ns["hist"].history["val_loss"][-1]),
     "acc_ent":float(ns["hist"].history["accuracy"][-1]),"acc_val":float(ns["hist"].history["val_accuracy"][-1]),
     "mal":int((ns["pred_c"]!=ns["y_prueba"]).sum())}
json.dump(out,open(f"/tmp/nn2_sem{s}.json","w"))
print("ok",s)
