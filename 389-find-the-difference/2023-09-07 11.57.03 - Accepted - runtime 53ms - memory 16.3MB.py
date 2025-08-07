class Solution:
  def findTheDifference(self, s: str, t: str) -> str:
    s = sorted(s)
    t = sorted(t)
    
    mapT = {}
    mapS = {}
    
    for char in t:
      if char not in mapT:
        mapT[char] = 1
      else: mapT[char] = mapT[char] + 1
      
    for char in s:
      if char not in mapS:
        mapS[char] = 1
      else: mapS[char] = mapS[char] + 1
      
    for val in mapT:
      if val not in s:
        return val
      elif mapT[val] > mapS[val]:
        return val
        
    
s = Solution()
print(s.findTheDifference(s="abcd", t="daebc"))

# s = abcd, t = daebc
