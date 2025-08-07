class Solution:
    def compressedString(self, word: str) -> str:
      ans = ''
      i, j = 0, 1
      
      while i < len(word):
        while j < len(word) and word[i] == word[j] and j - i < 9:
          j += 1
        ans += str(j-i) + word[i]
        i = j
      
      return ans