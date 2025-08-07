class Solution:
    def getMaximumGenerated(self, n: int) -> int:
      nums, i = [0,1]+[0 for _ in range(2, n+1)], 2
      
      if not n:
        return 0
      
      while i < len(nums):
        j = i//2
        if not i%2:
          nums[i] = nums[j]
        else:
          nums[i] = nums[j] + nums[j+1]
        i += 1
      
      return max(nums)