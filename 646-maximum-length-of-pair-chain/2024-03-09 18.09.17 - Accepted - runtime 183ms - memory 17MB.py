class Solution:
    def findLongestChain(self, pairs: List[List[int]]) -> int:
      pairs.sort(key=lambda x:x[-1])
      ans = 1
      prev = pairs[0][1]
      
      for l, r in pairs[1:]:
        if l > prev:
          ans += 1
          prev = r
      
      return ans