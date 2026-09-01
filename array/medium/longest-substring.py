#longest substring without duplicate characters

s = 'avanya'

def subs(str):
    current = max_string = str[0]
    for i in range(len(str)):
        if str[i] == str[i+1]:
            current.remove.all()
            continue
        else:
            current.add(str[i])
            max_string = max(current, max_string)   
    return max_string