class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
      if nums.count(0) >= 2:
        return [0]*len(nums)
      
      p, pz = 1, 1
      
      for i in range(len(nums)):
        if not nums[i]:
          pz = 0
        else:
          p *= nums[i]
        
      for i in range(len(nums)):
        if not nums[i]:
          nums[i]=p
        else:
          nums[i] = pz*p//nums[i]
      
      return nums