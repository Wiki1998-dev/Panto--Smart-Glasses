"""Run with Python 3.8+. Edit the inputs in this file and rerun to refresh both CSVs."""
import csv
from pathlib import Path
root=Path(__file__).resolve().parent
# Scenario inputs, NOT measured performance or recommended circuit settings.
ENERGY_UNITS=2
MAH_EACH=80
VOLTS=3.7
USABLE=0.80
DISPLAY_EFF=0.80
PROJECTOR_MW_PER_EYE={'Mini III':30,'Mini II':60}
# BM83 DVT3 BAT_IN current proxies in mA, DS70005403D table 8-14.
# 'idle' is a sniff-mode proxy. 'call' is muted, not an active voice estimate.
RADIO_MA={'idle':0.8638432,'music':12.3218,'call':14.1004}
# name, minutes per hour, radio proxy, display active fraction, other loads at battery mW,
# added stereo output stage at battery mW. Other loads include MCU, power, sensors,
# external mics when needed, and unmodelled radio/codec activity.
MODES=[
 ('Connected idle',35,'idle',0,7,0),
 ('Captions',10,'idle',1,55,0),
 ('Music',10,'music',0,12,60),
 ('Voice + display',5,'call',1,65,35),
 ('Music + display stress',0,'music',1,55,150)]
assert sum(m[1] for m in MODES)==60 and 0<USABLE<=1 and 0<DISPLAY_EFF<=1
energy=ENERGY_UNITS*MAH_EACH*VOLTS*USABLE
assert energy>0
with (root/'Scenarios.csv').open('w',newline='') as f:
 w=csv.writer(f)
 w.writerow(['Engine','Exclusive mode','min per hour','radio proxy','radio mW','display duty','display input mW','other mW','added audio mW','total mW','usable mWh','hours if sustained','mWh per hour contribution'])
 for eng,mw in PROJECTOR_MW_PER_EYE.items():
  avg=0
  for name,minutes,radio,duty,other,sound in MODES:
   assert 0<=duty<=1 and min(minutes,other,sound)>=0
   bt=RADIO_MA[radio]*3.8
   display=2*mw*duty/DISPLAY_EFF
   total=bt+display+other+sound
   avg+=total*minutes/60
   w.writerow([eng,name,minutes,radio,round(bt,3),duty,round(display,3),other,sound,round(total,3),round(energy,3),round(energy/total,3),round(total*minutes/60,3)])
  w.writerow([eng,'Repeated hour',60,'','','','','','',round(avg,3),round(energy,3),round(energy/avg,3),round(avg,3)])
  print(eng,'mixed mW',round(avg,3),'mixed hours',round(energy/avg,3))
with (root/'Pixel_budget.csv').open('w',newline='') as f:
 w=csv.writer(f)
 w.writerow(['illustration only','width','height','bits per pixel','frames per second','bytes per eye tightly packed','two independent eyes Mbit/s before overhead'])
 for name,x,y,hz in [('Mini III',500,380,30),('Mini II',640,480,30),('Retained window',128,32,10)]:
  for b in [1,8,10]:
   bits=x*y*b
   w.writerow([name,x,y,b,hz,(bits+7)//8,round(bits*hz*2/1e6,6)])
