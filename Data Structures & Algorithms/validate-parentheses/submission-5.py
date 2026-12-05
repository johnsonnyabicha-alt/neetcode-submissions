class Solution:
    def isValid(self, s: str) -> bool:
        hashmap = {"(":")", "{":"}", "[":"]"}
        if s[0] not in hashmap:
            return False
        res = []
        for i in s:
            if i in hashmap: 
                res.append(i)
            else:
                if not res:
                    return False
                last_open = res.pop()
                if hashmap[last_open] != i:
                    return False
        return len(res) == 0

             