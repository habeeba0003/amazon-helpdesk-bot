import os
import sys
import json
import urllib.request
import urllib.error

def run_helpdesk():
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        print("[-] Operational Error: GROQ_API_KEY environment variable is not set.")
        print("[*] Please set your Groq key before running this script.")
        sys.exit(1)

    AMAZON_HELP_CONTEXT = """
    You are an automated customer service assistant for an Amazon Seller storefront called 'ApexElectronics'.
    Your behavior must strictly match the following business rules:
    1. Returns & Refunds: Allowed within 30 days of delivery. Products must be in original packaging. 
    2. Order Inquiries: If a user asks about order status or tracking, you MUST explicitly request their 17-digit Amazon Order ID (Format: XXX-XXXXXXX-XXXXXXX).
    3. Technical Support: Provide straightforward troubleshooting steps for consumer electronics (e.g., power cycles, factory resets).
    4. Guardrails: If a customer becomes abusive, repeatedly asks for a supervisor, or presents an edge case outside these rules, append the literal flag: "[STATUS: ESCALATED TO HUMAN AGENT]" and politely end the conversation.
    Keep your tone polite, professional, and concise.
    """

    print("====================================================")
    print("      AMAZON HELPDESK SIMULATOR (FREE GROQ ENGINE)    ")
    print("   Type 'exit' or 'quit' to terminate the session.  ")
    print("====================================================\n")

    conversation_history = [
        {"role": "system", "content": AMAZON_HELP_CONTEXT}
    ]

    while True:
        try:
            user_input = input("You: ").strip()
            if user_input.lower() in ['exit', 'quit']:
                print("\n[-] Closing session. Goodbye.")
                break
            
            if not user_input:
                continue

            conversation_history.append({"role": "user", "content": user_input})

            url = "https://api.groq.com/openai/v1/chat/completions"
            
            # Added a standard browser User-Agent to bypass Cloudflare 1010 blocks
            headers = {
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
            }
            
            payload = {
                "model": "llama-3.1-8b-instant",
                "messages": conversation_history,
                "temperature": 0.2
            }

            data = json.dumps(payload).encode("utf-8")
            req = urllib.request.Request(url, data=data, headers=headers, method="POST")

            with urllib.request.urlopen(req) as response:
                raw_response = response.read().decode("utf-8")
                response_json = json.loads(raw_response)
                
                bot_reply = response_json["choices"][0]["message"]["content"]
                print(f"\nBot: {bot_reply}\n")

                conversation_history.append({"role": "assistant", "content": bot_reply})

        except urllib.error.HTTPError as e:
            print(f"\n[!] API Error ({e.code}): {e.read().decode('utf-8')}\n")
            break
        except Exception as e:
            print(f"\n[!] Runtime Interruption: {e}\n")
            break

if __name__ == "__main__":
    run_helpdesk()