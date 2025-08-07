class Solution:
  def maxScore(self, s: str) -> int:
    i = 1
    max_score = float('-inf')
    while i < len(s):
      cz = s[:i].count('0')
      co = s[i:].count('1')
      score = cz + co
      max_score = max(score, max_score)
      
      i += 1
    return max_score
    
    
s = Solution()
print(s.maxScore(s = "00111"))