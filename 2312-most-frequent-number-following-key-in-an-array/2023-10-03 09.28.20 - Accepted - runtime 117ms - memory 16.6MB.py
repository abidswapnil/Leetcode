class Solution:
    def mostFrequent(self, nums: List[int], key: int) -> int:
      stack, map = [], {}
      
      key_ids = [i for i in range(len(nums)) if nums[i] == key]
      
      for i in range(len(nums)):
        if i-1 in key_ids:
          stack.append(nums[i])
      
      for j in stack: map[j] = map.get(j, 0) + 1
      for k in map:
        if map[k] == max(map.values()):
          return k