class Solution(object):
  def removeElement(self, nums, val):
    nums[:] = [x for x in nums if x != val]
    return len(nums)
s = Solution()
print(s.removeElement([3,2,2,3], val=3))