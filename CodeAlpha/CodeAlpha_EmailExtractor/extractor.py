import re

print("===== EMAIL EXTRACTOR =====")

file = open("data.txt", "r")

content = file.read()

file.close()

pattern = r'\S+@\S+'

emails = re.findall(pattern, content)

output = open("emails.txt", "w")

print("\nEmails Found:\n")

for email in emails:

    print(email)

    output.write(email + "\n")

output.close()

print("\nEmails saved successfully")