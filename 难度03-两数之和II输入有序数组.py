"""
167. Two Sum II - Input Array Is Sorted

Original Problem
----------------
Given a 1-indexed array of integers numbers that is already sorted in
non-decreasing order, find two numbers such that they add up to a specific
target number. Let these two numbers be numbers[index1] and numbers[index2]
where 1 <= index1 < index2 <= numbers.length.

Return the indices of the two numbers, index1 and index2, each incremented by
one, as an integer array [index1, index2] of length 2.

The tests are generated such that there is exactly one solution. You may not
use the same element twice.

Your solution must use only constant extra space.

Example 1:
Input: numbers = [2,7,11,15], target = 9
Output: [1,2]
Explanation: The sum of 2 and 7 is 9. Therefore, index1 = 1, index2 = 2.
We return [1, 2].

Example 2:
Input: numbers = [2,3,4], target = 6
Output: [1,3]

Example 3:
Input: numbers = [-1,0], target = -1
Output: [1,2]

Constraints:
- 2 <= numbers.length <= 3 * 10^4
- -1000 <= numbers[i] <= 1000
- numbers is sorted in non-decreasing order.
- -1000 <= target <= 1000
- The tests are generated such that there is exactly one solution.


难度
----
3/10

这题比普通 Two Sum 多了一个重要条件：数组已经排好序。因为有序，所以可以不用
哈希表，直接用双指针，并且满足题目要求的 constant extra space。


中文关键词
----------
1-indexed:
从 1 开始编号；题目返回的 index1 和 index2 要比 Python 下标多 1。

indices:
下标的复数；表示多个位置编号。

incremented by one:
增加 1；这题里表示返回答案时要把 Python 的 0-based 下标加 1。

add up to:
加起来等于；这题里表示两个数的和等于 target。

target:
目标值；题目要求两个数字相加后正好等于这个值。

same element:
同一个元素；这题要求不能把同一个位置的数字用两次。

exactly one solution:
恰好一个答案；题目保证一定存在且只存在一组满足条件的下标。

constant extra space:
常数额外空间；不能使用随着输入变大而变大的额外数据结构。

input array is sorted:
输入数组已经排好序；这题可以利用升序特点用双指针从两边往中间找。


中文逻辑
--------
数组 numbers 已经按照非递减顺序排好，也就是从小到大。

放两个指针：
left = 0
right = len(numbers) - 1

每一轮计算：
current = numbers[left] + numbers[right]

如果 current == target：
找到答案。因为题目要 1-indexed 下标，所以返回 [left + 1, right + 1]。

如果 current < target：
说明当前和太小。数组是升序的，要让和变大，就移动 left：
left += 1

如果 current > target：
说明当前和太大。要让和变小，就移动 right：
right -= 1


为什么这样移动
--------------
因为数组是升序的：
- left 往右走，numbers[left] 会变大或不变，所以总和可能变大。
- right 往左走，numbers[right] 会变小或不变，所以总和可能变小。

这就是这题能用双指针的原因。


例子
----
numbers = [2, 7, 11, 15]
target = 9

开始：
left = 0，numbers[left] = 2
right = 3，numbers[right] = 15
current = 17

17 太大，所以 right 左移。

现在：
left = 0，numbers[left] = 2
right = 1，numbers[right] = 7
current = 9

找到答案，返回 [1, 2]。


常见错误
--------
1. 忘记返回 1-indexed 下标。
   Python 下标从 0 开始，但题目答案要从 1 开始，所以要 +1。

2. 用哈希表。
   哈希表能做，但这题要求 constant extra space，所以双指针更符合题意。

3. 和太小时移动 right。
   和太小时应该移动 left，让较小的一边变大。

4. 和太大时移动 left。
   和太大时应该移动 right，让较大的一边变小。

5. 使用同一个元素两次。
   while 条件应该是 left < right，不能让两个指针指向同一个位置。


复杂度
------
时间复杂度：O(n)
两个指针总共最多移动 n 次。

空间复杂度：O(1)
只使用 left、right、current 这些变量。


最终代码
--------
"""


class Solution(object):
    def twoSum(self, numbers, target):
        """
        :type numbers: List[int]
        :type target: int
        :rtype: List[int]
        """
        left = 0
        right = len(numbers) - 1

        while left < right:
            current = numbers[left] + numbers[right]

            if current == target:
                # 题目要求返回 1-indexed 下标，所以都要 +1。
                return [left + 1, right + 1]

            if current < target:
                # 和太小，左指针右移，让总和变大。
                left += 1
            else:
                # 和太大，右指针左移，让总和变小。
                right -= 1
