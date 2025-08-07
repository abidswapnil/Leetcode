class Solution:
    def maximumNumberOfStringPairs(self, words: List[str]) -> int:
      wrds, bin = {}, ''
      
      for w in words:
        if w[::-1] in words and w not in bin and w!=w[::-1]:
          wrds[w] = w[::-1]
          bin += w[::-1]
          
      return len(wrds)
    