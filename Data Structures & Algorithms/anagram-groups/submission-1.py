class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = {}
        for word in strs:
            s_string = ''.join(sorted(word))
            if s_string in hashmap:
                hashmap[s_string].append(word)
            else:
                hashmap[s_string] = [word]
        return list(hashmap.values())
        
        
                
            
            
        