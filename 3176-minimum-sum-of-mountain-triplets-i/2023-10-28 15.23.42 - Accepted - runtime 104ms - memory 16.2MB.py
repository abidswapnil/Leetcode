class Solution:
    def minimumSum(self, nums: List[int]) -> int:
      mins = float('inf')
      for i in range(len(nums)):
        for j in range(i+1, len(nums)):
          for k in range(j+1, len(nums)):
            if nums[i] < nums[j] and nums[k] < nums[j]:
              mins = min(mins, sum([nums[i], nums[j], nums[k]]))
      return -1 if mins == float('inf') else mins