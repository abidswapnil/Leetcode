class Solution:
    def occurrencesOfElement(self, nums: List[int], queries: List[int], x: int) -> List[int]:
      c = Counter(nums)
      hmap = defaultdict()
      gmap = defaultdict()
      
      for i in range(len(nums)):
        hmap[nums[i]] = hmap.get(nums[i], 0) + 1
        gmap[(nums[i], hmap[nums[i]])] = i

      
      for i in range(len(queries)):
        if c[x] >= queries[i]:
          queries[i] = gmap[(x, queries[i])]
        else:
          queries[i] = -1
      
      return queries    