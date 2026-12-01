#Timer mode
#Names: Peyton Anderson, Niko Diaz, Emmalin Sisa-At

from threading import Timer, Thread
import time

from .display import *


class Countdown(Thread):
    """Saves the time that the program starts and also sets up the variables that the functions throughout the code will use"""
    def __init__(self, seconds):
        super().__init__()
        #Setting variables
        self.seconds = seconds
        self.remaining = seconds
        self.start_time = 0.0
        self.blink_on = True
        self.led_on = True
        self.led_blinking = False
        self.got_interrupted = False

    def run(self):
        self.start_time = time.time()
        self.count_down()
        self.blink_colon()
        self.monitor_button()
        while not self.got_interrupted:
            clock_displays(self.to_mmss(self.remaining))
        clear_displays()

    #Converts a second value to mmss format
    def to_mmss(self, seconds):
        minutes = str(seconds // 60)
        secs = str(seconds % 60)
        if len(minutes) < 2:
            minutes = "0" + minutes
        if len(secs) < 2:
            secs = "0" + secs
        return minutes + secs

    #Compares against time.time() every 0.1s instead of subtracting 1 each second so it doesnt drift
    def count_down(self):
        if not self.got_interrupted:
            self.remaining = self.seconds - int(time.time() - self.start_time)
            if self.remaining <= 0:
                self.remaining = 0
                self.led_blinking = True
                print("Time is up, press the button.")
                self.blink_led()
            else:
                Timer(0.1, self.count_down).start()

    def blink_colon(self):
        if not self.got_interrupted:
            self.blink_on = not self.blink_on
            set_colon(self.blink_on)
            Timer(0.5, self.blink_colon).start()

    #Keeps going until monitor_button sets led_blinking to false
    def blink_led(self):
        if not self.got_interrupted:
            if self.led_blinking:
                set_led(self.led_on)
                self.led_on = not self.led_on
                Timer(0.5, self.blink_led).start()
            else:
                set_led(False)

    #Checks the button status every 50 ms to turn off the blinking led when pressed
    def monitor_button(self):
        if not self.got_interrupted:
            if get_button_pressed():
                self.led_blinking = False
            Timer(0.05, self.monitor_button).start()
    """Stops all timer functions and turns the display off"""
    def stop(self):
        self.got_interrupted = True
        clear_displays()
