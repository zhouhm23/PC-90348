"""Replay the rigid operations at all triangulated material vertices and draw the stages."""
import json,numpy as np
from matplotlib import pyplot as plt
from matplotlib.collections import PolyCollection
from matplotlib.lines import Line2D
d=json.load(open('g02.json'))
m=d['final_material_map']
u,v=np.array(m['material_uv_m']).T
tri=np.array(m['triangles'])
a=.0523986407
b=.2103523923
h=.0001032295
r=np.deg2rad(7.1464633)
def replay(sign):
 p=np.c_[v,sign*(u-.105),v*0]
 states=[p.copy()]
 for op in d['operations'][1:]:
    ax=np.array(op['axis_world_direction'])
    o=np.array(op['axis_world_origin_m'])
    ang=np.deg2rad(op['delta_angle_deg'])
    half=op.get('selected_material_half',0)
    hit=(sign*(u-.105)*half>1e-10) if half else np.ones_like(u,bool)
    plane=op.get('selection_plane')
    if plane:hit&=(p@plane['normal']>plane['offset_m']+1e-10)
    q=p[hit]-o
    p[hit]=o+q*np.cos(ang)+np.cross(ax,q)*np.sin(ang)+np.outer(q@ax,ax)*(1-np.cos(ang))
    states.append(p.copy())
 return states
states=replay(-1)
error=np.max(abs(states[-1]-np.array(m['spatial_xyz_m'])))
print('maximum absolute coordinate difference in m',error)
assert error<1e-9
fig,axes=plt.subplots(2,3,figsize=(12.6,8.1))
blue='#145775'
red='#c84524'
def line(x,y,cut=False):
 ax.plot(x,y,color=red,lw=1.7,ls='-' if cut else '--',zorder=5)
def body(k,j=1):
 p=states[k]
 xy=p[:,[0,j]]
 ax.add_collection(PolyCollection(xy[tri],facecolor='#469cb2',alpha=.28,edgecolor='none'))
 from shapely.geometry import Polygon
 from shapely.ops import unary_union
 from shapely import set_precision
 shp=unary_union([set_precision(Polygon(z),1e-8) for z in xy[tri] if Polygon(z).area>1e-14])
 for g in getattr(shp,'geoms',[shp]):ax.plot(*g.exterior.xy,color=blue,lw=1.5)
def caption(title,note):
 ax.set_title(title,loc='left',fontweight='bold',color='#14394b',fontsize=12)
 ax.text(0,-.035,note,transform=ax.transAxes,fontsize=9.4,va='top',color='#233943')
 ax.set_xlim(-.012,.31 if ix==0 else .236)
 ax.set_ylim(-.117,.117)
 ax.axis('off')
 ax.set_aspect('equal',adjustable='box')
for ix,ax in enumerate(axes.flat):
 if ix==0:
    body(0)
    ax.plot([b,.297,.297,b],[-.105,-.105,.105,.105],color='#8b9196')
    line([b,b],[-.105,.105],True)
    line([0,b],[0,0])
    ax.text(.252,0,'Discard',ha='center',fontsize=9,color=red)
    caption('1   Cut and precrease','Keep 210.3524 mm from the nose edge.\nCrease lengthwise, then open flat.')
 if ix==1:
    body(2)
    for s in [-1,1]:line([0,.105],[0,s*.105])
    caption('2   First corner pair','Bring both leading corners to the centre.\nFold on the two 45° diagonals.')
 if ix==2:
    body(4)
    line([a,a],[-a,a])
    caption('3   Turn the nose back','At 52.3986 mm fold all nose layers\ntoward the tail by 180°.')
 if ix==3:
    body(5)
    for s in [-1,1]:line([a,a+.105],[0,s*.105])
    caption('4   Second corner pair','From the new nose midpoint, fold all\noutside layers of each half inward.')
 if ix==4:
    body(7)
    line([a,b],[0,0])
    caption('5   Close along the spine','Fold the original right half underneath.\nStand the packet with the spine below.')
 if ix==5:
    body(9,2)
    line([a,b],[h,h+(b-a)*np.tan(r)])
    caption('6   Open the wings','Side view. Leave the narrow keel intact.\nOpen each side by 89.765°.')
    ax.set_ylim(-.058,.176)
fig.subplots_adjust(top=.86,bottom=.14,wspace=.19,hspace=.46,left=.04,right=.98)
fig.text(.04,.945,'Gull G02   /   V-Wing setting 01',fontsize=20,color='#14394b',fontweight='bold')
fig.text(.04,.902,'Nose at left throughout. Solid red marks the cut. Dashed red marks the next crease. Darker areas show overlapping layers.',fontsize=10.5)
fig.text(.04,.032,'Panel 6 shows the stacked halves before opening. The root line starts 0.10323 mm above the spine and rises at 7.1464633° toward the tail.',fontsize=10)
fig.savefig('folds.png',dpi=155)

