import tkinter as tk
from tkinter import messagebox, scrolledtext
import os
import threading

try:
    from groq import Groq
except ImportError:
    # Fallback to display error in GUI if groq is not installed, instead of crashing before Tkinter starts
    Groq = None

def generate_metadata(api_key, topic):
    if Groq is None:
        return "Error: Please install groq package using: pip install groq"

    client = Groq(api_key=api_key)
    prompt = f"""Generate a catchy YouTube video title, a detailed description, and relevant hashtags for the following topic:
Topic: {topic}

Format the output clearly with:
**Title:**
**Description:**
**Hashtags:**
"""
    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful YouTube content strategist expert."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            model="llama3-8b-8192",
            temperature=0.7,
            max_tokens=1024,
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}"

class YouTubeMetadataGenerator:
    def __init__(self, master):
        self.master = master
        master.title("YouTube Metadata Generator (Groq API)")
        master.geometry("600x600")

        # API Key
        tk.Label(master, text="Groq API Key:").pack(anchor="w", padx=10, pady=(10, 0))
        self.api_key_entry = tk.Entry(master, show="*", width=50)
        self.api_key_entry.pack(padx=10, pady=5, fill="x")

        # Pre-fill API key from environment if available
        env_api_key = os.environ.get("GROQ_API_KEY", "")
        if env_api_key:
            self.api_key_entry.insert(0, env_api_key)

        # Topic/Keywords
        tk.Label(master, text="Video Topic or Keywords:").pack(anchor="w", padx=10, pady=(10, 0))
        self.topic_entry = tk.Entry(master, width=50)
        self.topic_entry.pack(padx=10, pady=5, fill="x")

        # Generate Button
        self.generate_btn = tk.Button(master, text="Generate Metadata", command=self.start_generation)
        self.generate_btn.pack(pady=15)

        # Output Area
        tk.Label(master, text="Generated Output:").pack(anchor="w", padx=10)
        self.output_text = scrolledtext.ScrolledText(master, wrap=tk.WORD, width=70, height=20)
        self.output_text.pack(padx=10, pady=5, fill="both", expand=True)

        # Copy Button
        self.copy_btn = tk.Button(master, text="Copy Output", command=self.copy_to_clipboard)
        self.copy_btn.pack(pady=10)

    def start_generation(self):
        api_key = self.api_key_entry.get().strip()
        topic = self.topic_entry.get().strip()

        if not api_key:
            messagebox.showwarning("Input Error", "Please enter your Groq API Key.")
            return
        if not topic:
            messagebox.showwarning("Input Error", "Please enter a topic or keywords.")
            return

        self.generate_btn.config(state="disabled")
        self.output_text.delete(1.0, tk.END)
        self.output_text.insert(tk.END, "Generating... Please wait.\n")

        # Run generation in a separate thread to not freeze GUI
        threading.Thread(target=self.run_generation, args=(api_key, topic), daemon=True).start()

    def run_generation(self, api_key, topic):
        result = generate_metadata(api_key, topic)

        # Update GUI from the main thread
        self.master.after(0, self.update_output, result)

    def update_output(self, result):
        self.output_text.delete(1.0, tk.END)
        self.output_text.insert(tk.END, result)
        self.generate_btn.config(state="normal")

    def copy_to_clipboard(self):
        content = self.output_text.get(1.0, tk.END).strip()
        if content:
            self.master.clipboard_clear()
            self.master.clipboard_append(content)
            self.master.update() # keep the clipboard updated
            messagebox.showinfo("Copied", "Content copied to clipboard!")

if __name__ == "__main__":
    root = tk.Tk()
    app = YouTubeMetadataGenerator(root)
    root.mainloop()
