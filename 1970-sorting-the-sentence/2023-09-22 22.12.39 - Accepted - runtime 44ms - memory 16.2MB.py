class Solution:
  def sortSentence(self, s: str) -> str:
    res = s.split()
    stack = [''] * len(res)
    for w in res:
      l = len(w)
      stack[int(w[-1]) -1] += w[:l-1]
    return ' '.join(stack)
    

s = Solution()
print(s.sortSentence(s ="is2 sentence4 This1 a3"))