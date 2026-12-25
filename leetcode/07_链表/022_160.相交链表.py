"""
============================================================
160. 相交链表
难度：简单
标签：哈希表、链表、双指针
============================================================

【题目描述】
给定两条无环单链表的头节点 headA 和 headB，返回它们的首个公共节点。

【题目要求】
相交指共享同一节点对象，仅值相等不算相交。
无交点返回 null，保留原链表结构。

【示例 1】
输入：intersectVal = 8, listA = [4, 1, 8, 4, 5], listB = [5, 6, 1, 8, 4, 5], skipA = 2, skipB = 3
输出：Intersected at '8'
解释：两条链表在值为 8 的节点首次相交，后面的 4 和 5 也共享节点。

【示例 2】
输入：intersectVal = 2, listA = [1, 9, 1, 2, 4], listB = [3, 2, 4], skipA = 3, skipB = 1
输出：Intersected at '2'
解释：从 A 跳过 3 个节点，从 B 跳过 1 个节点，到达同一个值为 2 的节点。

【示例 3】
输入：intersectVal = 0, listA = [2, 6, 4], listB = [1, 5], skipA = 3, skipB = 2
输出：No intersection
解释：两条链表没有公共节点，返回 null。

【数据范围】
listA 中节点数目为 m
listB 中节点数目为 n
1 <= m, n <= 3 * 10^4
1 <= Node.val <= 10^5
0 <= skipA <= m
0 <= skipB <= n
如果 listA 和 listB 没有交点，intersectVal 为 0
如果 listA 和 listB 有交点，intersectVal == listA[skipA] == listB[skipB]

【进阶】
你能否设计一个时间复杂度 O(m + n)、仅用 O(1) 内存的解决方案？

【复杂度分析】（参考，额外空间不含返回结果）
时间复杂度：O(m+n)
空间复杂度：O(1)
m、n 为两条链表的长度。
============================================================
"""


from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        pass


# ==================== ACM 输入输出 ====================


"""
依次输入 intersectVal、listA、listB、skipA、skipB。交点值为 0 表示无交点。
两表各跳过指定数量的节点后共享同一段后缀。输出交点值，无交点输出 null。

测试输入：
8
4 1 8 4 5
5 6 1 8 4 5
2
3

预期输出：
8
"""
