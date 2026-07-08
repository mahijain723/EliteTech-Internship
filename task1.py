import tkinter as tk
from tkinter import scrolledtext
from transformers import pipeline

# Load summarizer
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

def summarize_text():
    input_text = text_input.get("1.0", tk.END)
    summary = summarizer(input_text, max_length=100, min_length=30, do_sample=False)
    summary_output.delete("1.0", tk.END)
    summary_output.insert(tk.END, summary[0]['summary_text'])

# GUI setup
root = tk.Tk()
root.title("Article Summarizer")
root.geometry("800x600")

tk.Label(root, text="Enter Article Text Below:").pack()
text_input = scrolledtext.ScrolledText(root, wrap=tk.WORD, width=100, height=15)
text_input.pack(pady=10)

tk.Button(root, text="Summarize", command=summarize_text).pack(pady=5)

tk.Label(root, text="Summary:").pack()
summary_output = scrolledtext.ScrolledText(root, wrap=tk.WORD, width=100, height=10)
summary_output.pack(pady=10)

root.mainloop()