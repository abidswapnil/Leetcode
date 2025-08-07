class Solution:
    def findLeastNumOfUniqueInts(self, arr: List[int], k: int) -> int:
      c = Counter(arr)
      d = sorted(c.keys(), key=lambda x: c[x])
      i = 0
      while k > 0:
        if c[d[i]] >= k:
          c[d[i]] -= k
          break
        else:
          k -= c[d[i]]
          c[d[i]] = 0
          i += 1
          
      return len([x for x in d if c[x] > 0])