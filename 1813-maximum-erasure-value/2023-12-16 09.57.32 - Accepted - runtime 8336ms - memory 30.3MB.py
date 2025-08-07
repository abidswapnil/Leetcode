class Solution:
    def maximumUniqueSubarray(self, nums: List[int]) -> int:
      dic = defaultdict(list)
      stack = []
      max_sum = 0
      
      for i, j in enumerate(nums):
        dic[j] += [i]
        l = len(dic[j])-2
        if j not in stack:
          stack.append(j)
        else:
          stack = nums[dic[j][l]+1:i+1]
        max_sum = max(max_sum, sum(stack))
      return max_sum