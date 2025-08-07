class Solution(object):
  def calPoints(self, ops):
    scores = []
    l = len(scores)
    for op in ops:
      if bool(scores):
        if op == "C":
          scores.remove(scores[l-1])
        elif op == "D":
          scores.append(2 * scores[l-1])
        elif op == "+":
          scores.append(scores[l-1]+scores[l-2])
        else: scores.append(int(op))
      else: scores.append(int(op))
    return sum(scores)
s = Solution()
print(s.calPoints(ops = ["1","C"]))