import os
import zipfile
from datetime import datetime


def get_app_data_folder_path(
    user_name: str
) -> str:
    return f"C:\\Users\\{user_name}\\AppData"


def create_folder(
    folder_name: str
):
    try:
        os.mkdir(folder_name)
    except FileExistsError:
        ""
    except Exception as e:
        print(f"An error occurred: [{e}]")


def create_archive(
    archive_name: str,
    folder_to_backup: str
):
    zip_file = zipfile.ZipFile(
        archive_name, 
        'w', 
        zipfile.ZIP_DEFLATED
    )

    zip_folder(
        folder_to_backup, 
        zip_file
    )


def zip_folder(
    path: str, 
    zip_file
):
    for root, dirs, files in os.walk(path):
        for file in files:
            zip_file.write(os.path.join(root, file), 
                os.path.relpath(os.path.join(root, file), 
                    os.path.join(path, '..')))


if __name__ == "__main__":
    user_name = "sanakan"

    folder_path = f"{get_app_data_folder_path(user_name)}\\Local\\LOTF2\\Saved"

    folder_to_save = "SaveGames"
    folder_backup = f"{folder_to_save}_backup"

    print(f"folder path: [{folder_path}]")
    print(f"folder to save: [{folder_to_save}] -> [{folder_backup}]")

    create_folder(
        folder_name=f"{folder_path}\\{folder_backup}"
    )

    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')

    create_archive(
        archive_name=f"{folder_path}\\{folder_backup}\\{folder_to_save}_{timestamp}.zip",
        folder_to_backup=f"{folder_path}\\{folder_to_save}"
    )
