import numpy as np, SimpleITK as S, scipy.ndimage as nd, nibabel as nib
z=np.load('hull.npz'); hull=z['hull']; lo=z['lo']; h=float(z['h'])
def img(a,sp,org,t=S.sitkFloat32): 
    i=S.GetImageFromArray(np.ascontiguousarray(a.transpose(2,1,0))); i=S.Cast(i,t); i.SetSpacing([float(x) for x in sp]); i.SetOrigin([float(x) for x in org]); return i
sd=lambda m,h: np.clip(nd.distance_transform_edt(m)-nd.distance_transform_edt(~m),-25,25)*h
H=hull[::4,::4,::4]; H=np.pad(H,8); hf=h*4; F=img(sd(H,hf),[hf]*3,lo-8*hf)
n=nib.as_closest_canonical(nib.load('ca/Diedrichsen_2009/atl-Anatom_space-MNI_dseg.nii')); L=np.asarray(n.dataobj).squeeze().astype(int); A=n.affine; print(L.shape,A)
m=nd.binary_closing(np.pad(L>0,10),iterations=5); m=nd.binary_fill_holes(m); L=np.pad(L,10); org=A[:3,3]-10; M=img(sd(m,1.),[1]*3,org)
T=S.CenteredTransformInitializer(F,M,S.AffineTransform(3),S.CenteredTransformInitializerFilter.MOMENTS) if 0 else S.AffineTransform(3)
cf=np.argwhere(H).mean(0)*hf+lo-8*hf; cm=np.argwhere(m).mean(0)+org; T.SetCenter([float(x) for x in cf]); T.SetTranslation([float(x) for x in cm-cf])
R=S.ImageRegistrationMethod(); R.SetMetricAsMeanSquares(); R.SetOptimizerAsRegularStepGradientDescent(1.,1e-4,300); R.SetOptimizerScalesFromPhysicalShift(); R.SetInterpolator(S.sitkLinear); R.SetInitialTransform(T,True); R.SetMetricSamplingStrategy(R.REGULAR); R.SetMetricSamplingPercentage(.2); R.Execute(F,M); print('aff',R.GetMetricValue()); print(np.array(T.GetMatrix()).reshape(3,3).round(2))
B=S.BSplineTransformInitializer(F,[7,6,5]); R=S.ImageRegistrationMethod(); R.SetMetricAsMeanSquares(); R.SetOptimizerAsLBFGSB(gradientConvergenceTolerance=1e-5,numberOfIterations=40); R.SetInterpolator(S.sitkLinear); R.SetMovingInitialTransform(T); R.SetInitialTransform(B,True); R.SetMetricSamplingStrategy(R.RANDOM); R.SetMetricSamplingPercentage(.04,7); R.Execute(F,M); print('bs',R.GetMetricValue())
C=S.CompositeTransform([T,B]); 
ref=img(np.pad(hull[::2,::2,::2],0).astype('f4'),[2*h]*3,lo); out=S.Resample(img(L.astype('f4'),[1]*3,org),ref,C,S.sitkNearestNeighbor,0.); O=S.GetArrayFromImage(out).transpose(2,1,0).round().astype('u1'); np.savez_compressed('lab0.npz',O=O); print(np.bincount(O.ravel())[:35])
