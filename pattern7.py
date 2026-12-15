'''

    1
    22
    333
    4444
    55555

'''


rows = 5
for r in range(1, rows + 1):
    for c in range(1, r + 1):
        print(r, end = "")
    print()