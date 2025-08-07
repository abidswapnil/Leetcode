class Solution:
    def intersection(self, nums: List[List[int]]) -> List[int]:
      res = None
      for lst in nums:
        if res:
          res &= set(lst)
        else: res = set(lst)
      
      return sorted(list(res))