from base64 import b64decode
import subprocess

lines = subprocess.check_output(["strings", "Gandalf.jpg"], text=True).split()
one = b64decode(lines[2][1:])
two = b64decode(lines[3][1:])

print("".join(chr(a ^ b) for a, b in zip(one, two)))
