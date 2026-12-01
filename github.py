import subprocess

# This script can be used to execute shell commands from Python


def run_command(command):
    try:
        result = subprocess.run(command, shell=True, check=True, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        print("Output:", result.stdout)
    except subprocess.CalledProcessError as e:
        print("Error:", e.stderr)

# Example usage
if __name__ == "__main__":
    command = input("Enter a command to execute: ")
    run_command(command)