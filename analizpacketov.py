import socket
import os
#yzel for sniffer
HOST='192.168.39.139'

def main():
    #create a raw socket and bind it to a public interface
    if os.name=='nt':
        socket_protocol=socket.IPPROTO_IP
    else:
        socket_protocol=socket.IPPROTO_ICMP

        sniffer=socket.socket(socket.AF_INET, socket.SOCK_RAW, socket_protocol)
        sniffer.bind((HOST, 0))
        #configure it to capture the ip header
        sniffer.setsockopt(socket.SPPROTO_IP, socket.IP_HDRINCL, 1)

        if os.name=='nt':
            sniffer.ioctl(socket.SIO_RCVALL, socket.RCVALL_ON)

        #readind one pac
        print(sniffer.recvfrom(65565))

        #if we are working on windows, tern on  non-selective mode
        if os.name=='nt':
            sniffer.ioctl(socket.SIO_RCVALL, socket.SIO_RCVALL_OFF)
if __name__=='__main__':
    main()

from ctypes import*
import socket
import struct

class IP(Structure):
    _fields_=[
        ("ihl", c_ubyte, 4),
        ("version", c_ubyte, 4),
        ("tos", c_ubyte, 8)
        ("len", c_ushort, 16)
        ("id", c_ushort, 16)
        ("offset", c_ushort, 16)
        ("ttl", c_ubyte,  8)
        ("protocol_num", c_ubyte, 8)
        ("sum", c_ushort, 16)
        ("src", c_uint32, 32)
        ("dst", c_uint32, 32)
    ]
def__new__(cls, socket_buffer=None):
return cls.from_buffer_copy(socket_buffer)
def__init__(self,socket_buffer=None):
#human readable IP addresses
self.scr_address=socket.inet_ntoa(struct.pack("<L",self.src))
self.dst_address=socket.inet_ntoa(struct.pack("<L"),self.dst)