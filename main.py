from glob import*
f=glob('/input/*')[0];t=iter(open(f).read().split());n=next;o=open('/output/'+f[7:-3]+'.out','w')
for _ in[0]*int(n(t)):
 r,c=int(n(t)),int(n(t));w=c+1;g='#'.join(n(t)for _ in[0]*r)+'#'*w;q=[g.find('S')];d={q[0]:0}
 for x in q:
  for m in x+1,x-1,x+w,x-w:
   if g[m]!='#'and m not in d:d[m]=d[x]+1;q+=m,
 print(d.get(g.find('E'),-1),file=o)
