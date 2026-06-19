# Proxy Tester by Rost1kaa 🚀

A lightning-fast, asynchronous proxy tester written in Python. It allows you to efficiently check hundreds of proxies simultaneously and saves the working ones into a clean, timestamped output file.

## Features

* **Multi-Protocol Support** – Tests HTTP, HTTPS, SOCKS4, and SOCKS5 proxies.
* **High Performance** – Uses `asyncio` and `aiohttp` to test multiple proxies concurrently without freezing.
* **Drag & Drop Functionality** – Simply drag and drop your proxy `.txt` file directly into the terminal.
* **Organized Output** – Automatically creates an `output` folder and saves working proxies in timestamped files (e.g., `2026-06-19_17-35-12.txt`) to prevent overwriting previous results.
* **Custom UI** – Features a cool, centered ASCII banner.

---

## Prerequisites

Before using the proxy tester, make sure you have:

* Python **3.7** or higher installed.
* Git installed (optional, only needed for cloning the repository).

---

## Installation

### Option 1: Clone the Repository (Recommended)

```bash
git clone https://github.com/yourusername/your-repo-name.git
cd your-repo-name
```

Then run:

```bash
install.bat
```

This will automatically install all required dependencies.

### Option 2: Download ZIP

1. Download the repository as a ZIP file.
2. Extract the archive.
3. Open the project folder.
4. Double-click `install.bat` to install all dependencies.

---

## Proxy File Format

The proxy list must be provided in a standard `.txt` file.

### Requirements

* One proxy per line.
* Include the protocol prefix.
* Supported protocols:

  * `http://`
  * `https://`
  * `socks4://`
  * `socks5://`

### Example (`proxies.txt`)

```txt
http://192.168.1.1:8080
https://10.0.0.5:3128
socks4://172.16.0.2:1080
socks5://8.8.8.8:1080
```

> **Note:** Proxies without a protocol prefix (e.g., `192.168.1.1:8080`) will fail because the tester won't know which protocol to use.

---

## Usage

1. Prepare your proxy list according to the format above.
2. Double-click `start.bat`.
3. When prompted, either:

   * Press **Enter** to use the default `proxies.txt` file.
   * Drag and drop any `.txt` file containing proxies into the terminal and press **Enter**.
4. Wait for the scan to complete.
5. All working proxies will be saved automatically inside the `output` directory using a timestamped filename.

Example output:

```txt
output/
└── 2026-06-19_17-35-12.txt
```

---

## Project Structure

```txt
ProxyTester/
├── start.bat
├── install.bat
├── proxies.txt
├── main.py
└── output/
    └── 2026-06-19_17-35-12.txt
```

---

## Disclaimer

This tool is intended for educational and testing purposes only. The developer is not responsible for any misuse of this software.
