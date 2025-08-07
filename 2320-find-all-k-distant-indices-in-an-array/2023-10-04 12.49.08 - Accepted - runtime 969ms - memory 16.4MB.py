class Solution:
    def findKDistantIndices(self, nums: List[int], key: int, k: int) -> List[int]:
      res = set()
      for i in range(len(nums)):
        if nums[i] == key:
          for j in range(i-k, i+k+1):
            if 0<= j <= len(nums)-1: res.add(j)
            
      return list(res)