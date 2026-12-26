primera = set(input().split())
segunda = set(input().split())

print("En ambas:", *sorted(primera & segunda))
print("Solo en la primera:", *sorted(primera - segunda))
print("En alguna:", *sorted(primera | segunda))
