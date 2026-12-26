import torch,h5py,numpy as np,torch.nn.functional as F
f=h5py.File('/home/claude/ss/synthseg_1.0.h5'); g=f['model_weights'] if 'model_weights' in f else f
W=lambda n,k: torch.tensor(np.array(g[n][n][k+':0']))
def conv(x,n,act=True):
    k=W(n,'kernel').permute(4,3,0,1,2); x=F.conv3d(x,k,W(n,'bias'),padding=k.shape[-1]//2); return F.elu(x) if act else x
def bn(x,n): v=lambda k: W(n,k); return F.batch_norm(x,v('moving_mean'),v('moving_variance'),v('gamma'),v('beta'),False,eps=1e-3)
@torch.no_grad()
def net(x):
    sk=[]
    for l in range(5):
        x=conv(conv(x,f'unet_conv_downarm_{l}_0'),f'unet_conv_downarm_{l}_1'); sk.append(x); x=bn(x,f'unet_bn_down_{l}')
        if l<4: x=F.max_pool3d(x,2)
    for l in range(4):
        x=F.interpolate(x,scale_factor=2); x=torch.cat([sk[3-l],x],1); x=bn(conv(conv(x,f'unet_conv_uparm_{5+l}_0'),f'unet_conv_uparm_{5+l}_1'),f'unet_bn_up_{l}')
    return conv(x,'unet_likelihood',False).softmax(1)[0].numpy()
def seg(V): # V z(top first),y(ant first),x(pat right first) -> probs same orientation
    X=V.transpose(2,1,0)[::-1,::-1,::-1].astype(np.float32); a,b=np.percentile(X[X>0],[.5,99.5]); X=((X.clip(a,b)-a)/(b-a)).copy().astype(np.float32)
    P=net(torch.tensor(X)[None,None]); return P[:,::-1,::-1,::-1].transpose(0,3,2,1)
LB=[0,14,15,16,2,3,4,5,7,8,10,11,12,13,17,18,26,28,41,42,43,44,46,47,49,50,51,52,53,54,58,60]
