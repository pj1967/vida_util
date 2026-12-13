import sys,json,copy,numpy as np; sys.path.insert(0,"/home/claude/noticias-web/p3")
import mknn1
orig=copy.deepcopy(mknn1.CODE); out={}
for s in [1,2,3,4]:
    for k in orig: mknn1.CODE[k]=orig[k].replace("set_random_seed(0)",f"set_random_seed({s})")
    sal,ns=mknn1.ejecuta()
    e=ns["error"]
    out[s]={"res":{k:[float(x) for x in v] for k,v in ns["resultados"].items()},
            "filas":[[f[0],int(f[1]),int(f[2]),float(f[3]),float(f[4]),float(f[5])] for f in ns["filas"]],
            "epocas":int(ns["n_epocas"]),"mejor":int(ns["mejor"]),"dentro5":float((np.abs(e)<5).mean()*100),"maxabs":float(np.abs(e).max()),"medio":float(e.mean())}
    json.dump(out,open("/tmp/nn/semillas.json","w"),indent=1); print("semilla",s,"ok",flush=True)
