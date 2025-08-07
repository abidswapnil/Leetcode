class Solution:
    def findPrefixScore(self, nums: List[int]) -> List[int]:
      mx = nums[0]
      for i in range(len(nums)):
        mx = max(mx, nums[i])
        if not i: nums[i] += mx
        else: nums[i] += nums[i-1]+mx
      return nums