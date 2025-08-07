class Solution:
    def climbStairs(self, n: int) -> int:
      base = [1, 2]
      for i in range(44):
        base.append(base[-1]+base[-2])
      return base[n-1] 
        