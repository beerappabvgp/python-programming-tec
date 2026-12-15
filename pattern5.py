'''
    * * * * * * * * *
      * * * * * * *
        * * * * *
          * * *
            *

'''


rows = 5

for r in range(1, rows + 1):
    # space
    for c in range(1, r):
        print(" ", end = " ")
    # stars
    for c in range(1, 2*(rows - r) + 2):
        print("*", end = " ")
    print()
    