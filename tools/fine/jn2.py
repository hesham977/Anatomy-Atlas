from jn import *
J=[]; a=lambda n,h,o,d,**k:J.append((n,h,o,d,k)); R='Right '
pre=R+'precentral gyrus (primary motor cortex)'; pos=R+'postcentral gyrus (primary somatosensory cortex)'
a('Central sulcus (of Rolando)',pre,pos,'LT'); a('Precentral sulcus',pre,R+'middle frontal gyrus','LT'); a('Postcentral sulcus',pos,R+'supramarginal gyrus','L'); a('Superior frontal sulcus',R+'middle frontal gyrus',R+'superior frontal gyrus','T'); a('Inferior frontal sulcus',R+'middle frontal gyrus',R+'triangular part of inferior frontal gyrus','L')
a('Lateral sulcus (of Sylvius), posterior ramus',R+'superior temporal gyrus',R+'supramarginal gyrus','L'); a('Anterior ascending ramus of lateral sulcus',R+'triangular part of inferior frontal gyrus',R+'opercular part of inferior frontal gyrus','L'); a('Anterior horizontal ramus of lateral sulcus',R+'triangular part of inferior frontal gyrus',R+'lateral orbital gyrus','L')
a('Superior temporal sulcus',R+'middle temporal gyrus',R+'superior temporal gyrus','L'); a('Inferior temporal sulcus',R+'inferior temporal gyrus',R+'middle temporal gyrus','L'); a('Occipitotemporal sulcus',R+'occipitotemporal fusiform gyrus, temporal part',R+'inferior temporal gyrus','U'); a('Collateral sulcus',R+'occipitotemporal fusiform gyrus, temporal part',R+'posterior parahippocampal gyrus','U')
a('Rhinal sulcus',R+'anterior parahippocampal gyrus',R+'perirhinal gyrus (rostral part of temporal fusiform gyrus)','U'); a('Intraparietal sulcus',R+'superior parietal lobule',R+'angular gyrus','LTB'); a('Primary intermediate sulcus (of Jensen)',R+'angular gyrus',R+'supramarginal gyrus','L'); a('Anterior occipital sulcus',R+'inferior occipital gyrus',R+'middle temporal gyrus','L')
a('Parieto-occipital sulcus',R+'precuneus',R+'cuneus','M'); a('Calcarine sulcus',R+'cuneus',R+'lingual gyrus','M'); a('Cingulate sulcus',R+'anterior cingulate gyrus',R+'superior frontal gyrus','M'); a('Subparietal sulcus',R+'precuneus',R+'posterior cingulate gyrus','M'); a('Paracentral sulcus',R+'paracentral lobule, rostral (anterior) part',R+'superior frontal gyrus','M')
a('Olfactory sulcus',R+'straight gyrus (gyrus rectus)',R+'medial orbital gyrus','U'); a('Orbital sulci',R+'lateral orbital gyrus',R+'intermediate orbital gyrus (anterior)','U'); a('Longitudinal cerebral fissure',R+'superior frontal gyrus','Left superior frontal gyrus','T'); a('Central sulcus of insula',R+'long insular gyri',R+'short insular gyri','L'); a('Circular sulcus of insula',R+'short insular gyri',R+'frontal operculum','L')
a('Primary fissure of cerebellum',R+'posterior quadrangular lobule (lobulus simplex)',R+'anterior quadrangular lobule','T'); a('Posterior superior fissure of cerebellum',R+'superior semilunar lobule',R+'posterior quadrangular lobule (lobulus simplex)','T'); a('Horizontal fissure of cerebellum',R+'superior semilunar lobule',R+'inferior semilunar lobule','LB'); a('Prebiventral (prepyramidal) fissure of cerebellum',R+'biventral lobule',R+'gracile lobule','UB')
if __name__=='__main__':
    out={}
    for sx in 'mf':
        for n,h,o,d,k in J:
            try: p,v,i,lo,mid=meet(sx,h,o,d,**k)
            except Exception as e: print(sx,n,'ERR',repr(e)[:120]); continue
            out[sx,n]=(p,v,i,lo,h,mid[::max(1,len(mid)//300)])
            if lo>2.5: print(sx,n,'gap %.1f'%lo)
    pickle.dump(out,open('jn2.pkl','wb')); print(len(J),len(out))
    import colorsys
    for sx in 'mf':
        S=[x for x in BB[sx].X if x['s'] in(('brain_hra',) if sx=='m' else('nervous',))and re.search('gyr|lobule|cuneus|operculum|pole|insula|Subcallosal|Planum',x['n']) and x['n'][:5]=='Right'] ; cb=[x for x in BB[sx].X if x['s']=='neuro' and re.match('NV_b_...?_L',x['id'])]
        col=lambda i:'#%02x%02x%02x'%tuple(int(255*c) for c in colorsys.hsv_to_rgb((i*.618)%1,.35,.95))
        Q=[(*BB[sx].m(x),col(i)) for i,x in enumerate(S)]; Qc=[(*BB[sx].m(x),col(i)) for i,x in enumerate(cb)]; L=[]
        for d,P_,flt in(('L',Q,'L'),('M',Q,'M'),('U',Q,'U'),('T',Q,'T'),('LBT',Qc,'c')):
            pts=[(k[1][:24],v[0]) for k,v in out.items() if k[0]==sx and (('cerebell' in k[1])==(flt=='c')) and (flt=='c' or v[1]@dirv(flt)>.5)]
            A=np.vstack([p[0] for p in P_]); c=(A.min(0)+A.max(0))/2; r=np.abs(A-c).max()*1.05; L.append(lab(scene(P_,dirv(d),c,r),dirv(d),c,r,pts))
        grid(f'/tmp/b_{sx}.jpg',L,3)
