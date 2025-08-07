class Solution:
    def search(self, nums: List[int], target: int) -> int:
      l, r = 0, len(nums)-1
      
      while l <= r:
        if target == nums[l]:
          return l
        elif target == nums[r]:
          return r
        l += 1
        r -= 1
      return -1