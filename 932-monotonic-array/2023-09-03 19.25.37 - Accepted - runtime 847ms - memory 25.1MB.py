class Solution(object):
  def isMonotonic(self, nums):
    monotone_i = nums == sorted(nums)
    monotone_d = nums == sorted(nums)[::-1]
    return monotone_i or monotone_d
   
s =Solution()
print(s.isMonotonic(nums = [1,3,2]))