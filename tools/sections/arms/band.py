import math
def band(w,pts):                      # a thin muscle given by its middle line and half its thickness
    a,b=[],[]
    for i,(x,y) in enumerate(pts):
        p,q=pts[max(0,i-1)],pts[min(len(pts)-1,i+1)]; dx,dy=q[0]-p[0],q[1]-p[1]; n=math.hypot(dx,dy) or 1; a.append((x-dy/n*w,y+dx/n*w)); b.append((x+dy/n*w,y-dx/n*w))
    return a+b[::-1]
