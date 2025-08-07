class Solution:
    def splitWordsBySeparator(self, words: List[str], separator: str) -> List[str]:
      return [x for s in words for x in s.split(separator) if x != '']
