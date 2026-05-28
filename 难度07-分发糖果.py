"""
135. Candy

Original Problem
----------------
There are n children standing in a line. Each child is assigned a rating value
given in the integer array ratings.

You are giving candies to these children subjected to the following
requirements:

- Each child must have at least one candy.
- Children with a higher rating get more candies than their neighbors.

Return the minimum number of candies you need to have to distribute the
candies to the children.

Example 1:
Input: ratings = [1,0,2]
Output: 5
Explanation: You can allocate to the first, second and third child with
2, 1, 2 candies respectively.

Example 2:
Input: ratings = [1,2,2]
Output: 4
Explanation: You can allocate to the first, second and third child with
1, 2, 1 candies respectively.
The third child gets 1 candy because it satisfies the above two conditions.

Constraints:
- n == ratings.length
- 1 <= n <= 2 * 10^4
- 0 <= ratings[i] <= 2 * 10^4


难度
----
7/10

这题是困难题。
主答案建议掌握“两遍数组版”，它清楚、稳定、容易提交。
O(1) 空间版可以作为进阶理解，但不要硬背特别反直觉的山形代码。


中文关键词
----------
candy:
糖果；这题里要分给孩子的物品。

ratings:
评分；每个孩子对应一个评分数字。

standing in a line:
站成一排；孩子按数组顺序排列，左右相邻关系由下标决定。

neighbors:
邻居；这题里指左边或右边相邻的孩子。

distribute:
分发；把糖果分给每个孩子。

higher rating:
更高评分；评分更高的孩子必须比相邻低评分孩子拿到更多糖果。

at least one candy:
至少一个糖果；每个孩子不能没有糖果。


中文逻辑
--------
题目给一个 ratings 数组，每个位置代表一个孩子的评分。
要给每个孩子分糖果，满足两个条件：

1. 每个孩子至少 1 个糖。
2. 如果某个孩子评分比相邻孩子高，那么这个孩子必须比那个相邻孩子拿更多糖。

最后返回最少需要多少个糖果。

例如：

ratings = [1, 0, 2]

最少可以分：

[2, 1, 2]

因为：

- 第 0 个孩子评分 1，比第 1 个孩子评分 0 高，所以要比第 1 个孩子糖多。
- 第 2 个孩子评分 2，也比第 1 个孩子评分 0 高，所以也要比第 1 个孩子糖多。

总数是 2 + 1 + 2 = 5。


你的原始思路
------------
你的想法是：

1. 先给每个孩子 1 个糖。
2. 遍历每个孩子，比较左右邻居。
3. 如果评分比邻居高，就调整糖果数量。

这个方向是对的，因为这题本质就是处理左右邻居关系。

但是一次遍历里同时处理左边和右边很容易出错。
原因是：左边约束和右边约束是两个方向。

比如：

ratings = [5, 4, 3, 2, 1]

正确糖果是：

[5, 4, 3, 2, 1]

这个只有从右往左看，才能自然知道左边每个孩子要比右边多。

再比如：

ratings = [1, 3, 4, 5, 2]

左到右以后可能已经得到：

[1, 2, 3, 4, 1]

如果右到左时直接覆盖，而不用 max，就可能把 4 改小，破坏左边关系。


方法一：两遍数组版，推荐提交
----------------------------
先给每个人 1 个糖：

candies = [1] * len(ratings)

第一遍从左到右：

如果 ratings[i] > ratings[i - 1]，说明当前孩子评分比左边高。
那么当前孩子糖果数必须比左边多 1：

candies[i] = candies[i - 1] + 1

这样可以保证所有“比左边评分高”的关系都满足。

第二遍从右到左：

如果 ratings[i] > ratings[i + 1]，说明当前孩子评分比右边高。
那么当前孩子糖果数至少要比右边多 1：

candies[i] = max(candies[i], candies[i + 1] + 1)

这里必须用 max。

因为 candies[i] 可能已经在第一遍里因为左边关系拿了更多糖。
第二遍只能让它变得足够大，不能把它改小。

最后返回：

sum(candies)

时间复杂度：O(n)
空间复杂度：O(n)


两遍数组例子
------------
ratings = [1, 3, 4, 5, 2]

开始：

candies = [1, 1, 1, 1, 1]

左到右：

- 3 > 1，所以第 1 个孩子比第 0 个孩子多 1 个糖：2。
- 4 > 3，所以第 2 个孩子比第 1 个孩子多 1 个糖：3。
- 5 > 4，所以第 3 个孩子比第 2 个孩子多 1 个糖：4。
- 2 不大于 5，不变。

得到：

candies = [1, 2, 3, 4, 1]

右到左：

- 5 > 2，第 3 个孩子至少要 candies[4] + 1 = 2。
  但它已经有 4，所以保持 4。

最终：

candies = [1, 2, 3, 4, 1]

答案是 11。


方法二：O(1) 空间进阶版，下降段延迟结算
---------------------------------------
这个版本的想法更适合人理解：

- 上升或相等：当前孩子糖果数可以立刻算进 result。
- 下降：先不立刻算，只记录连续下降了几步 desc。
- 等下降结束，或者数组结束，再一次性结算下降坡。

为什么下降要延迟？

因为下降时不知道会连续下降多长。

例如：

ratings = [1, 3, 2, 1]

看到 3 -> 2 时，只知道下降 1 步。
但后面还有 2 -> 1，下降变成 2 步。
下降坡越长，山顶可能需要补更多糖。

所以下降时先只做：

desc += 1

等下降结束后，再用等差和结算：

1 + 2 + ... + desc

也就是：

desc * (desc + 1) // 2


O(1) 变量含义
-------------
prev：
前一个已经正常结算的孩子拿了几个糖。
上升时，当前孩子就是 prev + 1。

desc：
当前连续下降了几步。
例如 [5, 4, 3] 里有 5 -> 4 和 4 -> 3，两步下降，所以 desc = 2。

result：
当前已经统计好的糖果总数。


为什么要给山顶补糖
------------------
下降坡结算时：

result += desc * (desc + 1) // 2

这句已经把下降坡右边孩子的糖果算好了。

例如：

ratings = [1, 2, 3, 2, 1, 0]

上升部分 [1, 2, 3] 已经当场算过：

糖果暂时是 [1, 2, 3]

这时候山顶 3 的糖果数是：

prev = 3

后面下降 3 步：

3 -> 2 -> 1 -> 0

下降坡右边三个孩子需要：

[3, 2, 1]

等差和会把这三个孩子算进去。

但是山顶必须比下降坡第一个孩子还多。
下降 desc 步时，山顶至少要：

desc + 1

如果山顶原来的 prev 不够，就补差值：

desc + 1 - prev

代码写成：

desc - prev + 1

注意：不是每个人都补糖。
下降坡内部已经是 desc, desc - 1, ..., 1，关系已经满足。
唯一可能不够的是山顶，所以只补山顶差值。


为什么最后还要结算下降坡
------------------------
因为这个 O(1) 解法遇到下降时，只记录 desc，不立刻加 result。

下降坡只有在遇到非下降时才会结算。

如果数组最后就是下降：

ratings = [1, 3, 2, 1]

循环里一直在记录 desc，却没有机会遇到“下降结束”。
所以需要在最后额外结算。

简化写法里使用：

for i in range(1, n + 1)

故意多走一轮 i == n。

这一轮不访问 ratings[n]，只用来强制触发最后下降坡结算。
代码里必须用：

if i < n and ratings[i] < ratings[i - 1]:

因为 Python 的 and 会短路。
当 i == n 时，i < n 是 False，后面的 ratings[i] 不会访问，所以不会越界。


常见错误
--------
1. 第二遍数组版不用 max，直接覆盖 candies[i]。
   这样可能破坏第一遍已经满足的左边关系。

2. 第二遍从 len(ratings) - 1 开始，却访问 ratings[i + 1]。
   最后一位没有右邻居，会下标越界。
   应该从 len(ratings) - 2 开始。

3. 把评分相等也当成要多给糖。
   相等没有高低要求，每人 1 个糖就可以。

4. O(1) 写法里下降坡当场结算。
   下降坡长度未知，应该先记录 desc，下降结束后统一结算。

5. 以为山顶补糖要给整段都补。
   下降坡内部已经算好，只有山顶可能不够高。

6. 忘记处理数组结尾仍然是下降坡的情况。


最终代码：推荐两遍数组版
------------------------
"""


