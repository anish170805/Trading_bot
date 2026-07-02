# Binance Futures Testnet Trading Bot

A modular Python-based CLI trading bot that interacts with the **Binance Futures Testnet REST API**. The application supports placing **Market**, **Limit**, and **Stop** orders (implementation included), along with input validation, structured logging, and an enhanced interactive command-line interface.

---

# Features

* ✅ Binance Futures Testnet Integration
* ✅ MARKET Orders
* ✅ LIMIT Orders
* ✅ STOP Order implementation *(see limitations)*
* ✅ BUY / SELL support
* ✅ Interactive CLI
* ✅ Command-line mode
* ✅ Input validation
* ✅ Logging of requests, responses, and errors
* ✅ Exception handling
* ✅ Modular project architecture

---

# Project Structure

```text
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── cli.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── logs/
│   └── trading_bot.log
│
├── .env.example
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Architecture

```mermaid
graph TD

A[User]

A --> B[CLI]

B --> C[Validators]

C --> D[Orders]

D --> E[Binance Client]

E --> F[Binance Futures REST API]

F --> E

E --> G[Logger]

E --> B

B --> A
```

---

# Order Execution Flow

```mermaid
flowchart TD

Start --> Input

Input --> Validate

Validate --> Decision

Decision -->|MARKET| Market

Decision -->|LIMIT| Limit

Decision -->|STOP| Stop

Market --> Send

Limit --> Send

Stop --> Send

Send --> Binance

Binance --> Response

Response --> Success

Response --> Error

Success --> Log

Error --> Log

Log --> End
```

---

# Validation Flow

```mermaid
flowchart TD

Input --> Symbol

Symbol --> Side

Side --> OrderType

OrderType --> Quantity

Quantity --> TypeCheck

TypeCheck -->|MARKET| Submit

TypeCheck -->|LIMIT| Price

TypeCheck -->|STOP| PriceStop

Price --> Submit

PriceStop --> Submit
```

---

# Installation

Clone the repository

```bash
git clone <repository-url>

cd trading_bot
```

Create a virtual environment

```bash
python -m venv venv
```

Activate

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file.

```env
API_KEY=YOUR_API_KEY

SECRET_KEY=YOUR_SECRET_KEY

BASE_URL=https://testnet.binancefuture.com
```

---

# Running the Application

## Interactive Mode

```bash
python -m bot.cli
```

The application automatically launches an interactive menu when no command-line arguments are supplied.

---

## Command Line Mode

### MARKET Order

```bash
python -m bot.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### LIMIT Order

```bash
python -m bot.cli --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 50000
```

### STOP Order

```bash
python -m bot.cli --symbol BTCUSDT --side BUY --type STOP --quantity 0.001 --price 50000 --stop-price 50500
```

---

# Logging

Every API interaction is logged.

The logger records:

* Request method
* Endpoint
* Parameters
* Successful API responses
* Binance API errors
* Network exceptions

Example

```text
POST REQUEST

Endpoint:
/fapi/v1/order

Parameters:
...

API RESPONSE

Order ID:
123456789
```

Error example

```text
BINANCE API ERROR

HTTP Status : 400

Error Code : -4164

Message :
Order's notional must be no smaller than 50.
```

---

# Input Validation

The application validates

* Trading Symbol
* Order Side
* Order Type
* Quantity
* Price
* Stop Price

Examples

* Negative quantity
* Invalid order type
* Missing price for LIMIT
* Missing stop price for STOP

---

# Technologies Used

* Python 3
* Requests
* python-dotenv
* Binance Futures REST API

---

# Assumptions

* Binance Futures Testnet (USDT-M) is used.
* API credentials are supplied using environment variables.
* Internet connection is available.
* User has a funded Testnet account.

---

# Known Limitations

## 1. STOP Orders

The STOP order implementation is included in the project.

However, during testing, Binance Futures Testnet returns:

```text
Error Code : -4120

Order type not supported for this endpoint.

Please use the Algo Order API endpoints instead.
```

This indicates that STOP orders require Binance's **Algo Order API**, which is different from the standard Futures order endpoint used in this assignment.

The implementation remains in the project to demonstrate support for a third order type, but execution depends on the API capabilities exposed by the Binance Futures Testnet.

---

## 2. Minimum Notional Requirement

Binance Futures enforces a minimum order value.

Example:

```text
Quantity = 0.001

Price = 15000

Notional = 15 USDT
```

This produces

```text
Error Code : -4164

Order's notional must be no smaller than 50.
```

A LIMIT or STOP order must satisfy

```text
Price × Quantity ≥ 50 USDT
```

---

## 3. Testnet Constraints

The Binance Testnet may behave differently from the production environment.

Some advanced order types and features may be unavailable or routed through different API endpoints.

---

# Future Improvements

* OCO Orders
* TWAP Orders
* Grid Trading
* Position Management
* Take Profit / Stop Loss
* WebSocket price streaming
* Unit testing
* Docker support
* Configuration file support

---

# Author

**Anish**