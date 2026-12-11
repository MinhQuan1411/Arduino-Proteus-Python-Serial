# Arduino + Proteus + Python Serial – Cảm biến khí gas MQ-2 và điều khiển Servo bằng giao diện Python

Bài thực hành **Vi điều khiển / Hệ thống nhúng**. Ba bài toán dùng **Arduino Uno (ATmega328P)**, được mô phỏng trên **Proteus** và giao tiếp với **Python (Tkinter + pySerial)** qua cổng nối tiếp ảo **COMPIM**:

| Câu | Mô phỏng Proteus | Arduino | Python | Chức năng |
|---|---|---|---|---|
| 1–2 | `Cau1-Cau2.pdsprj`: Arduino, **MQ-2**, LCD 16×2 (LM016L), LED xanh/đỏ, COMPIM | `CamBienKhiGas.ino` | `Cau2-Python.py` | Phát hiện khí gas: hiển thị trên LCD, LED và **đèn ảo trên giao diện Python** |
| 3 | `Cau3.pdsprj`: Arduino, **servo** (MOTOR-PWMSERVO), biến trở | `Cau3-arduino.ino` | — | Servo tự quét 0° → 180° → 0°, bước 5°, mỗi bước 200 ms |
| 4 | `Cau4.pdsprj`: Arduino, servo, COMPIM | `cau4-arduino.ino` | `Cau4-Python.py` | **Điều khiển góc servo** bằng 3 nút `−` / `0` / `+` (bước 5°) trên giao diện Python |

---

## 1. Cách hoạt động

### Câu 1–2: Cảnh báo khí gas
```
MQ-2 (D8, ngõ ra số) ─► Arduino ─► LCD 16x2 (RS 12, E 11, D4–D7: 5,4,3,2): "Gas Detected!" / "No Gas Detected"
                               ├─► LED xanh D6 / LED đỏ D7
                               └─► Serial 9600: "DETECTED" / "SAFE" ─► COMPIM ─► Python: đèn ảo đỏ/xanh
```
- Arduino đọc chân số của MQ-2 **mỗi 100 ms** bằng `millis()`, không dùng `delay`, nên vòng lặp không bị chặn.
- Chỉ cập nhật LCD/LED và gửi Serial **khi trạng thái thay đổi** (so sánh với `preState`), tránh làm nhấp nháy màn hình và gửi trùng lặp.
- Python mở `COM4` (9600 baud), có **luồng nền** (`threading`, daemon) đọc từng dòng. Nhận `DETECTED` thì tô đèn đỏ trên Canvas. Khi đóng cửa sổ, chương trình đóng cổng Serial an toàn.

### Câu 3: Servo quét tự động
- Hai vòng `for` quét góc theo bước 5°, mỗi bước 200 ms, nên đi hết một chiều mất khoảng 7,4 s.

### Câu 4: Điều khiển servo từ máy tính
```
Tkinter [−] [0] [+] ──"góc\n"──► Serial 9600 ──► Arduino: readStringUntil('\n') → toInt() → constrain(0,180) → servo D9
```
- Giao diện giữ biến `current_angle`, chỉ cho phép trong khoảng 0–180°, mỗi lần bấm tăng hoặc giảm 5°. Khi khởi động gửi góc 0° để đưa servo về vị trí đầu.
- Arduino **giới hạn lại** góc bằng `constrain`, nên vẫn an toàn nếu nhận dữ liệu sai.

## 2. Cấu trúc thư mục

```
proteus/   Cau1-Cau2.pdsprj, Cau3.pdsprj, Cau4.pdsprj   (Proteus 8)
arduino/   CamBienKhiGas/, Cau3-arduino/, cau4-arduino/  (Arduino IDE)
python/    Cau2-Python.py (giám sát gas), Cau4-Python.py (điều khiển servo), requirements.txt
```

