class Solution:
    def sortByBits(self, arr: List[int]) -> List[int]:
      hmap = defaultdict()
      arr.sort()
      for num in arr:
        hmap[num] = bin(num)[2:].count('1')

      arr.sort(key=lambda x:hmap[x])
      return arr  
        