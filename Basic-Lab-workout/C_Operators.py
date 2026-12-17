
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



def LogicalOperator():
  
    candidateAge = 27
    cbilScore    = 500

    if candidateAge > 18 and cbilScore > 700:
        print("Loan Elgible")
    else:
        print("Loan Not elgible")


#LogicalOperator()


















def membershipOperator():
    fruits = ["apple","orange","grapes","pineapple"]
    searchItem = "apple"

    if searchItem in fruits:
        print(f"""{searchItem} is available""")
    else:
        print(f"""{searchItem} Not available""")







# Identity Operator

def IdentityOperator():
    a = 5
    b = 4

    if a is not b:
        print("A and B is not same")
    else:
        print("A and B is both values same")


IdentityOperator()
