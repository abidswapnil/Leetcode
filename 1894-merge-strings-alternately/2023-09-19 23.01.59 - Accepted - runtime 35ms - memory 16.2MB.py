class Solution:
  def mergeAlternately(self, word1: str, word2: str) -> str:
    stack = []
    mn = min(len(word1), len(word2))
    for i,j in zip(word1, word2):
      stack.extend([i,j])
    
    stack.extend(word1[mn:]+word2[mn:])
    return ''.join(stack)
    

s = Solution()
print(s.mergeAlternately(word1 = "abcd", word2 = "pq"))