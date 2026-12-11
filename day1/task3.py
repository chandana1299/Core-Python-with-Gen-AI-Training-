shell = input().strip()
if shell == "bash":
	profile = "/etc/bashrc"
elif shell == "ksh":
	profile = "/etc/kshrc"
elif shell == "csh":
	profile = "/etc/cshrc"
else:
	shell = "/bin/nologin"
	profile = "/etc/profile"

print(f"Shell name: {shell}")
print(f"Profile name: {profile}")
