'''
LeetCode 2301
https://leetcode.cn/problems/match-substring-after-replacement/description/
给你两个字符串 s 和 sub 。同时给你一个二维字符数组 mappings ，
其中 mappings[i] = [oldi, newi] 表示你可以将 sub 中任意数目的 oldi 字符替换为 newi 。
sub 中每个字符 不能 被替换超过一次。

如果使用 mappings 替换 0 个或者若干个字符，可以将 sub 变成 s 的一个子字符串，
请你返回 true，否则返回 false 。

一个 子字符串 是字符串中连续非空的字符序列。
'''

'''
思路:
枚举 s 中所有与 sub 长度相同的子串，并逐一比较它们是否与 sub 相等:
判断 s 中的某个字符能否由替换 sub 中对应的字符得到.
'''

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n=len(s)
        m=len(sub)

        maps=dict()
        for ch in sub:
            maps[ch]={ch}
        for key, value in mappings:
            if key in maps:
                maps[key].add(value)

        '''
        优化1: 
        上面 maps[ch]={ch}, 判断s[i+j] in maps[sub[j]]时 复杂度O(1)
        但如果写 maps[ch]=[ch], 判断s[i+j] in maps[sub[j]]时 复杂度O(k), k表示该字符允许映射到的字符数量

        原因: 
        {ch}是字典, 通过哈希映射函数进行查找, 复杂度O(1);
        [ch]是列表, 需要通过类似for循环的逐个匹配查找, 平均复杂度O(k//2)
        '''

        '''
        优化2:
        if key in maps, 而不是 if key in sub
        由于前面 for ch in sub:maps[ch]={ch}, 因此, maps里面的key和 sub里面的 ch一一对应, 
        因此maps和 sub等价. 但二者的查找复杂度有区别:

        sub是字符串, 查找 key, 需要for循环逐个查找, 平均复杂度 O(m//2), m=len(sub).
        而maps是字典dict, if key in sub通过哈希映射函数进行查找, 复杂度O(1)
        '''

        for i in range(n-m+1):
            for j in range(0, m):
                if s[i+j] not in maps[sub[j]]: # O(1)
                    break
            else:
                 return True
            '''
            Python 的 for...else 语法：
            只有当 for 循环正常结束，没有触发 break 时，才会执行 else 中的代码
            '''
        
        # 整体复杂度: O(n*m)

        return False


            

            