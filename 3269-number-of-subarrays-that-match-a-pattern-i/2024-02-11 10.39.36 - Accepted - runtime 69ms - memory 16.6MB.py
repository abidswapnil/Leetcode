class Solution:
  def countMatchingSubarrays(self, nums: list[int], pattern: list[int]) -> int:
    res, l = 0, len(pattern)
    
    for i in range(len(nums) - l):
      check = False
      for j in range(len(nums[i:i + l + 1]) - 1):
        if pattern[j] == 1 and nums[j + i] >= nums[j + i + 1]: check = False; break
        elif pattern[j] == -1 and nums[j + i] <= nums[j + i + 1]: check = False; break
        elif not pattern[j] and nums[j + i] != nums[j + i + 1]: check = False; break
        else:check = True
      if check: res += 1
    
    return res
