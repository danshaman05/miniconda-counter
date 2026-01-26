import time
import sys
import logging

# 1. Setup the logger
logger = logging.getLogger("my-counter")
logger.setLevel(logging.INFO)

# 2. Create a file handler (logs to a file)
file_handler = logging.FileHandler('logs/app.log')
file_formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
file_handler.setFormatter(file_formatter)

# 3. Create a console handler (logs to docker logs/stdout)
console_handler = logging.StreamHandler(sys.stdout)
console_handler.setFormatter(file_formatter)

# 4. Add handlers to the logger
logger.addHandler(file_handler)
logger.addHandler(console_handler)




def count_forever():
    number = 1
    while True:
        # print(f"Current count: {number}", flush=True)
        logger.info(f"Current count: {number}")
        number += 1
        time.sleep(1)  # Wait 1 second between counts

if __name__ == "__main__":
    count_forever()