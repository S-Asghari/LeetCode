from collections import deque, defaultdict
from dataclasses import dataclass
from bisect import bisect_left, bisect_right

@dataclass(frozen=True)
class Packet:
    src: int
    dest: int
    ts: int

class Router:
    def __init__(self, memoryLimit: int):
        self.cap = memoryLimit 
        self.buffer = deque()
        self.seen = set()
        self.destinationIndex: dict[int, list[Packet]] = defaultdict(list)
        self.removalCount: dict[int, int] = defaultdict(int)

    def addPacket(self, source: int, destination: int, timestamp: int) -> bool:
        p = Packet(src=source, dest=destination, ts=timestamp)
        if p in self.seen:
            return False
        if len(self.buffer) == self.cap:
            rm_packet = self.buffer.popleft()
            self.seen.remove(rm_packet)
            self.removalCount[rm_packet.dest] += 1
        self.buffer.append(p)
        self.seen.add(p)
        self.destinationIndex[destination].append(p)
        return True

    def forwardPacket(self) -> List[int]:
        if not self.buffer:
            return []
        rm_packet = self.buffer.popleft()
        self.seen.remove(rm_packet)
        self.removalCount[rm_packet.dest] += 1
        return [rm_packet.src, rm_packet.dest, rm_packet.ts]

    def binary_search(self, d, x, target):
            s, e = x, len(self.destinationIndex[d]) - 1
            while s <= e:
                m = s + (e - s) // 2
                if target < self.destinationIndex[d][m].ts:
                    e = m - 1
                elif target > self.destinationIndex[d][m].ts:
                    s = m + 1
                else:
                    return (m, m)
            return (s, e)
    
    def getCount(self, destination: int, startTime: int, endTime: int) -> int:
        lst = self.destinationIndex.get(destination)
        if not lst:
            return 0
        x = self.removalCount[destination]
        lower_bound = bisect_left(lst, startTime, lo=x, key=lambda p: p.ts)
        upper_bound = bisect_right(lst, endTime, lo=x, key=lambda p: p.ts)
        return upper_bound - lower_bound
        

# Your Router object will be instantiated and called as such:
# obj = Router(memoryLimit)
# param_1 = obj.addPacket(source,destination,timestamp)
# param_2 = obj.forwardPacket()
# param_3 = obj.getCount(destination,startTime,endTime)