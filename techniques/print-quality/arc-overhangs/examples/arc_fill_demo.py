"""Toy greedy arc-overhang fill, used to draw the guide images (not a slicer).
Usage: python3 arc_fill_demo.py OUTPUT_DIR  -> writes arcfill.npz (family/ring per pixel).
Families of concentric arcs grow from supported material; each family stops at the
largest circle that fits in the region, then new families start from printed material."""
from PIL import Image
OUT=sys.argv[1]
W,H=360,220; LW=6
# region: L-shaped overhang to show corners; base along bottom row (y=H)
reg=np.zeros((H,W),bool); reg[:, :]=True; reg[:80,240:]=False  # notch top-right
yy,xx=np.mgrid[0:H,0:W]
covered=np.zeros((H,W),bool)
fam=np.full((H,W),-1); ring=np.full((H,W),-1); order=np.full((H,W),1e9)
t=0
padded=np.zeros((H+40,W),bool); padded[:H]=reg; padded[H:]=True  # base below counts as inside
edt=ndi.distance_transform_edt(np.pad(padded,((1,0),(1,1)),constant_values=False))[1:,1:-1]
def grow(cx,cy,f):
    global t
    d=np.hypot(xx-cx,yy-cy)
    rmax=edt[min(int(cy),H+39),min(int(cx),W-1)]
    r=LW
    while r<=rmax+LW:
        band=(d<r)&(d>=r-LW)&reg&~covered
        sel=band
        fam[sel]=f; ring[sel]=int(r/LW); order[sel]=t+ (np.arctan2(cy-yy[sel],xx[sel]-cx)+math.pi)/(2*math.pi)
        covered[sel]=True; t+=1; r+=LW
        if r>800: break
# base support line at bottom: cells at y=H-1 considered supported; first family from base midpoint
grow(W/2,H,0)
f=1
while (reg&~covered).sum()>30 and f<60:
    lab,n=ndi.label(reg&~covered)
    sizes=ndi.sum(np.ones_like(lab),lab,range(1,n+1)); k=int(np.argmax(sizes))+1
    blob=lab==k
    # center: covered pixel adjacent to blob, nearest to blob centroid
    edge=ndi.binary_dilation(blob,iterations=2)&covered
    cy0,cx0=ndi.center_of_mass(blob)
    ey,ex=np.nonzero(edge); i=np.argmin((ey-cy0)**2+(ex-cx0)**2)
    grow(ex[i],ey[i],f); f+=1
np.savez(os.path.join(OUT,'arcfill.npz'),fam=fam,ring=ring,order=order,reg=reg)
print('families',f,'uncovered',(reg&~covered).sum())
