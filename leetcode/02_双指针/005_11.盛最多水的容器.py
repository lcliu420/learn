"""
============================================================
11. 盛最多水的容器
难度：中等
标签：数组、双指针、贪心
============================================================

【题目描述】
给定一个整数数组 height，第 i 条垂线的两个端点为 (i, 0) 和 (i, height[i])。
选出两条垂线，与 x 轴共同构成容器，返回容器能装下的最大水量。

【题目要求】
容器不能倾斜。

【示例 1】
输入：height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
输出：49
解释：选择下标 1 和 8 处的垂线，宽度为 7，水面高度为 7，水量为 49。

【示例 2】
输入：height = [1, 1]
输出：1

【复杂度分析】
时间复杂度：O(n)
空间复杂度：O(1)
============================================================
"""


class Solution:
    def maxArea(self, height: list[int]) -> int:
        res = 0
        n = len(height)
        left = 0
        right = n - 1
        while left < right:
            # 水面高度由较短的垂线决定，宽度为两条垂线的下标差。
            weight = min(height[left], height[right]) * (right - left)
            res = max(weight, res)
            # 保留短边只会让宽度变小，水面也无法升高，因此移动短边。
            if height[left] > height[right]:
                right -= 1
            else:
                left += 1
        return res


# ==================== ACM 输入输出 ====================

height = list(map(int, input().split()))
print(Solution().maxArea(height))

"""
测试输入：
1 8 6 2 5 4 8 3 7

预期输出：
49
"""
