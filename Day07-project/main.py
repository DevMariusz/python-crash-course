from pathlib import Path

folder_path = input("enter path or press enter for C:/Users/marion/Desktop/day7 : ")
if folder_path == "":
    folder = Path("C:/Users/marion/Desktop/day7")
else:
    folder = Path(folder_path)

print("files in folder: ")
for file in folder.iterdir():
    print(file.name)


prefix = input("what prefix would you like to use: ")
extension = input("file extension to rename (eg. jpg): ")
dry_run_answer = input("test run first? (y/n): ")


dry_run = dry_run_answer.lower() == "y"

if not folder.exists():
    print(f"folder '{folder.name}' doesn't exist. exiting.")
else:

    files = sorted(folder.glob(f"*.{extension}"))
    if not files:
        print(f"no .{extension} files found in {folder_path}")
    else:
        if dry_run:
            print("dry run - no files will be changed.")
        else:
            print("renaming files - this is real.")
        print()

        new_name = f"{prefix}_{1:03d}.{extension}"
        print(f"\n{len(files)} files will be renamed.")
        print(f"from: {files[0].name}")
        print(f"to: {new_name}")

        proceed = input("proceed (y/n): ")

        if proceed.lower() == "y":


            for i, old_path in enumerate(files, start=1):
                new_name = f"{prefix}_{i:03d}.{extension}"
                new_path = old_path.parent/new_name
                print(f"    {old_path.name} -> {new_name}")
                if not dry_run:
                    old_path.rename(new_path)
            print(f"\n{len(files)} files processed.")
