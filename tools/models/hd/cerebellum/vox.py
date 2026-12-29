from ld import *; import vtk; from vtk.util import numpy_support as ns, numpy_support
import time; T=time.time()
v,t=surf('cerebmap20/surf/rh.pial'); v=v*.38*1.01
pd=vtk.vtkPolyData(); P=vtk.vtkPoints(); P.SetData(ns.numpy_to_vtk(v,deep=1)); pd.SetPoints(P)
ca=vtk.vtkCellArray(); c=np.empty((len(t),4),'i8'); c[:,0]=3; c[:,1:]=t; ca.SetCells(len(t),ns.numpy_to_vtkIdTypeArray(c.ravel(),deep=1)); pd.SetPolys(ca)
h=.22; lo=v.min(0)-2; n=np.ceil((v.max(0)+2-lo)/h).astype(int); print(n,n.prod()/1e6)
im=vtk.vtkImageData(); im.SetSpacing(h,h,h); im.SetOrigin(*map(float,lo)); im.SetDimensions(*map(int,n)); im.AllocateScalars(vtk.VTK_UNSIGNED_CHAR,1); im.GetPointData().GetScalars().Fill(1)
s=vtk.vtkPolyDataToImageStencil(); s.SetInputData(pd); s.SetOutputOrigin(im.GetOrigin()); s.SetOutputSpacing(im.GetSpacing()); s.SetOutputWholeExtent(im.GetExtent()); s.Update(); print(time.time()-T)
q=vtk.vtkImageStencil(); q.SetInputData(im); q.SetStencilConnection(s.GetOutputPort()); q.ReverseStencilOff(); q.SetBackgroundValue(0); q.Update()
a=ns.vtk_to_numpy(q.GetOutput().GetPointData().GetScalars()).reshape(n[2],n[1],n[0]).transpose(2,1,0); np.savez_compressed('vol.npz',a=a,lo=lo,h=h); print(a.mean(),a.sum()*h**3/1000,'cc',time.time()-T)
