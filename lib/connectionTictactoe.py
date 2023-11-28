import socket
from .segment import Segment
from .messageInfoTictactoe import MessageInfo

class Connection:
    def __init__(self, ip : str, port : int):
        # Init UDP socket
        self.ip = ip
        self.port = port
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.socket.bind((self.ip, self.port))

    # # kirim request
    # def req(self) :
    #     self.socket.sendto()

    # # get request
    # def getreq(self) :


    # ini send_data
    def send(self, msg : MessageInfo):
        # Send single segment into destination
        # self.socket.sendto(MessageInfo.segment.get_bytes(), MessageInfo.tuple())
        # print("messageee")
        # print(msg)
        self.socket.sendto(msg.segment.get_bytes(), msg.tuple())

    # ini listen_single_segment
    def listen(self) -> MessageInfo:
        # Listen single UDP datagram within timeout and convert into segment
        msg, addr = self.socket.recvfrom(32768)
        segment = Segment()
        segment.set_from_bytes(msg)
        if not segment.valid_checksum():
            raise Exception("Invalid checksum.")
        msginf=MessageInfo(addr[0],addr[1],segment)
        return msginf
    
    def set_timeout(self, int):
        # Set timeout for socket
        self.socket.settimeout(int)

    def close_socket(self):
        # Release UDP socket
        self.socket.close()