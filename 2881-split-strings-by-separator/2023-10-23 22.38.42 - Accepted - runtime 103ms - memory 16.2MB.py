class Solution:
    def splitWordsBySeparator(self, words: List[str], separator: str) -> List[str]:
      res = [x for s in words for x in s.split(separator) if x != '']
      return res