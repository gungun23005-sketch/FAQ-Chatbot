import tkinter as tk
from tkinter import scrolledtext

faq = {
    "what is python": "Python is a popular programming language.",
    "what is ai": "AI stands for Artificial Intelligence.",
    "what is machine learning": "Machine Learning is a branch of AI.",
    "who developed python": "Python was developed by Guido van Rossum."
}

def get_response():
    user_text = entry.get().strip().lower()
    print("User typed =", repr(user_text))

    response = faq.get(user_text, "Sorry, I don't know the answer.")

    chat_area.insert(tk.END, f"You: {user_text}\n")
    chat_area.insert(tk.END, f"Bot: {response}\n\n")

    entry.delete(0, tk.END)

root = tk.Tk()
root.title("FAQ Chatbot")

chat_area = scrolledtext.ScrolledText(root, width=50, height=15)
chat_area.pack(pady=10)

entry = tk.Entry(root, width=40)
entry.pack(pady=5)

send_btn = tk.Button(root, text="Send", command=get_response)
send_btn.pack()

root.mainloop()