from pathlib import Path
from collections import Counter
file = (Path(__file__).parent / "input" / "input.txt").read_text()
nums = list(map(int, file.splitlines()))

most_common = {}

# for i in nums:
#     most_common[i]=most_common.get(i, 0) + 1
    
# for i in most_common:

counts = Counter(nums)
max_3= counts.most_common()[-3:]
ans = 1
print(max_3)
for i in max_3:
    ans *= i[0]
print(ans)