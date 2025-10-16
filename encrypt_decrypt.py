# Unique Fernet-based file encryption/decryption tool
# Author: (your name or leave blank)
# This script encrypts or decrypts files using a generated key.
# Usage:
#   python encrypt_decrypt.py lock <input> <output> <keyfile>
#   python encrypt_decrypt.py unlock <input> <output> <keyfile>

import sys
from cryptography.fernet import Fernet

def write_key(destination):
	
	k = Fernet.generate_key()
	with open(destination, 'wb') as f:
		f.write(k)
	return k

def read_key(source):
	
	with open(source, 'rb') as f:
		return f.read()

def lock_file(src, dst, keyfile):
	
	key = write_key(keyfile)
	cipher = Fernet(key)
	with open(src, 'rb') as f:
		content = f.read()
	encrypted = cipher.encrypt(content)
	with open(dst, 'wb') as f:
		f.write(encrypted)
	print(f"Locked {src} -> {dst} (key: {keyfile})")

def unlock_file(src, dst, keyfile):
	
	key = read_key(keyfile)
	cipher = Fernet(key)
	with open(src, 'rb') as f:
		encrypted = f.read()
	decrypted = cipher.decrypt(encrypted)
	with open(dst, 'wb') as f:
		f.write(decrypted)
	print(f"Unlocked {src} -> {dst}")

def usage():
	print("Usage:")
	print("  python encrypt_decrypt.py lock <input> <output> <keyfile>")
	print("  python encrypt_decrypt.py unlock <input> <output> <keyfile>")

def main():
	if len(sys.argv) != 5:
		usage()
		sys.exit(1)
	cmd, src, dst, keyfile = sys.argv[1:5]
	if cmd == 'lock':
		lock_file(src, dst, keyfile)
	elif cmd == 'unlock':
		unlock_file(src, dst, keyfile)
	else:
		usage()

if __name__ == '__main__':
	main()
