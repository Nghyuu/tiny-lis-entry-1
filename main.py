import os
from bisect import*
f=os.listdir('/input')[0]
d=list(map(int,open('/input/'+f).read().split()))
t,i=d[0],1
r=[]
for _ in range(t):
 n=d[i];i+=1;s=[]
 for x in d[i:i+n]:
  j=bisect_left(s,x);s[j:j+1]=[x]
 i+=n;r+=[str(len(s))]
open('/output/'+f[:-3]+'.out','w').write('\n'.join(r)+'\n')
