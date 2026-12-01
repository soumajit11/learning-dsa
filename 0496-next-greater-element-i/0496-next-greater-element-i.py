from collections import deque
class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        dq = deque()
        next = {}
        for i in range(len(nums2)-1, -1, -1):
            while dq and nums2[dq[-1]] <= nums2[i]:
                dq.pop()
            next[nums2[i]] = nums2[dq[-1]] if dq else -1
            dq.append(i)
        return [next[x] for x in nums1]

        