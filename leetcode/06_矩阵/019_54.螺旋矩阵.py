"""
============================================================
54. 螺旋矩阵
难度：中等
标签：数组、矩阵、模拟
============================================================

【题目描述】
从矩阵 matrix 左上角开始，按顺时针螺旋顺序返回所有元素。

【题目要求】
初始方向向右，由外向内，每个位置恰好访问一次。

【示例 1】
输入：matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
输出：[1, 2, 3, 6, 9, 8, 7, 4, 5]

【示例 2】
输入：matrix = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12]
]
输出：[1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]

【数据范围】
m == matrix.length
n == matrix[i].length
1 <= m, n <= 10
-100 <= matrix[i][j] <= 100

【复杂度分析】（参考，额外空间不含返回结果）
时间复杂度：O(m·n)
空间复杂度：O(1)
============================================================
"""

import sys

class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        m = len(matrix)
        n = len(matrix[0])
        left = 0
        right = n - 1
        top = 0
        bottom = m - 1
        ans = []
        while left <= right and top <= bottom:
            for j in range(left, right + 1):
                ans.append(matrix[top][j])
            top += 1
            for i in range(top, bottom + 1):
                ans.append(matrix[i][right])
            right -= 1
            if top <= bottom:
                for j in range(right, left - 1, -1):
                    ans.append(matrix[bottom][j])
                bottom -= 1
            if left <= right:
                for i in range(bottom, top - 1, -1):
                    ans.append(matrix[i][left])
                left += 1
        return ans


# ==================== ACM 输入输出 ====================

matrix = []
for line in sys.stdin:
    if not line.strip():
        break
    matrix.append(list(map(int, line.split())))
print(Solution().spiralOrder(matrix))

"""
矩阵每行占一行，元素用空格分隔。

测试输入：
1 2 3
4 5 6
7 8 9

预期输出：
[1, 2, 3, 6, 9, 8, 7, 4, 5]
"""
