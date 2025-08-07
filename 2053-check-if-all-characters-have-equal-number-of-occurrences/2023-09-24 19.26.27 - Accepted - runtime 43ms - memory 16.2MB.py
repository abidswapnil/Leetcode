class Solution:
  def areOccurrencesEqual(self, s: str) -> bool:
    map = {}
    for c in s:
      map[c] = map.get(c,1)+1
    
    return len(set(map.values())) == 1
    
s = Solution()
print(s.areOccurrencesEqual(s = "abacbc"))