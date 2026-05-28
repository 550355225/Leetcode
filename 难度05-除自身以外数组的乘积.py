"""
238. Product of Array Except Self

Original Problem
----------------
Given an integer array nums, return an array answer such that answer[i] is
equal to the product of all the elements of nums except nums[i].

The product of any prefix or suffix of nums is guaranteed to fit in a 32-bit
integer.

You must write an algorithm that runs in O(n) time and without using the
division operation.

Example 1:
Input: nums = [1,2,3,4]
Output: [24,12,8,6]

Example 2:
Input: nums = [-1,1,0,-3,3]
Output: [0,0,9,0,0]

Constraints:
- 2 <= nums.length <= 10^5
- -30 <= nums[i] <= 30
- The product of any prefix or suffix of nums is guaranteed to fit in a
  32-bit integer.

Follow up:
Can you solve the problem in O(1) extra space complexity?
The output array does not count as extra space for space complexity analysis.


难度
----
5/10

这题的核心是：

answer[i] = nums[i] 左边所有数的乘积 * nums[i] 右边所有数的乘积

题目要求 O(n) 时间，并且不能用除法。
所以不能先算总乘积再除以 nums[i]。
而且数组里可能有 0，用除法也容易出问题。


中文关键词
----------
product:
乘积；一组数字全部相乘得到的结果。

except:
除了；题目里表示 answer[i] 要包含 nums 中除了 nums[i] 以外的所有元素。

prefix:
前缀；某个位置左边的一段元素，通常指从数组开头到当前位置前面的部分。

suffix:
后缀；某个位置右边的一段元素，通常指从当前位置后面到数组末尾的部分。

guaranteed:
保证；题目承诺某个条件一定成立，不需要自己额外验证。

32-bit integer:
32 位整数；通常表示结果能放进普通整数范围内。

division operation:
除法操作；这题明确要求不能用除法来做。


中文逻辑
--------
题目给一个数组 nums，要返回一个新数组 answer。

每个 answer[i] 等于：

nums 中除了 nums[i] 自己以外，其他所有数字的乘积。

例如：

nums = [1, 2, 3, 4]

那么：

- answer[0] = 2 * 3 * 4 = 24
- answer[1] = 1 * 3 * 4 = 12
- answer[2] = 1 * 2 * 4 = 8
- answer[3] = 1 * 2 * 3 = 6

所以结果是：

[24, 12, 8, 6]


你的暴力想法
------------
你的想法是：

对每个位置 i：

1. 重新算 i 左边所有数的乘积 res_left。
2. 重新算 i 右边所有数的乘积 res_right。
3. answer[i] = res_left * res_right。

这个想法逻辑是对的，非常适合理解题意。

但是如果每个 i 都重新算左边和右边，会重复计算很多次。
外层遍历 n 个位置，每个位置又可能扫描左右两边。
时间复杂度是 O(n^2)，不符合题目要求的 O(n)。

另外写暴力版本时要注意：

- 左边范围应该是 range(0, i)，不能写 range(0, i - 1)。
- 右边范围应该从 i + 1 开始，不能把 nums[i] 自己乘进去。
- 如果 results 是空列表，就不能直接 results[i] = ...，要么先创建固定长度，
  要么使用 append。


最佳思路：两次遍历
------------------
最佳常见解法是两次遍历：

第一遍从左到右：

把每个位置左边所有数的乘积放进 answer[i]。

第二遍从右到左：

再把每个位置右边所有数的乘积乘到 answer[i] 上。

这样每个位置只处理常数次，时间复杂度就是 O(n)。


第一遍：存左边乘积
------------------
初始化：

answer = [1] * n
left_product = 1

left_product 表示当前位置左边所有数的乘积。

每到一个位置 i：

1. 先把 left_product 放进 answer[i]。
2. 再把 nums[i] 乘进 left_product，留给下一个位置使用。

顺序不能反。

必须是：

answer[i] = left_product
left_product *= nums[i]

不能写成：

left_product *= nums[i]
answer[i] = left_product

因为 answer[i] 要的是 nums[i] 左边的乘积，不能包含 nums[i] 自己。

一句话记：

先存左边，不含自己；再乘自己，给下一个位置用。


第二遍：乘右边乘积
------------------
初始化：

right_product = 1

right_product 表示当前位置右边所有数的乘积。

从右往左遍历：

1. answer[i] 目前已经是左边乘积。
2. 再乘上 right_product，得到最终 answer[i]。
3. 然后把 nums[i] 乘进 right_product，留给左边的位置使用。

顺序同样不能反。

必须先使用 right_product，再更新 right_product。
这样才不会把 nums[i] 自己乘进去。


短数组例子：[1, 2]
------------------
nums = [1, 2]

初始化：

answer = [1, 1]

第一遍从左到右：

- i = 0，answer[0] = 1，left_product *= nums[0] 后还是 1。
- i = 1，answer[1] = 1，left_product *= nums[1] 后变成 2。

第一遍结束：

answer = [1, 1]

这只是左边乘积，不是最终答案。

第二遍从右到左：

- i = 1，answer[1] *= 1，还是 1；right_product *= nums[1]，变成 2。
- i = 0，answer[0] *= 2，变成 2；right_product *= nums[0]，还是 2。

最终：

answer = [2, 1]

含义是：

- answer[0] = 除了 nums[0]，剩下 nums[1] = 2。
- answer[1] = 除了 nums[1]，剩下 nums[0] = 1。


长数组例子：[2, 3, 4, 5, 6]
----------------------------
nums = [2, 3, 4, 5, 6]

第一遍从左到右，记录左边乘积。

开始：

answer = [1, 1, 1, 1, 1]
left_product = 1

逐步变化：

- i = 0，answer[0] = 1，left_product = 1 * 2 = 2。
- i = 1，answer[1] = 2，left_product = 2 * 3 = 6。
- i = 2，answer[2] = 6，left_product = 6 * 4 = 24。
- i = 3，answer[3] = 24，left_product = 24 * 5 = 120。
- i = 4，answer[4] = 120，left_product = 120 * 6 = 720。

第一遍结束：

answer = [1, 2, 6, 24, 120]

它表示：

- 下标 0 左边没有数，乘积是 1。
- 下标 1 左边是 2，乘积是 2。
- 下标 2 左边是 2 * 3 = 6。
- 下标 3 左边是 2 * 3 * 4 = 24。
- 下标 4 左边是 2 * 3 * 4 * 5 = 120。

第二遍从右到左，乘上右边乘积。

开始：

right_product = 1
answer = [1, 2, 6, 24, 120]

逐步变化：

- i = 4，answer[4] = 120 * 1 = 120，right_product = 1 * 6 = 6。
- i = 3，answer[3] = 24 * 6 = 144，right_product = 6 * 5 = 30。
- i = 2，answer[2] = 6 * 30 = 180，right_product = 30 * 4 = 120。
- i = 1，answer[1] = 2 * 120 = 240，right_product = 120 * 3 = 360。
- i = 0，answer[0] = 1 * 360 = 360，right_product = 360 * 2 = 720。

最终：

answer = [360, 240, 180, 144, 120]

检查：

- answer[0] = 3 * 4 * 5 * 6 = 360。
- answer[1] = 2 * 4 * 5 * 6 = 240。
- answer[2] = 2 * 3 * 5 * 6 = 180。
- answer[3] = 2 * 3 * 4 * 6 = 144。
- answer[4] = 2 * 3 * 4 * 5 = 120。


复杂度
------
时间复杂度：O(n)

第一遍从左到右 O(n)，第二遍从右到左 O(n)，合起来还是 O(n)。

空间复杂度：O(1) 额外空间

除了输出数组 answer 以外，只用了 left_product 和 right_product 两个变量。
题目的 follow up 说明输出数组不算额外空间。


常见错误
--------
1. 使用除法。
   题目明确要求不能用 division operation。

2. 第一遍时先更新 left_product，再写入 answer[i]。
   这样会把 nums[i] 自己乘进去。

3. 第二遍时先更新 right_product，再乘 answer[i]。
   这样也会把 nums[i] 自己乘进去。

4. 暴力解法每次重新算左右乘积。
   逻辑正确，但时间复杂度是 O(n^2)，不符合题目要求。

5. 忘记左边或右边没有元素时，乘积应该当作 1。
   所以 left_product 和 right_product 都从 1 开始。


最终代码
--------
"""


class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        n = len(nums)
        answer = [1] * n

        left_product = 1
        for i in range(n):
            answer[i] = left_product
            left_product *= nums[i]

        right_product = 1
        for i in range(n - 1, -1, -1):
            answer[i] *= right_product
            right_product *= nums[i]

        return answer
