class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)

        longest = 0
        for n in nums:
            if n - 1 in numSet:
                continue
            
            right = n + 1
            while right in numSet:
                right += 1
            longest = max(longest, right - n)
        
        return longest