import itertools

class Solution:
  def permute(self, nums: list[int]) -> list[list[int]]:
    res = itertools.permutations(nums, len(nums))
    return [list(perm) for perm in res]

s = Solution()
print(s.permute(nums=[0,1]))
