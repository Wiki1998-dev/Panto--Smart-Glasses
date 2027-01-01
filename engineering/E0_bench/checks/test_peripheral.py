"""No radio or device required."""
import unittest,sys,os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'firmware'))
import panto as p
class Stub:
    FLAG_READ=2
    FLAG_WRITE=8
    def __init__(self):
        self.ms=0
        self.values={}
        self.adverts=0
    def BLE(self):return self
    def UUID(self,v):return v
    def active(self,v):self.enabled=v
    def irq(self,f):self.callback=f
    def gap_advertise(self,us,adv_data=None):
        if us is not None:self.adverts+=1
    def gap_disconnect(self,c):self.closed=c
    def gatts_set_buffer(self,h,n):pass
    def gatts_register_services(self,s):
        self.services=s
        return ((11,12),)
    def gatts_write(self,h,v):self.values[h]=v
    def gatts_read(self,h):return self.values[h]
    def ticks_ms(self):return self.ms
    def ticks_diff(self,a,b):return (a-b+32768)%65536-32768
class Lab(unittest.TestCase):
    def setUp(self):
        self.b=Stub()
        self.d=p.Peripheral(self.b,self.b)
        self.b.callback(1,(7,0,b''))
    def send(self,msg):
        self.b.values[11]=msg
        self.b.callback(3,(7,11))
        return self.b.values[12]
    def test_setup(self):
        self.assertEqual(self.b.services[0],(p.SERVICE,((p.INPUT,8),(p.STATUS,2))))
        self.assertEqual(self.b.values[12],b'EMPTY')
        self.assertEqual(p.ADV,b'\x02\x01\x06\x09\x09Panto-E0')
    def test_both(self):
        for m in (b'A',b'HELLO PANTO',b'1234567890123456789'):
            self.assertEqual(self.send(m),b'+'+m)
            self.assertEqual((self.d.model.left,self.d.model.right),(m,m))
            self.assertEqual(self.b.values[11],b'')
    def test_reject(self):
        for m in (b'',b' '*5,b'X'*20,b'bad\n',b'\xff'):
            self.send(b'old')
            self.assertEqual(self.send(m),b'ERR')
            self.assertEqual(self.d.model.left+self.d.model.right,b'')
    def test_timeout_and_wrap(self):
        self.b.ms=64000
        self.send(b'TEST')
        self.b.ms=8463
        self.d.tick()
        self.assertEqual(self.b.values[12],b'+TEST')
        self.b.ms+=1
        self.d.tick()
        self.assertEqual(self.b.values[12],b'EMPTY')
    def test_reconnect(self):
        self.send(b'Hi')
        self.b.callback(2,(7,0,b''))
        self.assertEqual(self.b.values[12],b'EMPTY')
        self.assertEqual(self.b.adverts,2)
        self.b.callback(1,(8,0,b''))
        self.assertEqual(self.send(b'wrong'),b'EMPTY')
        self.b.values[11]=b'new'
        self.b.callback(3,(8,11))
        self.assertEqual(self.b.values[12],b'+new')
        self.d.stop()
        self.assertFalse(self.b.enabled)
if __name__=='__main__':unittest.main(verbosity=2)
