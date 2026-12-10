from bisect import*;import os
n=os.listdir('/input')[0]
d=iter(map(int,open('/input/'+n).read().split()))
o=''
for _ in range(next(d)):
 a=[]
 for _ in[0]*next(d):
  x=next(d);j=bisect_left(a,x);a[j:j+1]=[x]
 o+=f'{len(a)}\n'
open('/output/'+n[:-3]+'.out','w').write(o)