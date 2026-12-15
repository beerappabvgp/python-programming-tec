'''
            *
          * *
        * * *
      * * * *
    * * * * *
'''


rows = 5
for r in range(1, rows + 1):
    #  spaces 
    for c in range(1, rows - r + 1):
        print(" ", end = " ")
    
    # star
    for c in range(1, r + 1):
        print("*", end = " ")
    
    print()
    