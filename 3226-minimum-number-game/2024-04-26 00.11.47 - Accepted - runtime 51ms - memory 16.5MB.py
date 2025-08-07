class Solution:
    def numberGame(self, nums: List[int]) -> List[int]:
      nums.sort(reverse=True)
      i, j = 0, len(nums) - 2
      while i < j:
        nums[i], nums[j] = nums[j], nums[i]
        nums[i + 1], nums[j + 1] = nums[j + 1], nums[i + 1]
        i += 2
        j -= 2
      return nums
