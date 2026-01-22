import time

def count_forever():
    number = 1
    while True:
        print(f"Current count: {number}", flush=True)
        number += 1
        time.sleep(1)  # Wait 1 second between counts

if __name__ == "__main__":
    count_forever()