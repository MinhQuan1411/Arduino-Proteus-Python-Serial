import tkinter as tk
import serial
import time

# Khởi tạo kết nối Serial với Arduino (thay COM4 thành cổng phù hợp)
try:
    ser = serial.Serial('COM4', 9600, timeout=1)
    time.sleep(2)  # Đợi Arduino reset sau khi mở cổng
except serial.SerialException:
    print("Không thể mở cổng COM4. Kiểm tra kết nối.")
    exit()

# Góc hiện tại của servo
current_angle = 0

def send_angle(angle):
    """Gửi góc hiện tại đến Arduino qua Serial"""
    ser.write(f"{angle}\n".encode('utf-8'))
    print(f"Đã gửi góc: {angle}")

def update_label():
    """Cập nhật label hiển thị góc"""
    angle_label.config(text=f"Góc hiện tại: {current_angle}°")

def decrease_angle():
    global current_angle
    if current_angle >= 5:
        current_angle -= 5
        send_angle(current_angle)
        update_label()

def reset_angle():
    global current_angle
    current_angle = 0
    send_angle(current_angle)
    update_label()

def increase_angle():
    global current_angle
    if current_angle <= 175:
        current_angle += 5
        send_angle(current_angle)
        update_label()

# GUI setup
root = tk.Tk()
root.title("Điều khiển Servo")
root.geometry("350x200")

# Hiển thị MSSV và Họ tên
info_label = tk.Label(root, text="2386300044 - Lại Đỗ Minh Quân", font=("Arial", 12))
info_label.pack(pady=10)

# Label hiển thị góc hiện tại
angle_label = tk.Label(root, text=f"Góc hiện tại: {current_angle}°", font=("Arial", 14))
angle_label.pack(pady=10)

# Frame chứa 3 nút điều khiển
button_frame = tk.Frame(root)
button_frame.pack(pady=15)

btn_decrease = tk.Button(button_frame, text="-", font=("Arial", 16), width=5, command=decrease_angle)
btn_decrease.grid(row=0, column=0, padx=10)

btn_reset = tk.Button(button_frame, text="0", font=("Arial", 16), width=5, command=reset_angle)
btn_reset.grid(row=0, column=1, padx=10)

btn_increase = tk.Button(button_frame, text="+", font=("Arial", 16), width=5, command=increase_angle)
btn_increase.grid(row=0, column=2, padx=10)

# Gửi giá trị 0 độ khi khởi động để khởi tạo vị trí servo
send_angle(current_angle)

root.mainloop()
