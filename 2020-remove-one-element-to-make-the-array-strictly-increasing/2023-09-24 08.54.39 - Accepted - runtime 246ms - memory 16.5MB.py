class Solution:
  def canBeIncreasing(self, nums: list[int]) -> bool:
    
    for i in range(len(nums)):
      x = nums.pop(i)
      if len(nums) == 1: return True
      if nums == sorted(set(nums)): return True
      else: nums.insert(i, x)
    return False

s = Solution()
print(s.canBeIncreasing(nums = [1,1,1]))