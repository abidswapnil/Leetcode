class Solution:
    def mostFrequentEven(self, nums: List[int]) -> int:
      map = {}
      nums.sort()
      
      for n in nums:
        if not n % 2:
          map[n] = map.get(n, 0) + 1
      
      for i in map:
        if map and map[i] == max(map.values()):
          return i
      return -1