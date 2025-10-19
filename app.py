from tkinter import *

# Step 1: Create the main window
root = Tk()
root.title("Password Generator")
root.geometry("400x200")
root.config(bg="lightyellow")

# Step 2: Add Label widget
label = Label(root, text="Click the button to get your password", font=("Arial", 12), bg="lightyellow")
label.pack(pady=10)

label = Label(root, text="", font=("Arial", 14), fg="green", bg="lightyellow")
label.pack(pady=10)

# Step 3: Function to show the password
def show_password():
    password = "kw@12345"  # fixed password
    label.config(text=password)

# Step 4: Button to get password
button = Button(root, text="Get Password", font=("Arial", 12), bg="green", fg="white", command=show_password)
button.pack(pady=10)

# Step 5: Run the application
root.mainloop()