# CS425 Computer Networks Assignments

This repository contains assignments for the **CS425: Computer Networks** course. Each assignment demonstrates practical implementation of networking concepts through hands-on projects.

## Provenance and attribution

This repository is a maintained derivative/import of
[SmartCheese22/CS425-computer-networks-projects](https://github.com/SmartCheese22/CS425-computer-networks-projects)
(formerly named `SmartCheese22/CS425-Assignments`). The original A1 and A2
commits were authored by **Prathamesh Baviskar**. The assignment documentation
credits **Prathamesh Baviskar, Mayank Gupta, and Ayushmaan Jay Singh** for the
coursework.

Subsequent maintenance in this repository adds attribution, documentation,
characterization tests, dependency declarations, and build validation; it does
not claim authorship of the imported assignment work. The original Git authors,
dates, and commit history are retained.

## Repository Structure

```
CS425-Computer-Networks/
├── A1/                 # Assignment 1: Multi-Client Chat Server
├── A2/                 # Assignment 2: DNS Resolver
└── README.md           # This file
```

##  Assignments

### [Assignment 1: Multi-Client Chat Server](./A1)

A high-performance, multi-client chat server implementation using **epoll** for event-driven handling on Linux systems.

**Key Features:**
- Event-driven architecture using epoll for efficient handling of multiple clients
- Non-blocking I/O for scalable connections
- User authentication system with credentials stored in `users.txt`
- Private messaging between users
- Broadcast messaging to all connected clients
- Group chat functionality (create, join, leave groups)
- Graceful handling of client disconnections
- Prevention of duplicate logins

**Technologies:** C++, Linux epoll, Socket Programming

**Quick Start:**
```bash
cd A1
make
./server_grp
# Connect using: telnet localhost 12345
```

For detailed documentation, see [A1/README.md](./A1/README.md)

---

### [Assignment 2: DNS Resolver](./A2)

A Python-based DNS resolution system that demonstrates both iterative and recursive DNS lookup mechanisms.

**Key Features:**
- Iterative DNS lookup starting from root servers
- Recursive DNS lookup using system resolver
- Support for querying through ROOT, TLD, and authoritative name servers
- Comprehensive error handling (timeouts, NXDOMAIN, etc.)
- Detailed logging of DNS resolution process

**Technologies:** Python 3, dnspython library

**Quick Start:**
```bash
cd A2
python3 -m pip install -r requirements.txt

# Iterative lookup
python3 dnsresolver.py iterative example.com

# Recursive lookup
python3 dnsresolver.py recursive example.com
```

For detailed documentation, see [A2/README.md](./A2/README.md)

---

## Prerequisites

- Linux, a C++17 compiler, and Make for A1 (`epoll` is Linux-specific)
- Python 3 and the dependencies in `A2/requirements.txt` for A2

## Verification

```bash
make -C A1 clean all
python3 -m unittest discover -s A2 -p 'test_*.py'
```

## Getting Started

To explore any assignment:

1. Clone this repository:
   ```bash
   git clone https://github.com/Bhaumik2C2/CS425-Computer-Networks.git
   cd CS425-Computer-Networks
   ```

2. Navigate to the assignment directory:
   ```bash
   cd A1  # or A2
   ```

3. Follow the instructions in the assignment-specific README

##  Acknowledgments

- Course instructors and TAs for assignment design and guidance
- Beej's Guide to Network Programming
- dnspython documentation and community
- Linux man pages and documentation
