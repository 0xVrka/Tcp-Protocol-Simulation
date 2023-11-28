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
        self.p1move = None
        self.p2move = None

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

    def checkWinO(self) :
        if(len(self.Olist) >= 3) :
            if("1" in self.Olist and "2" in self.Olist and "3" in self.Olist) :
                return True
            elif("4" in self.Olist and "5" in self.Olist and "6" in self.Olist) :
                return True
            elif("7" in self.Olist and "8" in self.Olist and "9" in self.Olist) :
                return True
            elif("1" in self.Olist and "4" in self.Olist and "7" in self.Olist) :
                return True
            elif("2" in self.Olist and "5" in self.Olist and "8" in self.Olist) :
                return True
            elif("3" in self.Olist and "6" in self.Olist and "9" in self.Olist) :
                return True
            elif("1" in self.Olist and "5" in self.Olist and "9" in self.Olist) :
                return True
            elif("3" in self.Olist and "5" in self.Olist and "7" in self.Olist) :
                return True
            else :
                return False
        else :
            return False
        
    def checkWinX(self) :
        if(len(self.Xlist) >= 3) :
            if("1" in self.Xlist and "2" in self.Xlist and "3" in self.Xlist) :
                return True
            elif("4" in self.Xlist and "5" in self.Xlist and "6" in self.Xlist) :
                return True
            elif("7" in self.Xlist and "8" in self.Xlist and "9" in self.Xlist) :
                return True
            elif("1" in self.Xlist and "4" in self.Xlist and "7" in self.Xlist) :
                return True
            elif("2" in self.Xlist and "5" in self.Xlist and "8" in self.Xlist) :
                return True
            elif("3" in self.Xlist and "6" in self.Xlist and "9" in self.Xlist) :
                return True
            elif("1" in self.Xlist and "5" in self.Xlist and "9" in self.Xlist) :
                return True
            elif("3" in self.Xlist and "5" in self.Xlist and "7" in self.Xlist) :
                return True
            else :
                return False
        else :
            return False

    def game(self, player, turn) :
        # turn = turn % 2

        print("Olist :",self.Olist)
        print("Xlist :",self.Xlist)

        if(turn%2 == 0) :
            print("Player 1 Turn")
            msg = MessageInfo(player[0][0],player[0][1],Segment())
            msg.segment.set_map(self.Olist,self.Xlist)
            # if self.p2move != None :
            #     str1="player 2 last move: "+str(self.p2move)
            # else :
            #     str1="-"

            stri = ""
            for i in range(9):
                if(str(i+1) in self.Olist) :
                    stri += "O"
                elif(str(i+1) in self.Xlist) :
                    stri += "X"
                else :
                    stri += "_"

            msg.segment.set_payload(stri.encode())
            self.connection.send(msg)
            print("Waiting Player 1")
            msg = self.connection.listen()
            self.p1move=msg.segment.get_payload().decode()
            if(self.validateO(msg.segment.get_payload().decode())) :
                print("Player 1 move :", msg.segment.get_payload().decode())
                turn += 1

                if(self.checkWinO()) :
                    print("Player 1 Win")
                    msg = MessageInfo(player[0][0],player[0][1],Segment())
                    msg.segment.set_payload("Win".encode())
                    self.connection.send(msg)
                    
                    msg = MessageInfo(player[1][0],player[1][1],Segment())
                    msg.segment.set_payload("Lose".encode())
                    self.connection.send(msg)
                    # while True :
                    #     input("Press Enter to continue...")
                    #     break
                    return
                
                elif(len(self.Olist) + len(self.Xlist) == 9) :
                    print("Draw")
                    msg = MessageInfo(player[0][0],player[0][1],Segment())
                    msg.segment.set_payload("Draw".encode())
                    self.connection.send(msg)
                    
                    msg = MessageInfo(player[1][0],player[1][1],Segment())
                    msg.segment.set_payload("Draw".encode())
                    self.connection.send(msg)
                    return
                
                else :
                    self.game(player,turn)
                    
            else :
                print("Invalid Move")
                self.game(player,turn)
            
        else :
            print("Player 2 Turn")
            msg = MessageInfo(player[1][0],player[1][1],Segment())
            # msg.segment.set_map(self.Olist,self.Xlist)
            # str2="player 1 last move: "+str(self.p1move)

            stri = ""
            for i in range(9):
                if(str(i+1) in self.Olist) :
                    stri += "O"
                elif(str(i+1) in self.Xlist) :
                    stri += "X"
                else :
                    stri += "_"


            msg.segment.set_payload(stri.encode())
            self.connection.send(msg)
            print("Waiting Player 2")
            msg = self.connection.listen()
            self.p2move=msg.segment.get_payload().decode()
            if(self.validateX(msg.segment.get_payload().decode())) :
                print("Player 2 move :", msg.segment.get_payload().decode())
                turn += 1

                if(self.checkWinX()) :
                    print("Player 2 Win")
                    msg = MessageInfo(player[1][0],player[1][1],Segment())
                    msg.segment.set_payload("Win".encode())
                    self.connection.send(msg)
                    
                    msg = MessageInfo(player[0][0],player[0][1],Segment())
                    msg.segment.set_payload("Lose".encode())
                    self.connection.send(msg)
                    return
                
                elif(len(self.Olist) + len(self.Xlist) == 9) :
                    print("Draw")
                    msg = MessageInfo(player[1][0],player[1][1],Segment())
                    msg.segment.set_payload("Draw".encode())
                    self.connection.send(msg)
                    
                    msg = MessageInfo(player[0][0],player[0][1],Segment())
                    msg.segment.set_payload("Draw".encode())
                    self.connection.send(msg)
                    return
                
                else :
                    self.game(player,turn)

            else :
                print("Invalid Move")
                self.game(player,turn)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="TicTacToe Server")
    parser.add_argument("-sh","--host",default="127.0.0.1", help="Server host")
    parser.add_argument("-sp","--port",default=12345, help="Server port", type=int)
    args = parser.parse_args()
    serv = serverTicTacToe(args.host,args.port)
    player = serv.listenPlayer()
    # print(player)
    serv.game(player,0)