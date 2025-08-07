class Solution:
  def wordPattern(self, pattern, s):
    P = []
    S = []
    sentence = s.split()
    for a in pattern:
      P.append(pattern.index(a))
    for w in sentence:
      S.append(sentence.index(w))
    return P == S

s = Solution()
print(s.wordPattern(pattern = "abba", s = "dog cat cat fish"))