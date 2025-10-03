import os
folder_name = "Multiplication_Tables"
os.makedirs(folder_name, exist_ok=True)
for number in range(2, 21):
    filename = f"Table_of_{number}.txt"
    filepath = os.path.join(folder_name, filename)

    with open(filepath, 'w') as file:
        file.write(f"Multiplication Table for {number}\n")
        file.write("-" * 30 + "\n")
        for multiplier in range(1, 11):
            line = f"{number} x {multiplier} = {number * multiplier}\n"
            file.write(line)

print(f" All tables have been saved to the '{folder_name}' folder!")