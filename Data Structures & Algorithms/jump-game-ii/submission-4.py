class Solution:
    def jump(self, nums: List[int]) -> int:
        count = 0
        currRange, maxRange = 0, 0
        for i in range(len(nums) - 1):
            maxRange = max(maxRange, i + nums[i])
            if currRange == i:
                count += 1
                currRange = maxRange
        return count