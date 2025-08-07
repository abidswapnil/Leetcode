class Solution:
    def countVowelSubstrings(self, word: str) -> int:
      s = set()
      v = ['a', 'e', 'i', 'o', 'u']
      i, j = 0, 0
      ans = 0
      
      while i < len(word):
        if j < len(word) and word[j] in 'aeiou':
          s.add(word[j])
          j += 1
        else:
          s = set()
          i += 1
          j = i
        
        if sorted(list(s)) == v:
          ans += 1
        
        if j == len(word):
          s = set()
          i += 1
          j = i
          
      return ans