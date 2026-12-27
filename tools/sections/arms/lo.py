import sys; sys.path.insert(0,'/home/claude/arm'); from prop import *; import prop
b,o,k=sys.argv[1],sys.argv[2],float(sys.argv[3]); setup(b); r=[]
for q in sys.argv[4:]:
    z,x0,y0,w,h=map(int,q.split(',')); M=np.float32([[1/k/.66,0,(x0+prop.X0)/.66],[0,1/k/.66,(y0+prop.Y0)/.66]]); t=cv2.warpAffine(np.asarray(prop.P[z-1001]),M,(int(w*k),int(h*k)),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP); L=cv2.cvtColor(t,cv2.COLOR_BGR2LAB); L[...,0]=cv2.createCLAHE(5,(6,6)).apply(L[...,0]); t=cv2.cvtColor(L,cv2.COLOR_LAB2BGR)
    for x in range((x0//10+1)*10,x0+w,10): X=int((x-x0)*k); cv2.line(t,(X,0),(X,t.shape[0]),(170,170,60),1); cv2.putText(t,str(x),(X+1,10),0,.33,(255,255,120),1)
    for y in range((y0//10+1)*10,y0+h,10): Y=int((y-y0)*k); cv2.line(t,(0,Y),(t.shape[1],Y),(170,170,60),1); cv2.putText(t,str(y),(1,Y-1),0,.33,(255,255,120),1)
    cv2.putText(t,str(z),(t.shape[1]-60,24),0,.6,(0,255,255),2); r.append(t)
cv2.imwrite(o,np.vstack(r),[1,86])
