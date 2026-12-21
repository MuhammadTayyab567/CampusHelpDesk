# Backup Estimator for the campus lab
# Collects file sizes with a loop, then checks if the backup fits and estimates time

number_of_files = int(input("Number of files: "))
while number_of_files <= 0:
    print("Number of files must be greater than zero.")
    number_of_files = int(input("Number of files: "))

total_mb = 0  # running total of all file sizes
for file_number in range(1, number_of_files + 1):
    file_mb = float(input("Size of file " + str(file_number) + " (MB): "))
    while file_mb <= 0:
        print("File size must be greater than zero.")
        file_mb = float(input("Re-enter size of file " + str(file_number) + " (MB): "))
    total_mb = total_mb + file_mb

available_gb = float(input("Available storage (GB): "))
while available_gb <= 0:
    print("Available storage must be greater than zero.")
    available_gb = float(input("Available storage (GB): "))

speed_mbps = float(input("Speed (Mbps): "))
while speed_mbps <= 0:
    print("Speed must be greater than zero.")
    speed_mbps = float(input("Speed (Mbps): "))

number_of_copies = int(input("Number of backup copies: "))
while number_of_copies <= 0:
    print("Number of copies must be at least 1.")
    number_of_copies = int(input("Number of backup copies: "))

total_gb = total_mb / 1024                      # 1 GB = 1024 MB
total_backup_mb = total_mb * number_of_copies   # own feature: storage for all copies
total_backup_gb = total_backup_mb / 1024
seconds = (total_backup_mb * 8) / speed_mbps    # 8 megabits per megabyte

print("Size of one copy (GB):", round(total_gb, 2))
print("Size of all copies (GB):", round(total_backup_gb, 2))
print("Estimated time (seconds):", round(seconds, 2))

if total_backup_gb <= available_gb:
    print("Backup FITS. Remaining GB:", round(available_gb - total_backup_gb, 2))
else:
    print("Backup DOES NOT FIT. Shortfall GB:", round(total_backup_gb - available_gb, 2))