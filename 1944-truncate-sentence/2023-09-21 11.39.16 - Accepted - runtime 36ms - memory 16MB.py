class Solution:
  def truncateSentence(self, s: str, k: int) -> str:
    w = s.split()
    return ' '.join(w[:k])
    
s = Solution()
print(s.truncateSentence(s = "Hello how are you Contestant", k = 4))