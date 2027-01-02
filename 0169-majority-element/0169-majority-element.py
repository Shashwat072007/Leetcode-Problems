class Solution:
    def majorityElement(self, nums):
        x = 0
        c = 0

        for n in nums:
            if c == 0:
                x = n
                c = 1
            elif n == x:
                c += 1
            else:
                c -= 1

        return x
