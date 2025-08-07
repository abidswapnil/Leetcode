class Solution:
    def closestPrimes(self, left: int, right: int) -> List[int]:
      def isPrime(num):
        if num == 1: return False
        if num == 2 or num == 3: return True
        if not num % 2 or not num % 3: return False
        for i in range(5, int(num ** 0.5)+1, 2):
          if not num % i: return False
    
        return True
        
      primes = []
      for i in range(left, right + 1):
        if isPrime(i):
          if primes: primes[-1] += [i, i - primes[-1][0]]
          primes += [[i]]
          
      if primes: primes.pop()
      diff = [x[-1] for x in primes]
      
      for i in range(len(primes)):
        if primes[i][-1] == min(diff): return primes[i][:2]
      
      return [-1, -1]

        