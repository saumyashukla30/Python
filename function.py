def find_largest(*names):
    max=0
    for s in names:
        if len(s)>max:
            max=len(s)
    return max
find (find_largest("january","febuary","March"))
