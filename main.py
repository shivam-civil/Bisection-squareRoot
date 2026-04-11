def square_root_bisection(num,tol=1e-7,max_iters=100) :
    if num < 0 :
        raise ValueError("Square root of negative number is not defined in real numbers")
    if num in [0,1] :
        print(f"The square root of {num} is {num}")
        return num
    a = 0 
    b = max(1,num)
    func = lambda x:x**2 - num
    for i in range(max_iters):
        mid = (a+b)/2
        if func(mid) == 0 or (b - a) <= tol:
            print(f"The square root of {num} is approximately {mid}")
            return mid 
        elif func(a)*func(mid) < 0 :
            b = mid 
        else :
            a = mid 
    print(f"Failed to converge within {max_iters} iterations")
    return None        

