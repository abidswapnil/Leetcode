class Solution:
    def differenceOfSum(self, nums: List[int]) -> int:
      res = [int(y) for x in nums for y in list(str(x))]
    
      return abs(sum(res) - sum(nums))