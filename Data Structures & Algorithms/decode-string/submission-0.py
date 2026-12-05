class Solution:
    def decodeString(self, s: str) -> str:
        pattern = r"(\d+)\[([a-z]*)\]"

        while re.search(pattern,s):
            s = re.sub(pattern, lambda match:(int(match.group(1)) * match.group(2)), s)
        return s