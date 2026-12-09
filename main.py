"""Entry for "The First $1,000 Playbook" (make.fun bounty
u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519).

Writes one short plan to /output/entry.txt: how someone makes $1,000
in the first week with an AI agent. The gate accepts 1 to 900
characters of UTF-8 text, so the plan is length-checked before it
is written.
"""

import os

# Day 1: the job — a boring, billable task businesses already pay for.
PICK = "Day 1: pick one boring, billable job small businesses already pay for \u2014 replying to missed-call leads and booking them in."
# Day 2: the build — one afternoon, $20 of API credit, a demo on your own number.
BUILD = "Day 2: build the agent in an afternoon with a no-code tool and a $20 API credit; record a 60-second demo on your own phone number."
# Day 3: the pitch — 30 local businesses, a demo, and a price with a free-first-month guarantee.
PITCH = "Day 3: message 30 local clinics, salons and trades on WhatsApp with the demo and a price: $250 setup plus $150 a month, first month free if it books nothing."
# Days 4-5: the onboarding — connect inbox and calendar, watch it answer in under a minute.
ONBOARD = "Day 4-5: onboard the first two who reply, connect their inbox and calendar, and watch it answer in under a minute."
# Day 6: the proof — screenshots of bookings made, invoice by bank transfer or Stripe link.
PROOF = "Day 6: send each a screenshot of the bookings it made and an invoice by bank transfer or Stripe link."
# Day 7: the money — $500 from two setups, upsell the monthly plan, ask for referrals.
CLOSE = "Day 7: collect $500 from two setups, upsell the monthly plan, and ask both for one referral each. Cost to start: about $20."

LINE = " ".join([PICK, BUILD, PITCH, ONBOARD, PROOF, CLOSE])

assert 1 <= len(LINE) <= 900, f"entry must be 1-900 chars, got {len(LINE)}"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
