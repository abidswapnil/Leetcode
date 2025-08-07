class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
      i = 0
      curr_sum = max_sum = sum(nums[i:i + k])
      
      while i < len(nums) - k:
        curr_sum = curr_sum - nums[i] + nums[i + k]
        max_sum = max(max_sum, curr_sum)
        i += 1
      
      return max_sum / k