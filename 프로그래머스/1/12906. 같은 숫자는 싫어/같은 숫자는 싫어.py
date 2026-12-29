def solution(arr):
    ret = [-1]
    for a in arr:
        if a != ret[-1]:
            ret.append(a)
    return ret[1:]