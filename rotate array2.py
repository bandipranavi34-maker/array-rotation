a = [1, 2, 3, 4, 5, 6, 7, 8]
n = len(a)
mid = n // 2

# rotate first half (clockwise)
temp = a[mid-1]
for i in range(mid-1, 0, -1):
    a[i] = a[i-1]
a[0] = temp

# rotate second half (anti-clockwise)
temp = a[mid]
for i in range(mid, n-1):
    a[i] = a[i+1]
a[n-1] = temp

for i in range(n):
    print(a[i], end=" ")
