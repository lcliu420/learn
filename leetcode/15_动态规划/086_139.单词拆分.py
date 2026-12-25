"""
============================================================
139. 单词拆分
难度：中等
标签：字典树、记忆化、数组、哈希表、字符串、动态规划
============================================================

【题目描述】
判断能否把字符串 s 拆分成若干个字典 wordDict 中的单词。

【题目要求】
同一单词可以多次使用，无须用完字典中的全部单词。

【示例 1】
输入：s = "leetcode", wordDict = ["leet", "code"]
输出：true
解释：返回 true 因为 "leetcode" 可以由 "leet" 和 "code" 拼接成。

【示例 2】
输入：s = "applepenapple", wordDict = ["apple", "pen"]
输出：true
解释：返回 true 因为 "applepenapple" 可以由 "apple" "pen" "apple" 拼接成。 注意，你可以重复使用字典中的单词。

【示例 3】
输入：s = "catsandog", wordDict = ["cats", "dog", "sand", "and", "cat"]
输出：false

【数据范围】
1 <= s.length <= 300
1 <= wordDict.length <= 1000
1 <= wordDict[i].length <= 20
s 和 wordDict[i] 仅由小写英文字母组成
wordDict 中的所有字符串 互不相同

【复杂度分析】（参考，额外空间不含返回结果）
时间复杂度：O(S+n·L)
空间复杂度：O(S+n)
n 为字符串长度，S 为词典总字符数，L 为最长单词长度。
============================================================
"""


class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        pass


# ==================== ACM 输入输出 ====================


"""
首行为字符串，次行为 JSON 格式的单词列表。

测试输入：
leetcode
["leet", "code"]

预期输出：
true
"""
