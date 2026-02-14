with open("test.txt", "r") as f:
    data = f.read().strip().splitlines()

count = 0

def check_increasing(s):
    for n in range(1, len(s)):
        first = int(s[n-1])
        second = int(s[n])
        if (abs(second - first) <= 3) and (second > first) :
            continue
        else:
            return False
    return True

def check_decreasing(s):
    for n in range(1, len(s)):
        first = int(s[n-1])
        second = int(s[n])
        if (abs(second - first) <= 3) and (second < first) :
            continue
        else:
            return False
    return True

for line in data:
    s = line.split(" ")
    if check_increasing(s) or check_decreasing(s):
        count += 1
    
print(count) #502