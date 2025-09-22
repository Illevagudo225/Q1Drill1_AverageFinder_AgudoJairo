from pyscript import display
from js import document #got this from chatgpt because i ran out of troubleshooting ideas


def find_average(e): 
    num1 = float(document.getElementById("input1").value) 
    num2 = float(document.getElementById("input2").value)

    avg = (num1 + num2) / 2 #equation 
    
    if avg >= 75:
       result = f"Average: {avg:.1f} , Conrgats you passed! " #result if you passed
    else:
       result = f"Average: {avg:.1f} , Sorry, you failed!" #result if you failed

    display(result, target="output1")