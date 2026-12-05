class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for i in range(len(nums)):
            res = target - nums[i] 
            if res in hashmap:
                print(hashmap, "***")
                return [hashmap[res], i]
            else:
                hashmap[nums[i]] = i
        

        # target = x + y
        # y = target - x
        # check if - y is in hashmap, if not add it to the hashmap

        
        