from pyscript import document:

def compute_average(event):
    #Get the input values and convert to float
    score1 = float(document.getElementById("score1").value)
    score2 = float(document.getElementById("score2").value)

    #Calculate the average
    average = (score1 + score2) / 2

    #Determine if the average is passing or failing
    if average >= 75:   
        result = "Passed"
    else:
        result = "Failed"  

    #Display the result
    document.getElementById("result").innerText = str(round(average, 2))
    document.getElementById("result").innerText = result
    