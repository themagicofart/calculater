# imports

import tkinter as tk

#main screen
   # Create the main application window
root = tk.Tk()
# Set the NAME of the window
root.title("My Application")
# SET THE SIZE OF THE WINDOW
root.geometry("420x720")
# makes the ui elments look thou good
entry = tk.Entry(root, width=50, font=("lora", 19, "bold"), borderwidth=5, relief="groove")
#where to place the elemnts
entry.grid(row=0, column=0, pady=10, columnspan=2)
#take user input
def calculate(button):
    if button == "=":
        try:
            result = eval(entry.get()) #entry.get() → gets what’s inside the input box (eg "2+3*4")
            entry.delete(0, tk.END) #empty the input box
            entry.insert(0, str(result)) #replace the input box with the result
        #Error Handling
        except:
            entry.delete(0, tk.END) #empty the input box
            entry.insert(0, str("error")) #replace the input box with the error message
    elif button == "c":
        entry.delete(0, tk.END) #empty the input box
    else:
        entry.insert(tk.END, button) #put the button text at the end of the input box

#buttons layout
buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '.', '=', '+',
    'C'
]

#sets where the buttons will be placed
row, col = 1, 0 # set rwo and column for the first button
for btn in buttons: # loop over each button
    #DO NOT BE AFRAID #DO NOT BE AFRAID #DO NOT BE AFRAID #DO NOT BE AFRAID #DO NOT BE AFRAID #DO NOT BE AFRAID #DO NOT BE AFRAID
    action = lambda x=btn: calculate(x) # define the action for each button #DO NOT BE AFRAID #DO NOT BE AFRAID #DO NOT BE AFRAID 
#DO NOT BE AFRAID #DO NOT BE AFRAID #DO NOT BE AFRAID #DO NOT BE AFRAID #DO NOT BE AFRAID #DO NOT BE AFRAID #DO NOT BE AFRAID #DO NOT BE AFRAID
    b = tk.Button(root, text=btn, width=5, height=2, font=("Arial", 14), command=action)
    b.grid(row=row, column=col, padx=5, pady=5)
    col += 1
    if col > 3:
        col = 0
        row += 1

#makes the window stay open until closed by the user
root.mainloop()