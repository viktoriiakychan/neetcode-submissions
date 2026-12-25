class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # strs_sorted = ["".join(sorted(s)) for s in strs]
        # unique_hash = set(strs_sorted)

        # dict_hash = {s: [] for s in unique_hash}

        # for i, s in enumerate(strs):
        #     if "".join(sorted(s)) in dict_hash.keys():
        #         dict_hash["".join(sorted(s))].append(s)

        # l = []
        # for group in dict_hash.values():
        #     l.append(group)

        # return l

        # better version
        groups = defaultdict(list)
        for s in strs:
            groups["".join(sorted(s))].append(s)
        return list(groups.values())


        
        
