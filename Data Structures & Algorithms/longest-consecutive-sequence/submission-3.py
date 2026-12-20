class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)

        longest = 0
        for n in nums:
            left, right = n - 1, n + 1
            if left in numSet:
                continue
            
            currLen = 1
            while right in numSet:
                currLen += 1
                right += 1
            longest = max(longest, currLen)
        
        return longest