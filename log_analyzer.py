with open("server.log", "w") as file:
    file.write("Accepted password for user1 from 192.168.1.5\n")
    file.write("Failed password for admin from 10.0.0.12\n")
    file.write("Accepted password for guest from 192.168.1.8\n")
    file.write("Failed password for root from 10.0.0.12\n")

failed_counts = {}

with open("server.log", "r") as file:
    for line in file:
        if "Failed" in line:
            ip = line.strip().split()[-1]
            failed_counts[ip] = failed_counts.get(ip, 0) + 1

for ip, count in failed_counts.items():
    if count >= 2:
        print(f"BRUTE-FORCE ALERT: {ip} had {count} failed logins!")
    else:
        print(f"Notice: {ip} had {count} failed login.")


