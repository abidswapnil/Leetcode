class Solution:
    def maxBottlesDrunk(self, numBottles: int, numExchange: int) -> int:
      drunk = numBottles
      empty = numBottles
      full = 0

      while empty+full >= numExchange:
        full += 1
        empty -= numExchange
        numExchange += 1

      return drunk + full