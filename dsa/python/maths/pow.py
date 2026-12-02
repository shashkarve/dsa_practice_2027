# Pow(x, n) is a mathematical function to calculate the value of x raised to the power of n (i.e., x^n).

# Given a floating-point value x and an integer value n, implement the myPow(x, n) function, which calculates x raised to the power n.

# You may not use any built-in library functions.

# Example 1:

# Input: x = 2.00000, n = 5

# Output: 32.00000
# Example 2:

# Input: x = 1.10000, n = 10

# Output: 2.59374
# Example 3:

# Input: x = 2.00000, n = -3

# Output: 0.12500
class Solution:
    def myPow_iterative(self, x: float, n: int) -> float:
        if n == 0 :
            return 1.0
        if x == 0:
            return 0

        ans = 1
        c = abs(n)

        while c > 0 :
            ans *= x 
            c -= 1
        return ans if n >= 0 else 1/ ans

    def myPow_binary(self, x: float, n: int) -> float:
        def helper(x, n):
            if x == 0:
                return 0
            if n == 0:
                return 1
            res = helper(x * x, n //2)
            return x * res if n%2 else res
        
        res = helper(x, abs(n))
        return res if n >= 0 else 1 / res

