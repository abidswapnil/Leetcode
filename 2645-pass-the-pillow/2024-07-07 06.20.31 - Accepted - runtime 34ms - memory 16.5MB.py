class Solution:
    def passThePillow(self, n: int, time: int) -> int:
      i = 1
      dir = 1
      while time:
        i += dir
        
        if i >= n: dir = -1
        elif i == 1: dir = 1
        
        time -= 1

      return i  