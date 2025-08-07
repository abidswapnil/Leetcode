class Solution:
  def countConsistentStrings(self, allowed: str, words: list[str]) -> int:
    c = 0
    
    for w in words:
      if all(i in allowed for i in list(w)): c +=1
    return c
      
    
s = Solution()
print(s.countConsistentStrings(allowed = "cad", words = ["cc","acd","b","ba","bac","bad","ac","d"]))