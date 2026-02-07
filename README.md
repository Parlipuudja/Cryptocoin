# Krüptomünt

*This README.md file is 95% Claude-generated, with human-made adjustments and "What I learned" section*

A blockchain cryptocurrency platform built iteratively from a simple hash chain to a distributed peer-to-peer network with Flask REST APIs and real-time node synchronization.

## Motivation

Taking blockchain beyond theory by progressively building a working cryptocurrency system. Starting with basic block hashing, then adding transactions, then a web API, then peer-to-peer networking — each iteration tackled a new real-world challenge of distributed systems.

The code itself is mainly from a template off Medium, however I studied every part of it and even worked a lot on this, because I initially wanted to make this my high school 11th grade research project. Ended up authoring and selling books, though...  at least I made *real currency* from that!

## Features

- **Proof-of-work mining** — difficulty-based mining where block hashes must start with 4–5 leading zeros
- **Flask REST API** — endpoints for mining blocks (`/mine_block`), viewing the chain (`/get_chain`), and validating integrity (`/valid`)
- **Peer-to-peer networking** — TCP/UDP socket-based node communication with automatic peer discovery
- **Chain synchronization** — nodes fetch and validate blockchains from peers
- **Transaction handling** — sender, recipient, and quantity recorded in each block
- **Web frontend** — HTML templates for interacting with the blockchain through a browser
- **7+ iterations** — progressive evolution from simple hashes to distributed multi-node system

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Language | Python 3 |
| Web Framework | Flask |
| Hashing | hashlib (SHA-256) |
| Networking | socket (TCP/UDP), requests |
| Concurrency | threading |
| Frontend | HTML, CSS |
| Dependencies | Flask, requests |

## Getting Started

### Run a single node
```bash
python3 functional/blockchain5.py
```

### Run with P2P networking
```bash
python3 "Krüptomünt 2/main folder/blockchain7.py"
```

The Flask API runs on `http://localhost:5000` by default.

## Project Structure

```
├── blockchain2.1.py                # Legacy blockchain with transactions
├── blockchain5.py                  # Flask-based blockchain
├── functional/                     # Functional implementations
│   ├── blockchain5.py              # Basic Flask blockchain
│   └── blockchain6.py              # Port-finding, P2P peer class
│
├── templates/veebisait1.html       # HTML frontend
├── older versions/                 # Previous iterations (blockchain1–4)
│
└── Krüptomünt 2/                  # Advanced implementations
    ├── firstflask/                 # Flask web app with styled frontend
    │   ├── blockchain5.py
    │   ├── static/style.css
    │   └── templates/              # HTML templates
    ├── main folder/
    │   └── blockchain7.py          # Multi-node P2P version
    ├── secondserver/               # Server/client socket implementations
    │   ├── blockchain7.py
    │   ├── server1.py
    │   └── client1.py
    ├── p2p_v1/                     # UDP-based peer discovery
    │   └── server.py
    └── older versions/             # Earlier blockchain iterations
```

## What I Learned

- **I think that printing real money is in a way easier than this** — there is a lot of math and computer science in making a cryptocoin! 
