from collections import Counter
class Solution(object):
    def sumOfUnique(self, nums):
        cnt = Counter(nums)
        total=0
        for num in nums:
            if cnt[num]==1:
                total+=num
        return total
        