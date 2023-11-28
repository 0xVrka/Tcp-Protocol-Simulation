import argparse
from lib.connection import Connection
from lib.segment import Segment, synFlag, ackFLag, finFlag
from lib.messageInfoTictactoe import MessageInfo
from lib.parse import parse



class serverTicTacToe :
    def __init__(self,host,port) :
        self.host = host
        self.port = port
        self.connection = Connection(self.host,self.port)
        self.connection.set_timeout(99)
        self.Olist = []
        self.Xlist = []

    def listenPlayer(self) :
        arr = []
        print("Waiting Player (0/2)")
        while True :
            msg = self.connection.listen()
            print("Player 1 :", f" {msg.ip} : {msg.port}")
            arr.append(msg.tuple())
            break
        print("Waiting Player (1/2)")
        while True :
            msg = self.connection.listen()
            print("Player 2 :", f"{msg.ip} : {msg.port}")
            arr.append(msg.tuple())
            break
        return arr
    
    def validateO(self,move) :
        if(move in self.Olist or move in self.Xlist or int(move) < 1 or int(move) > 9) :
            return False
        else :
            self.Olist.append(move)
            return True
        
    def validateX(self,move) :
        if(move in self.Olist or move in self.Xlist or int(move) < 1 or int(move) > 9) :
            return False
        else :
            self.Xlist.append(move)
            return True

    def game(self, player, turn) :
        turn = turn % 2
        if(turn == 0) :
            print("Player 1 Turn")
            msg = MessageInfo(player[0][0],player[0][1],Segment())
            msg.segment.set_map(self.Olist,self.Xlist)
            self.connection.send(msg)
            print("Waiting Player 1")
            msg = self.connection.listen()
            if(self.validateO(msg.segment.get_move())) :
                print("Player 1 move :", msg.segment.get_move())
                turn += 1
                self.game(player,turn)
            else :
                print("Invalid Move")
                self.game(player,turn)
            
        else :
            print("Player 2 Turn")
            msg = MessageInfo(player[1][0],player[1][1],Segment())
            msg.set_map(self.Olist,self.Xlist)
            self.connection.send(msg)
            print("Waiting Player 2")
            msg = self.connection.listen()
            if(self.validateX(msg.segment.get_move())) :
                print("Player 2 move :", msg.segment.get_move())
                turn += 1
                self.game(player,turn)
            else :
                print("Invalid Move")
                self.game(player,turn)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="TicTacToe Server")
    parser.add_argument("port", help="Server port", type=int)
    args = parser.parse_args()
    serv = serverTicTacToe('127.0.0.1',args.port)
    player = serv.listenPlayer()
    # print(player)
    serv.game(player,0)