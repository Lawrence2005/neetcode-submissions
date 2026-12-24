class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        self.result = []
        self.helper([], nums)
        return self.result
    
    def helper(self, curr, nums):
        if not nums:
            self.result.append(curr[:])
            return
        
        for i in range(len(nums)):
            curr.append(nums[i])
            self.helper(curr, nums[:i] + nums[i + 1:])
            curr.pop()
        return