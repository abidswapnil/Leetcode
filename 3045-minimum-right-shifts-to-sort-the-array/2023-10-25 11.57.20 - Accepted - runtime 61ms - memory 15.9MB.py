class Solution:
    def minimumRightShifts(self, nums: List[int]) -> int:
      x, l = max(nums), len(nums)
      i = nums.index(x)

      if nums == sorted(nums):
        return 0
      elif nums[:i] == sorted(nums[:i]) and nums[i+1:] == sorted(nums[i+1:]) and nums[0] > nums[l-1]:
        return l-i-1
      
      return -1