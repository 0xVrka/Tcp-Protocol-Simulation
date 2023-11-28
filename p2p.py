import argparse
from serverdummy import ServerDummy
from clientdummy import ClientDummy
from lib.connection import Connection
from lib.messageInfo import MessageInfo
from lib.segment import Segment, synFlag, ackFLag
from lib.parse import parse, join


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    
    parser.add_argument("-sh","--host",default="127.0.0.1", help="Server host")
    parser.add_argument("-sp","--port",default=12345, help="Server port", type=int)
    args = parser.parse_args()
    print("Selamat datang di program p2p")
    ph=input("masukkan ip partner : ")
    pp=int(input("masukkan port partner : "))
    while True :
        print("kamu mau jadi server apa klien hari ini ? 1. server 2. klien 3. keluar")
        a = int(input("masukkan pilihan : "))
        while True :
            if(a == 1 or a == 2 or a == 3):
                break
            else :
                print("masukkan pilihan yang benar")
                a = input("masukkan pilihan : ")

        # server
        if(a == 1):
            f = input("masukkan path file yang mau dikirim : ")
            serv = ServerDummy(args.host,args.port, f)
            print("server menunggu koneksi dari klien")
            msg=serv.connection.listen()
            serv.three_way_handshake(msg.ip,msg.port)
            serv.send_file(msg.ip,msg.port)
            

        elif (a == 2) :
            f = input("masukkan path file yang mau diambil : ")
            client = ClientDummy(args.host,args.port, ph, pp, f)
            client.send_request()
            client.three_way_handshake()
            client.receive()
            print("file berhasil didownload")
            print("file tersimpan di folder client dengan nama file : "+ f)
        
        else :
            print("terima kasih sudah menggunakan program p2p")
            break
