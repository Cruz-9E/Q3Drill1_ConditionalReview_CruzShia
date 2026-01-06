from pyscript import display, document

def compute_average(event): 
    # Get input values and convert to float
    score1 = float(document.getElementById("score1").value)
    score2 = float(document.getElementById("score2").value)
   
    # Clear previous output
    document.getElementById('output1').innerHTML = ''
    document.getElementById('output2').innerHTML = ''
    
    # Calculate average and define passing score
    average = (score1 + score2)/2
    passing_score = 75
    
    # Conditional statement to determine if the user passed or failed
    if average >= passing_score: 
        status = "You Passed"
    else:
        status = "You Failed"
    
    # Display results    
    display(f"Average: {average}", target="output1")
    display(status, target = "output2")