import os
from bisect import*
e=os.getenv
i=e('MAKEFUN_INPUT_DIR');o=e('MAKEFUN_OUTPUT_DIR')
n=os.listdir(i)[0]
d=map(int,open(i+'/'+n).read().split());w=open(o+'/'+n[:-2]+'out','w')
for _ in[0]*next(d):
 s=[]
 for _ in[0]*next(d):
  j=bisect_left(s,x:=next(d));s[j:j+1]=x,
 print(len(s),file=w)