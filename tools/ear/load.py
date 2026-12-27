import gzip,zlib,numpy as np,sys
def nrrd(p):
    f=open(p,'rb'); h={}
    while True:
        l=f.readline().decode('latin1').rstrip('\r\n')
        if not l: break
        if ':=' in l: k,v=l.split(':=',1)
        elif ': ' in l: k,v=l.split(': ',1)
        else: continue
        h[k]=v
    raw=f.read(); d=zlib.decompressobj(31).decompress(raw) if h['encoding'] in('gzip','gz') else raw
    ty={'unsigned char':'u1','uchar':'u1','uint8':'u1','short':'<i2','unsigned short':'<u2','int8':'i1','float':'<f4'}[h['type']]
    return h,np.frombuffer(d,ty).reshape([int(x) for x in h['sizes'].split()][::-1])
