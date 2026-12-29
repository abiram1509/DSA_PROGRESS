# Greatest Common Divisor of Strings

| Field | Value |
|-------|-------|
| **Platform** | LeetCode |
| **Difficulty** | Easy |
| **Language** | python |
| **Solved On** | December 29, 2026 |
| **Link** | [View Problem](https://leetcode.com/problems/greatest-common-divisor-of-strings/) |
| **Runtime** | 0 ms |
| **Memory** | 12.3 MB |

## Problem Description

<p>For two strings <code>s</code> and <code>t</code>, we say "<code>t</code> divides <code>s</code>" if and only if <code>s = t + t + t + ... + t + t</code> (i.e., <code>t</code> is concatenated with itself one or more times).</p>

<p>Given two strings <code>str1</code> and <code>str2</code>, return <em>the largest string </em><code>x</code><em> such that </em><code>x</code><em> divides both </em><code>str1</code><em> and </em><code>str2</code>.</p>

<p>&nbsp;</p>
<p><span class="float-right -my-0.5 ml-2 inline-flex select-none items-center" data-example-lang-controls=""><span role="group" class="inline-flex h-6 items-center rounded-sd-md bg-sd-muted p-0.5" data-example-lang-toggle=""><button type="button" aria-pressed="true" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-sd-border bg-sd-background text-sd-foreground">Original</button><button type="button" aria-pressed="false" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-transparent text-sd-muted-foreground hover:text-sd-foreground">Python</button></span></span><strong class="example">Example 1:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">str1 = "ABCABC", str2 = "ABC"</span></p>

<p><strong>Output:</strong> <span class="example-io">"ABC"</span></p>
</div>

<p><strong class="example">Example 2:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">str1 = "ABABAB", str2 = "ABAB"</span></p>

<p><strong>Output:</strong> <span class="example-io">"AB"</span></p>
</div>

<p><strong class="example">Example 3:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">str1 = "LEET", str2 = "CODE"</span></p>

<p><strong>Output:</strong> <span class="example-io">""</span></p>
</div>

<p><strong class="example">Example 4:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">str1 = "AAAAAB", str2 = "AAA"</span></p>

<p><strong>Output:</strong> <span class="example-io">""</span>​​​​​​​</p>
</div>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= str1.length, str2.length &lt;= 1000</code></li>
	<li><code>str1</code> and <code>str2</code> consist of English uppercase letters.</li>
</ul>


##  Top Community Optimal Approach

<details>
<summary>Click to expand</summary>

**Title**: Python Solution Using Recursion || Easy to Understand
**Author**: [@Relgorn](https://leetcode.com/Relgorn/)
**Upvotes**: 166 👍
**Link**: [View Original Post](https://leetcode.com/problems/greatest-common-divisor-of-strings/solutions/3977616/)

---

# Intuition
<!-- Describe your first thoughts on how to solve this problem. -->
We can use a **recursive** approach to find the **greatest common divisor of two strings**. 

---


# Approach
<!-- Describe your approach to solving the problem. -->
This is the idea behind the solution in simple points :

- If concatenating **str1** and **str2** is **not equal** to concatenating **str2** and **str1**, then there\'s no common divisor possible. So, we return an empty string **""**.

- If the lengths of **str1** and **str2** are **equal**, and the concatenated strings are **equal**, then **str1** (or **str2**) itself is the greatest common divisor, and we return **str1** (or **str2**).

- If the length of **str1** is greater than the length of **str2**, it means that **str1** contains **str2** as a prefix. In this case, we **recurse** with the substring of **str1** after removing (slicing) the prefix that matches **str2**.

- If the length of **str2** is greater than the length of **str1**, it means that **str2** contains **str1** as a prefix. In this case, we **recurse** with the substring of **str2** after removing (slicing) the prefix that matches **str1**.

---

![Screenshot 2023-08-29 231552.png](https://assets.leetcode.com/users/images/9523e72d-3779-4afb-b8fa-68232c33761a_1693331865.71453.png)

![Screenshot 2023-08-29 231620.png](https://assets.leetcode.com/users/images/fa7498db-0ee7-46df-9c36-5ebaf7b80e83_1693331887.4960327.png)



---


# Complexity
- Time complexity: **O(n)**
<!-- Add your time complexity here, e.g. $$O(n)$$ -->

- Space complexity: **O(n)**
<!-- Add your space complexity here, e.g. $$O(n)$$ -->

---



# Code
```
class Solution(object):
    def gcdOfStrings(self, str1, str2):
        if str1 + str2 != str2 + str1:
            return ""
        if len(str1) == len(str2):
            return str1
        if len(str1) > len(str2):
            return self.gcdOfStrings(str1[len(str2):], str2)
        return self.gcdOfStrings(str1, str2[len(str1):])

```

</details>
