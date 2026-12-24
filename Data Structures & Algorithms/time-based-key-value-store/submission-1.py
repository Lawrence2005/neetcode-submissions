class TimeMap:

    def __init__(self):
        self.keyValTime = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.keyValTime:
            self.keyValTime[key] = []
        self.keyValTime[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.keyValTime:
            return ""
        
        result = ""
        left, right = 0, len(self.keyValTime[key]) - 1
        while left <= right:
            middle = left + (right - left) // 2
            if self.keyValTime[key][middle][0] > timestamp:
                right = middle - 1
            else:
                left = middle + 1
                result = self.keyValTime[key][middle][1]
        return result