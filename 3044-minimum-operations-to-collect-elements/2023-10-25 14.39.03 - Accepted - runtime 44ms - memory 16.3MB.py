class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
      cnt = 0
      res = [j for j in range(1, k+1)]
      while len(res) > 0:
        s = nums.pop()
        if s in res:
          res.remove(s)
        cnt += 1
        
      return cnt