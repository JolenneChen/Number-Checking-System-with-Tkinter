import tkinter as tk

def real_number(number):
    return number.isdigit()

def is_prime(n):
    if n <= 1:
        return False
    
    for i in range(2, int(n**0.5) + 1): #square root 0.5
        if n % i == 0:
            return False
    
    return True

def submit():
    n = number.get()
    window.destroy()
    new_window = tk.Tk()
    new_window.geometry("400x400")
    new_window['bg']="grey"

    if real_number(n):
        n = int(n)

        title = tk.Label(new_window,text="What is the number?",bg="pink",width=20)
        title.place(relx=0.5,rely=0.4 , anchor="center")

        output = tk.Label(new_window,text="",width=20)
        output.place(relx=0.5,rely=0.5 , anchor="center")
        
        Prime = tk.Label(new_window,text="",width=20)
        Prime.place(relx=0.5,rely=0.6 , anchor="center")


        if n % 2 == 0:
            output.config(text =f"{n} is a odd number")
        else :
            output.config(text = f"{n} is a even number")
        
        if is_prime(n):
            Prime.config(text=f"{n} is prime")
        else:
            Prime.config(text=f"{n} is not prime")


        new_window.mainloop()
    else:
        title= tk.Label(new_window,text="Login Failed",fg="red", width=20)
        title.place(relx=0.5,rely=0.5,anchor="center")


window= tk.Tk()
window.geometry("400x400")
window['bg']= "grey"
window.title("Number Checking System")

Title =tk.Label(window,text="Insert a number to check",)
Title.place(relx=0.5,rely=0.2,anchor= "center")

number = tk.Entry(window,bg="white")
number.place(relx=0.5,rely=0.3,anchor= "center")

button = tk.Button(window,text="Submit",bg="green",width=15, command=submit)
button.place(relx=0.5,rely=0.4,anchor="center")


window.mainloop()