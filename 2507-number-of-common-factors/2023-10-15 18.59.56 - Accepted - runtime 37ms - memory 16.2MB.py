class Solution:
    def commonFactors(self, a: int, b: int) -> int:
      mx, c = max(a,b), 0
      
      for i in range(1, mx+1):
        if not a%i and not b%i:
          c +=1
      
      return c 