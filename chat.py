"""Interactive VEROQ chat — financial intelligence REPL."""
from veroq import VeroqClient

client = VeroqClient()

print("VEROQ Chat — ask anything about markets")
print("Type 'quit' to exit\n")

while True:
    try:
        question = input("You: ").strip()
    except (EOFError, KeyboardInterrupt):
        break

    if not question or question.lower() in ("quit", "exit", "q"):
        break

    # Check if it's a verification request
    if question.lower().startswith("verify ") or question.lower().startswith("is it true"):
        claim = question.replace("verify ", "").replace("is it true ", "").strip()
        result = client.verify(claim)
        print(f"\nVEROQ: {result['verdict'].upper()} ({result['confidence']*100:.0f}%)")
        print(f"  {result.get('summary', '')}")
        chain = result.get("evidence_chain", [])
        if chain:
            print(f"  Evidence: {len(chain)} sources")
            for e in chain[:3]:
                print(f"    [{e['position']}] {e['source']}")
    else:
        # Stream the response
        print("\nVEROQ: ", end="", flush=True)
        final_data = {}
        for event in client.ask_stream(question):
            if event["type"] == "summary_token":
                print(event["data"].get("token", ""), end="", flush=True)
            elif event["type"] == "done":
                final_data = event["data"]

        print()
        ts = final_data.get("trade_signal")
        if ts and ts.get("action"):
            print(f"  Signal: {ts['action'].upper()} ({ts['score']}/100)")

        follow_ups = final_data.get("follow_ups", [])
        if follow_ups:
            print(f"  Try: {' | '.join(follow_ups[:3])}")

    print()
