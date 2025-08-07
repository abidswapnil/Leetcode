class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
      hmap = defaultdict(set)
      for i in range(len(nums)):
        if target - nums[i] in hmap:
          hmap[target - nums[i]].add(i)
          return list(hmap[target - nums[i]])
          
        hmap[nums[i]].add(i)