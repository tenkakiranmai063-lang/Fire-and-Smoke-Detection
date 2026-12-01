# ========================= IMPORTS =========================
import torch
import cv2
import sys
import smtplib
from email.mime.text import MIMEText
from datetime import datetime

# ================= EMAIL CONFIG =================
EMAIL_SENDER = "tenkakiranmai063@gmail.com"
EMAIL_PASSWORD = "hzci xvfi febj ishi"   # Gmail App Password
EMAIL_RECEIVER = "23211a66g9@bvrit.ac.in"
LOCATION = "Industrial Area, Hyderabad"


# ================= SEVERITY LOGIC =================
def estimate_severity(cls_name, conf, box, img_shape):
    h, w = img_shape[:2]
    x1, y1, x2, y2 = box

    box_area = max(1, (x2 - x1) * (y2 - y1))
    img_area = w * h
    area_ratio = box_area / img_area

    # FIRE
    if cls_name == "fire":
        if conf >= 0.45 or area_ratio >= 0.12:
            return "HIGH"
        elif conf >= 0.35 or area_ratio >= 0.06:
            return "MEDIUM"
        else:
            return "LOW"

    # SMOKE
    elif cls_name == "smoke":
        if conf >= 0.30 and area_ratio >= 0.20:
            return "MEDIUM"
        else:
            return "LOW"

    return "LOW"


severity_rank = {"LOW": 0, "MEDIUM": 1, "HIGH": 2}


# ================= EMAIL FUNCTION =================
def send_iot_alert(class_name, confidence, severity):
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    subject = f"🔥 Fire & Smoke Alert - {severity} Severity"

    message = f"""
IoT Fire & Smoke Detection Alert

Detected Object : {class_name.upper()}
Confidence      : {confidence:.2f}
Severity Level  : {severity}
Location        : {LOCATION}
Time            : {current_time}

Immediate action is recommended.
"""

    msg = MIMEText(message)
    msg['From'] = EMAIL_SENDER
    msg['To'] = EMAIL_RECEIVER
    msg['Subject'] = subject

    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login(EMAIL_SENDER, EMAIL_PASSWORD)
    server.send_message(msg)
    server.quit()

    print("📧 IoT Alert Email Sent Successfully")


# ================= LOAD YOLOv5 MODEL =================
sys.path.append('C:/Users/santh/yolov5')

model = torch.hub.load(
    'C:/Users/santh/yolov5',
    'custom',
    path="G:/c++ programs/yolov5_runs/fire_smoke_exp/weights/best.pt",
    source='local'
)

model.eval()
print("✅ YOLOv5 Model Loaded")


# ================= VIDEO INPUT =================
cap = cv2.VideoCapture(0)   # 0 = default webcam

if not cap.isOpened():
    print("❌ Could not open video")
    sys.exit()


# ================= VIDEO OUTPUT =================
width  = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps    = int(cap.get(cv2.CAP_PROP_FPS))

out = cv2.VideoWriter(
    '/content/output_fire_smoke.mp4',
    cv2.VideoWriter_fourcc(*'mp4v'),
    fps,
    (width, height)
)


# ================= PROCESS VIDEO =================
frame_count = 0
overall_severity = "LOW"
best_class = None
best_conf = 0.0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame_count += 1
    results = model(frame)

    if len(results.xyxy[0]) > 0:
        for det in results.xyxy[0]:
            x1, y1, x2, y2 = map(int, det[:4])
            conf = float(det[4])
            cls_id = int(det[5])

            class_name = model.names[cls_id]
            box = (x1, y1, x2, y2)

            severity = estimate_severity(class_name, conf, box, frame.shape)

            print(f"{class_name} {conf:.2f} | {severity}")

            # Track max severity in video
            if severity_rank[severity] > severity_rank[overall_severity]:
                overall_severity = severity
                best_class = class_name
                best_conf = conf

            # Draw bounding box
            color = (0, 0, 255) if class_name == "fire" else (255, 255, 0)
            cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)

            label = f"{class_name} {conf:.2f} | {severity}"
            cv2.putText(frame, label, (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

    out.write(frame)

    # Colab-safe display (every 30 frames)
    if frame_count % 30 == 0:
        cv2.imshow("Frame", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


# ================= SEND ALERT (ONCE) =================
if overall_severity in ["MEDIUM", "HIGH"]:
    print("🚨 Email Triggered")
    send_iot_alert(best_class, best_conf, overall_severity)
else:
    print("ℹf Overall severity LOW – No alert sent")


# ================= CLEANUP =================
cap.release()
cv2.destroyAllWindows()
out.release()
print("✅ Video processing completed. Output saved.")

x=ord('a')
print(x)