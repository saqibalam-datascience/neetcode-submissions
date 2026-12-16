class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        name_dict = dict()
        
        for word in strs:
            count = [0]*26
            for char in word:
                pos = ord(char) - ord('a')
                count[pos] +=1

            key = tuple(count)
            if key not in name_dict:
                name_dict[key] = []
            name_dict[key].append(word)
        return list(name_dict.values())
