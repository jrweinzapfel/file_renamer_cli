import os

def rename_files(folder_path):

    file_list = os.listdir(folder_path)
    jpg_files = [file for file in file_list if file.endswith(".jpg")]

    if len(jpg_files) == 0:
        print("No jpg files found in folder")
        return
    for index, old_filename in enumerate(jpg_files):
        new_filename = f"{index + 1}.jpg"
        old_filepath = os.path.join(folder_path,old_filename)
        new_filepath = os.path.join(folder_path, new_filename)

        try: 
            os.rename(old_filepath, new_filepath)
            print(f"Renamed {old_filename} to {new_filename}")
        except Exception as e:
            print(f"Error renaming {old_filename} : {e}")

folder_path = "test_files_dir"
rename_files(folder_path)
