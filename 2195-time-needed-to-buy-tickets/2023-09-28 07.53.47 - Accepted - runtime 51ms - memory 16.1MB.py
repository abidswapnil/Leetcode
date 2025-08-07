class Solution:
  def timeRequiredToBuy(self, tickets: List[int], k: int) -> int:
    c,n= 0,0
    while tickets[k] > 0:
      if tickets[k] == 1:
        tickets = tickets[:k+1]
      for t in tickets:
        if t > 0: n +=1
      tickets = [x-1 for x in tickets]
      c += n
      if not tickets[k]: break
      n = 0

    return c
