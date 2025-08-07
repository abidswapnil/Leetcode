class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
      map = defaultdict()
      for e in arr:
        map[abs(e-x)] = map.get(abs(e-x), []) + [e]
      
      keys = sorted(map.keys())
      
      res = []
      for ky in keys:
        if len(res) < k: res += map[ky]
      
      while len(res) > k: res.pop()
      return sorted(res)