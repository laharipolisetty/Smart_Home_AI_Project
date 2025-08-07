import random
import time
import keyboard  # 👉 Make sure to install with: pip install keyboard

def simulate_gas_sensor():
    print("⛽ Gas Sensor Activated. Press 'q' to stop.")
    try:
        while True:
            gas_level = random.randint(100, 900)
            print(f"Gas Level: {gas_level} ppm")
            if gas_level > 700:
                print("⚠️ ALERT: Dangerous Gas Level Detected!")
            
            time.sleep(2)

            # 🔑 Check for 'q' key press
            if keyboard.is_pressed('q'):
                print("⛔ 'q' key pressed. Gas Sensor Stopped.")
                break

    except KeyboardInterrupt:
        print("⛔ Gas Sensor Stopped by Ctrl+C.")

if __name__ == "__main__":
    simulate_gas_sensor()
