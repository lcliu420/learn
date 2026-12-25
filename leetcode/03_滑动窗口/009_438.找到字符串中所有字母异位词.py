"""
============================================================
438. 找到字符串中所有字母异位词
难度：中等
标签：哈希表、字符串、滑动窗口
============================================================

【题目描述】
给定字符串 s 和 p，返回 s 中所有与 p 互为字母异位词的子串的起始下标。

【题目要求】
子串中每种字母的出现次数必须与 p 相同。
允许重叠，结果顺序不限。

【示例 1】
输入：s = "cbaebabacd", p = "abc"
输出：[0, 6]
解释：从下标 0 和 6 开始的 cba 和 bac 均由 a、b、c 各一个组成。

【示例 2】
输入：s = "abab", p = "ab"
输出：[0, 1, 2]
解释：下标 0、1、2 对应的子串分别是 ab、ba、ab。

【数据范围】
1 <= s.length, p.length <= 3 * 10^4
s 和 p 仅包含小写字母

【复杂度分析】（参考，额外空间不含返回结果）
时间复杂度：O(n+m)
空间复杂度：O(1)
n、m 分别为两个字符串的长度，字母表大小固定。
============================================================
"""


class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        # dic_s 记录当前窗口的字母频次，dic_p 记录目标字符串的字母频次。
        dic_s = {}
        dic_p = {}
        for ch in p:
            dic_p[ch] = dic_p.get(ch, 0) + 1

        left = 0
        ans = []
        for right in range(len(s)):
            ch = s[right]
            dic_s[ch] = dic_s.get(ch, 0) + 1

            # 每轮只加入一个字母，窗口超过目标长度时，移出最左边一个字母即可。
            if right - left + 1 > len(p):
                ch = s[left]
                dic_s[ch] -= 1
                # 字典比较会检查所有键。计数归零时删除该键，避免多余的键导致匹配失败。
                if dic_s[ch] == 0:
                    del dic_s[ch]
                left += 1

            # 频次完全相同就说明长度也相同，left 即为这个异位词的起始下标。
            if dic_s == dic_p:
                ans.append(left)
        return ans


# ==================== ACM 输入输出 ====================

s = input()
p = input()
print(Solution().findAnagrams(s, p))

"""
预期输出仅列出一种合法答案。

测试输入：
cbaebabacd
abc

预期输出：
[0, 6]
"""
