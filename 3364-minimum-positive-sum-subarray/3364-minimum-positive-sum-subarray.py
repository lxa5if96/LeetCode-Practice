class Solution(object):
    def minimumSumSubarray(self, nums, l, r):
        """
        :type nums: List[int]
        :type l: int
        :type r: int
        :rtype: int
        """
        n = len(nums)
        ans = float('inf')

        prefix = [0] * (n + 1)

        for i in range(n):
            prefix[i + 1] = prefix[i] + nums[i]

        for i in range(n):
            for length in range(l, r + 1):
                j = i + length

                if j <= n:
                    total = prefix[j] - prefix[i]

                    if total > 0:
                        ans = min(ans, total)

        return ans if ans != float('inf') else -1