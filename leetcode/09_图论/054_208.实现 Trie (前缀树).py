"""
============================================================
208. 实现 Trie (前缀树)
难度：中等
标签：设计、字典树、哈希表、字符串
============================================================

【题目描述】
实现前缀树 Trie，支持插入单词、查找完整单词和查找前缀。

【题目要求】
insert(word) 插入单词，search(word) 判断完整单词是否已插入，startsWith(prefix) 判断是否有已插入的单词以该前缀开头。

【示例 1】
输入：
["Trie", "insert", "search", "search", "startsWith", "insert", "search"]
[[], ["apple"], ["apple"], ["app"], ["app"], ["app"], ["app"]]
输出：[null, null, true, false, true, null, true]
解释：插入 apple 后，app 是有效前缀。单独插入 app 后，它也成为完整单词。

【数据范围】
1 <= word.length, prefix.length <= 2000
word 和 prefix 仅由小写英文字母组成
insert、search 和 startsWith 调用次数 总计 不超过 3 * 10^4 次

【复杂度分析】（参考，额外空间不含返回结果）
时间复杂度：O(L)
空间复杂度：O(S)
L 为本次操作的字符串长度，S 为已插入单词总长度。
============================================================
"""


class Trie:
    def __init__(self):
        pass

    def insert(self, word: str) -> None:
        pass

    def search(self, word: str) -> bool:
        pass

    def startsWith(self, prefix: str) -> bool:
        pass


# ==================== ACM 输入输出 ====================


"""
第一行为操作名列表，第二行为对应的参数列表。构造和无返回值操作输出 null。

测试输入：
["Trie", "insert", "search", "search", "startsWith", "insert", "search"]
[[], ["apple"], ["apple"], ["app"], ["app"], ["app"], ["app"]]

预期输出：
[null, null, true, false, true, null, true]
"""
