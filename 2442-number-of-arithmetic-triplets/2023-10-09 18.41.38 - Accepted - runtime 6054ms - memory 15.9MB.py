class Solution:
    def arithmeticTriplets(self, nums: List[int], diff: int) -> int:
      c = 0
      
      for i in range(len(nums)):
        for j in range(1, len(nums)):
          for k in range(2,len(nums)):
            if nums[j] - nums[i] == diff == nums[k] - nums[j]:
              c +=1
              
      return c