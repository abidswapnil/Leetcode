class Solution:
    def passThePillow(self, n: int, time: int) -> int:
      i = 1
      dir = 1
      while time:
        if dir > 0: i += dir
        else: i -= 1
        
        if i >= n: dir = -1
        elif i == 1: dir = 1
        
        time -= 1

      return i  