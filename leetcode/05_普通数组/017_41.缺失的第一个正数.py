"""
============================================================
41. 缺失的第一个正数
难度：困难
标签：数组、哈希表
============================================================

【题目描述】
给定未排序的整数数组 nums，返回其中没有出现的最小正整数。

【题目要求】
时间复杂度必须为 O(n)，额外空间必须为 O(1)。

【示例 1】
输入：nums = [1, 2, 0]
输出：3
解释：范围 [1, 2] 中的数字都在数组中。

【示例 2】
输入：nums = [3, 4, -1, 1]
输出：2
解释：1 在数组中，但 2 没有。

【示例 3】
输入：nums = [7, 8, 9, 11, 12]
输出：1
解释：最小的正数 1 没有出现。

【数据范围】
1 <= nums.length <= 10^5
-2^31 <= nums[i] <= 2^31 - 1

【复杂度分析】（参考，额外空间不含返回结果）
时间复杂度：O(n)
空间复杂度：O(1)
============================================================
"""


class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        n = len(nums)
        for i in range(n):
            while 1 <= nums[i] <= n:
                j = nums[i] - 1
                if nums[i] == nums[j]:
                    break
                nums[i], nums[j] = nums[j], nums[i]
        for i in range(n):
            if nums[i] != i + 1:
                return i + 1
        return n + 1



# ==================== ACM 输入输出 ====================

nums = list(map(int, input().split()))
print(Solution().firstMissingPositive(nums))

"""
测试输入：
1 2 0

预期输出：
3
"""
