class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False 
        s_store = defaultdict(int)
        t_store = defaultdict(int)

        for a in s:
            s_store[a] += 1
        for b in t:
            t_store[b] += 1
        
        for k,v in s_store.items():
            if t_store[k] != v:
                return False
        return True
            
        