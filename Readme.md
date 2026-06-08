# Project 3: Random Password Generator (Entropy Integration Engine)

## 📌 Overview
Welcome to **Project 3: The Random Password Generator**, the definitive Security Milestone completed during the DecodeLabs Industrial Training framework.

This specific project moves beyond foundational dynamic array inputs and static memory accumulators to explore **Library Integration, Random Character Sampling Algorithms, and Advanced String Manipulations**. This system introduces interns to leveraging built-in Python modules (`random`, `string`) to build functional, secure backend tools that mitigate security vulnerabilities.

---

## 🔒 Modern Security Architecture & Logic

[ User Target Length (N) ] + [ Chosen Character Matrix Flags ]
│
▼
┌──────────────────────────────────────┐
│       CHAR POOL AGGREGATION          │
│   Dynamically joins alpha/symbol     │
│   subsets inside memory stacks       │
└──────────────────────────────────────┘
│
▼ [ Array Pool Feed ]
┌──────────────────────────────────────┐
│       RANDOM INDICES SAMPLING        │
│ Loop runs N times selecting elements │
│   via pseudo-random index mapping    │
└──────────────────────────────────────┘
│
▼
[ Final Validated Output String ]


### 1. The Core Implementation Logic
* **Built-In Library Anchors:** Using native library frameworks prevents unsafe human engineering patterns by generating strings that rely on proper cryptographic distribution profiles.
* **Pool Amortization:** Character options are grouped together dynamically inside transient runtime structures before running iterative index collection passes.

### 2. The NIST 2024 Guidelines Pivot
As described in modern architecture specifications (NIST SP 800-63-4 standard documentation):
* **Length Rules over Character Rigidity:** Forcing intricate criteria combinations (such as forcing at least one lowercase letter, numeral, and punctuation string symbol) often leads to predictable human password generation habits.
* **Exponential Entropy Calculation:** Maximizing absolute layout bounds (minimum length of 12-15 items) expands brute force attack search paths much more cleanly by dramatically raising total exponential key matrix limits ($Base^{Length}$).

---

## 🚀 Execution & Environment Guidelines

### Prerequisites
* Operating Runtime Target: Python 3.8+
* User Dashboard Dependency: Streamlit

### Run CLI Engine Code Interface
To run the clean core script locally within your current console command thread environment shell:
```bash
python main_cli.py
Run Streamlit Web Application Board
To initialize the script system using an interactive frontend dashboard panel display layout environment:

Bash
pip install streamlit
streamlit run app.py