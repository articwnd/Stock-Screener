import tkinter as tk 

window = tk.Tk()
window.title("Test search bar")
window.geometry("400x300")

search_var = tk.StringVar()
search_entry = tk.Entry(window, textvariable=search_var, font=("Arial", 12))
search_entry.pack()

suggestion_list = tk.Listbox(window, font=("Arial", 12))
suggestion_list.pack()

# word suggestion 
'''
def update_suggestions(*args):
    search_term = search_var.get()
    suggestions = ["New York", "Los Angeles", "Chicago", "Houston"]
    matching_suggestions = [suggestion for suggestion in suggestions if suggestions.lower().startswith(search_term.lower())]
'''



window.mainloop()