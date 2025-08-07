class Solution:
  def makeEqual(self, words: list[str]) -> bool:
    l = len(words)
    map = {}
    s = ''
    for w in words:
      s += w
    
    for c in s:
      map[c] = map.get(c, 0) + 1
    
    for n in map.values():
      if n % l : return False
    return True
  
s = Solution()
print(s.makeEqual(words =["aa","abaab"]))