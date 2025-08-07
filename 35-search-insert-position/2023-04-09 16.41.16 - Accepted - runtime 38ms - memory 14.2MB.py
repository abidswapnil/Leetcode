class Solution(object):
  def searchInsert(self, nums, target):
    if target in nums:
      return nums.index(target)
    else:
      nums.append(target)
      nums.sort()

    return nums.index(target)


answer = Solution()
print(answer.searchInsert([1, 3, 5, 7], 4))
