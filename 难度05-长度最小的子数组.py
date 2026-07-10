"""
209. Minimum Size Subarray Sum

Original Problem
----------------
Given an array of positive integers nums and a positive integer target, return
the minimal length of a subarray whose sum is greater than or equal to target.
If there is no such subarray, return 0 instead.

Example 1:
Input: target = 7, nums = [2,3,1,2,4,3]
Output: 2

Example 2:
Input: target = 4, nums = [1,4,4]
Output: 1

Example 3:
Input: target = 11, nums = [1,1,1,1,1,1,1,1]
Output: 0

Constraints:
- 1 <= target <= 10^9
- 1 <= nums.length <= 10^5
- 1 <= nums[i] <= 10^4


难度
----
5/10

这题的关键是看出 nums 里全是正整数。因为都是正数，窗口向右扩张时总和只会变大；
窗口从左边收缩时总和只会变小。所以可以用滑动窗口在线性时间内完成。


中文关键词
----------
positive integers:
正整数；大于 0 的整数，这题里 nums 中每个数都至少是 1。

subarray:
子数组；数组中连续的一段元素，不能跳着选。

minimal length:
最小长度；这题要求满足条件的连续子数组里，元素个数尽可能少。

greater than or equal to:
大于或等于；这题里表示子数组的和必须至少达到 target。

sliding window:
滑动窗口；用 left 和 right 维护一段连续区间，区间向右扩张或收缩。


中文逻辑
--------
维护一个窗口 nums[left ... right]，再用 window_sum 记录窗口里的数字和。

right 负责扩大窗口：
每次把 nums[right] 加入 window_sum。

当 window_sum >= target 时，说明当前窗口已经满足条件。
但题目要最短长度，所以此时要尝试缩小窗口：
1. 记录当前长度 right - left + 1。
2. 用 min_len 更新最短长度。
3. 从 window_sum 中减掉 nums[left]。
4. left 往右移动。

只要 window_sum 仍然 >= target，就继续缩小。
一旦 window_sum < target，说明当前窗口不能再缩了，再让 right 继续往右扩张。


为什么循环条件是 while window_sum >= target
------------------------------------------
这个 while 表示：
只要当前窗口已经达标，就不断尝试去掉左边元素，看能不能得到更短答案。

它不是 while left < right。
因为单个元素也可能满足 target，例如 target = 4, nums = [1,4,4]。
当窗口只有 [4] 时，left == right，但这仍然是合法答案。


例子
----
target = 7
nums = [2,3,1,2,4,3]

窗口扩张到 [2,3,1,2]，sum = 8，满足条件，长度 4。
缩小左边，去掉 2，变成 [3,1,2]，sum = 6，不满足，继续扩张。

扩张到 [3,1,2,4]，sum = 10，长度 4。
去掉 3，变成 [1,2,4]，sum = 7，长度 3。
再去掉 1，变成 [2,4]，sum = 6，不满足。

继续扩张到 [2,4,3]，sum = 9，长度 3。
去掉 2，变成 [4,3]，sum = 7，长度 2。

最终最短长度是 2。


常见错误
--------
1. 用双层循环枚举所有子数组，容易超时。
2. 忘记 nums[i] 都是正整数，没想到可以用滑动窗口。
3. window_sum >= target 时只更新一次，没有用 while 反复收缩。
4. 用 left < right 当收缩条件，漏掉单个元素满足 target 的情况。
5. 没找到答案时忘记返回 0。


复杂度
------
时间复杂度：O(n)
每个元素最多被 right 加入一次，也最多被 left 移出一次。

空间复杂度：O(1)
只使用 left、window_sum、min_len 等常数变量。


最终代码
--------
"""


class Solution(object):
    def minSubArrayLen(self, target, nums):
        """
        :type target: int
        :type nums: List[int]
        :rtype: int
        """
        left = 0
        window_sum = 0
        min_len = float('inf')

        for right in range(len(nums)):
            window_sum += nums[right]

            while window_sum >= target:
                current_len = right - left + 1
                min_len = min(min_len, current_len)

                window_sum -= nums[left]
                left += 1

        if min_len == float('inf'):
            return 0

        return min_len
