# SubSpaceAssignment

# B2B Lead Generation & Automated Outreach Pipeline 🚀

An automated **Growth Engineering Pipeline** built in Python to minimize manual marketing operations. This system automates corporate prospect discovery, target data enrichment, and transactional email distribution into a single software loop.

---

## 🛠️ What This Project Does & How It Works

This system connects directly to backend developer APIs to automate a multi-step workflow:

1. **Stage 1 (Discovery):** Takes a seed domain (e.g., `hubspot.com`) and queries the **Hunter.io API** to locate associated tech peer nodes and confirm structural domain visibility.
2. **Stage 2 (Enrichment):** Uses a service layer fallback to extract active **organizational profiles and decision-makers** (Heads of Engineering, VPs, Directors) matching the targets.
3. **Stage 3 (Identity Resolution):** Processes target profiles through an **Eazyreach identity sandbox** to dynamically format and resolve secure business target routing vectors.
4. **Stage 4 (Execution):** Automatically structures a personalized outreach email payload and dispatches it live through the **Brevo SMTP API Gateway**.

---

```text
[ Input Seed Domain ]
              │
              ▼
    ┌───────────────────┐
    │  Stage 1: Hunter  │ ──► Confirms target domain indices
    └───────────────────┘
              │
              ▼
    ┌─────────────────────────┐
    │  Stage 2: Hunter/Prospeo  │ ──► Extracts live organizational names & titles
    └─────────────────────────┘
              │
              ▼
    ┌───────────────────┐
    │ Stage 3: Eazyreach│ ──► Formats identity target structures
    └───────────────────┘
              │
              ▼
  🔒 [ SECURITY CHECKPOINT MATRIX ] ──► Manual review boundary ("yes"/"no")
              │
              ▼
    ┌───────────────────┐
    │  Stage 4: Brevo   │ ──► Dispatches live transactional outreach
    └───────────────────┘
```

## 🛡️ Key Engineering Features

* **Modular Service Architecture:** Built using decoupled classes under the `stages/` folder. `main.py` acts strictly as a central orchestrator.
* **Defensive Fault Tolerances:** The codebase captures API rate limits and network drops gracefully, utilizing structured logs (`[INFO]`, `[WARNING]`) and mock fallback arrays to prevent application crashes.
* **Security Control Gate:** Includes a terminal-rendered **Target Verification Matrix** that explicitly halts execution until manual clearance (`yes`) is provided.

---

## 📸 Live Pipeline Run

* **Terminal Outputs**
<img width="1920" height="1021" alt="Screenshot (165)" src="https://github.com/user-attachments/assets/d708a893-e723-4aa3-9f0a-5a75d5d1746e" />

* **2**
<img width="1920" height="1021" alt="Screenshot (166)" src="https://github.com/user-attachments/assets/53f28f20-9184-4c36-bbea-bb6ecc56a224" />

* **3**
<img width="1920" height="1021" alt="Screenshot (167)" src="https://github.com/user-attachments/assets/7de1fcc3-8521-4178-b7c4-57ef01ae02fd" />

---

## ⚙️ Configuration & Installation

Create a `.env` file in the root folder to securely map your API keys (this file is excluded from git tracking via `.gitignore`):

```text
HUNTER_API_KEY=your_actual_hunter_io_key
PROSPEO_API_KEY=your_actual_prospeo_key
BREVO_API_KEY=your_actual_brevo_smtp_key
EAZYREACH_API_KEY=STUDENT_SANDBOX_ACTIVE
```

