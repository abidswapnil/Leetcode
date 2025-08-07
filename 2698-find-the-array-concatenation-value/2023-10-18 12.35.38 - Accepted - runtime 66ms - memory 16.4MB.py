class Solution:
    def findTheArrayConcVal(self, nums: List[int]) -> int:
      s = 0
      
      while len(nums) > 0:
        if len(nums) == 1:
          s += nums[0]
          break
        else:
          s += int(str(nums[0]) + str(nums[-1]))
          
        nums.pop(len(nums) - 1)
        nums.pop(0)
      
      return s