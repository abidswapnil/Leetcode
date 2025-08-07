import itertools
class Solution(object):
  permutations = []
  def permute(self, nums):
    res = itertools.permutations(nums)
    permutations = [list(x) for x in res]
    return permutations
s = Solution()
print(s.permute([1]))