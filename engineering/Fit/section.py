"""Straight test section. CadQuery 2.7. All sizes in mm. No shell ends or fillets."""
import cadquery as cq
import csv,itertools
from pathlib import Path
root=Path(__file__).resolve().parent
L,H,D,t=106,9,6,.6
def brick(x,l,h,d,z=0):
 return cq.Workplane('XY').box(l,h,d).translate((x+l/2,0,z)).val()
parts=[
 ('Front_mic_zone',1,5,4,2,'#d0a351'),
 ('Electronics_zone',8,31,7,3.8,'#108881'),
 ('Cell_reservation',41,38,7,4,'#4f7189'),
 ('Speaker_allowance',82,12,6,3,'#dd8457'),
 ('RF_keep_clear',97,8,7.8,4.8,'#9a92b4')]
assembly=cq.Assembly(name='Panto_E1_section')
shell=brick(0,L,H,D).cut(brick(-1,L+2,H-2*t,D-2*t))
solids=[shell]
assembly.add(shell,name='Straight_shell',color=cq.Color(.23,.30,.32,.22))
with (root/'Zones.csv').open('w',newline='') as f:
 w=csv.writer(f)
 w.writerow(['reservation only','start X','length X','height Y','depth Z','total height margin','total depth margin'])
 for name,x,l,h,d,color in parts:
  assert 0<=x<x+l<=L and h<=H-2*t and d<=D-2*t
  shape=brick(x,l,h,d)
  solids.append(shape)
  assembly.add(shape,name=name,color=cq.Color(color))
  w.writerow([name,x,l,h,d,round(H-2*t-h,3),round(D-2*t-d,3)])
def check(objects):
 assert len(objects)==6
 assert all(s.isValid() for s in objects)
 assert all(a.intersect(b).Volume()<1e-6 for a,b in itertools.combinations(objects,2))
check(solids)
path=str(root/'Arm_section.step')
assembly.export(path)
reloaded=cq.importers.importStep(path).solids().vals()
check(reloaded)
assert abs(sum(a.Volume() for a in solids)-sum(a.Volume() for a in reloaded))<1e-4
print('PASS | STEP imported with 6 valid solids, 15 non-overlapping solid pairs, volume preserved.')
print('Limit | Rectangular reservations only. No verification of assembly clearance, actual hardware or arm length.')
