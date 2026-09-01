'''Write a function flatten(nested) that takes a list which may contain other lists nested to 
arbitrary depth, and returns a single flat list of all the
 non-list elements, in order. Example: flatten([1, [2, [3, 4], 5], 6]) should return
  [1, 2, 3, 4, 5, 6].'''

def flatten(nested):
    result = []
    for item in nested:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item) 
    return result

a = [1,2,[3,4,[5],6]]
print(flatten(a))