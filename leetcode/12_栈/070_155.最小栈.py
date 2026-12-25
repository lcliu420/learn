"""
============================================================
155. 最小栈
难度：中等
标签：栈、设计
============================================================

【题目描述】
实现 MinStack，同时支持入栈、出栈、读取栈顶和读取当前最小值。

【题目要求】
push(val) 入栈，pop() 删除栈顶，top() 返回栈顶，getMin() 返回最小值。
每项操作都要求常数时间。

【示例 1】
输入：
["MinStack", "push", "push", "push", "getMin", "pop", "top", "getMin"]
[[], [-2], [0], [-3], [], [], [], []]
输出：[null, null, null, null, -3, null, 0, -2]
解释：弹出 -3 后，栈顶为 0，最小值变为 -2。

【数据范围】
-2^31 <= val <= 2^31 - 1
pop、top 和 getMin 操作总是在 非空栈 上调用
push, pop, top, and getMin最多被调用 3 * 10^4 次

【复杂度分析】（参考，额外空间不含返回结果）
时间复杂度：O(1)
空间复杂度：O(n)
n 为栈内元素个数。
============================================================
"""


class MinStack:
    def __init__(self):
        pass

    def push(self, value: int) -> None:
        pass

    def pop(self) -> None:
        pass

    def top(self) -> int:
        pass

    def getMin(self) -> int:
        pass


# ==================== ACM 输入输出 ====================


"""
第一行为操作名列表，第二行为对应的参数列表。构造和无返回值操作输出 null。

测试输入：
["MinStack", "push", "push", "push", "getMin", "pop", "top", "getMin"]
[[], [-2], [0], [-3], [], [], [], []]

预期输出：
[null, null, null, null, -3, null, 0, -2]
"""
