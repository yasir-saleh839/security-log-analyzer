from collections import Counter

with open("logs.txt", "r") as file:
    lines = file.readlines()

lines = [line.strip() for line in lines if line.strip()]

total_attempts = len(lines)
successful = 0
failed = 0
ip_list = []
failed_users = []

for line in lines:
    date, username, ip, status = line.split(", ")
    ip_list.append(ip)

    if status == "SUCCESS":
        successful += 1
    else:
        failed += 1
        failed_users.append(username)

ip_counter = Counter(ip_list)
most_repeated_ip = ip_counter.most_common(1)[0][0]

user_fail_counter = Counter(failed_users)
suspicious_users = [user for user, count in user_fail_counter.items() if count >= 3]

unique_ips = len(set(ip_list))

print("Total Attempts:", total_attempts)
print("Successful Attempts:", successful)
print("Failed Attempts:", failed)
print("Most Repeated IP:", most_repeated_ip)
print("Suspicious Users:", ", ".join(suspicious_users))
print("Unique IP Addresses:", unique_ips)