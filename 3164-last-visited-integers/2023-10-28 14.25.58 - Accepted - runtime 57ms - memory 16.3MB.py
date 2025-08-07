class Solution:
    def lastVisitedIntegers(self, words: List[str]) -> List[int]:
      stack, res, prev, d = [], [], 0, 0
      for w in words:
        if w != "prev":
          stack.append(w)
          prev = 0
          d += 1
        else:
          prev +=1
          if prev <= d:
           res.append(int(stack[-prev]))
          else:
            res.append(-1)
      return res