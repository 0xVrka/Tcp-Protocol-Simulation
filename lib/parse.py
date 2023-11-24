DATA_LIMIT = 2**15 - 12

def parse(data: bytes) -> list:
  arr = []
  while len(data) > 0:
    if len(data) > DATA_LIMIT:
      arr.append(data[:DATA_LIMIT])
      data = data[DATA_LIMIT:]
    else:
      arr.append(data)
      data = b''
  return arr

def join(data: list) -> bytes:
  return b''.join(data)