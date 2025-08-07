class Solution(object):
  def search(self, nums, target):
    try:
      res = nums.index(target)
      return res
    except ValueError:
      return -1

s = Solution()
print(s.search(nums = [4,5,6,7,0,1,2], target = 3))