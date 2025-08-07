class Solution:
    def secondsToRemoveOccurrences(self, s: str) -> int:
      t = 0
      while '01' in s:
        temp, i = '', 0
        while i < len(s):
          if s[i:i+2] == '01':
            temp += '10'
            i += 2
          else:
            temp += s[i]
            i += 1
        s = temp
        t += 1

      return t