class Solution:
    def partitionArray(self, nums: List[int], k: int) -> int:
      nums.sort()
      part, min, i = 0, nums[0], 1

      while i < len(nums):
        if nums[i] - min > k:
          part += 1
          min = nums[i]
        i += 1
    
      return part + 1