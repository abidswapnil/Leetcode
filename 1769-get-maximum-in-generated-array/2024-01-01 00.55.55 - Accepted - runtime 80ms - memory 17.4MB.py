class Solution:
    def getMaximumGenerated(self, n: int) -> int:
      nums = [0,1]+[0 for _ in range(2, n+1)]
      
      if not n:
        return 0
      
      for i in range(2, n+1):
        j = i//2
        if not i%2:
          nums[i] = nums[j]
        else:
          nums[i] = nums[j] + nums[j+1]
      
      return max(nums)