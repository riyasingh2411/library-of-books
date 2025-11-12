import webbrowser
print("WELCOME")

def run():
    while True:
        print("\npress 1 for Continue")
        print("press 2 for Exit")

        a = int(input("Continue or Exit: "))

        if a == 1:
            book1()
        elif a == 2:
            print("Thank you for visiting!")
            break
        else:
            print("Invalid choice. Please try again.")


def book1():
    print("press 1 for Maths")
    print("press 2 for Chemistry")
    print("press 3 for Physics")
    print("press 4 for BEEE")

    b = int(input("Enter book number to continue: "))

    if b == 1:
        print("Maths: Calculus and Linear Algebra")
        webbrowser.open("https://courses.smp.uq.edu.au/MATH3401/Lectures/1051nosol.pdf")
    elif b == 2:
        print("Chemistry: Electrochemistry")
        webrowser.open("https://www.bdu.ac.in/cde/SLM/B.Sc.%20Chemistry/I%20Year/Major%20Paper%20-%20I%20General%20Chemistry.pdf")
    elif b == 3:
        print("Physics: Semiconductor")
        webbrowser.open("https://ncert.nic.in/textbook/pdf/leph206.pdf")
    elif b == 4:
        print("BEEE: AC and DC Circuit")
        webbrowser.open("https://www.griet.ac.in/nodes/BEEE.pdf")
    else:
        print("Invalid book number.")

# Start the program
run()
