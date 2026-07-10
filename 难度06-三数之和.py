"""
15. 3Sum

Original Problem
----------------
Given an integer array nums, return all the triplets
[nums[i], nums[j], nums[k]] such that i != j, i != k, and j != k, and
nums[i] + nums[j] + nums[k] == 0.

Notice that the solution set must not contain duplicate triplets.

Example 1:
Input: nums = [-1,0,1,2,-1,-4]
Output: [[-1,-1,2],[-1,0,1]]

Example 2:
Input: nums = [0,1,1]
Output: []

Example 3:
Input: nums = [0,0,0]
Output: [[0,0,0]]

Constraints:
- 3 <= nums.length <= 3000
- -10^5 <= nums[i] <= 10^5


难度
----
6/10

这题是中等偏经典的双指针题。难点不是相加，而是：
1. 如何把三数之和降成两数之和。
2. 如何避免重复三元组。
3. 如何理解排序后 left 和 right 的移动方向。


中文关键词
----------
3Sum:
三数之和；从数组中找三个不同位置的数字，让它们的和等于 0。

triplets:
三元组；这题里表示由三个数字组成的一组答案。

duplicate triplets:
重复三元组；数字内容相同的三元组，题目要求结果中不能重复出现。

solution set:
答案集合；所有满足条件且不重复的三元组组成的结果。

distinct:
不同的、互不重复的；这题里 distinct triplets 表示结果里的三元组不能重复。

two pointers:
双指针；用 left 和 right 在排序后的数组两端向中间扫描。


中文逻辑
--------
暴力做法是三层循环，枚举 i、j、k 三个位置，时间复杂度是 O(n^3)。
因为 nums.length 最大可以到 3000，所以三层循环会超时。

最优常用做法是：排序 + 固定一个数 + 双指针。

先排序：
nums.sort()

排序以后，数组从小到大排列。这样固定第一个数 nums[i] 后，问题就变成：
在 i 右边找两个数 nums[left] 和 nums[right]，让：

nums[i] + nums[left] + nums[right] == 0

如果 total 太小，说明需要更大的数，所以 left 往右移动。
如果 total 太大，说明需要更小的数，所以 right 往左移动。
如果 total 等于 0，就找到一组三元组。


为什么 i 只到 n - 3
-------------------
for i in range(n - 2)

因为 i 后面至少要留两个位置给 left 和 right。
最后一种合法形态是：

i      left      right
n-3    n-2       n-1

所以 i 最大只能是 n - 3。


去重逻辑
--------
这题最容易错的是重复答案。

第一层去重：
如果 nums[i] 和 nums[i - 1] 相同，说明这个固定数之前已经处理过，直接跳过。

例如：
[-4, -1, -1, 0, 1, 2]
      i   i

第二个 -1 作为固定数时，会产生重复三元组，所以跳过。

第二层去重：
当找到一个答案后，left 和 right 都要移动。
移动以后，如果新的 nums[left] 和刚才一样，就继续跳过。
如果新的 nums[right] 和刚才一样，也继续跳过。


例子
----
nums = [-1,0,1,2,-1,-4]
排序后：
[-4,-1,-1,0,1,2]

固定 -1：
left 指向 -1，right 指向 2。

total = -1 + -1 + 2 = 0
得到 [-1,-1,2]

继续移动：
left 指向 0，right 指向 1。

total = -1 + 0 + 1 = 0
得到 [-1,0,1]

最后结果：
[[-1,-1,2],[-1,0,1]]


常见错误
--------
1. 忘记排序，导致 left/right 移动没有方向依据。
2. 找到答案后没有给 left 和 right 去重，导致重复三元组。
3. 只给 i 去重，没有给 left/right 去重。
4. range 写到 n，导致 left 或 right 没有足够位置。
5. total < 0 时移动 right，这是反的；排序后 total 太小应该移动 left。


复杂度
------
时间复杂度：O(n^2)
排序是 O(n log n)，外层 i 是 O(n)，内层双指针总共是 O(n)，整体主导是 O(n^2)。

空间复杂度：O(1)
不计算返回答案时，只用了几个指针变量。排序本身的额外空间取决于语言实现。


最终代码
--------
"""


class Solution(object):
    def threeSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        nums.sort()
        res = []
        n = len(nums)

        for i in range(n - 2):
            if nums[i] > 0:
                break

            if i > 0 and nums[i] == nums[i - 1]:
                continue

            left = i + 1
            right = n - 1

            while left < right:
                total = nums[i] + nums[left] + nums[right]

                if total == 0:
                    res.append([nums[i], nums[left], nums[right]])

                    left += 1
                    right -= 1

                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1

                elif total < 0:
                    left += 1
                else:
                    right -= 1

        return res
