class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
      w1, w2 = Counter(word1), Counter(word2)
      x, y = sorted(w1.keys()), sorted(w2.keys())
      a, b = sorted(w1.values()), sorted(w2.values())
      
      return x == y and a == b