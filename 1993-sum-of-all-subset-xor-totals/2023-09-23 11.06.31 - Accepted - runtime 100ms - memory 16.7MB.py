import itertools

class Solution:
  def subsetXORSum(self, nums: list[int]) -> int:
    stack, res = [], None
    gSum,j  = sum(nums), 0
    for i in range(2, len(nums)+1):
      res = itertools.combinations(nums, i)
      for e in res:
        stack.append(list(e))
    
    for comb in stack:
      lSum = 0
      while j < len(comb):
        if lSum: lSum ^= comb[j]
        else: lSum = comb[j]
        j +=1
      gSum += lSum; j = 0
    
    return gSum
    
s = Solution()
print(s.subsetXORSum(nums = [3,4,5,6,7,8]))