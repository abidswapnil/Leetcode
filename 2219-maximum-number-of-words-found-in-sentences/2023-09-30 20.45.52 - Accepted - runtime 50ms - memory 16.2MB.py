class Solution:
    def mostWordsFound(self, sentences: List[str]) -> int:
      res = [len(s.split()) for s in sentences]
      return max(res)