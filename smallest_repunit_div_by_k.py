class Solution(object):
    def smallestRepunitDivByK(self, k):
        d=1
        x=1
        while x<=k:
            if d%k==0:
                return x
            d = d*10+1
            x = x+1
        return -1