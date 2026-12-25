"""
============================================================
42. 接雨水
难度：困难
标签：栈、数组、双指针、动态规划、单调栈
============================================================

【题目描述】
数组 height 表示一排宽度为 1 的柱子的高度，求下雨后能积存的雨水总量。

【题目要求】
柱子紧密相邻，水可从两端流走，积水量按单位方格计算。

【示例 1】
输入：height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
输出：6
解释：下标 2、4、5、6、9 分别积水 1、1、2、1、1 个单位，合计 6。

【示例 2】
输入：height = [4, 2, 0, 3, 2, 5]
输出：9

【数据范围】
n == height.length
1 <= n <= 2 * 10^4
0 <= height[i] <= 10^5

【复杂度分析】（前缀最大值与后缀最大值）
时间复杂度：O(n)
空间复杂度：O(n)（两个长度为 n 的辅助数组）
============================================================
"""


class Solution:
    def trap(self, height: list[int]) -> int:
        n = len(height)
        ans = 0

        # 初始化左右指针
        left = 0
        right = n - 1

        # 记录左右两侧已经遍历过的最大高度
        left_max = 0
        right_max = 0

        while left <= right:
            # 更新左右两侧的最大高度
            left_max = max(left_max, height[left])
            right_max = max(right_max, height[right])

            # 左侧最大高度较小，计算左指针位置的积水量
            if left_max < right_max:
                ans += left_max - height[left]
                left += 1

            # 右侧最大高度较小或相等，计算右指针位置的积水量
            else:
                ans += right_max - height[right]
                right -= 1

        return ans

# ==================== ACM 输入输出 ====================

height = list(map(int, input().split()))
print(Solution().trap(height))

"""
测试输入：
0 1 0 2 1 0 1 3 2 1 2 1

预期输出：
6
"""
