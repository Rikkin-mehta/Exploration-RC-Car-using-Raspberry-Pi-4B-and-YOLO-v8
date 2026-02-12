import time
import cv2
from ultralytics import YOLO
import RPi.GPIO as GPIO

IN1 = 17
IN2 = 27
IN3 = 22
IN4 = 23
ENA = 18
ENB = 13

CAM_INDEX = 0
FRAME_W = 640
FRAME_H = 480

MODEL_PATH = "best.pt"
CONF = 0.45
IOU = 0.5

BASE_SPEED = 55
TURN_SPEED = 45
BACK_SPEED = 45

TARGET_CLASSES = None

GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

for p in [IN1, IN2, IN3, IN4, ENA, ENB]:
    GPIO.setup(p, GPIO.OUT)

pwmA = GPIO.PWM(ENA, 1000)
pwmB = GPIO.PWM(ENB, 1000)
pwmA.start(0)
pwmB.start(0)

def clamp(x, lo=0, hi=100):
    return max(lo, min(hi, int(x)))

def set_speed(a, b):
    pwmA.ChangeDutyCycle(clamp(a))
    pwmB.ChangeDutyCycle(clamp(b))

def stop():
    GPIO.output(IN1, GPIO.LOW)
    GPIO.output(IN2, GPIO.LOW)
    GPIO.output(IN3, GPIO.LOW)
    GPIO.output(IN4, GPIO.LOW)
    set_speed(0, 0)

def forward(speed=60):
    GPIO.output(IN1, GPIO.HIGH)
    GPIO.output(IN2, GPIO.LOW)
    GPIO.output(IN3, GPIO.HIGH)
    GPIO.output(IN4, GPIO.LOW)
    set_speed(speed, speed)

def backward(speed=40):
    GPIO.output(IN1, GPIO.LOW)
    GPIO.output(IN2, GPIO.HIGH)
    GPIO.output(IN3, GPIO.LOW)
    GPIO.output(IN4, GPIO.HIGH)
    set_speed(speed, speed)

def left(speed=45):
    GPIO.output(IN1, GPIO.LOW)
    GPIO.output(IN2, GPIO.HIGH)
    GPIO.output(IN3, GPIO.HIGH)
    GPIO.output(IN4, GPIO.LOW)
    set_speed(speed, speed)

def right(speed=45):
    GPIO.output(IN1, GPIO.HIGH)
    GPIO.output(IN2, GPIO.LOW)
    GPIO.output(IN3, GPIO.LOW)
    GPIO.output(IN4, GPIO.HIGH)
    set_speed(speed, speed)

def shutdown(cap):
    try:
        stop()
    except:
        pass
    try:
        cap.release()
    except:
        pass
    try:
        cv2.destroyAllWindows()
    except:
        pass
    try:
        pwmA.stop()
        pwmB.stop()
    except:
        pass
    try:
        GPIO.cleanup()
    except:
        pass

model = YOLO(MODEL_PATH)

cap = cv2.VideoCapture(CAM_INDEX)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_W)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_H)
cap.set(cv2.CAP_PROP_FPS, 30)

if not cap.isOpened():
    GPIO.cleanup()
    raise RuntimeError("Camera not opened")

last_action = "stop"
last_change = time.time()
min_action_interval = 0.08

try:
    while True:
        ok, frame = cap.read()
        if not ok:
            stop()
            continue

        results = model.predict(frame, conf=CONF, iou=IOU, verbose=False)[0]

        h, w = frame.shape[:2]
        cx_frame = w // 2

        best = None
        best_score = -1.0

        if results.boxes is not None and len(results.boxes) > 0:
            for b in results.boxes:
                cls = int(b.cls[0].item())
                if TARGET_CLASSES is not None and cls not in TARGET_CLASSES:
                    continue
                confv = float(b.conf[0].item())
                x1, y1, x2, y2 = map(float, b.xyxy[0].tolist())
                area = (x2 - x1) * (y2 - y1)
                score = confv * area
                if score > best_score:
                    best_score = score
                    best = (x1, y1, x2, y2, cls, confv)

        action = "forward"

        if best is None:
            action = "forward"
        else:
            x1, y1, x2, y2, cls, confv = best
            bx = int((x1 + x2) / 2)
            bw = max(1, int(x2 - x1))
            frac = bw / float(w)

            deadband = 0.12 * w
            if abs(bx - cx_frame) <= deadband and frac < 0.22:
                action = "forward"
            elif abs(bx - cx_frame) <= deadband and frac >= 0.22:
                action = "stop"
            elif bx < cx_frame - deadband:
                action = "left"
            elif bx > cx_frame + deadband:
                action = "right"
            else:
                action = "forward"

        now = time.time()
        if action != last_action and (now - last_change) < min_action_interval:
            action = last_action
        elif action != last_action:
            last_action = action
            last_change = now

        if action == "forward":
            forward(BASE_SPEED)
        elif action == "backward":
            backward(BACK_SPEED)
        elif action == "left":
            left(TURN_SPEED)
        elif action == "right":
            right(TURN_SPEED)
        else:
            stop()

        vis = results.plot()
        cv2.putText(vis, f"action: {action}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 0), 2)
        cv2.imshow("RC Car - YOLOv8", vis)

        k = cv2.waitKey(1) & 0xFF
        if k == ord('q'):
            break
        if k == ord('w'):
            last_action = "forward"
            forward(BASE_SPEED)
        if k == ord('s'):
            last_action = "backward"
            backward(BACK_SPEED)
        if k == ord('a'):
            last_action = "left"
            left(TURN_SPEED)
        if k == ord('d'):
            last_action = "right"
            right(TURN_SPEED)
        if k == ord(' '):
            last_action = "stop"
            stop()

except KeyboardInterrupt:
    pass
finally:
    shutdown(cap)

