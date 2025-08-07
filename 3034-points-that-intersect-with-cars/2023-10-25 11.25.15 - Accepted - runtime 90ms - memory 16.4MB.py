class Solution:
    def numberOfPoints(self, nums: List[List[int]]) -> int:
      res = [[i for i in range(x[0], x[1]+1)] for x in nums]
      s = [x for y in res for x in y]
      
      return len(set(s))