class Solution:
    def divideArray(self, nums: List[int], k: int) -> List[List[int]]:
      nums.sort()
      res = []
      
      if len(nums)%3: return []
      for i in range(0, len(nums), 3):
        seg = nums[i:i+3]
        if max(seg) - min(seg) <= k:
          res += [seg]
        else: return []
        
      return res
   

