class Solution:
    def removeAnagrams(self, words: List[str]) -> List[str]:
      prev,i  = None, 0

      while i < len(words):
        s = ''.join(sorted(words[i]))
        if prev and prev == s:
          words.pop(i)
        else: i +=1
        prev = s
        
      return words