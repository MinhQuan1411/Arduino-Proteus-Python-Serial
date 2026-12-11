import tkinter as tk
import serial
import threading

# Kết nối Serial
try:
    ser = serial.Serial('COM4', 9600, timeout=1)
except serial.SerialException:
    print("Không thể mở COM4. Kiểm tra lại kết nối.")
    exit()

# Hàm đọc serial
def read_serial():
    while True:
        if ser.in_waiting:
            try:
                line = ser.readline().decode('utf-8').strip()
                print(f"[Serial] Received: {line}")
                if line == "DETECTED":
                    canvas.itemconfig(red_led, fill="red")
                    canvas.itemconfig(green_led, fill="black")
                elif line == "NO":
                    canvas.itemconfig(green_led, fill="green")
                    canvas.itemconfig(red_led, fill="black")
            except Exception as e:
                print(f"Lỗi đọc serial: {e}")

# GUI Tkinter
root = tk.Tk()
root.title("Lại Đỗ Minh Quân - 2386300044")  # ✅ Đổi tên giao diện ở đây
root.geometry("320x150")
root.resizable(False, False)

canvas = tk.Canvas(root, width=320, height=150, bg="white")
canvas.pack()

canvas.create_text(80, 30, text="No Gas Detected", font=("Arial", 12))
green_led = canvas.create_oval(60, 50, 90, 80, fill="green")

canvas.create_text(240, 30, text="Gas Detected", font=("Arial", 12))
red_led = canvas.create_oval(220, 50, 250, 80, fill="black")

# Luồng đọc serial
serial_thread = threading.Thread(target=read_serial, daemon=True)
serial_thread.start()

# Đảm bảo đóng serial khi thoát
def on_closing():
    try:
        if ser.is_open:
            ser.close()
    except:
        pass
    root.destroy()

root.protocol("WM_DELETE_WINDOW", on_closing)
root.mainloop()
