class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for s in strs:
            result += str(len(s)) + '#' + s
        return result

    def decode(self, s: str) -> List[str]:
        result = []
        currIdx = 0
        while currIdx < len(s):
            header = currIdx
            while header < len(s) and s[header] != '#':
                header += 1
            length = int(s[currIdx : header])
            
            result.append(s[header + 1: header + 1 + length])
            currIdx = header + 1 + length
        return result