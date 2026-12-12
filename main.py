import bisect,os
os.umask(0);f='/input/'+os.listdir('/input')[0];_,*a=map(int,open(f).read().split());r=''
while a:
 n,*a=a;t=[]
 for x in a[:n]:t[(_:=bisect.bisect_left(t,x)):_+1]=x,
 a=a[n:];r+=f'{len(t)}\n'
open(f.replace('in','out'),'w').write(r)