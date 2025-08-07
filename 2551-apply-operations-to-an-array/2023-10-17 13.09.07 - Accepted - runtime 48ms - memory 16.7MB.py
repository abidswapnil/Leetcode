class Solution:
    def applyOperations(self, nums: List[int]) -> List[int]:
      z, nz = [], []
      
      for i in range(len(nums)-1):
        if nums[i] == nums[i+1]:
          nums[i] *=2
          nums[i+1] = 0
      
      for n in nums:
        if n:
          nz.append(n)
        else:
          z.append(n)
      
      return nz+z