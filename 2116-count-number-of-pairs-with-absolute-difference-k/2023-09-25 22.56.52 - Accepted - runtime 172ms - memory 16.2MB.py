class Solution:
  def countKDifference(self, nums: list[int], k: int) -> int:
    c = 0
    for i in range(len(nums)):
      for j in nums[i+1:]:
        if abs(nums[i] - j) == k:
          c += 1
    return c

