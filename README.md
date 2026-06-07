# Amazon E-Commerce Helpdesk Chatbot Simulator

A high-performance, state-managed Python customer support intelligence engine. This system hooks into the **Groq Cloud Infrastructure API** utilizing the `llama-3.1-8b-instant` model to simulate a restricted, compliant Amazon Seller storefront helpdesk.

##  Key Features

* **Zero-Dependency Core:** Built purely on Python's native `urllib` and `json` libraries. No bloated SDKs.
* **Network Cloaking:** Manual HTTP header injection (`User-Agent` spoofing) to bypass Cloudflare/WAF traffic blocks.
* **Deterministic Guardrails:** * Strict validation for 17-digit Amazon Order IDs.
    * Return/Refund policy enforcement (30-day window, packaging constraints).
    * Automated escalation: Detects hostility and appends `[STATUS: ESCALATED TO HUMAN AGENT]`.

# Setup & Execution

### 1. Credentials
Set your Groq API key in your terminal environment:
```powershell
$env:GROQ_API_KEY="your_gsk_key_here"