class Solution(object):
  def findDisappearedNumbers(self, nums):
    l = len(nums)
    full_nums = [x for x in range(1,l+1)]
    res_nums = set(full_nums) - set(nums)
    return list(res_nums)

s = Solution()
print(s.findDisappearedNumbers(nums = [1,1]))