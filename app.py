import subprocess

user_input = input("Enter command: ")

subprocess.Popen(user_input.split(), shell=False)