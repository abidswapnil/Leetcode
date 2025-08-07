class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
      l = len(nums)-1
      if target in nums:
        s = nums.index(target)
        nums.sort(reverse=True)
        e = nums.index(target)
        return [s, l-e]
      return [-1, -1]