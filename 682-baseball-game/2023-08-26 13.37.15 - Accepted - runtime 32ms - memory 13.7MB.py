class Solution(object):
  def calPoints(self, ops):
    scores = []
    for i in range(len(ops)):
      if scores != None:
        if ops[i] == "C":
          scores.remove(scores[len(scores) - 1])
        elif ops[i] == "D":
          scores.append(2 * scores[len(scores) - 1])
        elif ops[i] == "+":
          scores.append(scores[len(scores) - 1]+scores[len(scores)-2])
        else: scores.append(int(ops[i]))
      else: scores.append(int(ops[i]))
    return sum(scores)
s = Solution()
print(s.calPoints(ops = ["5","2","C","D","+"]))