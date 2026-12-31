"""
============================================================
240. 搜索二维矩阵 II
难度：中等
标签：数组、二分查找、分治、矩阵
============================================================

【题目描述】
在 m × n 的整数矩阵 matrix 中查找 target，返回是否存在。

【题目要求】
每行从左到右递增，每列从上到下递增。

【示例 1】
输入：matrix = [
    [1, 4, 7, 11, 15],
    [2, 5, 8, 12, 19],
    [3, 6, 9, 16, 22],
    [10, 13, 14, 17, 24],
    [18, 21, 23, 26, 30]
], target = 5
输出：true

【示例 2】
输入：matrix = [
    [1, 4, 7, 11, 15],
    [2, 5, 8, 12, 19],
    [3, 6, 9, 16, 22],
    [10, 13, 14, 17, 24],
    [18, 21, 23, 26, 30]
], target = 20
输出：false

【数据范围】
m == matrix.length
n == matrix[i].length
1 <= n, m <= 300
-10^9 <= matrix[i][j] <= 10^9
每行的所有元素从左到右升序排列
每列的所有元素从上到下升序排列
-10^9 <= target <= 10^9

【复杂度分析】（参考，额外空间不含返回结果）
时间复杂度：O(m+n)
空间复杂度：O(1)
============================================================
"""

import sys

class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        i = 0
        j = n - 1
        while i <= m - 1 and j >= 0:
            if matrix[i][j] > target:
                j -= 1
            elif matrix[i][j] < target:
                i += 1
            else:
                return True

        return False


# ==================== ACM 输入输出 ====================

matrix = []
for line in sys.stdin:
    if not line.strip():
        break
    matrix.append(list(map(int, line.split())))
target = matrix.pop()[0]
print(Solution().searchMatrix(matrix, target))

"""
矩阵每行占一行，元素用空格分隔。最后一行为额外参数。

测试输入：
1 4 7 11 15
2 5 8 12 19
3 6 9 16 22
10 13 14 17 24
18 21 23 26 30
5

预期输出：
true
"""
