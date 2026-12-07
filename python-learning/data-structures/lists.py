servers = ["web-01", "web-02", "db-01"]

print(servers)
print(len(servers))
print(servers[0])

servers = ["web-01", "web-02", "db-01"]

# Modify an existing value
servers[1] = "app-01"

# Add a new server
servers.append("web-03")

print(servers)