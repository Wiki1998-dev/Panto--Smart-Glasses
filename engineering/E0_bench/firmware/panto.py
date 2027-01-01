"""Camera-free E0. MicroPython BLE lab peripheral. No pin or power control.
One connected central, one outstanding message. Synthetic data only.
"""
SERVICE = "5c8d1020-3453-4c52-b813-a927a5210bc1"
INPUT =   "5c8d1021-3453-4c52-b813-a927a5210bc1"
STATUS =  "5c8d1022-3453-4c52-b813-a927a5210bc1"
NAME = b'Panto-E0'
ADV = b'\x02\x01\x06' + bytes((len(NAME)+1,9)) + NAME
TTL = 10000

class Mirror:
    def __init__(self):
        self.clear()
    def clear(self):
        self.left = self.right = b''
        self.born = None
        self.reply = b'EMPTY'
        return self.reply
    def accept(self, p, now):
        self.clear()
        if not (1 <= len(p) <= 19) or any(x < 32 or x > 126 for x in p) or not p.strip():
            self.reply = b'ERR'
        else:
            self.left = self.right = bytes(p)
            self.born = now
            self.reply = b"+" + self.left
        return self.reply
    def expire(self, now, diff):
        if self.born is not None and diff(now,self.born) >= TTL:
            self.clear()
            return True
        return False

class Peripheral:
    def __init__(self, bt, clock):
        self.clock=clock
        self.model=Mirror()
        self.conn=None
        self.ble=bt.BLE()
        self.ble.active(True)
        svc=(bt.UUID(SERVICE),((bt.UUID(INPUT),bt.FLAG_WRITE),(bt.UUID(STATUS),bt.FLAG_READ)))
        ((self.rx,self.tx),)=self.ble.gatts_register_services((svc,))
        self.ble.gatts_set_buffer(self.rx,128)
        self.ble.gatts_set_buffer(self.tx,32)
        self.ble.gatts_write(self.tx,b'EMPTY')
        self.ble.irq(self.irq)
        self.advertise()
    def advertise(self):
        self.ble.gap_advertise(150000,adv_data=ADV)
    def irq(self,event,data):
        if event==1:
            self.conn=data[0]
        elif event==2 and data[0]==self.conn:
            self.conn=None
            self.ble.gatts_write(self.rx,b'')
            self.ble.gatts_write(self.tx,self.model.clear())
            self.advertise()
        elif event==3 and data[0]==self.conn and data[1]==self.rx:
            raw=self.ble.gatts_read(self.rx)
            self.ble.gatts_write(self.rx,b'')
            self.ble.gatts_write(self.tx,self.model.accept(raw,self.clock.ticks_ms()))
    def tick(self):
        if self.model.expire(self.clock.ticks_ms(),self.clock.ticks_diff):
            self.ble.gatts_write(self.tx,self.model.reply)
    def stop(self):
        self.ble.irq(None)
        self.ble.gap_advertise(None)
        if self.conn is not None:
            self.ble.gap_disconnect(self.conn)
        self.ble.active(False)

def run():
    import bluetooth,time
    bench=Peripheral(bluetooth,time)
    last=None
    print("Panto-E0. Unsecured bench. Only send test text. Ctrl-C to stop.")
    try:
        while True:
            bench.tick()
            sample=(bench.model.left,bench.model.right)
            if sample!=last:
                print("L",sample[0],"R",sample[1])
                last=sample
            time.sleep_ms(40)
    finally:
        bench.stop()

if __name__=='__main__':
    run()
