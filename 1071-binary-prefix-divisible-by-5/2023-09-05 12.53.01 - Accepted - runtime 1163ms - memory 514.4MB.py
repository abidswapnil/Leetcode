import itertools


class Solution(object):
  def prefixesDivBy5(self, nums):
    i = 0
    
    arr = []
    s = ''
    while i <= len(nums) - 1:
      s += str(nums[i])
      arr.append(s)
      i += 1
      
    numbers = [int(str(elem), 2) for elem in arr]
    
    return [bool(num % 5 == 0) for num in numbers]

s = Solution()
print(s.prefixesDivBy5(nums=[0,0,1,0,1,1,1,1,1,0,0,1,0,0,0,1,1,0,0,1,0,0,0,0,1,0,1,1,0,0,0,1,0,1,0,0,0,0,1,0,1,1,1,1,0,1,0,1,1]))
