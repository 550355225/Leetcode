"""
45. Jump Game II

Original Problem
----------------
You are given a 0-indexed array of integers nums of length n. You are
initially positioned at index 0.

Each element nums[i] represents the maximum length of a forward jump from
index i. In other words, if you are at index i, you can jump to any index
(i + j) where:

- 0 <= j <= nums[i]
- i + j < n

Return the minimum number of jumps to reach index n - 1. The test cases are
generated such that you can reach index n - 1.

Example 1:
Input: nums = [2,3,1,1,4]
Output: 2
Explanation: The minimum number of jumps to reach the last index is 2.
Jump 1 step from index 0 to 1, then 3 steps to the last index.

Example 2:
Input: nums = [2,3,0,1,4]
Output: 2

Constraints:
- 1 <= nums.length <= 10^4
- 0 <= nums[i] <= 1000


难度
----
6/10

这题是 55. Jump Game 的升级版。
上一题只问能不能到最后一个下标，这题问最少跳几次到最后一个下标。
难点不是代码长，而是理解“当前跳数能覆盖的范围”和“下一跳能扩展到的范围”。


中文关键词
----------
0-indexed:
从 0 开始编号；数组第一个位置的下标是 0，不是 1。

forward jump:
向前跳；这题里表示只能往右跳到更大的下标，不能往回跳。

in other words:
换句话说；题目用另一种说法解释前一句规则。

any index:
任意下标；这里表示可以选择跳到范围内的任何一个位置。

minimum number:
最小数量；这题里表示到达最后位置所需的最少跳跃次数。

generated such that:
生成时保证；题目保证测试用例一定能到达最后一个下标。


中文逻辑
--------
题目给我们一个数组 nums。
如果站在下标 i，nums[i] 表示从这里最多可以往右跳 nums[i] 步。
目标是返回到达最后一个下标需要的最少跳跃次数。

题目里的 j 不是输入数组里的变量，而是“这一次准备跳几步”。
如果站在下标 i，那么可以跳到 i + j。

j 有两个限制：

1. 0 <= j <= nums[i]
   这表示跳的步数不能是负数，也不能超过当前位置允许的最大跳跃长度。

2. i + j < n
   这表示跳到的位置不能超过数组边界。

例如数组长度 n = 5，合法下标是 0, 1, 2, 3, 4。
如果站在 i = 3，nums[3] = 3，那么 3 + 1 = 4 可以，
但 3 + 2 = 5 和 3 + 3 = 6 都越界，所以不合法。

这题不要真的枚举每一条路线，也不要每次都直接跳最大步数。

比如 nums = [2, 3, 1, 1, 4]：
从下标 0 最多可以跳到下标 2。
如果直接跳最大步数，路线会变成 0 -> 2。
但下标 2 的值是 1，不如下标 1 好。
更好的路线是 0 -> 1 -> 4。

所以关键不是“当前跳到最远的位置”，而是：

在当前这一步能覆盖的所有位置里，找出下一步最多能扩展到哪里。


贪心分层思想
------------
可以把这题想成一层一层扩大活动范围。

一开始站在下标 0：

- 跳 0 次：只能覆盖下标 0。

检查下标 0 后，如果它最多能跳到下标 4，那么：

- 跳 1 次：最多可以覆盖到下标 4。

接下来不要立刻决定第一跳到底跳到 1、2、3、还是 4。
只需要知道：反正跳 1 次以后，下标 1 到 4 都有机会到。

然后检查下标 1 到 4：

- 如果从下标 1 再跳，最远到 3。
- 如果从下标 2 再跳，最远到 7。
- 如果从下标 3 再跳，最远到 4。
- 如果从下标 4 再跳，最远到 5。

那就知道：

- 跳 2 次：最多可以覆盖到下标 7。

继续检查新的范围，直到某一次覆盖到最后一个下标。
第一次覆盖到终点时，用的跳数就是最少跳数。


三个变量
--------
常用三个变量：

- jumps：已经使用了几次跳跃。
- cur_end：当前 jumps 次跳跃最多能覆盖到哪里。
- farthest：在当前覆盖范围内，再跳一次最多能覆盖到哪里。

遍历每个下标 i 时，先用 i + nums[i] 更新 farthest。
这表示如果能到 i，那么从 i 再跳一次，最远可以到哪里。

但是 jumps 不能在 farthest 变大时就加。
因为在当前覆盖范围内，farthest 可能会被更新很多次。

只有当 i 走到 cur_end 时，才说明：

当前 jumps 次跳跃能覆盖的所有位置都已经检查完了。

这时候必须进入下一层：

- jumps 加 1。
- cur_end 更新成 farthest。

如果新的 cur_end 已经大于等于最后一个下标，就可以返回 jumps。


20 位数组例子
-------------
nums = [4, 2, 5, 1, 1, 3, 2, 1, 6, 1, 1, 2, 4, 1, 1, 3, 1, 1, 1, 0]

下标是：

index: 0  1  2  3  4  5  6  7  8  9  10 11 12 13 14 15 16 17 18 19

目标是到达下标 19。

开始：

- jumps = 0
- cur_end = 0
- farthest = 0

检查 i = 0：

- 0 + nums[0] = 4，所以 farthest = 4。
- i == cur_end，说明跳 0 次的范围看完了。
- jumps = 1，cur_end = 4。

现在表示：跳 1 次最多覆盖到下标 4。

检查下标 1 到 4：

- i = 1，1 + nums[1] = 3。
- i = 2，2 + nums[2] = 7。
- i = 3，3 + nums[3] = 4。
- i = 4，4 + nums[4] = 5。

这一层里，下一跳最远可以到 7。
走到 i = 4 时，当前范围结束：

- jumps = 2
- cur_end = 7

现在表示：跳 2 次最多覆盖到下标 7。

检查下标 5 到 7：

- i = 5，5 + nums[5] = 8。
- i = 6，6 + nums[6] = 8。
- i = 7，7 + nums[7] = 8。

下一跳最远到 8。
走到 i = 7 时：

- jumps = 3
- cur_end = 8

检查下标 8：

- i = 8，8 + nums[8] = 14。

走到 i = 8 时：

- jumps = 4
- cur_end = 14

检查下标 9 到 14：

- i = 9，9 + nums[9] = 10。
- i = 10，10 + nums[10] = 11。
- i = 11，11 + nums[11] = 13。
- i = 12，12 + nums[12] = 16。
- i = 13，13 + nums[13] = 14。
- i = 14，14 + nums[14] = 15。

下一跳最远到 16。
走到 i = 14 时：

- jumps = 5
- cur_end = 16

检查下标 15 到 16：

- i = 15，15 + nums[15] = 18。
- i = 16，16 + nums[16] = 17。

下一跳最远到 18。
走到 i = 16 时：

- jumps = 6
- cur_end = 18

检查下标 17 到 18：

- i = 17，17 + nums[17] = 18。
- i = 18，18 + nums[18] = 19。

下一跳最远到 19。
走到 i = 18 时：

- jumps = 7
- cur_end = 19

已经覆盖到最后一个下标，所以答案是 7。

注意：整个过程没有真的记录路线。
它只记录每个跳数能覆盖的最远边界。


边界情况
--------
如果 nums = [0]，答案是 0。
因为一开始就在下标 0，而下标 0 同时也是最后一个下标。
站在起点不算一次跳跃，移动一次才算一跳。


常见错误
--------
1. 把站在下标 0 算成一次跳跃。
   初始位置不算跳，jumps 应该从 0 开始。

2. 每次都跳到当前能跳到的最远位置。
   这不一定正确，因为当前范围里较近的位置，可能拥有更强的下一跳能力。

3. farthest 一变大就 jumps 加 1。
   jumps 只有在 i 走到 cur_end，也就是当前层结束时，才加 1。

4. 遍历到最后一个下标后还继续跳。
   我们只需要到达最后一个下标，不需要站在最后一个下标再往后跳。

5. 忘记题目保证一定可以到达最后一个下标。
   这题不需要额外处理完全无法到达的情况。


最终代码
--------
"""


class Solution(object):
    def jump(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        jumps = 0
        cur_end = 0
        farthest = 0

        for i in range(len(nums) - 1):
            farthest = max(farthest, i + nums[i])

            if i == cur_end:
                jumps += 1
                cur_end = farthest

                if cur_end >= len(nums) - 1:
                    return jumps

        return jumps
