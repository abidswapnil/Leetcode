class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
      res = [[]]
      for i in range(1, len(nums)+1):
        tmp = itertools.combinations(nums, i)
      
        for j in tmp:
          x = sorted(list(j))
          if x not in res:
            res.append(x)
      
      return res