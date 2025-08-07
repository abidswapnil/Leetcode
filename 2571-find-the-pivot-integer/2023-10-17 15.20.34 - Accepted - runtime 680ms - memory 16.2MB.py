class Solution:
    def pivotInteger(self, n: int) -> int:
      res = [n for n in range(1, n+1)]
      
      for i in range(len(res)):
        if sum(res[:i]) == sum(res[i+1:]):
          return res[i]
      return -1 