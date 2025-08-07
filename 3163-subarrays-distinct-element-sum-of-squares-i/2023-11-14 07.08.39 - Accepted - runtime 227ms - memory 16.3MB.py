class Solution:
    def sumCounts(self, nums: List[int]) -> int:
      s,l, r = 0, 0, 0
      for i in range(1, len(nums)+1):
        while r < len(nums):
          r = l+i
          s += len(set(nums[l:r]))**2
          l += 1
        l, r = 0, 0
      
      return s