"""
============================================================
105. 从前序与中序遍历序列构造二叉树
难度：中等
标签：树、数组、哈希表、分治、二叉树
============================================================

【题目描述】
根据前序遍历 preorder 和中序遍历 inorder 重建二叉树，返回根节点。

【题目要求】
遍历序列来自同一棵树，节点值互不重复。

【示例 1】
输入：preorder = [3, 9, 20, 15, 7], inorder = [9, 3, 15, 20, 7]
输出：[3, 9, 20, null, null, 15, 7]

【示例 2】
输入：preorder = [-1], inorder = [-1]
输出：[-1]

【数据范围】
1 <= preorder.length <= 3000
inorder.length == preorder.length
-3000 <= preorder[i], inorder[i] <= 3000
preorder 和 inorder 均 无重复 元素
inorder 均出现在 preorder
preorder 保证 为二叉树的前序遍历序列
inorder 保证 为二叉树的中序遍历序列

【复杂度分析】（参考，额外空间不含返回结果）
时间复杂度：O(n)
空间复杂度：O(n)
============================================================
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        pass


# ==================== ACM 输入输出 ====================


"""
二叉树用层序数组表示，null 表示空节点。输入两行分别为前序和中序遍历，输出为层序数组。

测试输入：
3 9 20 15 7
9 3 15 20 7

预期输出：
[3, 9, 20, null, null, 15, 7]
"""
