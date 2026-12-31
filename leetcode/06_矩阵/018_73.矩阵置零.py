"""
============================================================
73. 矩阵置零
难度：中等
标签：数组、哈希表、矩阵
============================================================

【题目描述】
给定 m 行 n 列的矩阵 matrix，将每个零元素所在的整行和整列置零。

【题目要求】
原地修改矩阵，只有原始矩阵中的零能触发置零。

【示例 1】
输入：matrix = [
    [1, 1, 1],
    [1, 0, 1],
    [1, 1, 1]
]
输出：[
    [1, 0, 1],
    [0, 0, 0],
    [1, 0, 1]
]

【示例 2】
输入：matrix = [
    [0, 1, 2, 0],
    [3, 4, 5, 2],
    [1, 3, 1, 5]
]
输出：[
    [0, 0, 0, 0],
    [0, 4, 5, 0],
    [0, 3, 1, 0]
]

【数据范围】
m == matrix.length
n == matrix[0].length
1 <= m, n <= 200
-2^31 <= matrix[i][j] <= 2^31 - 1

【进阶】
一个直观的解决方案是使用 O(mn) 的额外空间，但这并不是一个好的解决方案。
一个简单的改进方案是使用 O(m + n) 的额外空间，但这仍然不是最好的解决方案。
你能想出一个仅使用常量空间的解决方案吗？

【复杂度分析】（参考，额外空间不含返回结果）
时间复杂度：O(m·n)
空间复杂度：O(1)
============================================================
"""

import sys

class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        m = len(matrix)
        n = len(matrix[0])
        row = set()
        col = set()

        for i in range(m):
            for j in range(n):
                if matrix[i][j] == 0:
                    row.add(i)
                    col.add(j)
        for i in range(m):
            for j in range(n):
                if i in row or j in col:
                    matrix[i][j] = 0


# ==================== ACM 输入输出 ====================

matrix = []
for line in sys.stdin:
    if not line.strip():
        break
    matrix.append(list(map(int, line.split())))
Solution().setZeroes(matrix)
print(matrix)

"""
矩阵每行占一行，元素用空格分隔。

测试输入：
1 1 1
1 0 1
1 1 1

预期输出：
[[1, 0, 1], [0, 0, 0], [1, 0, 1]]
"""
