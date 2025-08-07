import itertools
class Solution(object):
  def subsets(self, nums):
    subsets = [[]]
    for i in range(1,len(nums)+1):
      res = itertools.combinations(nums,i)
      for combo in res:
        subsets.append(list(combo))
    return subsets
s = Solution()
print(s.subsets([0]))