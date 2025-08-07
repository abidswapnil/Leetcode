class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
      l = len(nums)
      if k > l:
        d = k-l
        nums[:] = nums[l-d:] + nums[:l-d]
      else:  
        nums[:] = nums[l-k:]+nums[:l-k]
    
        