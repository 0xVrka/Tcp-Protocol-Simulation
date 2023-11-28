import argparse
from lib.connection import Connection
from lib.segment import Segment, synFlag, ackFLag, finFlag
from lib.messageInfo import MessageInfo
from lib.parse import parse, join

import socket

class ClientDummy:
    def __init__(self, host, port, sh, sp, path):
        self.host = host
        self.port = port
        self.serverPort = sp
        self.connection = Connection(self.host, self.port)
        self.path = path
        self.serverHost = sh


    def send_request(self):
        msg = MessageInfo(self.serverHost, self.serverPort, Segment())
        self.connection.send(msg)
        print("Sending Request")

    def three_way_handshake(self):
        while True :
            self.connection.set_timeout(5)
            try:
                # while True :
                msg = self.connection.listen()
                if msg.segment.get_flag().getFlag() == synFlag:
                    print("Received SYN")
                        # break
            except:
                return False
            
            print("Sending SYN-ACK")
            msg.segment.set_flag([True,True,False])
            self.connection.send(msg)
            self.connection.set_timeout(5)
            try:    
                while True :
                    msg = self.connection.listen()
                    if msg.segment.get_flag().getFlag() == ackFLag:
                        print("Received ACK")
                        return True
            except:
                return False
        

    # def three_way_handshake(self):
    #     segs = Segment()
    #     msg = MessageInfo('127.0.0.1', 12345, segs)
    #     print("Sending SYN")
    #     segs.set_flag([True,False,False])
    #     self.connection.set_timeout(99)
    #     self.connection.send(msg)

    #     print("Waiting for SYN-ACK")
    #     while True :
    #         msg = self.connection.listen()
    #         if msg.segment.get_flag().getFlag() == (synFlag | ackFLag):
    #             print("Received SYN-ACK")
    #             break
            
    #     print("Sending ACK")
    #     msg.segment.set_flag([False,True,False])
    #     self.connection.send(msg)

    # def three_way_handshake2(self):
    
    def receive(self):
        print("Receiving file")
        data = b''
        arr= []
        rn = 0
        sb = 0
        sm = 0
        while True:
            self.connection.set_timeout(5)
            try:
                msg = self.connection.listen()
            except:
                print("Timeout")
                continue
            if (msg.segment.valid_checksum()):
                # and msg.segment.get_header()['seqNumber'] == rn
                if (msg.segment.get_flag().getFlag() == finFlag):
                    final=join(arr)
                    print("Received FIN")
                    break
                
                if (msg.segment.get_header()['seqNumber'] < rn):
                    print("Duplicate packet")
                    stemp = Segment()
                    stemp.set_ack_number(msg.segment.get_header()['seqNumber'] + 1)
                    stemp.set_flag([False, True, False])
                    reply = MessageInfo(msg.ip, msg.port, stemp)
                    self.connection.send(reply)
                    continue

                if (msg.segment.get_header()['seqNumber'] > rn):
                    print("Out of order packet")
                    # stemp = Segment()
                    # stemp.set_ack_number(msg.segment.get_header()['seqNumber'] + 1)
                    # stemp.set_flag([False, True, False])
                    # reply = MessageInfo(msg.ip, msg.port, stemp)
                    # self.connection.send(reply)
                    continue
                #    python clientdummy.py 127.0.0.1 5432 127.0.0.1 12345 initest.pdf

                print(msg.segment.get_header()['seqNumber'])
                rn += 1
                arr.append(msg.segment.get_payload())
                stemp = Segment()
                stemp.set_ack_number(msg.segment.get_header()['seqNumber'] + 1)
                stemp.set_flag([False, True, False])
                reply = MessageInfo(msg.ip, msg.port, stemp)
                self.connection.send(reply)
                # print(f"Sending ACK {rn}")
                
            else:
                print("Invalid Checksum")

        if self.path == '':
            self.path = msg.segment.get_payload().decode()
        
        self.connection.close_socket()

        with open(self.path, "wb") as f:
            f.write(final)
        



if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument("-ch","--host",default="127.0.0.1", help="Client host")
    parser.add_argument("-cp","--port",default=54321, help="Client port", type=int)
    parser.add_argument("-sh","--server_host", default="127.0.0.1", help="Server host")
    parser.add_argument("-sp","--server_port", default=12345, help="Server port", type=int)
    parser.add_argument("-f","--path",default='', help="Output file path")
    args = parser.parse_args()
    main = ClientDummy(args.host, args.port, args.server_host, args.server_port, args.path)
    main.send_request()
    
    thw = main.three_way_handshake()
    while not thw :
        thw = main.three_way_handshake()
    main.receive()


# server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
# client_host = '127.0.0.1'
# client_port = 42069
# server_socket.bind((client_host, client_port))

# while True :
#     data, client_address = server_socket.recvfrom(1024)  # Buffer size is 1024 bytes
#     print(f"Received message from {client_address}: {data.decode()}")