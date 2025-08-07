class Solution:
    def evenOddBit(self, n: int) -> List[int]:
      b, e, o = bin(n)[2:][::-1], 0, 0
      
      for i in range(len(b)):
        if b[i] == '1':
          if i % 2:
            o += 1
          else: e += 1
      
      return [e, o]