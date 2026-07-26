from space_network_lib import *
import time
class Satellite(SpaceEntity):
    def __init__(self, name, distance_from_earth):
        super().__init__(name, distance_from_earth)

    def receive_signal(self, packet):
        print(f"[{self.name}] Received: {packet}")
class BrokenConnectionError(CommsError):
    pass

def attempt_transmission(packet):
    try:
        sended=False
        while sended==False:
            try:
                network.send(packet)
                print("worked")
                sended=True
            except TemporalInterferenceError:
                print("waiting Interference.." )
                time.sleep(2)
            except DataCorruptedError:
                print("data retraying, corruped..")
            except LinkTerminatedError:
                raise BrokenConnectionError ("link lost")
            except OutOfRangeError:
                raise BrokenConnectionError ("Target out of range.")
    except BrokenConnectionError:
        print("Transmission failed")

network=SpaceNetwork(level=3)
sat1=Satellite("sat1",100)
sat2=Satellite("sat2",200)
packet1=Packet("first message",sat1,sat2)
attempt_transmission(packet1)   
        