
def arithmeticOperator():

    firstNumber  = 100
    secondNumber = 10

    additonResult         = firstNumber + secondNumber
    subractionResult      = firstNumber - secondNumber
    multiplicationResult  = firstNumber * secondNumber
    divisionResult        = firstNumber / secondNumber
    modResult             = firstNumber % secondNumber

    arithmeticResult = f"""
        Arithmetic Operator
        *******************
        firstNumber = {firstNumber}
        secondNumber = {secondNumber}

        additon Result =====>    {additonResult}
        Subraction Result =====> {subractionResult}
        Multiplication Result =====> {multiplicationResult}                 
        division Result =======> {divisionResult}
        modResult =========> {modResult}
    """
    print(arithmeticResult)




def membershipOperator():
    fruits = ["apple","orange","grapes","pineapple"]
    searchItem = "apple"
    availabilityCheck = "apple" in fruits       # positivity check 
    membershipResult = f"""
        Membership Operator
        ******************
        fruit list =====> {fruits}
        searchItem ===> {searchItem}
        fruit availble status ====> {availabilityCheck}
    """
    print(membershipResult)

membershipOperator()




# Identity Operator

def IdentityOperator():
    list1 = [5,10,6,8]
    list2 = [5,10,6,8]
    
    result =  list1 is list2

    print("result====>",result)
