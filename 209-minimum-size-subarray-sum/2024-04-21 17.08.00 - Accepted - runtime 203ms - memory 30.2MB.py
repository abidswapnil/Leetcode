class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
      l, r = 0, 1
      summ = nums[l]
      ans = float('inf')
      
      while r < len(nums):
        while r < len(nums) and summ < target:
          summ += nums[r]
          r += 1
        if summ >= target: ans = min(ans, r - l)
        
        while l < len(nums) and summ >= target:
          summ -= nums[l]
          l += 1
          if summ >= target: ans = min(ans, r - l)
      
      if summ >= target: ans = min(ans, r - l)

      return 0 if ans == float('inf') else ans