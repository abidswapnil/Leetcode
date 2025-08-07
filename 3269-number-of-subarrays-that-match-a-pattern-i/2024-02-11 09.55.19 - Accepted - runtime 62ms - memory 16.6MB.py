class Solution:
    def countMatchingSubarrays(self, nums: List[int], pattern: List[int]) -> int:
      res, l, check = 0, len(pattern), False

      for i in range(len(nums)-l):
        for j in range(len(nums[i:i+l+1])-1):
          if pattern[j] == 1 and nums[j+i] >= nums[j+i+1]:
            check = False
            break
          elif pattern[j] == -1 and nums[j+i] <= nums[j+i+1]:
            check = False
            break
          elif not pattern[j] and nums[j+i] != nums[j+i+1]:
            check = False
            break
          else: check = True
        if check: res += 1

      return res
