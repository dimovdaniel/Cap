# wgcgrab.py <out prefix> <count>: one Windows Graphics Capture frame of each monitor 1..count WITH the
# cursor, as Windows composes it (the ground truth for the drawn pointer). Writes <prefix>-<i>.png.
import sys, threading
from windows_capture import WindowsCapture, Frame, InternalCaptureControl

prefix, count = sys.argv[1], int(sys.argv[2])
for i in range(1, count + 1):
    done = threading.Event()
    cap = WindowsCapture(cursor_capture=True, draw_border=None, monitor_index=i, window_name=None)

    @cap.event
    def on_frame_arrived(frame: Frame, control: InternalCaptureControl):
        frame.save_as_image(f"{prefix}-{i}.png")
        control.stop()

    @cap.event
    def on_closed():
        done.set()

    cap.start()
    print(f"monitor {i} captured")
