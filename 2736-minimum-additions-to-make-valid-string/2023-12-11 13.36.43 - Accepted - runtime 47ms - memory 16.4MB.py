class Solution:
    def addMinimum(self, word: str) -> int:
      m = {'b':['a'], 'c':['b', 'a']}
      num = 0
      for i in range(len(word)):
        if word[i] in m:
          if i > 0 and word[i-1] in m[word[i]]:
            num -= 1
          else:
            num += 2
        else:
          num += 2
          
      return num  