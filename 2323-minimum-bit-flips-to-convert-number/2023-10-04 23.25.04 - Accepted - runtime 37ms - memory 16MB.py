class Solution:
    def minBitFlips(self, start: int, goal: int) -> int:
      _start, _goal, c = bin(start)[2:], bin(goal)[2:], 0
      ld = len(_start) - len(_goal)
      if ld > 0: _goal = '0'*abs(ld) + _goal
      else: _start = '0'*abs(ld) + _start
      
      for i, j in zip(list(_start), list(_goal)):
        if i != j:
          c += 1
      
      return c