"""
============================================================
283. 移动零
难度：简单
标签：数组、双指针
============================================================

【题目描述】
给定一个数组 nums，将所有 0 移到数组末尾，保持非零元素的相对顺序。

【题目要求】
必须原地修改数组，不能复制数组。

【示例 1】
输入：nums = [0, 1, 0, 3, 12]
输出：[1, 3, 12, 0, 0]

【示例 2】
输入：nums = [0]
输出：[0]

【复杂度分析】
时间复杂度：O(n)
空间复杂度：O(1)
============================================================
"""


class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # slow 指向下一个非零元素应放置的位置。
        slow = 0
        fast = 0
        for fast in range(len(nums)):
            if nums[fast] != 0:
                # 按遍历顺序把非零元素放到前面，保持它们的相对顺序。
                nums[fast], nums[slow] = nums[slow], nums[fast]
                slow += 1


# ==================== ACM 输入输出 ====================

nums = list(map(int, input().split()))
Solution().moveZeroes(nums)
print(nums)

"""
测试输入：
0 1 0 3 12

预期输出：
[1, 3, 12, 0, 0]
"""
