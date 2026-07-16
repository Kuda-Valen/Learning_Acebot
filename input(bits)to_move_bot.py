from machine import Pin, PWM
import time

# 1. we start by defining pins exactly like the hardware
PWM1 = PWM(Pin(19))          # This pin controls speed of left side motors
PWM2 = PWM(Pin(23))			 # This pin controls speed of right side motors
SHCP = Pin(18, Pin.OUT)		 # This pin shifts directional data in bit in
EN = Pin(16, Pin.OUT)        # This pin Pulls LOW/OFF() to enable motor outputs
DATA = Pin(5, Pin.OUT)       # Sends the 8-bit direction byte (MSB first)
STCP = Pin(17, Pin.OUT)		 # Latches shifted bits to the output pins

# This is to set speed frequency
PWM1.freq(500)
PWM2.freq(500)


# Setup initial state
EN.off()					# Enable teh motor driver (LOW=ON)
PWM1.duty(512)				# Set speed to roughtly 50% (PWM range in ESP32 is 0 - 1023)
PWM2.duty(512)

def manual_send_byte(value):
    """ Manually shifts an 8-bit integer into the shift register without
        using complex library layers."""
    
    STCP.off()              # Hold latch LOW while sending data
    
    # Loop through all 8-bits, starting from MSB (Most Significant Bit, Bit 7)
    for i in range(8):
        # Extract the state of the i-th bit
        bit = (value >> (7-i)) & 1
        
        # Set the data pin high or low
        if bit == 1:
            DATA.on()
        else:
            DATA.off()
        
        # Pulse the clock pin (Low -> High -> Low) to shift the bit in
        SHCP.on()
        SHCP.off()
    
    STCP.on()				# Pull latch HIGH to updatae the physical motor pins


# -------- Testing Manual Movement ------------- #
while True:
    print("\n===== Manual Robot Movement ==\n")
    print("1. Move robot")
    print("2. Exit")
    
    option = int(input("Choose an option: "))
    
    if option == 1:
        value = int(input("Enter bit value for movement: "))
        duration = int(input("Enter time to run in seconds: "))
        print("Moving in 3....")
        print("2....")
        print("1....")
        manual_send_byte(value)
        time.sleep(duration)
        manual_send_byte(0)
    
    elif option == 2:
        break
    
    else:
        print("Invalid input. Choose a valid option")


print("\nStopping....")
manual_send_byte(0)
time.sleep(1)

#print("\nMoving Backward....")
#manual_send_byte(92)			# Binary: 01011100
#time.sleep(2)

manual_send_byte(0)
