
import math
import os
import re
import sys
from collections import Counter, defaultdict, deque
from dataclasses import dataclass, field
for row in os.scandir('/input'):
    for line in open(row).read().split(' '):
        file = int(line.split()[0]) + 1;
        dist = [-(row in'.S') for row in line + '\n' * file];
        queue = deque([line.find('E')])
        while queue:
            node = queue.popleft()
            for nxt in [node + 1, node - 1, node -file, node + file]:
                if dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[line.find('S')])
        sys.stdout = open('out'.join(row.path .split('in')), 'a')