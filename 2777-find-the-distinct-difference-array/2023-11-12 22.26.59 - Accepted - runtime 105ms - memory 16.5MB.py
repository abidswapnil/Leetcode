class Solution:
    def distinctDifferenceArray(self, nums: List[int]) -> List[int]:
      n = nums.copy()
      for i in range(len(nums)):
        m = len(set(n[:i+1]))
        l = len(set(n[i+1:]))
        nums[i] = m-l

      return nums  