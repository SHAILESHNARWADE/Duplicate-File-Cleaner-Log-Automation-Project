import hashlib
import os
import logging
import smtplib
from email.message import EmailMessage


# ---------------- LOGGING ----------------

logging.basicConfig(
    filename="logs.txt",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

# ---------------- CHECKSUM FUNCTION ----------------

def CalculateChecksum(FileName):

    fobj = open(FileName, "rb")

    hobj = hashlib.md5()

    Buffer = fobj.read(1024)

    while(len(Buffer) > 0):
        hobj.update(Buffer)
        Buffer = fobj.read(1024)

    fobj.close()

    return hobj.hexdigest()

# ---------------- FIND DUPLICATES FUNCTION ----------------

def FindDuplicate(DirectoryName):

    Duplicate = {}

    if not os.path.exists(DirectoryName):
        return "Directory does not exist"
    

    if not os.path.isdir(DirectoryName):
        return "Given path is not directory"

    for FolderName, SubFolderName, Filename in os.walk(DirectoryName):

        for fname in Filename:

            path = os.path.join(FolderName, fname)

            try:
                Checksum = CalculateChecksum(path)

                if Checksum in Duplicate:
                    Duplicate[Checksum].append(path)
                else:
                    Duplicate[Checksum] = [path]

            except Exception as e:
                logging.error(f"Error processing {path}: {e}")

    return Duplicate

# ---------------- DELETE DUPLICATES FUNCTION ----------------

def DeleteDuplicate(Path):

    MyDict = FindDuplicate(Path)

    if isinstance(MyDict, str):
        return MyDict

    Result = list(filter(lambda x: len(x) > 1, MyDict.values()))

    Count = 0
    DeletedFiles = []

    for value in Result:

        Count = 0

        for subvalue in value:

            Count += 1

            if Count > 1:

                try:
                    
                    os.remove(subvalue)

                    logging.info(f"Deleted file : {subvalue}")

                    DeletedFiles.append(subvalue)

                except Exception as e:
                    logging.error(f"Unable to delete {subvalue}: {e}")

    logging.info(f"Total deleted files : {len(DeletedFiles)}")

    return DeletedFiles

# ---------------- SEND EMAIL FUNCTION ----------------

def SendMail(receiver_email):

    sender_email = "SENDER_EMAIL@gmail.com"
    sender_password = "GOOGLE_APP_PASSWORD"

    msg = EmailMessage()

    msg["Subject"] = "Duplicate File Removal Log"
    msg["From"] = sender_email
    msg["To"] = receiver_email

    msg.set_content("Attached is the log file.")

    with open("logs.txt", "rb") as f:
        file_data = f.read()
        file_name = f.name

    msg.add_attachment(
        file_data,
        maintype="text",
        subtype="plain",
        filename=file_name
    )

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)

        server.starttls()

        server.login(sender_email, sender_password)

        server.send_message(msg)

        server.quit()

        logging.info("Mail sent successfully")

        return "Mail Sent Successfully"

    except Exception as e:
        logging.error(f"Mail sending failed: {e}")
        return str(e)