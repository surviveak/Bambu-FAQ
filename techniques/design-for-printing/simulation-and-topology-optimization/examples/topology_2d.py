"""Free 2D topology optimization you can run yourself (Python + numpy + scipy).

Usage: python3 topology_2d.py [output_folder]
Writes topo.npz (final density field and snapshots). Change nelx/nely, volfrac, the
support band and the load node below to fit your own part. Each element is 2 mm.

2D SIMP topology optimization (after Andreassen et al. 2011 'top88') for a wall bracket like CNC Kitchen's spool holder.
Design space 160 x 200 mm (x out from wall, y up), bolted at top and bottom of the wall edge, load at x=140 mm mid-height."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, sys, os, json
OUT=sys.argv[1] if len(sys.argv)>1 else "topo_out"; os.makedirs(OUT,exist_ok=True)
nelx,nely=80,100; volfrac=0.3; penal=3.0; rmin=2.0; E0,Emin,nu=1,1e-9,0.3
def lk():
    k=np.array([1/2-nu/6,1/8+nu/8,-1/4-nu/12,-1/8+3*nu/8,-1/4+nu/12,-1/8-nu/8,nu/6,1/8-3*nu/8])
    return E0/(1-nu**2)*np.array([[k[0],k[1],k[2],k[3],k[4],k[5],k[6],k[7]],[k[1],k[0],k[7],k[6],k[5],k[4],k[3],k[2]],[k[2],k[7],k[0],k[5],k[6],k[3],k[4],k[1]],[k[3],k[6],k[5],k[0],k[7],k[2],k[1],k[4]],[k[4],k[5],k[6],k[7],k[0],k[1],k[2],k[3]],[k[5],k[4],k[3],k[2],k[1],k[0],k[7],k[6]],[k[6],k[3],k[4],k[1],k[2],k[7],k[0],k[5]],[k[7],k[2],k[1],k[4],k[3],k[6],k[5],k[0]]])
KE=lk(); ndof=2*(nelx+1)*(nely+1)
edofMat=np.zeros((nelx*nely,8),dtype=int)
for elx in range(nelx):
    for ely in range(nely):
        el=ely+elx*nely; n1=(nely+1)*elx+ely; n2=(nely+1)*(elx+1)+ely
        edofMat[el]=[2*n1+2,2*n1+3,2*n2+2,2*n2+3,2*n2,2*n2+1,2*n1,2*n1+1]
iK=np.kron(edofMat,np.ones((8,1))).flatten(); jK=np.kron(edofMat,np.ones((1,8))).flatten()
# filter
H=[];I=[];J=[]
for i1 in range(nelx):
    for j1 in range(nely):
        e1=i1*nely+j1
        for i2 in range(max(i1-int(np.ceil(rmin))+1,0),min(i1+int(np.ceil(rmin)),nelx)):
            for j2 in range(max(j1-int(np.ceil(rmin))+1,0),min(j1+int(np.ceil(rmin)),nely)):
                e2=i2*nely+j2; I.append(e1); J.append(e2); H.append(max(0,rmin-np.hypot(i1-i2,j1-j2)))
H=sp.coo_matrix((H,(I,J)),shape=(nelx*nely,nelx*nely)).tocsc(); Hs=np.asarray(H.sum(1)).ravel()
# BCs: node (ix,iy) index = (nely+1)*ix+iy, iy=0 top
band=10  # 20 mm bolt pads (2 mm/element)
fixed=[]
for iy in list(range(0,band+1))+list(range(nely-band,nely+1)):
    n=iy; fixed+= [2*n,2*n+1]
fixed=np.array(fixed); free=np.setdiff1d(np.arange(ndof),fixed)
F=np.zeros(ndof); ln=(nely+1)*70+nely//2; F[2*ln+1]=1.0   # x=140 mm, mid height, pointing down (y grows downward in index)
# passive solid ring around load point
xc,yc=np.meshgrid(np.arange(nelx)+0.5,np.arange(nely)+0.5,indexing='ij'); xc=xc.ravel(); yc=yc.ravel()
solid=np.hypot(xc-70,yc-nely/2)<9; solid|= (xc<3)&((yc<band)|(yc>nely-band))
x=volfrac*np.ones(nelx*nely); x[solid]=1; xPhys=x.copy()
snaps=[]; hist=[]
for loop in range(120):
    sK=((KE.flatten()[np.newaxis]).T*(Emin+xPhys**penal*(E0-Emin))).flatten(order='F')
    K=sp.coo_matrix((sK,(iK,jK)),shape=(ndof,ndof)).tocsc(); K=K[free,:][:,free]
    u=np.zeros(ndof); u[free]=sla.spsolve(K,F[free])
    ce=(np.dot(u[edofMat],KE)*u[edofMat]).sum(1)
    obj=((Emin+xPhys**penal*(E0-Emin))*ce).sum()
    dc=-penal*xPhys**(penal-1)*(E0-Emin)*ce; dv=np.ones(nelx*nely)
    dc=np.asarray(H*(dc[np.newaxis].T/Hs[np.newaxis].T)).ravel()*1; dv=np.asarray(H*(dv[np.newaxis].T/Hs[np.newaxis].T)).ravel()
    l1,l2,move=0,1e9,0.2
    while (l2-l1)/(l1+l2)>1e-3:
        lmid=0.5*(l2+l1)
        xnew=np.maximum(0,np.maximum(x-move,np.minimum(1,np.minimum(x+move,x*np.sqrt(-dc/dv/lmid)))))
        xnew[solid]=1
        xP=np.asarray(H*xnew[np.newaxis].T/Hs[np.newaxis].T).ravel(); xP[solid]=1
        if xP.sum()>volfrac*nelx*nely: l1=lmid
        else: l2=lmid
    change=np.abs(xnew-x).max(); x=xnew; xPhys=xP
    hist.append(obj)
    if loop in (0,1,2,3,5,8,12,18,25,35,50,70,95) or loop%5==0: snaps.append((loop,xPhys.reshape(nelx,nely).T.copy()))
    if change<0.01 and loop>40: break
snaps.append((loop,xPhys.reshape(nelx,nely).T.copy()))
np.savez(os.path.join(OUT,'topo.npz'),final=xPhys.reshape(nelx,nely).T,snap_it=[s[0] for s in snaps],snaps=np.array([s[1] for s in snaps]),hist=hist)
print('iters',loop,'compliance first/last',hist[0],hist[-1],'vol',xPhys.mean())

try:
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    plt.imshow(1-xPhys.reshape(nelx,nely).T,cmap="gray",vmin=0,vmax=1); plt.axis("off")
    plt.savefig(os.path.join(OUT,"result.png"),dpi=120,bbox_inches="tight"); print("wrote",os.path.join(OUT,"result.png"))
except ImportError:
    pass
