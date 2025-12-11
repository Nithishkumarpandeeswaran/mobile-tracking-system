import time
import random


class MobileDevice:
    def __init__(self, device_id, owner_name):
        self.device_id = device_id
        self.owner_name = owner_name
        self.is_locked = False
        self.is_wiped = False
        self.location = self.generate_random_location()

    def generate_random_location(self):
        # Simulates latitude and longitude
        return (
            round(random.uniform(-90, 90), 5),
            round(random.uniform(-180, 180), 5)
        )

    def update_location(self):
        if not self.is_wiped:
            self.location = self.generate_random_location()

    def lock_device(self):
        self.is_locked = True
        print(f"Device {self.device_id} has been locked.")

    def wipe_data(self):
        self.is_wiped = True
        print(f"Device {self.device_id} data has been wiped.")

    def get_status(self):
        return {
            "Device ID": self.device_id,
            "Owner": self.owner_name,
            "Location": self.location,
            "Locked": self.is_locked,
            "Wiped": self.is_wiped
        }


class MobileTrackingSystem:
    def __init__(self):
        self.devices = {}

    def register_device(self, device_id, owner_name):
        device = MobileDevice(device_id, owner_name)
        self.devices[device_id] = device
        print(f"Device '{device_id}' registered for {owner_name}.")

    def locate_device(self, device_id):
        device = self.devices.get(device_id)
        if device:
            device.update_location()
            print(f"Current Location of {device_id}: {device.location}")
        else:
            print("Device not found.")

    def monitor_device(self, device_id, duration=5):
        device = self.devices.get(device_id)
        if device:
            print(f"Tracking movement of device {device_id}...")
            for i in range(duration):
                device.update_location()
                print(f"Time {i+1}: {device.location}")
                time.sleep(1)
        else:
            print("Device not found.")

    def secure_device(self, device_id, action):
        device = self.devices.get(device_id)
        if device:
            if action == "lock":
                device.lock_device()
            elif action == "wipe":
                device.wipe_data()
        else:
            print("Device not found.")

    def device_status(self, device_id):
        device = self.devices.get(device_id)
        if device:
            status = device.get_status()
            for k, v in status.items():
                print(f"{k}: {v}")
        else:
            print("Device not found.")


# CLI menu
def main():
    mts = MobileTrackingSystem()

    while True:
        print("\n--- Mobile Tracking System Menu ---")
        print("1. Register Device")
        print("2. Locate Device")
        print("3. Monitor Device Movement")
        print("4. Lock Device")
        print("5. Wipe Device Data")
        print("6. View Device Status")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            device_id = input("Enter Device ID: ")
            owner = input("Enter Owner Name: ")
            mts.register_device(device_id, owner)

        elif choice == '2':
            device_id = input("Enter Device ID to locate: ")
            mts.locate_device(device_id)

        elif choice == '3':
            device_id = input("Enter Device ID to monitor: ")
            mts.monitor_device(device_id)

        elif choice == '4':
            device_id = input("Enter Device ID to lock: ")
            mts.secure_device(device_id, "lock")

        elif choice == '5':
            device_id = input("Enter Device ID to wipe data: ")
            mts.secure_device(device_id, "wipe")

        elif choice == '6':
            device_id = input("Enter Device ID to check status: ")
            mts.device_status(device_id)

        elif choice == '0':
            print("Exiting Mobile Tracking System.")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
