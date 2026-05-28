import schedule
import time
from duplicate import DeleteDuplicate, SendMail

def Job():

    path = "Marvellous"

    result = DeleteDuplicate(path)

    # if invalid directory
    if isinstance(result, str):
        print(result)
        return

    print("Task Completed")


schedule.every(1).minutes.do(Job)

while True:
    schedule.run_pending()
    time.sleep(1)
