class Solution:
    def isGood(self, nums: List[int]) -> bool:
      nums.sort()
      mx = nums[-1]
      
      return nums[:-1] == [x for x in range(1, mx+1)]