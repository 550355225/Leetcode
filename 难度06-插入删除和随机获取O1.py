"""
380. Insert Delete GetRandom O(1)

Original Problem
----------------
Implement the RandomizedSet class:

- RandomizedSet() Initializes the RandomizedSet object.
- bool insert(int val) Inserts an item val into the set if not present.
  Returns true if the item was not present, false otherwise.
- bool remove(int val) Removes an item val from the set if present.
  Returns true if the item was present, false otherwise.
- int getRandom() Returns a random element from the current set of elements
  (it's guaranteed that at least one element exists when this method is
  called). Each element must have the same probability of being returned.

You must implement the functions of the class such that each function works
in average O(1) time complexity.

Example 1:
Input
["RandomizedSet", "insert", "remove", "insert", "getRandom", "remove",
 "insert", "getRandom"]
[[], [1], [2], [2], [], [1], [2], []]

Output
[null, true, false, true, 2, true, false, 2]

Explanation
RandomizedSet randomizedSet = new RandomizedSet();
randomizedSet.insert(1); // Inserts 1 to the set. Returns true as 1 was
inserted successfully.
randomizedSet.remove(2); // Returns false as 2 does not exist in the set.
randomizedSet.insert(2); // Inserts 2 to the set, returns true. Set now
contains [1,2].
randomizedSet.getRandom(); // getRandom() should return either 1 or 2 randomly.
randomizedSet.remove(1); // Removes 1 from the set, returns true. Set now
contains [2].
randomizedSet.insert(2); // 2 was already in the set, so return false.
randomizedSet.getRandom(); // Since 2 is the only number in the set,
getRandom() will always return 2.

Constraints:
- -2^31 <= val <= 2^31 - 1
- At most 2 * 10^5 calls will be made to insert, remove, and getRandom.
- There will be at least one element in the data structure when getRandom is
  called.


难度
----
6/10

这题是设计数据结构。
难点不是 insert，也不是 getRandom，而是如何让 remove 也保持平均 O(1)。

单独使用 list 不行，因为删除某个值前要先查找位置，查找是 O(n)。
单独使用 set 也不够，因为 set 没有下标，不能 O(1) 地随机取某个位置。

最佳思路是同时使用：

- list：保存所有元素，方便随机取下标。
- dict：保存每个元素在 list 里的下标，方便 O(1) 查位置。


中文关键词
----------
RandomizedSet:
随机集合；这题要求你自己设计一个支持插入、删除、随机取值的数据结构。

initialize:
初始化；创建对象时准备好内部需要用的数据结构。

insert:
插入；把一个新元素加入数据结构。

remove:
移除；把一个已经存在的元素从数据结构中删除。

GetRandom:
随机获取；从当前已有元素中随机返回一个。

present:
存在；这题里表示元素当前已经在集合中。

current set:
当前集合；现在数据结构里实际保存的所有元素。

probability:
概率；某个元素被随机返回的可能性。

same probability:
相同概率；每个元素被返回的机会要一样大。

average O(1):
平均 O(1)；平均情况下每次操作都要接近常数时间。

data structure:
数据结构；用来组织和保存数据的方式。


中文逻辑
--------
题目要求实现一个 RandomizedSet 类。

它有三个操作：

1. insert(val)
   如果 val 不存在，就插入并返回 True。
   如果 val 已经存在，就不插入并返回 False。

2. remove(val)
   如果 val 存在，就删除并返回 True。
   如果 val 不存在，就返回 False。

3. getRandom()
   从当前已有元素中随机返回一个。
   每个元素被返回的概率要一样。

题目还要求每个操作平均 O(1)。


为什么需要 list + dict
---------------------
如果只用 list：

- getRandom 很方便。
  随机一个下标，然后返回 list[index] 就可以。

- 但是 remove 不方便。
  删除一个值之前，要先找到这个值在哪个下标，查找是 O(n)。

如果只用 set：

- insert 和 remove 都很快。
- 但是 getRandom 不方便。
  set 没有下标，不能直接随机访问第几个元素。

所以要两个结构一起用：

- self.nums：一个 list，保存当前所有元素。
- self.index_map：一个 dict，记录每个值在 self.nums 里的下标。

例如：

self.nums = [10, 20, 30, 40]

self.index_map = {
    10: 0,
    20: 1,
    30: 2,
    40: 3
}

这样：

- 判断 20 是否存在：看 20 是否在 index_map 里。
- 找 20 的下标：index_map[20]，结果是 1。
- 随机返回：从 nums 中随机选一个元素。


insert 的逻辑
-------------
插入 val 时：

1. 如果 val 已经在 index_map 中，说明它已经存在，返回 False。
2. 如果不存在：
   - 把 val 的下标记录成当前 nums 的长度。
   - 把 val 追加到 nums 末尾。
   - 返回 True。

例如当前：

self.nums = [10, 20]
self.index_map = {10: 0, 20: 1}

插入 30：

- 30 的下标会是 len(self.nums)，也就是 2。
- index_map[30] = 2。
- nums.append(30)。

最后：

self.nums = [10, 20, 30]
self.index_map = {10: 0, 20: 1, 30: 2}


remove 的核心：用最后一个元素补洞
--------------------------------
删除是这题最重要的地方。

如果直接从 list 中间删除一个元素，后面的元素会整体往前移动，可能是 O(n)。
所以不能直接删除中间位置。

更好的办法：

先把最后一个元素搬到要删除的位置，然后 pop 掉最后一个位置。

因为 list.pop() 删除最后一个元素是 O(1)。

例如：

self.nums = [10, 20, 30, 40]

self.index_map = {
    10: 0,
    20: 1,
    30: 2,
    40: 3
}

现在要删除 val = 20。

第一步：

remove_index = self.index_map[val]

这里得到的是 val 在 self.nums 里的下标。
不是得到 20 本身，而是得到 20 的位置。

因为 self.index_map[20] = 1，所以：

remove_index = 1

第二步：

last_val = self.nums[-1]

self.nums[-1] 是 list 的最后一个元素。
这里最后一个元素是 40，所以：

last_val = 40

第三步：

把最后一个元素放到要删除的位置：

self.nums[remove_index] = last_val

原来：

[10, 20, 30, 40]

变成：

[10, 40, 30, 40]

现在位置 1 的 20 被 40 覆盖掉了。
最后一个位置还有一个旧的 40，等一下会 pop 掉。

第四步：

更新 last_val 的下标：

self.index_map[last_val] = remove_index

因为 40 已经被放到了下标 1，所以字典里也要改成：

40: 1

第五步：

self.nums.pop()

删除最后那个多余的 40：

[10, 40, 30]

第六步：

del self.index_map[val]

删除 val 的字典记录，也就是删除 20 的记录。

最后变成：

self.nums = [10, 40, 30]

self.index_map = {
    10: 0,
    40: 1,
    30: 2
}

整个过程没有移动一整段数组，所以是 O(1)。


删除最后一个元素时也能工作
--------------------------
如果要删除的 val 本身就是最后一个元素，也没问题。

例如：

self.nums = [10, 20, 30]
self.index_map = {10: 0, 20: 1, 30: 2}

删除 30：

- remove_index = 2
- last_val = 30
- self.nums[2] = 30，相当于自己覆盖自己。
- self.index_map[30] = 2，也还是原来的位置。
- pop 删除最后一个 30。
- del self.index_map[30] 删除字典记录。

最后剩下：

self.nums = [10, 20]
self.index_map = {10: 0, 20: 1}

所以不需要单独处理删除最后一个元素的情况。


getRandom 的逻辑
----------------
因为 self.nums 是一个 list，每个元素占一个位置。

只要随机选择 list 中的一个元素，每个位置被选中的概率一样，
那么每个元素被返回的概率也一样。

Python 里可以用：

random.choice(self.nums)

题目保证调用 getRandom 时，集合里至少有一个元素，
所以不需要处理空数组随机的问题。


复杂度
------
insert：

- 查字典 O(1)
- 追加到 list 末尾 O(1)
- 平均时间复杂度 O(1)

remove：

- 查字典 O(1)
- 覆盖 list 某个位置 O(1)
- 更新字典 O(1)
- pop 最后一个元素 O(1)
- 平均时间复杂度 O(1)

getRandom：

- random.choice(list) 平均 O(1)

空间复杂度：

- list 保存所有元素，O(n)
- dict 保存元素到下标的映射，O(n)
- 总空间复杂度 O(n)


常见错误
--------
1. 只用 list。
   这样删除时要先查找元素位置，查找是 O(n)，不符合题目要求。

2. 只用 set。
   这样 insert 和 remove 很快，但 getRandom 不能 O(1) 随机按下标取值。

3. 直接删除 list 中间元素。
   中间删除会导致后面元素整体移动，可能是 O(n)。

4. 删除时忘记更新 last_val 的下标。
   把最后一个元素搬到前面后，字典也必须同步更新。

5. 混淆 remove_index 的含义。
   remove_index 是 val 在 self.nums 里的下标，不是 val 的值。

6. 忘记 import random。
   使用 random.choice 前需要导入 random 模块。


最终代码
--------
"""

import random


class RandomizedSet(object):

    def __init__(self):
        self.nums = []
        self.index_map = {}

    def insert(self, val):
        """
        :type val: int
        :rtype: bool
        """
        if val in self.index_map:
            return False

        self.index_map[val] = len(self.nums)
        self.nums.append(val)
        return True

    def remove(self, val):
        """
        :type val: int
        :rtype: bool
        """
        if val not in self.index_map:
            return False

        remove_index = self.index_map[val]
        last_val = self.nums[-1]

        self.nums[remove_index] = last_val
        self.index_map[last_val] = remove_index

        self.nums.pop()
        del self.index_map[val]

        return True

    def getRandom(self):
        """
        :rtype: int
        """
        return random.choice(self.nums)
