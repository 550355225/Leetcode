"""
1. Two Sum

Original Problem
----------------
Given an array of integers nums and an integer target, return indices of the
two numbers such that they add up to target.

You may assume that each input would have exactly one solution, and you may not
use the same element twice.

You can return the answer in any order.

Example 1:
Input: nums = [2,7,11,15], target = 9
Output: [0,1]
Explanation: Because nums[0] + nums[1] == 9, we return [0, 1].

Example 2:
Input: nums = [3,2,4], target = 6
Output: [1,2]

Example 3:
Input: nums = [3,3], target = 6
Output: [0,1]

Constraints:
- 2 <= nums.length <= 10^4
- -10^9 <= nums[i] <= 10^9
- -10^9 <= target <= 10^9
- Only one valid answer exists.

Follow-up:
Can you come up with an algorithm that is less than O(n^2) time complexity?


难度
----
2/10

这题的核心是：对当前数字 num，去找它需要的另一个数字 target - num。
为了快速知道某个数字以前有没有出现过，使用字典保存已经看过的数字和下标。


中文关键词
----------
two sum:
两数之和；从数组中找两个不同位置的数字，使它们相加等于 target。

indices:
下标的复数；表示多个位置编号。这题返回的是两个数字的位置，不是数字本身。

target:
目标值；题目要求两个数字相加后正好等于这个值。

complement:
补数；为了凑出 target，当前数字 num 需要的另一个数字是 target - num。

hash map:
哈希表；Python 里通常用 dict 实现，用来快速查找某个数字是否已经出现过。

enumerate:
Python 遍历工具；同时拿到元素的下标和值，例如 for i, num in enumerate(nums)。

same element:
同一个元素；这题要求不能把同一个位置的数字用两次。


本题推荐代码用法
----------------
这题推荐使用字典：

seen = {}

字典里保存：

数字 -> 这个数字的下标

例如：

seen = {
    2: 0
}

表示数字 2 在下标 0 出现过。

遍历数组时推荐使用 enumerate：

for i, num in enumerate(nums):
    ...

enumerate 是用来遍历时同时拿到下标和值的。
例如：

nums = [2, 7, 11, 15]

for i, num in enumerate(nums):
    print(i, num)

每一轮会得到：
- 第 1 轮：i = 0, num = 2
- 第 2 轮：i = 1, num = 7
- 第 3 轮：i = 2, num = 11
- 第 4 轮：i = 3, num = 15

这题必须返回下标，所以需要 enumerate。


中文逻辑
--------
遍历每一个数字 num。

当前数字需要的另一个数字是：

key = target - num

如果 key 已经在 seen 里，说明以前出现过一个数字 key，现在的 num 和它相加
正好等于 target。

此时返回：

[seen[key], i]

如果 key 不在 seen 里，就把当前数字和下标存起来：

seen[num] = i

注意顺序一定是先查 key，再存 num。
这样可以避免当前数字和自己配对。

例如：
nums = [3, 3]
target = 6

第 1 轮：
num = 3, i = 0
key = 3
seen 里还没有 3，所以存 seen[3] = 0

第 2 轮：
num = 3, i = 1
key = 3
seen 里有 3，说明下标 0 的 3 和下标 1 的 3 能相加得到 6。
返回 [0, 1]。


常见错误
--------
1. 返回数字本身，而不是返回下标。
2. 用 key in nums 在列表里查找，外面又遍历一层，整体接近 O(n^2)。
3. 没有保存下标，导致找到数字后不知道它的位置。
4. 先存当前 num 再查 key，可能会让一个数字和自己配对。
5. 忘记题目保证 exactly one solution，所以找到答案后可以直接 return。


复杂度
------
时间复杂度：O(n)
每个数字最多处理一次，字典查找平均是 O(1)。

空间复杂度：O(n)
最坏情况下，需要把很多已经看过的数字存进字典。


最终代码
--------
"""


class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        seen = {}

        for i, num in enumerate(nums):
            key = target - num

            if key in seen:
                return [seen[key], i]

            seen[num] = i
