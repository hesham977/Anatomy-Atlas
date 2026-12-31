from a1 import *
import scipy.ndimage as nd
from skimage.measure import marching_cubes
z=np.load('vox.npz');n=z['n'];lo=z['lo'];h=float(z['h']);O=np.unpackbits(z['O'])[:np.prod(n)].reshape(n).astype(bool)
j=int((1640-lo[1])/h);O=O[:,:j]
S=(nd.distance_transform_edt(O)-nd.distance_transform_edt(~O)).astype('f4')*h;S=np.clip(S,-6,6);S=nd.gaussian_filter(S,1.15)
np.savez_compressed('sdf.npz',S=S.astype('f2'),lo=lo,h=h);print(S.shape)
# floor seen from above, roof seen from below, on the grid of x and z
T=S>0;nz_=T.any(1);top=np.where(nz_,j-1-T[:,::-1].argmax(1),-1);bot=np.where(nz_,T.argmax(1),-1)
def at(a,x,zz): i,k=int((x-lo[0])/h),int((zz-lo[2])/h);return round(lo[1]+a[i,k]*h,1)
np.savez('hm.npz',top=top,bot=bot)
for nm,(x,zz) in dict(optic=(9.1,10),opt2=(9,17),sof=(16,18),rot=(17,13),ova=(22.9,3),spi=(27.8,-7),lac=(12.5,-2),iam=(20,-24),jug=(27,-25),hyp=(14,-29),fc=(0,60),crib=(3.5,50),pal=(16.5,29),carext=(33,-12.6)).items():
    print(nm,[(at(top,-.65+s*x,zz),at(bot,-.65+s*x,zz)) for s in(1,-1)])
