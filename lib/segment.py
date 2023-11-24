import struct

synFlag = 0b00000010
ackFLag = 0b00001000
finFlag = 0b00000001
defFlag = 0b00000000


class SegmentFlag :
    def __init__(self, flag : bytes):
        
        self.syn = flag & synFlag
        self.ack = flag & ackFLag
        self.fin = flag & finFlag

    def getFlag(self) -> bytes :

        retflag = defFlag
        if self.syn :
            retflag = retflag | synFlag
        if self.ack :
            retflag = retflag | ackFLag
        if self.fin :
            retflag = retflag | finFlag
        return retflag


class Segment:
    # -- Internal Function --
    def __init__(self):
        # Initalize segment
        self.header = {}
        self.header['seqNumber'] = 0
        self.header['ackNumber'] = 0
        self.header['checksum'] = 0
        self.header['flag'] = defFlag
        self.payload = b""

    def __str__(self):
        output = ""
        output += f"{'Sequence number':24} | {self.header['seqNumber']}\n"
        output += f"{'Acknowledgement number':24} | {self.header['ackNumber']}\n"
        output += f"{'Checksum':24} | {self.header['checksum']}\n"
        output += f"{'Flag':24} | {self.header['flag']}\n"
        output += f"{'Payload':24} | {self.payload}\n"
        return output

    # def calculate_checksum(data_bytes):
    #     # CRC-32 parameters (CRC-32 algorithm using polynomial 0x04C11DB7)
    #     crc_table = [0] * 256
    #     polynomial = 0x04C11DB7  # Polynomial for CRC-32

    #     for i in range(256):
    #         crc = i << 24
    #         for _ in range(8):
    #             if crc & 0x80000000:
    #                 crc = (crc << 1) ^ polynomial
    #             else:
    #                 crc <<= 1
    #         crc_table[i] = crc & 0xFFFFFFFF

    #     crc = 0xFFFFFFFF  # Initial value of the CRC register

    #     for byte in data_bytes:
    #         crc = ((crc << 8) & 0xFFFFFFFF) ^ crc_table[((crc >> 24) ^ byte) & 0xFF]

    #     return crc & 0xFFFFFFFF  # Final CRC-32 value (32 bits)

    def calculate_checksum(self) -> int:
        # Calculate checksum here, return checksum result
        sum = 0
        data_bytes = self.get_bytes_no_checksum()

        if (len(data_bytes) % 2 != 0):
            data_bytes = b'\x00' + data_bytes
            
        for i in range(0, len(data_bytes), 2):
            sum += int.from_bytes(data_bytes[i:i+2], byteorder='big')

        # print("check sum atas", sum)

        while sum >> 16:
            sum = (sum & 0xffff) + (sum >> 16)
            # print("check sum bawah", sum)
        return ~sum & 0xffff
    
    def update_checksum(self):
        # Update checksum value
        self.header['checksum'] = self.calculate_checksum()
        

    # -- Setter --
    def set_header(self, header : dict):
        # Set header from dictionary
        self.header = header
        self.update_checksum()

    def set_payload(self, payload : bytes):
        # Set payload from bytes
        self.payload = payload
        self.update_checksum()
    
    def set_seq_number(self, seq_number : int):
        # Set sequence number
        self.header['seqNumber'] = seq_number
        self.update_checksum()
    
    def set_ack_number(self, ack_number : int):
        # Set acknowledgement number
        self.header['ackNumber'] = ack_number
        self.update_checksum()

    def set_flag(self, flag_list : list):
        # Set flag from list of flag (SYN, ACK, FIN)
        initial_flag = defFlag
        if flag_list[0]:
            initial_flag |= synFlag
        if flag_list[1]:
            initial_flag |= ackFLag
        if flag_list[2]:
            initial_flag |= finFlag
        self.header['flag'] = initial_flag
        self.update_checksum()
    

    # -- Getter --
    def get_flag(self) -> SegmentFlag:
        # return flag in segmentflag
        return SegmentFlag(self.header['flag'])

    def get_header(self) -> dict:
        # Return header in dictionary form
        return self.header

    def get_payload(self) -> bytes:
        # Return payload in bytes
        return self.payload

    def set_from_bytes(self, src : bytes):
        # From pure bytes, unpack() and set into python variable
        # 44112: iibbh
        header_bytes = src[:12]
        header_tup = struct.unpack('iibbh', header_bytes)
        header = {
            'seqNumber': header_tup[0],
            'ackNumber': header_tup[1],
            'flag': header_tup[2],
            'checksum': header_tup[4]
        }
        self.header = header
        self.payload = src[12:]
        self.update_checksum()

    def get_bytes(self) -> bytes:
        # Convert this object to pure bytes
        header_bytes = struct.pack('iibbH', self.header['seqNumber'], self.header['ackNumber'], self.header['flag'], defFlag, self.header['checksum'])
        return header_bytes + self.payload

    def get_bytes_no_checksum(self) -> bytes:
        # Get bytes without checksum
        header_bytes = struct.pack('iibb', self.header['seqNumber'], self.header['ackNumber'], self.header['flag'], defFlag)
        return header_bytes + self.payload

    # -- Checksum --
    def valid_checksum(self) -> bool:
        # Use __calculate_checksum() and check integrity of this object
        return self.calculate_checksum() == self.header['checksum']


