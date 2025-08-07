class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
      if len(hand) % groupSize == 0 :
        hand.sort()
        count = Counter(hand)
        
        for num in hand:
          k = groupSize
          while k and count[num]:
            count[num] -= 1
            num += 1
            k -= 1
          if 0 < k < groupSize:
            return False
        return True
      
      return False