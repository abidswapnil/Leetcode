class Solution:
  def isSubsequence(self, s: str, t: str) -> bool:
    res = [x for x in t if x in s]
    new = list(s)
    
    for i,j in zip(new, res):
      if i != j:
        res.remove(j)
    return new == res
  
s = Solution()
print(s.isSubsequence(s = "abc", t = "ahbgdc"))