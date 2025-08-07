class Solution:
    def distributeCandies(self, n: int, limit: int) -> int:
      ans = 0
      for i in range(n + 1):
        for j in range(n + 1):
          for k in range(n + 1):
            if i <= limit and j <= limit and k <= limit and i+j+k == n:
              ans += 1
      return ans