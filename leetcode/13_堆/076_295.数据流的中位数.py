"""
============================================================
295. 数据流的中位数
难度：困难
标签：设计、双指针、数据流、排序、堆（优先队列）
============================================================

【题目描述】
实现 MedianFinder，用 addNum(num) 添加整数，用 findMedian() 查询当前中位数。

【题目要求】
元素总数为偶数时返回中间两数的平均值。
允许误差为 10^-5。

【示例 1】
输入：
["MedianFinder", "addNum", "addNum", "findMedian", "addNum", "findMedian"]
[[], [1], [2], [], [3], []]
输出：[null, null, null, 1.5, null, 2.0]
解释：前两个数的中位数是 1.5，加入 3 后中位数变为 2。

【数据范围】
-10^5 <= num <= 10^5
在调用 findMedian 之前，数据结构中至少有一个元素
最多 5 * 10^4 次调用 addNum 和 findMedian

【复杂度分析】（参考，额外空间不含返回结果）
时间复杂度：O(log(n+1))
空间复杂度：O(n)
添加为 O(log(n + 1))，查询为 O(1)，n 为已添加的元素数。
============================================================
"""


class MedianFinder:
    def __init__(self):
        pass

    def addNum(self, num: int) -> None:
        pass

    def findMedian(self) -> float:
        pass


# ==================== ACM 输入输出 ====================


"""
第一行为操作名列表，第二行为对应的参数列表。构造和无返回值操作输出 null。

测试输入：
["MedianFinder", "addNum", "addNum", "findMedian", "addNum", "findMedian"]
[[], [1], [2], [], [3], []]

预期输出：
[null, null, null, 1.5, null, 2.0]
"""
