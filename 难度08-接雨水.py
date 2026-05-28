"""
42. Trapping Rain Water

Original Problem
----------------
Given n non-negative integers representing an elevation map where the width of
each bar is 1, compute how much water it can trap after raining.

Example 1:
Input: height = [0,1,0,2,1,0,1,3,2,1,2,1]
Output: 6
Explanation: The above elevation map is represented by array
[0,1,0,2,1,0,1,3,2,1,2,1]. In this case, 6 units of rain water are being
trapped.

Example 2:
Input: height = [4,2,0,3,2,5]
Output: 9

Constraints:
- n == height.length
- 1 <= n <= 2 * 10^4
- 0 <= height[i] <= 10^5


难度
----
8/10

这题是困难题。
真正难点不是写循环，而是理解：某个位置能不能接水，不由它旁边是否开始上升决定，
而由它左边最高墙和右边最高墙中较矮的那一边决定。


中文关键词
----------
trapping rain water:
接雨水；题目要求计算柱子之间最多能存住多少雨水。

non-negative integers:
非负整数；数组里的高度都大于等于 0。

elevation map:
高度图；数组每个数字表示一个柱子的高度。

width:
宽度；题目规定每根柱子的宽度都是 1。

bar:
柱子；高度图中的每一根竖条。

compute:
计算；这题里是计算总共能接多少单位的水。

trap:
困住、存住；这里指雨水被左右两边较高的柱子挡住。

unit:
单位；水量的计量单位，因为每根柱子宽度为 1。

left pointer:
左指针；从数组左边向中间移动的位置变量。

right pointer:
右指针；从数组右边向中间移动的位置变量。

left_max:
左侧最高墙；从左边扫描到当前位置为止见过的最高柱子。

right_max:
右侧最高墙；从右边扫描到当前位置为止见过的最高柱子。


中文逻辑
--------
题目给一个 height 数组，每个数字表示一根柱子的高度。
下雨以后，低的位置如果左右两边都有更高的柱子，就可以存水。

每个位置能存多少水，核心公式是：

min(左边最高柱子, 右边最高柱子) - 当前柱子高度

如果结果小于等于 0，说明这里不能存水。

例如：

height = [4, 2, 0, 3, 2, 5]

下标 2 的高度是 0。
它左边最高是 4，右边最高是 5。
水位只能到较矮的 4，所以这个位置能存：

4 - 0 = 4

注意：水位看短板，不是看最高的那一边。


你的原始思路
------------
你的想法是从一个不为 0 的值开始，向右找边界。
当发现趋势从下降变成上升时，就认为可能遇到了右边界，然后计算中间能存的水。

这个方向很接近“找坑”的直觉，是对的。
因为水确实要被左右边界夹住。

但是它有一个关键问题：

右边界不能只看“第一个开始上升的位置”。

例如：

height = [5, 2, 1, 2, 1, 5]

从 1 到 2 确实开始上升了，但这个 2 不是最终最好的右边界。
真正能形成大水池的是最后那个 5。

如果太早把 2 当作右边界，就会提前结算，少算后面的水。

所以这题不能只靠局部趋势判断边界。
更稳的方法是直接关心：

- 当前左边见过的最高墙是多少？
- 当前右边见过的最高墙是多少？
- 当前水位由较矮的那一边决定。


方法一：动态规划，最容易理解
----------------------------
先准备两个数组：

left_max[i] 表示下标 i 左边到当前位置为止的最高柱子。
right_max[i] 表示下标 i 右边到当前位置为止的最高柱子。

然后每个位置的水量就是：

min(left_max[i], right_max[i]) - height[i]

如果这个值大于 0，就加到答案里。

时间复杂度：O(n)
空间复杂度：O(n)

这个方法非常清楚，适合理解公式。
缺点是需要额外两个数组。


方法二：双指针，推荐提交
------------------------
双指针就是用两个位置变量一起工作：

left 从最左边开始。
right 从最右边开始。

同时维护：

left_max：从左边到 left 为止见过的最高柱子。
right_max：从右边到 right 为止见过的最高柱子。

每次比较 height[left] 和 height[right]。

如果 height[left] < height[right]：

说明右边至少存在一根比 height[left] 高的柱子。
所以 left 位置能不能接水，只取决于 left_max。

- 如果 height[left] >= left_max，更新 left_max。
- 否则这个位置能接 left_max - height[left] 的水。
- 然后 left 向右移动。

如果 height[right] <= height[left]：

说明左边至少存在一根不低于 height[right] 的柱子。
所以 right 位置能不能接水，只取决于 right_max。

- 如果 height[right] >= right_max，更新 right_max。
- 否则这个位置能接 right_max - height[right] 的水。
- 然后 right 向左移动。

一句话记忆：

短板决定水位；双指针每次处理较矮的一边。

时间复杂度：O(n)
空间复杂度：O(1)


双指针例子
----------
height = [0,1,0,2,1,0,1,3,2,1,2,1]

开始：

left = 0
right = 11
left_max = 0
right_max = 0
water = 0

左右比较后，谁矮就处理谁。

当走到中间那些低柱子时：

- 左边已经见过高度 2 或 3 的墙。
- 右边也有墙挡住。
- 当前高度低于对应最高墙时，就能加水。

最后总水量是 6。


常见错误
--------
1. 把“开始上升的位置”直接当作右边界。
   这只看了局部趋势，可能错过更远处更高的右边界。

2. 忘记水位由较矮边界决定。
   应该用 min(左边最高, 右边最高)，不是 max。

3. 双指针里移动错边。
   谁当前更矮，就先处理谁，因为较矮的一边先确定水位。

4. 先移动指针再计算当前格子。
   容易跳过当前位置。通常先处理当前位置，再移动指针。

5. 把 left_max 和 right_max 理解成全局最大。
   它们是扫描过程中当前方向见过的最高值。


最终 Python 解法
----------------
"""


class Solution(object):
    def trap(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        left = 0
        right = len(height) - 1

        left_max = 0
        right_max = 0
        water = 0

        while left < right:
            if height[left] < height[right]:
                if height[left] >= left_max:
                    left_max = height[left]
                else:
                    water += left_max - height[left]
                left += 1
            else:
                if height[right] >= right_max:
                    right_max = height[right]
                else:
                    water += right_max - height[right]
                right -= 1

        return water
