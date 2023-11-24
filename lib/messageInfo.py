from .segment import Segment

class MessageInfo:
  def __init__(self, ip : str, port : int, segment : Segment):
    self.ip = ip
    self.port = port
    self.segment = segment
  
  def __str__(self):
    return f"{self.ip}:{self.port}:{self.segment}"
  
  def tuple(self):
    return (self.ip, self.port)