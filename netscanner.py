import subprocess
import sys

# Force output buffering
sys.stdout.reconfigure(line_buffering=True)

def get_local_subnet():
    return "192.168.1.0/24"  # HARDCODED FOR TESTING

print("[DEBUG] Script Started...")
sys.stdout.flush()

subnet = get_local_subnet()
print(f"[DEBUG] Using subnet: {subnet}")
sys.stdout.flush()

print("[DEBUG] Running Nmap...")
sys.stdout.flush()

# Run nmap directly to see if it works
try:
    # Use 'nmap' command with simple args
    result = subprocess.run(
        ["nmap", "-sn", subnet], 
        capture_output=True, 
        text=True
    )
    print("[DEBUG] Nmap Exit Code:", result.returncode)
    print("[DEBUG] Nmap Stdout Length:", len(result.stdout))
    if result.stderr:
        print("[DEBUG] Nmap Stderr:", result.stderr[:200]) # Print first 200 chars of error
except Exception as e:
    print(f"[ERROR] Nmap failed: {e}")

print("[DEBUG] Script Finished.")
