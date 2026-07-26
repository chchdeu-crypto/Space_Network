from space_network_lib import *
import time
class Satellite(SpaceEntity):
    def __init__(self, name, distance_from_earth):
        super().__init__(name, distance_from_earth)

    def receive_signal(self, packet):
        if isinstance(packet,RelayPacket):
            inner_packet = packet.data
            print(f"Unwrapping and forwarding to {inner_packet.receiver}")
            attempt_transmission(inner_packet) 
        else:
            print(f"Final destination reached: {packet.data}")
class BrokenConnectionError(CommsError):
    pass

def attempt_transmission(packet):
    try:
        sended=False
        while sended==False:
            try:
                network.send(packet)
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

class Earth(SpaceEntity):
    def __init__(self, name, distance_from_earth):
        super().__init__(name, distance_from_earth)
    def receive_signal(self, packet):
        pass
    
class RelayPacket(Packet):
    def __init__(self, packet_to_relay, sender, proxy):
        super().__init__(packet_to_relay,sender,proxy)
    def __repr__(self):
        return f"RelayPacket(Relaying [{self.data}] to {self.receiver} from {self.sender})"

network=SpaceNetwork(level=3)
sat1=Satellite("sat1",100)
sat2=Satellite("sat2",200)
earth=Earth("Earth",0)
p_finel=Packet("hello from Earth",earth,sat2)
p_earth_to_sat1=RelayPacket(p_finel,earth,sat1)
attempt_transmission(p_earth_to_sat1)   
        