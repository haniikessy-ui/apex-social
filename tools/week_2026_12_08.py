import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from apex import *

OUT = "/home/claude/apex-social/posts"
REELS = "/home/claude/apex-social/reels"

posts = {
 "post15_bpra": [
  cover("Starting a company", "Registering a<br>company in<br><em>Zanzibar.</em>", "The steps, in the right order."),
  checks("The steps", [
   ("Choose the structure", "Local, foreign or joint ownership — it shapes everything after."),
   ("Reserve the name", "Check availability and reserve it with BPRA."),
   ("Prepare the documents", "Constitution, directors, shareholders and addresses."),
  ], 2, 4),
  checks("Then", [
   ("Incorporate with BPRA", "Receive your certificate of incorporation."),
   ("Register for tax &amp; licences", "TIN, ZRA/TRA registration, and your sector licence."),
  ], 3, 4),
  cta("Company setup", "From name search to <em>first invoice.</em>", "DM “START”", 4, 4),
 ],
 "tip04_records": [tip("04", "File every receipt and invoice — <em>by month.</em>",
    "Organised records turn an audit from weeks into hours, and make every claim easy to prove.")],
 "tip05_contracts": [tip("05", "Every employee needs a <em>written</em> contract.",
    "Clear terms protect both sides and are one of the first things an inspection asks for.", "cream hatch")],
 "tip06_renewals": [tip("06", "Check licence renewal dates <em>before</em> high season.",
    "Renewing in a rush during your busiest weeks is how permits lapse. Diary them now.")],
 "q02_headache": [question("What’s your biggest business <em>headache?</em>",
    ["A · Tax compliance", "B · Licences", "C · Staff", "D · Cash flow"])],
}

reels = {
 "apex_reel5": [
  (reel_hook("Opening soon?", "No e-receipts on <em>day one?</em>", "Fix these 3 before guest one."), 2.4),
  (reel_item(1, "Register the device", "Fiscal receipting set up and linked before you open."), 2.6),
  (reel_item(2, "Connect every till", "Front desk, restaurant and bar all issuing receipts."), 2.6),
  (reel_item(3, "Train the team", "Every sale, every shift — no handwritten bills."), 2.6),
  (reel_cta("E-receipt setup", "Compliant <em>before</em> you open.", "DM “RECEIPT”"), 3.0),
 ],
 "apex_reel6": [
  (reel_hook("High season", "Hiring extra staff for <em>December?</em>", "Don’t skip these 3."), 2.4),
  (reel_item(1, "Written contracts", "Even short-term and casual staff need clear terms."), 2.6),
  (reel_item(2, "On the payroll", "Casual wages still belong in payroll and PAYE."), 2.6),
  (reel_item(3, "Proper records", "Names, days worked and payments — auditors ask."), 2.6),
  (reel_cta("Seasonal staffing", "Busy season, <em>clean</em> books.", "DM “STAFF”"), 3.0),
 ],
}

if __name__ == "__main__":
    jpgs = render_posts(posts, OUT)
    contact_sheet(jpgs, "/home/claude/work/contact_week.png")
    for name, scenes in reels.items():
        mp4 = render_reel(scenes, f"{REELS}/{name}.mp4")
        tot = sum(s for _, s in scenes)
        reel_frames(mp4, [0.1, 3, 6, tot - 1], f"/home/claude/work/{name}_frames.png")
    print(jpgs)
