q = int(input())
 
while q > 0:
    n, m = map(int, input().split())
 
    s = input()
    t = input()
 
    freq = [0] * 26
 
    i = 0
    while i < n:
        index = ord(s[i]) - ord('a')
        freq[index] += 1
        i += 1
 
    i = 0
    while i < m:
        index = ord(t[i]) - ord('a')
        freq[index] -= 1
        i += 1
 
    target = [0] * 26
 
    target[ord('s') - ord('a')] = 1
    target[ord('i') - ord('a')] = 1
    target[ord('x') - ord('a')] = 1
 
    if freq == target:
        print("YES")
    else:
        print("NO")
 
    q -= 1