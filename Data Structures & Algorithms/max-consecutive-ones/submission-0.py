class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        counter = 0
        max = 0
        for n in nums:
            if n == 1:
                counter += 1
                if max < counter:
                    max = counter
            else:
                counter = 0
        return max        