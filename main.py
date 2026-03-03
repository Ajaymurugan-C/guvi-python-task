# 1) Even and Odd Numbers
x = [10, 501, 22, 37, 100, 999, 87, 351]
even = []
odd = []
for a in x:
    if a % 2 == 0:
        even.append(a)
    else:
        odd.append(a)
print("Even:", even)
print("Odd:", odd)

# 2) Prime Numbers Count and List
x = [10, 501, 22, 37, 100, 999, 87, 351]
prime = []
for a in x:
    if a > 1:
        c = 0
        for b in range(2, a):
            if a % b == 0:
                c = 1
                break
        if c == 0:
            prime.append(a)
print("Prime Count:", len(prime))

# 4) Sum of First and Last Digit
a = 97
last = a % 10
b = a
while b >= 10:
    b = b // 10
first = b
c = first + last
print("Sum of the First and Last Digit:", c)

# 5) Ways to Make Rs.10
count = 0
for a in range(11):
    for b in range(6):
        for c in range(3):
            for d in range(2):
                if a*1 + b*2 + c*5 + d*10 == 10:
                    print(a, b, c, d)
                    count = count + 1
print("Total Ways:", count)

# 6) Duplicates in Three Lists
x = [3, 9, 5, 8]
y = [8, 6, 5, 0]
z = [6, 7, 8, 3]
dup = []
for a in x:
    if a in y and a in z:
        dup.append(a)
print("Duplicates:", dup)

# 7) First Non-Repeating Element
x = [4, 5, 1, 2, 0, 4]
for a in x:
    if x.count(a) == 1:
        print(a)
        break

# 8) Minimum in Rotated Sorted List
x = [4, 5, 6, 7, 1, 2, 3]
min = x[0]
for a in x:
    if a < min:
        min = a
print("Minimum number:", min)

# 9) Triplet with Given Sum
x = [10, 20, 30, 9]
target = 59
found = 0
for a in range(len(x)):
    for b in range(a+1, len(x)):
        for c in range(b+1, len(x)):
            if x[a] + x[b] + x[c] == target:
                print("Triplet:", x[a], x[b], x[c])
                found = 1
if found == 0:
    print("No Triplet")

# 10) Sublist with Sum Zero
x = [4, 2, -3, 1, 6]
found = 0
for a in range(len(x)):
    sum = 0
    for b in range(a, len(x)):
        sum = sum + x[b]
        if sum == 0:
            found = 1
print("Sublist:", found)