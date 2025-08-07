class Solution(object):
  def maximumGap(self, nums):
    nums.sort()
    diff_list = []
    if len(nums) <=1:
      return 0
    for i in range(1, len(nums)):
      diff = abs(nums[i] - nums[i-1])
      diff_list.append(diff)
    return max(diff_list)

s = Solution()
print(s.maximumGap([3,6,9,1]))