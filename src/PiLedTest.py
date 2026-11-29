import time
from hal import hal_led as led
from hal import hal_input_switch as switch

LEFT = 1  # flip to 0 if your switch reads the other way

def blink(period):
    led.set_output(24, 1)
    time.sleep(period / 2)
    led.set_output(24, 0)
    time.sleep(period / 2)

def main():
    led.init()
    switch.init()
    right_start = None          # time the switch moved to the right

    while True:
        if switch.read_slide_switch() == LEFT:
            right_start = None
            blink(0.2)          # 5 Hz
        else:
            if right_start is None:
                right_start = time.time()
            if time.time() - right_start < 5:
                blink(0.1)      # 10 Hz for 5 s
            else:
                led.set_output(24, 0)
                time.sleep(0.05)

if __name__ == "__main__":
    main()