class Solution:
    def minPairSum(self, nums: List[int]) -> int:
      nums.sort()
      i, j, mx = 0, len(nums)-1, None
      
      while i <= j:
        if mx:
          mx = max(mx, nums[i]+nums[j])
        else:
          mx = nums[i]+nums[j]
        i += 1
        j -= 1
        
      return mx