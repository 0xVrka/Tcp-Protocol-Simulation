# Tubes 1 : Batu TCP
Tugas Besar 1 IF3130 Jaringan Komputer Implementasi protokol TCP-like Go-Back-N



## Authors

- [Angger Ilham Amanullah](https://www.github.com/ilhamanullah) 13521001
- [Raditya Naufal Abiyyu](https://github.com/Raditss/) 13521022

- [Muhammad Haidar Akita Tresnadi](https://github.com/Darmodar) 13521025




## How To Install
1. Clone this repository
2. Make sure to have all the dependencies installed

## How To Run
- On mac/linux
  - server
  
  ``` python3 server.py -sh <server ip> -sp <server port> -f <path to file>```
  - client

  ``` python3 client.py -ch <client ip> -cp <client port> -sh <server ip> -sp <server port> -f <path to new file>```
- On mac/linux
  - server
  
  ``` python server.py -sh <server ip> -sp <server port> -f <path to file>```
  - client

  ``` python client.py -ch <client ip> -cp <client port> -sh <server ip> -sp <server port> -f <path to new file>```


## How to play Tic Tac Toe
- On mac/linux
  - server
  
  ``` python3 serverTictactoe.py -sh <server ip> -sp <server port>```
  - client

  ``` python3 clientTictactoe.py -ch <client ip> -cp <client port> -sh <server ip> -sp <server port>```

- On windows
  - server
  
  ``` python serverTictactoe.py -sh <server ip> -sp <server port>```
  - client

  ``` python clientTictactoe.py -ch <client ip> -cp <client port> -sh <server ip> -sp <server port>```


## Bonus
- [x] seek function
- [x] sending metadata
- [x] peer to peer implementation
- [x] parralelization
- [ ] ECC
- [X] Different end device
- [X] Tic Tac Toe game