import itertools

class Solution:
  def countQuadruplets(self, nums: List[int]) -> int:
    stack,c  = [], 0
    res = itertools.combinations(nums, 4)
    
    for i in res:
      stack.append(list(i))
      
    for j in stack:
      if sum(j[:3]) == j[-1]:
        c += 1
    return c
