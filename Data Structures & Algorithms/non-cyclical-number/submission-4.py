class Solution:
    def isHappy(self, n: int) -> bool:
        seen = {n}
        while n:
            newNum = 0
            for digit in str(n):
                newNum += int(digit) ** 2
            
            if newNum == 1:
                break
            
            if newNum in seen:
                return False
            
            seen.add(newNum)
            n = newNum
        return True