class Solution(object):
    def candy(self, ratings):
        """
        :type ratings: List[int]
        :rtype: int
        """
        candies = [1] * len(ratings)

        for i in range(1, len(ratings)):
            if ratings[i] > ratings[i - 1]:
                candies[i] = candies[i - 1] + 1

        for i in range(len(ratings) - 2, -1, -1):
            if ratings[i] > ratings[i + 1]:
                candies[i] = max(candies[i], candies[i + 1] + 1)

        return sum(candies)


class SolutionO1(object):
    def candy(self, ratings):
        """
        进阶：O(1) 额外空间。

        :type ratings: List[int]
        :rtype: int
        """
        n = len(ratings)
        if n == 0:
            return 0

        # 第一个孩子先给 1 个糖。
        result = 1

        # prev 表示前一个已经正常结算的孩子拿了几个糖。
        prev = 1

        # desc 表示当前连续下降了几步。
        desc = 0

        # 多走一轮 i == n，用来结算数组结尾的下降坡。
        for i in range(1, n + 1):
            # 还没越界，并且当前在下降：只记录下降长度。
            if i < n and ratings[i] < ratings[i - 1]:
                desc += 1
                continue

            # 走到这里，说明下降结束了，或者数组结束了。
            if desc > 0:
                # 结算下降坡右侧孩子：desc + (desc - 1) + ... + 1。
                result += desc * (desc + 1) // 2

                # 山顶至少要 desc + 1 个糖。
                # 如果原来的 prev 不够，就只给山顶补差值。
                if desc >= prev:
                    result += desc - prev + 1

                desc = 0
                prev = 1

            # i == n 是额外多走的一轮，没有真实孩子要处理。
            if i == n:
                break

            if ratings[i] > ratings[i - 1]:
                # 上升：当前孩子比前一个多 1 个糖，当场结算。
                prev += 1
            else:
                # 相等：没有高低要求，当前孩子拿 1 个糖。
                prev = 1

            result += prev

        return result
