# Remove Duplicates from Sorted Array

| Field | Value |
|-------|-------|
| **Platform** | LeetCode |
| **Difficulty** | Easy |
| **Language** | python |
| **Solved On** | December 31, 2026 |
| **Link** | [View Problem](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) |
| **Runtime** | 2 ms |
| **Memory** | 13.1 MB |

## Problem Description

<p>You are given an integer array <code>nums</code> sorted in <strong>non-decreasing order</strong>. Let <code>k</code> be the number of distinct elements in <code>nums</code>.</p>

<p>Your task is to:</p>

<ul>
	<li>Modify <code>nums</code> <a href="https://en.wikipedia.org/wiki/In-place_algorithm" target="_blank"><strong>in-place</strong></a> so that its first <code>k</code> elements contain each distinct value exactly once, in sorted order.</li>
	<li>Return <code>k</code>.</li>
</ul>

<p>Only the first <code>k</code> elements of <code>nums</code> are checked. The remaining elements can have any value, and you do not need to change the length of the array.</p>

<p><strong>Custom Judge:</strong></p>

<p>The judge will test your solution with the following code:</p>

<pre>int[] nums = [...]; // Input array
int[] expectedNums = [...]; // The expected answer with correct length

int k = removeDuplicates(nums); // Calls your implementation

assert k == expectedNums.length;
for (int i = 0; i &lt; k; i++) {
    assert nums[i] == expectedNums[i];
}
</pre>

<p>If all assertions pass, then your solution will be <strong>accepted</strong>.</p>

<p>&nbsp;</p>
<p><span class="float-right -my-0.5 ml-2 inline-flex select-none items-center" data-example-lang-controls=""><span role="group" class="inline-flex h-6 items-center rounded-sd-md bg-sd-muted p-0.5" data-example-lang-toggle=""><button type="button" aria-pressed="true" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-sd-border bg-sd-background text-sd-foreground">Original</button><button type="button" aria-pressed="false" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-transparent text-sd-muted-foreground hover:text-sd-foreground">Python</button></span></span><strong class="example">Example 1:</strong></p>

<pre><strong>Input:</strong> nums = [1,1,2]
<strong>Output:</strong> 2, nums = [1,2,_]
<strong>Explanation:</strong> Your function should return k = 2, with the first two elements of nums being 1 and 2 respectively.
It does not matter what you leave beyond the returned k (hence they are underscores).
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre><strong>Input:</strong> nums = [0,0,1,1,1,2,2,3,3,4]
<strong>Output:</strong> 5, nums = [0,1,2,3,4,_,_,_,_,_]
<strong>Explanation:</strong> Your function should return k = 5, with the first five elements of nums being 0, 1, 2, 3, and 4 respectively.
It does not matter what you leave beyond the returned k (hence they are underscores).
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= nums.length &lt;= 3 * 10<sup>4</sup></code></li>
	<li><code>-100 &lt;= nums[i] &lt;= 100</code></li>
	<li><code>nums</code> is sorted in <strong>non-decreasing</strong> order.</li>
</ul>


##  Top Community Optimal Approach

<details>
<summary>Click to expand</summary>

**Title**: [Py]All 4 Methods: Intuitions Walk-through Wrong answer explanations for Beginners [Python]]
**Author**: [@ziaiz-zythoniz](https://leetcode.com/ziaiz-zythoniz/)
**Upvotes**: 795 👍
**Link**: [View Original Post](https://leetcode.com/problems/remove-duplicates-from-sorted-array/solutions/2107606/)

---


## \u2705 Method 1: sort in place using `[:]`
```
	def removeDuplicates(self, nums: List[int]) -> int:
		nums[:] = sorted(set(nums))
		return len(nums)
```


**Time Complexity:** `O(n)`
**Space Complexity:** `O(1)`


### \u274C Common Wrong Answers:
```
	nums = sorted(set(nums))
	return len(nums)
```
\xA0`nums =`\xA0 doesn\'t replace elements in the original list.
 `nums[:] =`\xA0replaces element in place

In short, without `[:]`, we\'re creating a new list object, which is against what this problem is asking for:
"Do not allocate extra space for another array. You must do this by modifying the input array in-place with O(1) extra memory."

-----------------------
##  \u2705 Method 2: Two-pointers
### \uD83E\uDD14 Initial Intuition:
Use a `slow`  pointer to "lock" the "wanted" element, and use a `fast` pointer to move forward along the list and look for new unique elements in the list.
Or, in other words,  the current `slow` pointer is used to locate the latest unique number for the results, and `fast` is used for iterating and discovery.

Have `fast` advanced in every iteration, but `slow` is only advanced when two pointers are onto two different elements. 

That means, the elements after `nums[slow]` and before `nums[fast]` are numbers we\'ve **seen** before and don\'t need anymore (one copy of these numbers is already saved before the current `slow` (inclusive)).  

Therefore, in order to have this newly discovered (unseen) number pointed by the current `fast` to the front of the array for the final answer, we just need to swap this newly discovered number to the location that follows the current `slow` pointer, with one of the **seen** numbers (we don\'t need it for the answer regardlessly), and then advance the `slow` in the same iteration to lock this new number.

```
	def removeDuplicates(self, nums: List[int]) -> int:
		slow, fast = 0, 1
		while fast in range(len(nums)):
			if nums[slow] == nums[fast]:
				fast += 1
			else:
				nums[slow+1] = nums[fast]
				fast += 1
				slow += 1

		return slow + 1
```

### \u2747\uFE0F Simplified two-pointers with for loops:
\uD83D\uDCA1 However, observe,  `fast` pointer is simply incremented in every iteration regardless of the conditions, that\'s just a typical for loop\'s job.  Therefore, we can simplify this "two-pointers" system as follows:
```
	def removeDuplicates(self, nums: List[int]) -> int:
		j = 0
		for i in range(1, len(nums)):
			if nums[j] != nums[i]:
				j += 1
				nums[j] = nums[i]
		return j + 1
```

**Time Complexity:** `O(n)`
**Space Complexity:** `O(1)`

-----------------------
## Method 3: Using `.pop()`
```
	def removeDuplicates(self, nums: List[int]) -> int:
		i = 1
		while i < len(nums):
			if nums[i] == nums[i - 1]:
				nums.pop(i)
			else:
				i += 1
		return len(nums)
```
-----------------------
## Method 4: Using `OrderedDict.fromkeys()`
```
from collections import OrderedDict
class Solution(object):
    def removeDuplicates(self, nums):
        nums[:] =  OrderedDict.fromkeys(nums)
        return len(nums)
```
-------------------
-----------------------
As a total beginner, I am writing these all out to help myself, and hopefully also help anyone out there who is like me at the same time.

Please upvote\u2B06\uFE0F if you find this helpful or worth-reading for beginners in anyway.
Your upvote is much more than just supportive to me. \uD83D\uDE33\uD83E\uDD13\uD83E\uDD70

If you find this is not helpful, needs improvement, or is questionable, would you please leave a quick comment below to point out the problem before you decide to downvote? It will be very helpful for me (maybe also others) to learn as a beginner.

Thank you very much either way \uD83E\uDD13.

</details>
