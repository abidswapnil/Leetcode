class Solution:
    def countVowelSubstrings(self, word: str) -> int:
      v, ans = ['a', 'e', 'i', 'o', 'u'], 0
      
      for i in range(len(word)):
        s = set()
        for j in range(i, len(word)):
          if word[j] in 'aeiou':
            s.add(word[j])
          else:
            break
        
          if sorted(list(s)) == v:
            ans += 1
             
      return ans