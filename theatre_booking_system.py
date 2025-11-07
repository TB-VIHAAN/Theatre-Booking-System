import tkinter as tk
from tkinter import messagebox
import turtle

root = tk.Tk()
root.title("🎟 Theatre Ticket Booking System")
root.geometry("1920x1200")
root.configure(bg="#1a1a1a")

# ---- Header ----
tk.Label(root, text="🎬 Theatre Ticket Booking", font=("Arial", 18, "bold"), bg="#1a1a1a", fg="gold").pack(pady=15)

# ---- Movie Selection ----
tk.Label(root, text="Select Movie:", font=("Arial", 12), bg="#1a1a1a", fg="white").pack()
movies = ["Dune 2", "Jok er 2", "Deadpool 3", "Oppenheimer"]
movie_var = tk.StringVar(value=movies[0])
tk.OptionMenu(root, movie_var, *movies).pack(pady=5)

# ---- Show Time Selection ----
tk.Label(root, text="Select Show Time:", font=("Arial", 12), bg="#1a1a1a", fg="white").pack()
times = ["10:00 AM", "1:30 PM", "7:00 PM"]
time_var = tk.StringVar(value=times[0])
tk.OptionMenu(root, time_var, *times).pack(pady=5)

# ---- Seat Selection ----
tk.Label(root, text="Select Seats:", font=("Arial", 12, "bold"), bg="#1a1a1a", fg="white").pack(pady=10)

seat_frame = tk.Frame(root, bg="#1a1a1a")
seat_frame.pack()

seat_selected = []

# Pre-booked seats (already taken)
booked_seats = {"A3", "B2", "C4", "D5", "E1"}

def select_seat(seat_button, seat_no):
    if seat_no in booked_seats:
        messagebox.showwarning("Unavailable", f"Seat {seat_no} is already booked!")
        return
    if seat_no in seat_selected:
        seat_selected.remove(seat_no)
        seat_button.config(bg="SystemButtonFace")
    else:
        seat_selected.append(seat_no)
        seat_button.config(bg="lightgreen")

# Create 5x5 seat grid
for row in range(5):
    for col in range(5):
        seat_no = f"{chr(65+row)}{col+1}"
        btn = tk.Button(seat_frame, text=seat_no, width=4)
        btn.grid(row=row, column=col, padx=5, pady=5)
        if seat_no in booked_seats:
            btn.config(bg="red", state="disabled")  # booked seat
        else:
            btn.config(command=lambda button=btn, seat=seat_no: select_seat(button, seat))

# ---- Color Legend (Index) ----
legend_frame = tk.Frame(root, bg="#1a1a1a")
legend_frame.pack(pady=15)

def color_box(color):
    box = tk.Label(legend_frame, bg=color, width=2, height=1)
    box.pack(side="left", padx=5)
    return box

color_box("red")
tk.Label(legend_frame, text="Booked", bg="#1a1a1a", fg="white").pack(side="left", padx=10)

color_box("lightgreen")
tk.Label(legend_frame, text="Selected", bg="#1a1a1a", fg="white").pack(side="left", padx=10)

color_box("SystemButtonFace")
tk.Label(legend_frame, text="Available", bg="#1a1a1a", fg="white").pack(side="left", padx=10)

# ---- Price Calculation ----
ticket_price = 150

def confirm_booking():
    if not seat_selected:
        messagebox.showwarning("No Seats Selected", "Please select at least one seat!")
        return
    total = len(seat_selected) * ticket_price
    info = f"""
🎬 Movie: {movie_var.get()}
🕒 Time: {time_var.get()}
💺 Seats: {', '.join(seat_selected)}
💰 Total: ₹{total}
"""
    messagebox.showinfo("Booking Confirmed ✅", info)
    root.destroy()  # close Tkinter window
    thank_you_animation()  # start turtle animation

# ---- Confirm Button ----
tk.Button(root, text="Confirm Booking", font=("Arial", 12, "bold"), bg="gold", fg="black", command=confirm_booking).pack(pady=20)

# ---- Turtle Animation ----
def thank_you_animation():
    t = turtle.Turtle()
    t.hideturtle()
    t.speed(5)
    screen = turtle.Screen()
    screen.bgcolor("black")
    t.color("gold")
    t.penup()
    t.goto(0, 0)
    t.write("🎟 Thank You for Booking! 🎬", align="center", font=("Arial", 20, "bold"))
    t.goto(0, -40)
    t.color("white")
    t.write("Enjoy Your Movie!", align="center", font=("Arial", 16, "italic"))
    turtle.done()

root.mainloop()
