class Solution(object):
  def repeatedNTimes(self, nums):
    n = len(nums)//2
    map = {}
    for num in nums:
      if num not in map: map[num] = 1
      else: map[num] = map[num] + 1
    
    for val in map:
      if map[val] == n:
        return val
  
s = Solution()
print(s.repeatedNTimes(nums = [5,1,5,2,5,3,5,4]))