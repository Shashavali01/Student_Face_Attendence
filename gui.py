import tkinter as tk
from tkinter import ttk, messagebox
import subprocess
import os
import csv

PYTHON = os.path.join("venv", "Scripts", "python.exe")


class FaceAttendanceApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Face Attendance System")
        self.root.state("zoomed")
        self.root.configure(bg="#edf4ff")

        # ================= HEADER =================
        header = tk.Frame(self.root, bg="#0B5ED7", height=80)
        header.pack(fill="x")

        tk.Label(
            header,
            text="FACE ATTENDANCE SYSTEM",
            bg="#0B5ED7",
            fg="white",
            font=("Segoe UI", 28, "bold")
        ).pack(pady=20)

        # ================= MAIN AREA =================
        main = tk.Frame(self.root, bg="#edf4ff")
        main.pack(fill="both", expand=True)

        # Center Card
        card = tk.Frame(
            main,
            bg="white",
            bd=3,
            relief="ridge"
        )

        card.place(relx=0.5, rely=0.5, anchor="center",
                   width=650, height=500)

        tk.Label(
            card,
            text="Student Registration",
            font=("Segoe UI", 22, "bold"),
            bg="white",
            fg="#0B5ED7"
        ).pack(pady=20)

        # ---------------- Name ----------------
        tk.Label(
            card,
            text="Name",
            font=("Segoe UI", 14),
            bg="white"
        ).pack()

        self.name_entry = tk.Entry(
            card,
            font=("Segoe UI", 14),
            width=35
        )
        self.name_entry.pack(pady=10)

        # ---------------- Roll No ----------------
        tk.Label(
            card,
            text="Roll Number",
            font=("Segoe UI", 14),
            bg="white"
        ).pack()

        self.roll_entry = tk.Entry(
            card,
            font=("Segoe UI", 14),
            width=35
        )
        self.roll_entry.pack(pady=10)

        # ---------------- Department ----------------
        tk.Label(
            card,
            text="Department",
            font=("Segoe UI", 14),
            bg="white"
        ).pack()

        self.dept_entry = tk.Entry(
            card,
            font=("Segoe UI", 14),
            width=35
        )
        self.dept_entry.pack(pady=10)

        # ---------------- Year ----------------
        tk.Label(
            card,
            text="Year",
            font=("Segoe UI", 14),
            bg="white"
        ).pack()

        self.year_entry = tk.Entry(
            card,
            font=("Segoe UI", 14),
            width=35
        )
        self.year_entry.pack(pady=10)

        # Capture Button
        ttk.Button(
            card,
            text="📸 Register & Capture",
            command=self.capture_faces
        ).pack(pady=25)

        # ================= BOTTOM BUTTONS =================
        bottom = tk.Frame(self.root, bg="#edf4ff")
        bottom.pack(pady=20)

        ttk.Button(
            bottom,
            text="🧠 Train Model",
            command=self.train_model,
            width=20
        ).grid(row=0, column=0, padx=10)

        ttk.Button(
            bottom,
            text="🎥 Take Attendance",
            command=self.take_attendance,
            width=20
        ).grid(row=0, column=1, padx=10)

        ttk.Button(
            bottom,
            text="📄 View Attendance",
            command=self.view_attendance,
            width=20
        ).grid(row=0, column=2, padx=10)

        ttk.Button(
            bottom,
            text="❌ Exit",
            command=self.root.destroy,
            width=20
        ).grid(row=0, column=3, padx=10)

    # ================= FUNCTIONS =================

    def capture_faces(self):
        name = self.name_entry.get().strip()
        roll = self.roll_entry.get().strip()
        dept = self.dept_entry.get().strip()
        year = self.year_entry.get().strip()

        if not all([name, roll, dept, year]):
            messagebox.showwarning(
                "Missing Details",
                "Please fill all fields."
            )
            return

        subprocess.run(
            [PYTHON, "capture_faces.py", name, roll, dept, year],
            check=True
        )

    def train_model(self):
        subprocess.run([PYTHON, "train_model.py"], check=True)

    def take_attendance(self):
        subprocess.run([PYTHON, "attendance.py"], check=True)

    def view_attendance(self):

        path = os.path.join("attendance", "attendance.csv")

        if not os.path.exists(path):
            messagebox.showerror("Error", "Attendance file not found.")
            return

    # New window
        window = tk.Toplevel(self.root)
        window.title("Attendance Records")
        window.geometry("700x450")
        window.configure(bg="white")

    # Heading
        tk.Label(
        window,
        text="Attendance Records",
        font=("Arial", 18, "bold"),
        bg="white",
        fg="blue"
        ).pack(pady=10)

    # Table
        columns = ("Name", "Date", "Time")

        tree = ttk.Treeview(window, columns=columns, show="headings")

        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=200, anchor="center")

        scrollbar = ttk.Scrollbar(window, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)

        scrollbar.pack(side="right", fill="y")
        tree.pack(fill="both", expand=True, padx=20, pady=10)

        with open(path, "r", newline="") as file:
            reader = csv.reader(file)
            next(reader, None)

            for row in reader:
                tree.insert("", tk.END, values=row)

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    app = FaceAttendanceApp()
    app.run()