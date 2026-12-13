import glob
i,=glob.glob('/input/*');o=open('/output'+i[6:-2]+'out','w');t=open(i);next(t)
for s in t:
 r,c=map(int,s.split());c+=1;g=t.read(r*c)+'#'*c;a,e=map(g.find,'SE');f=v={a};d=0
 while{e}-f and f:f={s+r for s in f for r in(1,-1,c,-c)if g[s+r]>'#'}-v;v|=f;d+=1
 print(d if f else-1,file=o)