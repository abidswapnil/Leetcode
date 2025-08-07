class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
      l = 0
      summ = 0
      ans = float('inf')
      
      for r, val in enumerate(nums):
        summ += val
        while summ >= target:
          summ -= nums[l]
          ans = min(ans, r - l + 1)
          l += 1
          
      return 0 if ans == float('inf') else ans