## 3. Cài đặt và chạy (mô phỏng)
1. Biên dịch sketch trong Arduino IDE (*Sketch → Export Compiled Binary*). Trong Proteus, nhấp đôi vào Arduino và chọn file `.hex` ở mục *Program File*.
2. Tạo cặp cổng COM ảo bằng **VSPE** hoặc **com0com**, ví dụ COM3 ⇄ COM4. Đặt **COMPIM** trong Proteus dùng COM3, 9600 baud. Python dùng COM4.
3. Chạy mô phỏng Proteus, sau đó:
   ```bash
   pip install -r python/requirements.txt
   python python/Cau4-Python.py      # hoặc Cau2-Python.py
   ```
4. Với câu 1–2: trong Proteus, bật/tắt chân TestPin của MQ-2 để giả lập có hoặc không có khí gas.

## 4. Ưu điểm
- **Mô phỏng trọn vẹn** trên Proteus, không cần phần cứng. Dùng COMPIM để ghép mô phỏng với chương trình Python thật.
- Arduino câu 1–2 dùng **millis() không chặn** và **chỉ gửi khi trạng thái đổi**, giúp tiết kiệm băng thông Serial và LCD không nhấp nháy.
- Câu 4 giới hạn góc **ở cả hai phía** (Python và `constrain` trên Arduino). Giao thức theo dòng (`\n`) đơn giản, dễ thử bằng Serial Monitor.
- Python câu 2 đọc Serial trên **luồng riêng**, nên giao diện không bị đứng. Có đóng cổng khi thoát.

## 5. Nhược điểm / lỗi còn tồn tại
1. **Lỗi không khớp giao thức ở câu 1–2:** Arduino gửi `"SAFE"` khi hết khí gas, nhưng Python lại chờ chuỗi `"NO"`. Vì vậy sau lần báo gas đầu tiên, **đèn xanh trên giao diện không bao giờ sáng lại**.
2. Luồng đọc Serial **cập nhật Canvas trực tiếp** từ luồng phụ. Tkinter không an toàn khi gọi từ nhiều luồng, nên có thể lỗi ngẫu nhiên. Vòng `while True` kiểm tra `in_waiting` liên tục, không nghỉ, nên tốn CPU.
3. **Cổng `COM4` ghi cứng.** Lỗi mở cổng thì gọi `exit()` thay vì báo trên giao diện.
4. Câu 4 **không đọc phản hồi** từ Arduino (vòng hở). Ngay sau khi mở cổng, Arduino thật sẽ reset nên gói tin đầu có thể mất; bản này có `sleep(2)` để giảm rủi ro nhưng không kiểm chứng.
5. Câu 3 dùng `delay()`, chặn toàn bộ chương trình trong lúc quét. Biến trở trong mạch Proteus câu 3 không được đọc trong code.
6. MQ-2 chỉ dùng **ngõ ra số** (ngưỡng chỉnh bằng biến trở trên module), không đo nồng độ (ppm). Không có còi báo động.
7. Giao diện Python hiển thị cứng họ tên và MSSV. File Proteus là định dạng nhị phân, không xem được trên GitHub. Repo chưa có ảnh chụp sơ đồ mạch.

## 6. Hướng khắc phục & tối ưu
- Sửa Python thành `elif line == "SAFE":`, hoặc thống nhất một bảng lệnh chung cho cả hai phía.
- Đưa dữ liệu từ luồng đọc về luồng giao diện bằng `queue.Queue` + `root.after(50, poll)`. Dùng `ser.readline()` có timeout thay cho vòng lặp bận.
- Tự dò cổng bằng `serial.tools.list_ports`, cho chọn cổng và baud trên giao diện, báo lỗi bằng `messagebox`.
- Câu 4: Arduino trả `OK:<góc>` để Python xác nhận. Thêm thanh trượt (Scale) chọn góc trực tiếp và nút quét tự động.
- Câu 3: viết lại không chặn bằng `millis()`. Đọc biến trở (`analogRead` + `map`) để chỉnh tốc độ hoặc góc.
- Đọc **ngõ ra analog** của MQ-2 để hiển thị mức khí gas, đặt ngưỡng có trễ (hysteresis), thêm buzzer và ghi log ra CSV.
- Thêm ảnh chụp mạch Proteus và GIF demo vào `docs/`.

---
*Bài thực hành Vi điều khiển · Arduino Uno, Proteus 8, Python (Tkinter, pySerial).*
