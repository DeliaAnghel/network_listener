#Send a numbered HTTP POST message to the receiver every two seconds

import os
import time
import urllib.request

# Destination address, can be changed to route traffic through a proxy
TARGET_URL = os.environ.get("TARGET_URL", "http://localhost:8080")


def main():
    print(f"Sending to {TARGET_URL}", flush=True)
    number = 1

    while True:
        message = f"salut {number}".encode()
        try:
            # Passing data makes this a POST request.
            with urllib.request.urlopen(TARGET_URL, data=message, timeout=5) as response:
                reply = response.read().decode().strip()
                print(f"Response {response.status}: {reply}", flush=True)
            number += 1
        # The receiver may not be ready yet, so keep trying.
        except OSError as error:
            print(f"Could not send: {error}", flush=True)
        time.sleep(2)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Stopping")
