# NetSanner

A minimal Python wrapper around **Nmap** for performing a quick ping sweep (host discovery) on a local subnet. This script is currently in a debug/testing state and prints verbose output at each step to help trace execution and diagnose issues.

## Features

- Runs an Nmap ping scan (`-sn`) against a target subnet to discover live hosts
- Prints debug information at every stage (start, subnet used, Nmap exit code, output length, errors)
- Captures and displays Nmap's `stdout`/`stderr` for troubleshooting
- Line-buffered output so logs appear in real time when piped or redirected

## Requirements

- Python 3.x
- [Nmap](https://nmap.org/download.html) installed and available on your system `PATH`

### Installing Nmap

**Debian/Ubuntu**
```bash
sudo apt install nmap
```

**macOS (Homebrew)**
```bash
brew install nmap
```

**Windows**
Download and install from the [official Nmap site](https://nmap.org/download.html).

## Usage

```bash
python3 netsanner.py
```

By default, the script scans the subnet `192.168.1.0/24` (currently **hardcoded for testing** — see [Known Limitations](#known-limitations)).

### Example Output

```
[DEBUG] Script Started...
[DEBUG] Using subnet: 192.168.1.0/24
[DEBUG] Running Nmap...
[DEBUG] Nmap Exit Code: 0
[DEBUG] Nmap Stdout Length: 512
[DEBUG] Script Finished.
```

## Known Limitations

- The target subnet is currently hardcoded in `get_local_subnet()` rather than being auto-detected or passed as an argument. Planned improvement: dynamically detect the local subnet or accept it as a CLI parameter.
- The script currently prints debug logs only — it does not yet parse or display the list of discovered hosts from Nmap's output.
- Running Nmap may require elevated/administrator privileges depending on your OS and the scan type used.

## Legal / Ethical Notice

Only run network scans against networks and devices you own or have explicit authorization to test. Scanning networks without permission may violate laws or terms of service in your jurisdiction.

## License

Add your preferred license here (e.g., MIT, Apache 2.0).
