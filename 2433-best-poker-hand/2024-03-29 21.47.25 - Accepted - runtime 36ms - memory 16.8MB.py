class Solution:
    def bestHand(self, ranks: List[int], suits: List[str]) -> str:
      ranks = Counter(ranks)
      suits = Counter(suits)
      
      for val in suits.values():
        if val == 5: return 'Flush'
      for val in ranks.values():
        if val >= 3: return 'Three of a Kind'
      for val in ranks.values():
        if val == 2: return 'Pair'
        
      return 'High Card'