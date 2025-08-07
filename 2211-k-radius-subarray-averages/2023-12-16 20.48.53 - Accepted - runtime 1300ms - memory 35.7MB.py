class Solution:
    def getAverages(self, nums: List[int], k: int) -> List[int]:
      nu = nums.copy()
      l, slice, summ = len(nums)-1, 2*k+1, 0
      
      
      for i in range(len(nums)):
        if i < k or i > l-k:
          nu[i] = -1
        else:
          if i == k:
            summ = sum(nums[:slice])
          else:
            summ = summ - nums[i-k-1] + nums[i+k]
          nu[i] = summ // slice
        
      return nu