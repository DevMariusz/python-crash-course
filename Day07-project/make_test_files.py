from pathlib import Path

folder = Path("C:/Users/marion/Desktop/day7")

for i in range(10):
    filename = f"DSC_{i:04d}.jpg"
    new_file_path = folder / filename
    new_file_path.touch()
    print(f"Created: {filename}")
print("Done")

