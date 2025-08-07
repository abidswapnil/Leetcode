class Solution:
  def shortestToChar(self, s: str, c: str):
    
    answer = []
    c_occured = [i for i in range(len(s)) if s[i] == c]
    
    for i in range(len(s)):
      mn = min([abs(idx - i) for idx in c_occured])
      answer.append(mn)
      
    return answer
  
s = Solution()
print(s.shortestToChar(s = "aaab", c = "b"))