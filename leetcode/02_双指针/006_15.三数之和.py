"""
============================================================
15. 三数之和
难度：中等
标签：数组、双指针、排序
============================================================

【题目描述】
给定一个整数数组 nums，找出所有满足以下条件的三元组：
nums[i] + nums[j] + nums[k] == 0。

【题目要求】
三个下标 i、j、k 必须互不相同。
结果中不能包含重复的三元组，三元组内部和结果列表的顺序均不限。

【示例 1】
输入：nums = [-1, 0, 1, 2, -1, -4]
输出：[[-1, -1, 2], [-1, 0, 1]]
解释：两个位置上的 -1 都能与 0 和 1 配对，但 [-1, 0, 1] 只保留一次。

【示例 2】
输入：nums = [0, 1, 1]
输出：[]
解释：唯一可选的三个数之和为 2。

【示例 3】
输入：nums = [0, 0, 0]
输出：[[0, 0, 0]]
解释：三个 0 的下标不同，可以组成一个三元组。

【复杂度分析】
时间复杂度：O(n²)
空间复杂度：O(n)（计入 Python 排序的辅助空间，忽略返回结果）
============================================================
"""


class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        n = len(nums)
        res = []
        for i in range(n-2):
            # 排序后，若第一个数已经为正，后面的数也都为正。
            if nums[i] > 0:
                break
            # 跳过重复的第一个数，避免再次找到相同的三元组。
            if i > 0 and nums[i-1] == nums[i]:
                continue
            left = i + 1
            right = n - 1
            while left < right:
                sum = nums[i] + nums[left] + nums[right]
                # 和偏小时增大左侧的数，和偏大时减小右侧的数。
                if sum < 0:
                    left += 1
                elif sum > 0:
                    right -= 1
                else:
                    res.append([nums[i], nums[left], nums[right]])
                    # 找到一组解后，先跳过两端的重复值，再向内移动两个指针。
                    while left < right and nums[left] == nums[left+1]:
                        left += 1
                    while left < right and nums[right-1] == nums[right]:
                        right -= 1
                    left += 1
                    right -= 1
        return res


# ==================== ACM 输入输出 ====================

nums = list(map(int, input().split()))
print(Solution().threeSum(nums))

"""
测试输入：
-1 0 1 2 -1 -4

预期输出：
[[-1, -1, 2], [-1, 0, 1]]
"""
