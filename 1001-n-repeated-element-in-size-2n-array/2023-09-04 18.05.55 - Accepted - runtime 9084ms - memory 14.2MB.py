class Solution(object):
  def repeatedNTimes(self, nums):
    n = len(nums)//2
    map = {num:nums.count(num) for num in nums}
    
    for val in map:
      if map[val] == n:
        return val
  
s = Solution()
print(s.repeatedNTimes(nums = [5,1,5,2,5,3,5,4]))