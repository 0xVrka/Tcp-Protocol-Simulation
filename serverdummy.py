import argparse
from lib.connection import Connection
from lib.messageInfo import MessageInfo
from lib.segment import Segment, synFlag, ackFLag
from lib.parse import parse, join
from multiprocessing import Process
import threading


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
    def __init__(self, host, port, path):
        self.path = path
        self.host = host
        self.port = port
        self.connection = Connection(self.host, self.port)
        self.connection.set_timeout(999999)
        self.file = open(self.path, "rb").read()

    def run(self):
        while True:
            message = input("Enter message: ")
            self.connection.send(message)
            print(self.connection.receive())
    
    def list_request(self):
        queue = []
        thw = False
        print("listening request")
        while True:
            try:
                self.connection.set_timeout(50)
                msg = self.connection.listen()
                # check if tuple already in queue
                if (msg.tuple() in queue):
                    print("tuple already in queue")
                    continue
                else: 
                    print("received request from : ", f"{msg.ip} : {msg.port}")
                    # print(msg.segment.get_bytes())
                    # print(msg.tuple())
                    queue.append(msg.tuple())
                    # add three way handshake
                    thw = self.three_way_handshake(msg.ip,msg.port)
                    while not thw:
                        thw = self.three_way_handshake(msg.ip,msg.port)
                    # break
                    while True:
                        print("listen more ? (y/n)")
                        x= input()
                        if x == 'n'or x == 'y':
                            break
                    if x == 'n':
                        return queue
                    print("listening request")
            except:
                print("Timeout")
                continue

    def three_way_handshake(self,host:str,port:int) :
        segs = Segment()
        msg = MessageInfo(host,port,segs)
        print("Sending SYN")
        segs.set_flag([True,False,False])
        self.connection.send(msg)
        
        self.connection.set_timeout(5)
        print("Waiting for SYN-ACK")
        try:
            while True :
                msg = self.connection.listen()
                if msg.segment.get_flag().getFlag() == (synFlag | ackFLag) and host == msg.ip and port == msg.port:
                    print("Received SYN-ACK")
                    break
        except:
            return False
        
        print("Sending ACK")
        msg.segment.set_flag([False,True,False])
        self.connection.send(msg)
        return True
    
    # def parse(segment):
    # def three_way_handshake(self):
    #     while True :
    #         msg = self.connection.listen()
    #         if msg.segment.get_flag().getFlag() == synFlag:
    #             print("Received SYN")
    #             break
        
        
    #     print("Sending SYN-ACK")
    #     msg.segment.set_flag([True,True,False])
    #     self.connection.send(msg)
        
    #     while True :
    #         msg = self.connection.listen()
    #         if msg.segment.get_flag().getFlag() == ackFLag:
    #             print("Received ACK")
    #             break
    
    def send_file (self,host:str,port:int):
        print("Sending file")
        n = 4
        sn = 0
        sb = 0
        sm = n - 1
        ack_number = 0
        ack_count = 1
        DATA_LIMIT = 32756

        # timeout = False
        array_of_data=parse(self.file)
        count = len(array_of_data)
        # count = -99
        end = False
        # print(count)
        file = open(self.path, "rb")
        while True:
            # try:
            if ack_number == count:
                for i in range(20):
                    
                    print("Sending FIN")
                    msg = MessageInfo(host,port,Segment())
                    msg.segment.set_payload(self.path.encode())
                    msg.segment.set_flag([False,False,True])
                    self.connection.send(msg)
                    print(msg.segment.get_payload())
                        # print exception
                break
                
                       
                
            
            while sb<=sn<=sm and not end and sn < count:
                # file.seek((sn) * 32756)
                # data_segmen = file.read(32756)
                data_segmen = array_of_data[sn]
                print(f"Sending segment {sn}")

                msg = MessageInfo(host,port,Segment())
                msg.segment.set_payload(data_segmen)
                msg.segment.set_seq_number(sn)
                self.connection.send(msg)
                sn+=1
            
                # if len(data_segmen) < 32756:
                #     # print("Masuk sini")
                #     count = sn
                #     end = True
                        # print(count)
            # except:
            #     print("Timeout")
            #     continue

            self.connection.set_timeout(0.5)

            try :
                msg = self.connection.listen()
                if (msg.segment.valid_checksum()):
                    if msg.segment.get_flag().getFlag() == ackFLag and host == msg.ip and port == msg.port:
                        print("Received ACK")
                        ack_number = msg.segment.get_header()['ackNumber']
                        
                        # if ack_number == ack_count:
                            # ack_count += 1
                        sb = ack_number
                        print(f"ack count : {ack_number}")
                        sm = sb + n - 1
                        # else:
                            # raise Exception("ack number not in order")
                else :
                    print("Checksum invalid")
                    
                
            except :
                sn = sb
                end = False
                print("Timeout")


    def send_file_seek (self,host:str,port:int):
        print("Sending file")
        n = 4
        sn = 0
        sb = 0
        sm = n - 1
        ack_number = 0
        # ack_count = 1
        # DATA_LIMIT = 32756
        # timeout = False
        # array_of_data=parse(self.file)
        # count = len(array_of_data)
        count = -99
        end = False
        file = open(self.path, "rb")
        while True:
            # try:
            if ack_number == count:
                # send fin
                for i in range(20):
                    print("Sending FIN")
                    msg = MessageInfo(host,port,Segment())
                    msg.segment.set_payload(self.path.encode())
                    msg.segment.set_flag([False,False,True])
                    self.connection.send(msg)
                    print(msg.segment.get_payload())
                        # print exception
                break
                        
            while sb<=sn<=sm and not end:
                file.seek((sn) * 32756)
                data_segmen = file.read(32756)
                # data_segmen = array_of_data[sn]
                print(f"Sending segment {sn}")

                msg = MessageInfo(host,port,Segment())
                msg.segment.set_payload(data_segmen)
                msg.segment.set_seq_number(sn)
                self.connection.send(msg)
                sn+=1
            
                if len(data_segmen) < 32756:
                    # print("Masuk sini")
                    count = sn
                    end = True
                        # print(count)
            # except:
            #     print("Timeout")
            #     continue

            self.connection.set_timeout(0.5)

            try :
                msg = self.connection.listen()
                if (msg.segment.valid_checksum()):
                    if msg.segment.get_flag().getFlag() == ackFLag and host == msg.ip and port == msg.port:
                        print("Received ACK")
                        ack_number = msg.segment.get_header()['ackNumber']
                        
                        # if ack_number == ack_count:
                            # ack_count += 1
                        sb = ack_number
                        print(f"ack count : {ack_number}")
                        sm = sb + n - 1
                        # else:
                            # raise Exception("ack number not in order")
                else :
                    print("Checksum invalid")
                    
                
            except :
                # file.seek((sn) * 32756)
                sn = sb
                end = False
                print("Timeout")

    def shake_and_send (self,host:str,port:int):
        twh = False
        while not twh :
            twh=self.three_way_handshake(host,port)
        self.send_file(host,port)






# serv = ServerDummy('127.0.0.1', 12345)
# serv.three_way_handshake()

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    
    parser.add_argument("-sh","--host",default="127.0.0.1", help="Server host")
    parser.add_argument("-sp","--port",default=12345, help="Server port", type=int)
    parser.add_argument("-f","--path", help="File path")
    args = parser.parse_args()
    serv = ServerDummy(args.host,args.port, args.path)
    while True :
        opt=input("parallel (y/n)?")
        if opt == 'n' or opt == 'y':
            break
        print("invalid input")
    if opt == 'y':
        # print(queue)
        queue = serv.list_request()
        while True :
            threads = []
            for i in queue:
                thread = threading.Thread(target=serv.send_file, args=(i[0], i[1]))
                threads.append(thread)
                thread.start()
                print("send file to", i)
            for thread in threads:
                thread.join()
            print("finish")
            break
    elif opt == 'n':
        queue = serv.list_request()
        while True :
            tuple = queue.pop(0)
            print("Sending file to", tuple)
            serv.send_file_seek(tuple[0],tuple[1])
            if(queue == []):
                print("finish")
                break
            print("Next send file")