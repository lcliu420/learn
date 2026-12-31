"""
============================================================
48. 旋转图像
难度：中等
标签：数组、数学、矩阵
============================================================

【题目描述】
将 n × n 的方阵 matrix 顺时针旋转 90 度。

【题目要求】
必须原地旋转，不能使用另一个矩阵存放结果。

【示例 1】
输入：matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
输出：[
    [7, 4, 1],
    [8, 5, 2],
    [9, 6, 3]
]

【示例 2】
输入：matrix = [
    [5, 1, 9, 11],
    [2, 4, 8, 10],
    [13, 3, 6, 7],
    [15, 14, 12, 16]
]
输出：[
    [15, 13, 2, 5],
    [14, 3, 4, 1],
    [12, 6, 8, 9],
    [16, 7, 10, 11]
]

【数据范围】
n == matrix.length == matrix[i].length
1 <= n <= 20
-1000 <= matrix[i][j] <= 1000

【复杂度分析】（参考，额外空间不含返回结果）
时间复杂度：O(n²)
空间复杂度：O(1)
============================================================
"""

import sys

class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        n = len(matrix)
        for i in range(n - 1):
            for j in range(i + 1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        for row in matrix:
            row.reverse()



# ==================== ACM 输入输出 ====================

matrix = []
for line in sys.stdin:
    if not line.strip():
        break
    matrix.append(list(map(int, line.split())))
Solution().rotate(matrix)
for row in matrix:
    print(*row)

"""
矩阵每行占一行，元素用空格分隔。

测试输入：
1 2 3
4 5 6
7 8 9

预期输出：
[[7, 4, 1], [8, 5, 2], [9, 6, 3]]
"""
