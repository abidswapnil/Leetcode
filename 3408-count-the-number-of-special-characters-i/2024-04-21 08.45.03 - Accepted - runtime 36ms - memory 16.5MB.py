class Solution:
    def numberOfSpecialChars(self, word: str) -> int:
      res = 0
      prev = None
      for char in sorted(word):
        if char.islower() and char.upper() in word and prev and prev != char.lower(): res += 1
        prev = char
      return res