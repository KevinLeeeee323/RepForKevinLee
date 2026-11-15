'''
LeetCode1524: https://leetcode.cn/problems/number-of-sub-arrays-with-odd-sum/solutions/357914/he-wei-qi-shu-de-zi-shu-zu-shu-mu-by-leetcode-solu/?envType=daily-question&envId=2026-11-15
给你一个整数数组 arr 。请你返回和为 奇数 的子数组数目。
由于答案可能会很大，请你将结果对 10^9 + 7 取余后返回。
'''

'''
这道题要求返回和为奇数的子数组数目。
为了快速计算任意子数组的和，可以通过维护前缀和的方式。
这道题只需要知道每个子数组的和的奇偶性，不需要知道子数组的和的具体值，
因此不需要维护每一个前缀和，只需要维护奇数前缀和的数量与偶数前缀和的数量。

分别使用 odd 和 even 表示奇数前缀和的数量与偶数前缀和的数量。
初始时，odd=0，even=1，因为空的前缀的和是 0，也是偶数前缀和。

遍历数组 arr 并计算前缀和。
对于下标 i 的位置的前缀和（即 arr[0]+arr[1]+…+arr[i]），
根据奇偶性进行如下操作：

当下标 i 的位置的前缀和是偶数时，
    和为奇数的子数组的数量即为奇数前缀和的数量 odd；

当下标 i 的位置的前缀和是奇数时，
    和为奇数的子数组的数量即为偶数前缀和的数量 even。

在更新和为奇数的子数组数量之后，需要根据下标 i 的位置的前缀和的奇偶性更新 odd 或 even 的值。
如果前缀和是奇数，则 odd 的值加 1；如果前缀和是偶数，则 even 的值加 1。
'''

def numOfSubarrays(self, arr: list[int]) -> int:
    
    n=len(arr)
    presum=[0 for _ in range(n+1)]
    for i in range(1, n+1):
        presum[i]=presum[i-1]+arr[i-1]

    cnt=0
    MAX=1000000007
    for i in range(1, n+1):
        for j in range(0, i):
            tmp=presum[i]-presum[j]
            if tmp%2!=0:
                cnt+=1
    return cnt%MAX
