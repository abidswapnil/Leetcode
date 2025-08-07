class Solution:
    def maxSum(self, nums: List[int]) -> int:
      nums.sort(reverse= True)
      map, max_sum = {}, -1
      
      for i in range(len(nums)):
        k = max(list(str(nums[i])))
        map[k] = map.get(k, []) + [nums[i]]
      
      for j in map:
        if len(map[j]) >= 2:
          max_sum = max(max_sum, sum(map[j][:2]))
          
      return max_sum