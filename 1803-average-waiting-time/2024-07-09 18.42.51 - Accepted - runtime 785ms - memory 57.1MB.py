class Solution:
  def averageWaitingTime(self, customers: List[List[int]]) -> float:
    totalWait = 0
    start = customers[0][0]
    for arrivTime, prepTime in customers:
         start = max(start, arrivTime)
         totalWait += prepTime + max(0, start - arrivTime)
         start  += prepTime
    
    return totalWait / len(customers)