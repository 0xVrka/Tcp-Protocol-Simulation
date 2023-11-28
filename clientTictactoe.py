import argparse
from lib.connectionTictactoe import Connection
from lib.segment import Segment, synFlag, ackFLag, finFlag
from lib.messageInfoTictactoe import MessageInfo
from lib.parse import parse, join
import socket

class clientTictactoe :
    def __init__(self, host, port, sh, sp) :
        self.host = host
        self.port = port
        self.serverHost = sh
        self.serverPort = sp
        self.connection = Connection(self.host,self.port)
        self.list = []
        self.opponentList = []

    def requestJoin(self) :
        msg = MessageInfo(self.serverHost, self.serverPort, Segment())
        self.connection.send(msg)
        print("Request to join")

    def playGame(self) :

        while True :
            print("Waiting for your turn")
            msg = self.connection.listen()
            if(msg.segment.get_payload().decode() == "Win" or msg.segment.get_payload().decode() == "Lose") :
                print("You", msg.segment.get_payload().decode())
                return
            if(msg.segment.get_payload().decode() == "Draw") :
                print("Draw")
                return
            else:
                print("Your turn")
                print("Map :")
                for i in range(9) :
                    if(msg.segment.get_payload().decode()[i] == "O") :
                        print("O", end="")
                    elif(msg.segment.get_payload().decode()[i] == "X") :
                        print("X", end="")
                    else :
                        print("_", end="")
                    if(i%3 == 2) :
                        print()
            # print(msg.segment.get_payload().decode())
            # print("list and opponent list")

            # if(msg.segment.get_payload().decode() != self.opponentList) :
            #     self.opponentList = msg.segment.get_payload().decode()[0]
            
            # else :
            #     self.list.pop(len(self.list)-1)
            
            # print("Map :")
            # for i in range(9) :
            #     if(msg.segment.get_payload().decode() == "O") :
            #         if(i+1 in self.list) :
            #             print("X", end="")
            #         elif(i+1 in self.list) :
            #             print("O", end="")
            #         else :
            #             print("_", end="")
            #     else :
            #         if(i+1 in self.list) :
            #             print("O", end="")
            #         elif(i+1 in self.list) :
            #             print("X", end="")
            #         else :
            #             print("_", end="")
                
            #     if(i%3 == 2) :
            #         print()

                
            print("Input your move (1-9) :", end="")
            # move = input()
            while True:
                try:
                    move = int(input())
                    if move < 1 or move > 9:
                        raise ValueError
                    break
                except ValueError:
                    print("Invalid input, please input number between 1-9")
            msg = MessageInfo(self.serverHost, self.serverPort, Segment())
            # encode move first become bit
            move=str(move)
            msg.segment.set_payload(move.encode())
            self.connection.send(msg)
            # self.list.append(move)

            



if __name__ == '__main__' :
    parser = argparse.ArgumentParser(description="TicTacToe Client")
    parser.add_argument("-ch","--host",default="127.0.0.1", help="Client host")
    parser.add_argument("-cp","--port",default=54321, help="Client port", type=int)
    parser.add_argument("-sh","--server_host", default="127.0.0.1", help="Server host")
    parser.add_argument("-sp","--server_port", default=12345, help="Server port", type=int)
    args = parser.parse_args()
    cli = clientTictactoe(args.host,args.port,args.server_host,args.server_port)
    cli.requestJoin()
    cli.playGame()