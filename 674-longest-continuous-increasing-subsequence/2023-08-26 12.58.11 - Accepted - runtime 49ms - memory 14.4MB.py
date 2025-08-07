class Solution(object):
  def findLengthOfLCIS(self, nums):
    counter = 1
    max_seq = 1
    for i in range(len(nums)-1):
      if nums[i]<nums[i+1]:
        counter +=1
        if counter > max_seq:
          max_seq = counter
      else:
        counter = 1
    return max_seq
s = Solution()
print(s.findLengthOfLCIS(nums = [1,3,5,7]))