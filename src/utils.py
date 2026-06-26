import os

def create_folders():

    folders = [
        "images",
        "outputs",
        "report"
    ]

    for folder in folders:
        os.makedirs(
            folder,
            exist_ok=True
        )