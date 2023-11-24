import argparse
from lib.connection import Connection
from lib.messageInfo import MessageInfo
from lib.segment import Segment, synFlag, ackFLag
from lib.parse import parse, join


# conn = Connection('127.0.0.1', 6942)
# messages = b'angger ganteng'

# segment = Segment()
# segment.header['seqNumber'] = 1
# segment.header['ackNumber'] = 2
# segment.header['flag'] = synFlag
# segment.payload = messages
# segment.update_checksum()
# print(segment.calculate_checksum())
# if segment.valid_checksum():
#     print("Checksum valid")
# else:
#     print("Checksum invalid")
# print(segment.get_bytes_no_checksum().hex())
# print(segment.get_bytes().hex())

# message = MessageInfo('127.0.0.1', 42069, segment)
# conn.send(message)

class ServerDummy:
    def __init__(self, host, port,path):
        self.path = path
        self.host = host
        self.port = port
        self.connection = Connection(self.host, self.port)
        self.connection.set_timeout(99)
        self.file = open(self.path, "rb").read()

    def run(self):
        while True:
            message = input("Enter message: ")
            self.connection.send(message)
            print(self.connection.receive())

    def three_way_handshake(self):
        while True :
            msg = self.connection.listen()
            if msg.segment.get_flag().getFlag() == synFlag:
                print("Received SYN")
                break
        
        
        print("Sending SYN-ACK")
        msg.segment.set_flag([True,True,False])
        self.connection.send(msg)
        
        while True :
            msg = self.connection.listen()
            if msg.segment.get_flag().getFlag() == ackFLag:
                print("Received ACK")
                break
    
    def send_file (self,host:str,port:int):
        print("Sending file")
        n = 4
        sn = 0
        sb = 0
        sm = n - 1

        timeout = False
        array_of_data=parse(self.file)
        count = len(array_of_data)

        while True:

            if sn == count:
                # send fin
                print("Sending FIN")
                msg = MessageInfo(host,port,Segment())
                msg.segment.set_flag([False,False,True])
                self.connection.send(msg)
                break

            while (sb<=sn<=sm and sn<count) or timeout:
                print(f"Sending segment {sn}")
                msg = MessageInfo(host,port,Segment())
                msg.segment.set_payload(array_of_data[sn])
                msg.segment.set_seq_number(sn)
                self.connection.send(msg)
                sn+=1
            
            self.connection.set_timeout(1)
            try :
                msg = self.connection.listen()
                if msg.segment.get_flag().getFlag() == ackFLag:
                    print("Received ACK")
                    ack_number = msg.segment.get_header()['ackNumber']
                    sb = ack_number
                    sm = sb + n - 1
                
            except :
                print("Timeout")





# serv = ServerDummy('127.0.0.1', 12345)
# serv.three_way_handshake()

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument("port", help="Server port", type=int)
    parser.add_argument("path", help="File path")
    args = parser.parse_args()
    serv = ServerDummy('127.0.0.1',args.port, args.path)
    serv.three_way_handshake()
    serv.send_file('127.0.0.1',54321)
