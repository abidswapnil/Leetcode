class Solution:
    def sortColors(self, nums: List[int]) -> None:
      l = len(nums)
      i, j = 0, 0
      
      while i < l-1:
        while j < l-1:
          if nums[j] > nums[j+1]:
            nums[j], nums[j+1] = nums[j+1], nums[j]
          j += 1
        i += 1; j = 0
      return nums