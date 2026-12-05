class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = defaultdict(list)
        for string in strs:
            chars = [0] * 26 
            for x in string:
                chars[ord('a') - ord(x)] += 1
            hashmap[str(chars)].append(string) 
        return list(hashmap.values())