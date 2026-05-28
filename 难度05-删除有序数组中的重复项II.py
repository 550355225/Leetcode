"""
80. Remove Duplicates from Sorted Array II

Original Problem
----------------
Given an integer array nums sorted in non-decreasing order, remove some
duplicates in-place such that each unique element appears at most twice. The
relative order of the elements should be kept the same.

Since it is impossible to change the length of the array in some languages,
you must instead have the result be placed in the first part of the array nums.
More formally, if there are k elements after removing the duplicates, then the
first k elements of nums should hold the final result. It does not matter what
you leave beyond the first k elements.

Return k after placing the final result in the first k slots of nums.

Do not allocate extra space for another array. You must do this by modifying
the input array in-place with O(1) extra memory.

Custom Judge:
The judge will test your solution with the following code:

int[] nums = [...]; // Input array
int[] expectedNums = [...]; // The expected answer with correct length

int k = removeDuplicates(nums); // Calls your implementation

assert k == expectedNums.length;
for (int i = 0; i < k; i++) {
    assert nums[i] == expectedNums[i];
}

If all assertions pass, then your solution will be accepted.

Example 1:
Input: nums = [1,1,1,2,2,3]
Output: 5, nums = [1,1,2,2,3,_]
Explanation: Your function should return k = 5, with the first five elements
of nums being 1, 1, 2, 2 and 3 respectively. It does not matter what you leave
beyond the returned k.

Example 2:
Input: nums = [0,0,1,1,1,1,2,3,3]
Output: 7, nums = [0,0,1,1,2,3,3,_,_]
Explanation: Your function should return k = 7, with the first seven elements
of nums being 0, 0, 1, 1, 2, 3 and 3 respectively. It does not matter what you
leave beyond the returned k.

Constraints:
- 1 <= nums.length <= 3 * 10^4
- -10^4 <= nums[i] <= 10^4
- nums is sorted in non-decreasing order.


难度
----
5/10

这题是第 26 题“删除有序数组中的重复项”的升级版。
第 26 题要求每个数字最多保留 1 次，这题要求每个数字最多保留 2 次。
代码仍然不长，但对初学者来说难点在于理解为什么要比较 nums[i] 和 nums[k - 2]，
以及为什么 k 和 i 都从 2 开始。


中文关键词
----------
duplicates:
重复项；重复出现的元素。题目里表示数组中重复的数字。

in-place:
原地修改。这里要求直接修改传入的 nums，而不是创建新数组返回。

at most twice:
最多两次。题目里表示每个不同的数字最多允许保留两个。

some duplicates:
一部分重复项。题目不是删除所有重复，而是多于两次的重复才删除。

relative order:
相对顺序。题目里表示保留下来的元素前后顺序要和原数组一致。

allocate:
分配。题目里 do not allocate extra space 表示不要开额外数组空间。

extra space:
额外空间。题目要求使用 O(1) 额外内存。

slots:
位置；槽位。题目里 first k slots 表示数组前 k 个位置。


中文逻辑
--------
这道题给了一个已经排好序的数组 nums，要求我们原地去重。
但是和第 26 题不同，这题不是每个数字只保留一次，而是每个数字最多可以保留两次。

比如：
nums = [1, 1, 1, 2, 2, 3]

数字 1 出现了 3 次，但最多只能保留 2 次。
数字 2 出现了 2 次，可以全部保留。
数字 3 出现了 1 次，也可以保留。

所以结果应该是：
[1, 1, 2, 2, 3]

题目仍然只检查 nums 的前 k 个元素。
nums[k] 后面的内容是什么不重要。
所以我们的目标依然是把合法元素覆盖到 nums 前面，然后返回合法长度 k。

因为数组已经是非递减顺序，所以相同的数字一定会挨在一起。
我们可以用 k 表示当前答案区长度，也表示下一个合法元素应该写入的位置。

这题最多允许同一个数字出现两次，所以前两个元素一定可以默认保留。
如果 nums 长度小于等于 2，直接返回 len(nums)。
否则令 k = 2，表示 nums[0] 和 nums[1] 已经放进答案区，下一个可写位置是 nums[2]。

读指针 i 也要从 2 开始。
因为前两个元素已经被默认处理过了，不能再从 i = 1 开始读。
如果 k = 2 但 i 从 1 开始，就会出现读写指针一开始错位的问题：
写指针认为前两个元素已经处理过，读指针却又重新处理 nums[1]，
可能把 nums[1] 写到 nums[2]，覆盖掉还没读取的 nums[2]。

核心判断是：
if nums[i] != nums[k - 2]

为什么比较 nums[k - 2]？
因为我们最多允许同一个数字出现两次。
当准备把 nums[i] 放进 nums[k] 时，如果 nums[i] 等于 nums[k - 2]，
说明答案区里倒数第二个元素和当前元素一样。
如果再把当前元素放进去，就会出现三个相同数字。

例如：
nums = [1, 1, 1, 2]

开始默认保留前两个 1：
答案区 = [1, 1]
k = 2

现在 i = 2，nums[i] 是第三个 1。
nums[k - 2] 是 nums[0]，也是 1。
因为 nums[i] == nums[k - 2]，如果放进去就会变成 [1, 1, 1]，
超过最多两次，所以跳过。

再看到 2 时：
nums[i] = 2
nums[k - 2] = 1
二者不同，说明放入 2 不会造成三个重复值。
于是把 2 放到 nums[k]，然后 k += 1。

这题的核心是：
用 k 维护前面的合法区。
最多允许两个相同元素，所以每次判断当前元素能不能进入合法区时，
只需要看它是否等于合法区倒数第二个元素。
如果相等，放进去就会成为第三个重复值；如果不等，就可以保留。


易错点
------
1. i 从 1 开始，但 k 从 2 开始。
   这样一开始读写指针关系就错位了。k = 2 表示前两个元素已处理，
   所以 i 也应该从 2 开始。

2. 比较 nums[k - 1] 而不是 nums[k - 2]。
   这会变成“每个数字最多保留一次”的逻辑，不符合本题最多两次的要求。

3. 把 k += 1 放到 if 外面。
   k 只有在当前元素真的被写入合法区时才增加。
   如果跳过重复元素时也增加 k，返回长度会变大。

4. 忘记处理长度小于等于 2 的数组。
   本题最多允许两个重复，所以长度为 1 或 2 的数组一定可以原样保留。

5. 误以为要真正删除数组后面的元素。
   判题只检查 nums 前 k 个元素，k 后面的残留值不用清理。


题解代码
--------
"""


class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if not nums:
            return 0

        if len(nums) <= 2:
            return len(nums)

        k = 2

        for i in range(2, len(nums)):
            if nums[i] != nums[k - 2]:
                nums[k] = nums[i]
                k += 1

        return k


if __name__ == "__main__":
    nums = [0, 0, 1, 1, 1, 1, 2, 3, 3]
    k = Solution().removeDuplicates(nums)
    print(k, nums[:k])
