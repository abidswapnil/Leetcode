class Solution:
  def wordPattern(self, pattern, s):
    P = []
    S = []
    for a in pattern:
      P.append(pattern.index(a))
    for w in s.split():
      S.append(s.split().index(w))
    return P == S

s = Solution()
print(s.wordPattern(pattern = "abba", s = "dog cat cat fish"))