class Solution:
    def isPalindrome(self, s: str) -> bool:
        processed = ""
        for c in s:
            if c.isalpha():
                processed += c.lower()
            if c.isnumeric():
                processed += c
        
        for i in range(len(processed) // 2):
            if processed[i] != processed[len(processed) - 1 - i]:
                return False
            
        return True