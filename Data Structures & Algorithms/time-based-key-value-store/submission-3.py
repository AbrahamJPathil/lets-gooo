class TimeMap:

    def __init__(self):
        self.coll = collections.defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.coll[key].append([value,timestamp])

    def get(self, key: str, timestamp: int) -> str:
        currColl = self.coll[key][::-1]
        l = 0
        r = len(currColl) - 1
        while(l <= r):
            mid = (l + r)//2
            if(currColl[mid][1] <= timestamp):
                if(mid != 0 and currColl[mid-1][1] <= timestamp):
                    l = mid + 1
                    continue
                else:
                    return currColl[mid][0]
        
        
        return ""
