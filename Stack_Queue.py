#implement a stack function that takes input an array of integers 
#and then performs the LIFO operation twice and prints both the current stack as well as the values removed



input_data = [0,1,2,56,6,275,27,2,6245,5,6,245,245,5,9,72,8]


def stack_func(input_var:list): 
    ''' Input: list
        Output: print to screen and returns array
        LastChanged: NA
        Dependencies: NA
    '''
    pop1 = input_var.pop()
    pop2 = input_var.pop()
    print(pop1,pop2)
    print(input_var)


    return input_var

def queue_func(input_var:list):
    ''' Input: list
        Output: print to screen and returns array
        LastChanged: NA
        Dependencies: NA
    '''
    pop1 = input_var.pop(0)
    pop2 = input_var.pop(0)
    print(pop1,pop2)
    print(input_var)

    return input_var



if __name__ == "__main__":
    stack_func(input_data)
    #queue_func(input_data)