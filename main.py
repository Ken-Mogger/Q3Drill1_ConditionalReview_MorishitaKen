from pyscript import document

def compute_average(event):
    # Collect input scores
    first_score = float(document.getElementById("score1").value)
    second_score = float(document.getElementById("score2").value)

    # Calculate the final average
    final_average = (first_score + second_score) / 2

    # Determine grade status
    if final_average >= 85:
        status = "Passed (Excellent)"
    elif 75 <= final_average < 85:
        statues = "Passed"
    else:
        status = "Failed"

    # SHow output on the page
    document.getElementById("average").innerText = round(round(final_average, 2))
    document.getElementById("result").innerText = status
