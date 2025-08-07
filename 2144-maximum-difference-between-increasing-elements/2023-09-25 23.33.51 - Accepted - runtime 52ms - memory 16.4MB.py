class Solution:
  def maximumDifference(self, nums: list[int]) -> int:
    prev = None
    max_diff = -1
    
    for i in range(len(nums)):
      if prev and nums[i] > prev:
        max_diff = max(max_diff, nums[i]-prev)
      else: prev = nums[i]
      if not prev: prev = nums[i]
    return max_diff
