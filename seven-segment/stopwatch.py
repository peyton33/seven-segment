#Stopwatch mode
#Names: Peyton Anderson, Niko Diaz, Emmalin Sisa-At

from threading import Timer, Thread
import time

from .display import *


#Define stopwatch class
class Stopwatch(Thread):
    def __init__(self):
        super().__init__()
        #Set variables
        self.state = "reset"   #Reset to running to stoppped then back to reset
        self.elapsed = 0.0     #Time on the display
        self.start_time = 0.0
        self.was_pressed = False
        self.led_on = True
        self.got_interrupted = False
    """Same idea as clock.py, start the timer functions then keep refreshing the display"""
    def run(self):
        self.monitor_button()
        self.update_time()
        self.blink_led()
        # decimal point
        dp = [False] * 4
        dp[2] = True    #Decimal point after 3rd digit so it shows 000.0
        #Show the time
        while not self.got_interrupted:
            activate_displays(self.to_tenths(self.elapsed), decimal_point=dp)
        #Turn everything off
        clear_displays()

    #Converts seconds to 4 digits of tenths
    def to_tenths(self, seconds):
        digits = str(int(seconds * 10) % 10000)   #Rolls over after value of 999.9
        #Add the zeros in front
        while len(digits) < 4:
            digits = "0" + digits
        return digits

    #Check the button, only switch once the button is let go, if we switched on the press, then it will keep flipping states the whole time the button was held down
    def monitor_button(self):
        if not self.got_interrupted:
            if get_button_pressed():
                self.was_pressed = True
            elif self.was_pressed:
                self.was_pressed = False
                self.next_state()
            #check again
            Timer(0.05, self.monitor_button).start()

    #Move to the next state
    def next_state(self):
        # Reset then starts running
        if self.state == "reset":
            self.led_on = True #LED always starts blinking on instead of remembering the state it ended on
            self.start_time = time.time()
            self.state = "running"
            print("started")
        # Running then goes stopped
        elif self.state == "running":
            self.elapsed = time.time() - self.start_time
            self.state = "stopped"
            set_led(True)   # led on
            print(f"stopped at {self.elapsed:.1f} s")
        #Stopped then gets reset
        else:
            self.elapsed = 0.0
            self.state = "reset"
            set_led(False)
            print("reset")
    """Updates the time passed every 50 ms"""
    def update_time(self):
        if not self.got_interrupted:
            if self.state == "running":
                self.elapsed = time.time() - self.start_time
            Timer(0.05, self.update_time).start()

    # blinks while running, solid on when stopped, off when reset
    def blink_led(self):
        if not self.got_interrupted:
            if self.state == "running":
                set_led(self.led_on)
                self.led_on = not self.led_on
            elif self.state == "stopped":
                set_led(True)
            else:
                set_led(False)
            Timer(0.5, self.blink_led).start()

    def stop(self):
        self.got_interrupted = True
        clear_displays()
