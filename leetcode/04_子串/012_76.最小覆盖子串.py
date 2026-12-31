"""
============================================================
76. 最小覆盖子串
难度：困难
标签：哈希表、字符串、滑动窗口
============================================================

【题目描述】
在字符串 s 中找到能包含字符串 t 全部字符的最短连续子串。

【题目要求】
每种字符的次数都要足够，区分大小写。
无解返回空串，有解时最短答案唯一。

【示例 1】
输入：s = "ADOBECODEBANC", t = "ABC"
输出："BANC"
解释：最小覆盖子串 "BANC" 包含来自字符串 t 的 'A'、'B' 和 'C'。

【示例 2】
输入：s = "a", t = "a"
输出："a"
解释：整个字符串 s 是最小覆盖子串。

【示例 3】
输入：s = "a", t = "aa"
输出：""
解释：t 中两个字符 'a' 均应包含在 s 的子串中， 因此没有符合条件的子字符串，返回空字符串。

【数据范围】
m == s.length
n == t.length
1 <= m, n <= 10^5
s 和 t 由英文字母组成

【进阶】
你能设计一个在 O(m + n) 时间内解决此问题的算法吗？

【复杂度分析】（参考，额外空间不含返回结果）
时间复杂度：O(m+n)
空间复杂度：O(Σ)
m、n 分别为 s、t 的长度，Σ 为字符集大小。
============================================================
"""


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s) or not t:
            return ""

        # need 记录每种字符的最低需求，window 只统计窗口中与 t 有关的字符。
        need = {}
        window = {}
        for ch in t:
            need[ch] = need.get(ch, 0) + 1

        left = 0
        min_length = float('inf')
        start = 0
        # valid 统计出现次数已达标的字符种类数。例如 t = "AAB" 时，最多有 2 种达标。
        valid = 0

        for right in range(len(s)):
            ch = s[right]
            if ch in need:
                window[ch] = window.get(ch, 0) + 1
                # 只有从不足变为刚好达标时才加 1，多出的同类字符不重复计数。
                if window[ch] == need[ch]:
                    valid += 1

            # 所有字符都达标后，先记录当前答案，再尝试收缩左端，直到窗口无法覆盖 t。
            while valid == len(need):
                if right - left + 1 < min_length:
                    start = left
                    min_length = right - left + 1

                d = s[left]
                if d in need:
                    # 移出前若数量刚好够用，移出后就会缺少一种字符。
                    if window[d] == need[d]:
                        valid -= 1
                    window[d] -= 1
                left += 1

        if min_length == float('inf'):
            return ""
        return s[start:start+min_length]






# ==================== ACM 输入输出 ====================

s = input()
t = input()
print(Solution().minWindow(s, t))

"""
测试输入：
ADOBECODEBANC
ABC

预期输出：
BANC
"""
