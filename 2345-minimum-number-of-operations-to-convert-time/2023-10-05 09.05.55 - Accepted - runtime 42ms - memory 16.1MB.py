class Solution:
    def convertTime(self, current: str, correct: str) -> int:
      cu, co = [int(c) for c in current.split(':')], [int(c) for c in correct.split(':')]
      hd, md, res = abs(co[0] - cu[0]), co[1] - cu[1], 0
      
      diff = abs(hd*60 + md if hd > 0 else hd*60 - md)
      
      for i in [60, 15, 5, 1]:
        if diff >= i:
          res += diff // i
          diff = diff % i
        
      return res