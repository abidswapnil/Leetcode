class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
      S, o, c, i = list(s), 0, 0, 0
      
      while i < len(S):
        if S[i] in '()':
          if S[i] == '(':
            o += 1
          else:
            if not o:
              S.pop(i)
              i -= 1
            else:
              o -= 1
        i += 1
        
      j = len(S)-1
      while o > 0:
        if S[j] == '(':
          S.pop(j)
          o -= 1
        j -= 1

      return ''.join(S)  