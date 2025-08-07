class Solution:
    def countSymmetricIntegers(self, low: int, high: int) -> int:
      c = 0
      for i in range(low, high+1):
        s = str(i)
        l = len(s)
        if not l%2:
          a = l//2
          st, ed = [int(x) for x in list(s[:a])], [int(x) for x in list(s[a:])]
          if sum(st) == sum(ed):
            c += 1
            
      return c