import sys; sys.path.insert(0,'.')
from rw import *
D=data()
for nm in ('plow','dropbox','door','tray_deck','tray_flight','top_plate','head','sled','deck'):
    q=D['meshes'][nm]; v=np.frombuffer(base64.b64decode(q['v']),'<f4').reshape(-1,3); f=np.frombuffer(base64.b64decode(q['i']),'<u4').reshape(-1,3)
    np.savez('../rwm/%s.npz'%nm,v=v,f=f)
