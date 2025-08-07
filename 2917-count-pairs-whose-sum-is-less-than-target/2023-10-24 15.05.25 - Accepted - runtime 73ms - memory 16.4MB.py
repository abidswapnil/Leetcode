class Solution:
    def countPairs(self, nums: List[int], target: int) -> int:
      stack = []
      res = itertools.combinations(nums, 2)
      for p in res:
        stack.append(list(p))
      
      stack[:] = [x for x in stack if sum(x) < target]
      
      return len(stack)