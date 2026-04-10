import math 
import logging 
file=input("Enter Filname or Space to default : ")
logging.basicConfig(filename=file if file.strip() else 'logs.log' ,level=logging.INFO,format='%(asctime)s - %(levelname)s - %(message)s')

class BisectionSquareRoot:
    def __init__(self):
        pass


    def find_interval(self,func,start=0,end=100,step=1,tol=1e-10):
        """
        This function returns (root,root) if it fnds the root on integers 0 to 100.
        Elif 
        """
        logging.info("Inside find_interval method")
        a = start
        b = a+step 
        while b<= end :
            if abs(func(a)) < tol :
                logging.info(f"we found the root on intergers 0-100 and root is {a}")
                return a,a
            elif abs(func(b)) < tol :
                logging.info(f"we found the root on intergers 0-100 and root is {b}")
                return b,b
            
            if func(a)*func(b) < 0 :
                logging.info(f"We found the interval at ({a},{b})")
                return a,b 
            a = b
            b += step 
        raise ValueError("No possible roots found..")

    def bisection_method_root_calc(self,func,a,b,tol=1e-10,max_iters=100) :
        """
        This function uses binary search to get the root.
        """
        logging.info("Inside Bisection Method")
        if func(a) * func(b) >= 0 :
            raise ValueError("func has no roots in interval [a,b]")
        for i in range(max_iters) :
            mid = (a+b)/2
            if abs(func(mid)) < tol :
                logging.info(f"Got the root in {i} iterations")
                return mid 
            elif func(a)*func(mid) < 0 :
                b=mid 
            else :
                a = mid 
        logging.info(f"We can't match the tolerance {max_iters} iterations so return the almost matched mid. ")        
        return (a+b)/2      # In case of not match of tolerance, it returns the last mid value      

    
def main(): 
    logging.info('Inside main function...')
    obj1=BisectionSquareRoot()
    number=int(input("Enter a number to find square root : "))
    func=lambda x:x**2 - number 
    a,b = obj1.find_interval(func)
    if a==b:
        logging.info("We find the root from find_interval method")
        print(f"Root is {a}")
    else :
        root = obj1.bisection_method_root_calc(func,a,b)    
        print(f"Root is {root}")
        

if __name__ == "__main__" :
    main()      
