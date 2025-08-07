class Solution(object):
  def findDisappearedNumbers(self, nums):
    full_nums = [x for x in range(1,len(nums)+1)]
    return list(set(full_nums) - set(nums))

s = Solution()
print(s.findDisappearedNumbers(nums = [1,1]))