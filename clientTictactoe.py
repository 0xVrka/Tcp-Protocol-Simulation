import argparse
from lib.connectionTictactoe import Connection
from lib.segment import Segment, synFlag, ackFLag, finFlag
from lib.messageInfoTictactoe import MessageInfo
from lib.parse import parse, join
import socket

class clientTictactoe :
    def __init__(self, host, port, sp) :
        self.host = host
        self.port = port
        self.serverPort = sp
        self.connection = Connection(self.host,self.port)

    def requestJoin(self) :
        msg = MessageInfo(self.host, self.serverPort, Segment())
        self.connection.send(msg)
        print("Request to join")

    def playGame(self) :
        while True :
            print("Waiting for your turn")
            msg = self.connection.listen()
            # Olist, Xlist = msg.segment.get_map()
            # print("Map :")
            # for i in range(9) :
            #     if i+1 in Olist :
            #         print("O",end=" ")
            #     elif i+1 in Xlist :
            #         print("X",end=" ")
            #     else :
            #         print("_",end=" ")
            #     if i%3 == 2 :
            #         print()
                
            print("Input your move (1-9) :", end="")
            move = input()
            msg = MessageInfo(self.host, self.serverPort, Segment())
            msg.segment.set_move(move)
            self.connection.send(msg)

            



if __name__ == '__main__' :
    parser = argparse.ArgumentParser(description="TicTacToe Client")
    parser.add_argument("port", help="Client port", type=int)
    parser.add_argument("serverPort", help="Server port", type=int)
    args = parser.parse_args()
    cli = clientTictactoe('127.0.0.1',args.port,args.serverPort)
    cli.requestJoin()
    cli.playGame()