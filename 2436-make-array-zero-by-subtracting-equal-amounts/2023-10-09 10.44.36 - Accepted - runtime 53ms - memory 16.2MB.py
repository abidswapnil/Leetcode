class Solution:
    def minimumOperations(self, nums: List[int]) -> int:
      nums.sort()
      c = 0
      nums = [n for n in nums if n != 0]
      
      while len(nums) > 0:
        mini = min(nums)
        
        for i in range(len(nums)):
          nums[i] -= mini
        c +=1
        nums = [n for n in nums if n != 0]
        
      return c