'''
    1
    2 3
    4 5 6
    7 8 9 10

'''

rows = 4
start = 1
for r in range(1, rows + 1):
    for c in range(1, r + 1):
        print(start, end = " ")
        start += 1
    print()