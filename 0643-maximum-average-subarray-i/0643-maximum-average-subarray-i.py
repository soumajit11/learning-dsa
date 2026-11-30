class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        total = sum(nums[:k])
        hi = total/k
        for i in range(k,len(nums)):
            total += nums[i] - nums[i-k]
            hi = max(hi, total/k)
        return hi
        

        