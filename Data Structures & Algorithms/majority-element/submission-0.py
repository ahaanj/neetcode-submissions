class Solution:
    def majorityElement(self, nums: List[int]) -> int:

        frequency = {}
        n = len(nums)
        majority = n / 2
        for x in nums:
            frequency[x] = frequency.get(x, 0) + 1
            if frequency[x] > majority:
                return x
    

        