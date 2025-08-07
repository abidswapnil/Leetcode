class Solution:
    def minimumCardPickup(self, cards: List[int]) -> int:
      dic = defaultdict(int)
      min_length = float('inf')
      
      for i, card in enumerate(cards):
        if card in dic:
          min_length = min(min_length, i - dic[card] + 1)

        dic[card] = i

      return min_length if min_length < float('inf') else -1