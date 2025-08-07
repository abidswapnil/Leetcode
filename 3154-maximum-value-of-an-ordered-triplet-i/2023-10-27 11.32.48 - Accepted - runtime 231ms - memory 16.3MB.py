class Solution:
    def maximumTripletValue(self, nums: List[int]) -> int:
      res = 0
      
      for i in range(len(nums)-2):
        for j in range(i+1, len(nums)-1):
          for k in range(j+1, len(nums)):
            x = (nums[i]-nums[j])*nums[k]
            res = max(x, res)
      
      return res