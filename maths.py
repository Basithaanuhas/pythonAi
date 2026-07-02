from sympy import *
from javis import speek
from custom_output import *
def calcm(expr):
    allowed = "0123456789+-*/().% "

    if all(char in allowed for char in expr):
        ans=eval(expr)
        print(Responce(f"AI (Calculator): {ans}"))
        speek(f"{expr} equals {ans}")
        return ans

    else:
        print(Error("AI: Invalid characters in expression. eq keyword for equations."))
        speek("Invalid characters in expression. Try using eq keyword for equations.")
        return "Invalid characters in expression. Try using eq keyword for equations."

def eq(question):
    if "=" in question:
        try:
            x, y, z = symbols('x y z')

            left, right = question.split("=")

            equation = Eq(eval(left), eval(right))

            answer = solve(equation)

            print(Responce(f"AI (equation): {answer}"))
            speek(f"Answer is {answer}")
            return answer
        except Exception as e:
            print(Error(f"ERROR: {e}"))
            speek(f"error occured: {e}")
            return f"ERROR: {e}" #-----------------
    else:
        print(Error("Calcualtion ERROR: equation must include a = sign. try using calc keyword for calculations"))
        speek("Calcualtion ERROR: equation must include a = sign. try using calc keyword for calculations")
        return "Calcualtion ERROR: equation must include a = sign. try using calc keyword for calculations"