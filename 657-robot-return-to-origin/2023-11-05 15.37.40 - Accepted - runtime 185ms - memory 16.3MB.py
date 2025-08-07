class Solution:
    def judgeCircle(self, moves: str) -> bool:
      stack = []
      d = {"R": "L", "L": "R", "U": "D", "D": "U"}
      for m in moves:
        if d[m] in stack:
          stack.remove(d[m])
        else:
          stack.append(m)
          
      return not stack
        