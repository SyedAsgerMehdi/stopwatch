import tkinter as tk
from tkinter import ttk
import time
import threading

class Stopwatch:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Stopwatch")
        self.root.geometry("300x150")
        self.root.resizable(False, False)
        
        # Variables
        self.start_time = 0
        self.elapsed_time = 0
        self.running = False
        self.time_var = tk.StringVar()
        self.time_var.set("00:00:00")
        
        # Create GUI
        self.create_widgets()
        
    def create_widgets(self):
        # Time display
        time_frame = tk.Frame(self.root)
        time_frame.pack(pady=20)
        
        time_label = tk.Label(
            time_frame, 
            textvariable=self.time_var,
            font=("Helvetica", 24, "bold"),
            fg="blue"
        )
        time_label.pack()
        
        # Buttons frame
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)
        
        self.start_button = tk.Button(
            button_frame,
            text="Start",
            command=self.start,
            width=8,
            height=2,
            bg="green",
            fg="white",
            font=("Helvetica", 10, "bold")
        )
        self.start_button.pack(side=tk.LEFT, padx=5)
        
        self.stop_button = tk.Button(
            button_frame,
            text="Stop",
            command=self.stop,
            width=8,
            height=2,
            bg="red",
            fg="white",
            font=("Helvetica", 10, "bold")
        )
        self.stop_button.pack(side=tk.LEFT, padx=5)
        
        self.reset_button = tk.Button(
            button_frame,
            text="Reset",
            command=self.reset,
            width=8,
            height=2,
            bg="orange",
            fg="white",
            font=("Helvetica", 10, "bold")
        )
        self.reset_button.pack(side=tk.LEFT, padx=5)
        
    def format_time(self, seconds):
        """Convert seconds to HH:MM:SS format"""
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"
        
    def update_display(self):
        """Update the time display"""
        while self.running:
            current_time = time.time()
            self.elapsed_time = current_time - self.start_time
            time_str = self.format_time(self.elapsed_time)
            self.time_var.set(time_str)
            time.sleep(0.1)
            
    def start(self):
        """Start the stopwatch"""
        if not self.running:
            self.running = True
            self.start_time = time.time() - self.elapsed_time
            
            # Start update thread
            self.update_thread = threading.Thread(target=self.update_display)
            self.update_thread.daemon = True
            self.update_thread.start()
            
    def stop(self):
        """Stop the stopwatch"""
        self.running = False
        
    def reset(self):
        """Reset the stopwatch"""
        self.running = False
        self.elapsed_time = 0
        self.time_var.set("00:00:00")
        
    def run(self):
        """Start the GUI main loop"""
        self.root.mainloop()

if __name__ == "__main__":
    stopwatch = Stopwatch()
    stopwatch.run()