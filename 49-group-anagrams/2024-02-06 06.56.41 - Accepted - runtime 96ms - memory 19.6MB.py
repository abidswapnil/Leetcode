class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
      map = {}
      for s in strs:
        x = str(sorted(list(s)))
        map[x] = map.get(x, []) + [s]
      
      return list(map.values())