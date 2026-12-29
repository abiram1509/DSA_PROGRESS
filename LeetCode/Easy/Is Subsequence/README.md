# Is Subsequence

| Field | Value |
|-------|-------|
| **Platform** | LeetCode |
| **Difficulty** | Easy |
| **Language** | python |
| **Solved On** | December 29, 2026 |
| **Link** | [View Problem](https://leetcode.com/problems/is-subsequence/) |
| **Runtime** | 1 ms |
| **Memory** | 12.6 MB |

## Problem Description

<p>Given two strings <code>s</code> and <code>t</code>, return <code>true</code><em> if </em><code>s</code><em> is a <strong>subsequence</strong> of </em><code>t</code><em>, or </em><code>false</code><em> otherwise</em>.</p>

<p>A <strong>subsequence</strong> of a string is a new string that is formed from the original string by deleting some (can be none) of the characters without disturbing the relative positions of the remaining characters. (i.e., <code>"ace"</code> is a subsequence of <code>"<u>a</u>b<u>c</u>d<u>e</u>"</code> while <code>"aec"</code> is not).</p>

<p>&nbsp;</p>
<p><span class="float-right -my-0.5 ml-2 inline-flex select-none items-center" data-example-lang-controls=""><span role="group" class="inline-flex h-6 items-center rounded-sd-md bg-sd-muted p-0.5" data-example-lang-toggle=""><button type="button" aria-pressed="true" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-sd-border bg-sd-background text-sd-foreground">Original</button><button type="button" aria-pressed="false" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-transparent text-sd-muted-foreground hover:text-sd-foreground">Python</button></span></span><strong class="example">Example 1:</strong></p>
<pre><strong>Input:</strong> s = "abc", t = "ahbgdc"
<strong>Output:</strong> true
</pre><p><strong class="example">Example 2:</strong></p>
<pre><strong>Input:</strong> s = "axc", t = "ahbgdc"
<strong>Output:</strong> false
</pre>
<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>0 &lt;= s.length &lt;= 100</code></li>
	<li><code>0 &lt;= t.length &lt;= 10<sup>4</sup></code></li>
	<li><code>s</code> and <code>t</code> consist only of lowercase English letters.</li>
</ul>

<p>&nbsp;</p>
<strong>Follow up:</strong> Suppose there are lots of incoming <code>s</code>, say <code>s<sub>1</sub>, s<sub>2</sub>, ..., s<sub>k</sub></code> where <code>k &gt;= 10<sup>9</sup></code>, and you want to check one by one to see if <code>t</code> has its subsequence. In this scenario, how would you change your code?

##  Top Community Optimal Approach

<details>
<summary>Click to expand</summary>

**Title**: [Python , Javascript]  Easy solution with very clear Explanation
**Author**: [@mageshyt](https://leetcode.com/mageshyt/)
**Upvotes**: 665 👍
**Link**: [View Original Post](https://leetcode.com/problems/is-subsequence/solutions/1811508/)

---


**Please dont downvote guys if cannot support,We are putting lot of effort in it\uD83D\uDE42**

```
Question asking us to return true if s is a subsequence of t, or false otherwise.

Example:
    s=\'code\'
    t=\'leetcode\'
    here s is subsequence of t ,we can get code from leetcode.


What is subsequence and subString?
    Subsequence: a sequence that appears in the same relative order, but not necessarily contiguous.
    SubString: a contiguous sequence of symbols that appears in the same relative order as the original string.
  
  
  Big O:
    Time: O(n) # n is the length of t
    Space: O(1)
```
![image](https://assets.leetcode.com/users/images/c450ba53-2978-44bc-b11b-6736902c4c16_1646192237.8284814.gif)

![image](https://assets.leetcode.com/users/images/94d56cc4-67b6-4fec-884b-e73eea4292d2_1646193232.0056262.png)



`JavaScript`

```
const isSubsequence = (s, t) => {
  //! Edge case
  if (s.length > t.length) return false; //! if len of s is greater than len of t, return false because s cant be a subsequence of t
  `
  Example:
    s=\'Leetcode\'
    t=\'Code\'
    here we are trying to find if \'Leetcode\' is a subsequence of \'Code\' which is not possible because \'Leetcode\' is longer than \'Code\'

  `;
  const t_length = t.length;
  let subsequence = 0;
  for (let i = 0; i < t_length; i++) {
    if (s[subsequence] === t[i]) {
      // ! if it is matching, increment subsequence
      subsequence++;
    }
  }
  return subsequence === s.length
};
```

`Python`

```
class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if len(s) > len(t):return False
        if len(s) == 0:return True
        subsequence=0
        for i in range(0,len(t)):
            if subsequence <= len(s) -1:
                print(s[subsequence])
                if s[subsequence]==t[i]:

                    subsequence+=1
        return  subsequence == len(s) 
```


`UPVOTE if you like \uD83D\uDE03 , If you have any question, feel free to ask.
`

</details>
