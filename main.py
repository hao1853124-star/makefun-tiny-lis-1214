import glob,bisect as b,os
f=glob.glob('/input/*')[0];a=list(map(int,open(f).read().split()));o=[];i=1
for _ in range(a[0]):
 n=a[i];i+=1;t=[]
 for x in a[i:i+n]:
  j=b.bisect_left(t,x)
  if j==len(t):t+=x,
  else:t[j]=x
 i+=n;o+=str(len(t)),
os.makedirs('/output',exist_ok=1)
open('/output/'+f.rsplit('/',1)[-1][:-3]+'.out','w').write('\n'.join(o))
