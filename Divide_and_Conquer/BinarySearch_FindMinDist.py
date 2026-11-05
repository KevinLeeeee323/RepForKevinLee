'''
给定一个长度为 n 的数组nums, 查找 nums 中与 key 距离最近的元素, 并且计算最小距离 min_dist 的值

具体方法:
1. 用二分查找, 找到数组中最后一个小于等于 key 的元素的位置:
    即 pos=max{i | nums[i]<= key}.
    如果所有元素都大于 key，就返回 -1.
    这正是下面 binary_search()函数做的事.

2. 寻找最近距离
    对于所有位于 pos 左侧的元素，它们都不可能比 arr2[pos] 更接近 key。
    同理，对于所有位于 pos+1 右侧的元素，它们都不可能比 arr2[pos+1] 更接近 key。
    
    在 pos==-1 时, 看abs(arr2[0] - key)的大小;
    在 pos==n-1 时, 看 abs(arr2[n-1] - key)的大小
    在 0 <= pos < n-1时, 需要比较 key 左右的两个元素距离 key 哪个近:
        min_dist = min(abs(arr2[pos] - key), abs(arr2[pos + 1] - key))
    
    就能得到全局最小距离min_dist.

3. 复杂度分析: 
    二分查找前对 nums的排序: O(n logn)
    二分查找: O(log n)
    确定最小距离: O(1)
    总复杂度: O(n log n)

4. 可行性分析
    上面的算法适用于有多个 key 需要找 min_dist 的情况.
    假设有 m 个 key, 只需要一轮对 nums 的排序, 以及 m 次二分查找即可,
    总复杂度 O(n*logn+m*logn).

    对于单个 key 找 min_dist, 更快的方法是: 
    构造数组 arr=[ abs(num-key) for num in nums], 然后计算 arr的最小值, 即为 min_dist.
    这样复杂度只有 O(n).
'''

def findTheDistanceValue(key:int, nums: list[int]) -> int:
        
    nums.sort(reverse=False)
    n=len(nums)

    def binary_search(key):
        left=0
        right=n-1
        res=-1
        while left<=right:
            mid=left+(right-left)//2
            if nums[mid]<=key:
                res=mid
                left=mid+1
            else:
                right=mid-1
        return res

    pos=binary_search(key)
    if pos==-1:
        min_dist=abs(nums[0]-key)
    elif pos==n-1:
        min_dist=abs(nums[n-1]-key)
    else:
        min_dist=min(abs(nums[pos]-key), abs(nums[pos+1]-key))
    return min_dist


if __name__=='__main__':
    arr = [4,5,8]
    nums = [10,9,1,8]
    d = 2
    for num in arr:
        print(findTheDistanceValue(arr, nums))

            

