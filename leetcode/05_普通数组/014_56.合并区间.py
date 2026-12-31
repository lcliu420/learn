"""
============================================================
56. 合并区间
难度：中等
标签：数组、排序
============================================================

【题目描述】
将 intervals 中互相重叠的闭区间合并，返回覆盖范围相同且互不重叠的区间。

【题目要求】
两个区间仅在端点相接也算重叠。

【示例 1】
输入：intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]
输出：[[1, 6], [8, 10], [15, 18]]
解释：区间 [1, 3] 和 [2, 6] 重叠, 将它们合并为 [1, 6].

【示例 2】
输入：intervals = [[1, 4], [4, 5]]
输出：[[1, 5]]
解释：区间 [1, 4] 和 [4, 5] 可被视为重叠区间。

【示例 3】
输入：intervals = [[4, 7], [1, 4]]
输出：[[1, 7]]
解释：区间 [1, 4] 和 [4, 7] 可被视为重叠区间。

【数据范围】
1 <= intervals.length <= 10^4
intervals[i].length == 2
0 <= start_i <= end_i <= 10^4

【复杂度分析】（参考，额外空间不含返回结果）
时间复杂度：O(n·log(n))
空间复杂度：O(n)
计入 Python 排序的辅助空间。
============================================================
"""

import json

class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        ans = []
        intervals.sort(key = lambda x : x[0])
        for interval in intervals:
            start = interval[0]
            end = interval[1]
            if not ans or ans[-1][1] < start:
                ans.append([start, end])
            else:
                ans[-1][1] = max(ans[-1][1], end)
        return ans


# ==================== ACM 输入输出 ====================

intervals = json.loads(input())
print(Solution().merge(intervals))

"""
区间列表用一行 JSON 二维数组表示。

测试输入：
[[1, 3], [2, 6], [8, 10], [15, 18]]

预期输出：
[[1, 6], [8, 10], [15, 18]]
"""
