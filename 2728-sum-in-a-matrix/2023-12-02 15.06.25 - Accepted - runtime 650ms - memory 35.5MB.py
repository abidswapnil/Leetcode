class Solution:
    def matrixSum(self, nums: List[List[int]]) -> int:
      res = [sorted(x) for x in nums]
      s, c, mx = 0, 1, 0
      while c <= len(nums[0]):
        for i in range(len(res)):
          mx = max(mx, res[i][-c])
        s += mx
        c += 1
        mx = 0
      
      return s