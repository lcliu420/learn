"""
============================================================
72. 编辑距离
难度：中等
标签：字符串、动态规划
============================================================

【题目描述】
求把 word1 转换为 word2 所需的最少编辑次数。

【题目要求】
每次可插入、删除或替换一个字符，每次操作的代价均为 1。

【示例 1】
输入：word1 = "horse", word2 = "ros"
输出：3
解释：horse → rorse → rose → ros，共 3 次编辑。

【示例 2】
输入：word1 = "intention", word2 = "execution"
输出：5
解释：intention → inention → enention → exention → exection → execution，共 5 次编辑。

【数据范围】
0 <= word1.length, word2.length <= 500
word1 和 word2 由小写英文字母组成

【复杂度分析】（参考，额外空间不含返回结果）
时间复杂度：O(m·n)
空间复杂度：O(min(m,n))
m、n 为两个单词的长度。
============================================================
"""


class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        pass


# ==================== ACM 输入输出 ====================


"""
测试输入：
horse
ros

预期输出：
3
"""
