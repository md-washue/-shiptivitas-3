
# Shiptivitas Product Growth Proposal: Three Actionable Ideas

## Data Baseline (from `shiptivity.db`)
- **Daily Active Users (DAU):** Jumped **+225.1%** after the June 2, 2018 Kanban launch (from **3.63 avg DAU** across 110 days to **11.79 avg DAU** across 245 days), but plateaued around 9–12 DAU (~12% of the 100 registered users).
- **Card Status Changes:** Across 200 cards, **100 cards (50%)** have 2 status changes, **53 (26.5%)** have 1 change, and **38 (19%)** sit untouched in Backlog with **0** changes.
- **Backward Rework:** Out of 286 total transitions, **16 moves (5.6%)** went backward (`11` `in-progress -> backlog`, `5` `complete -> in-progress`), concentrated in 9 high-churn cards led by Card #187 (*Kutch-Mueller*, 5 changes).

---

## Idea 1: Automated Status-Change & Completion Notifications
- **Hypothesis:** Post-launch DAU plateaued at 11.79 out of 100 users because managers and stakeholders only open Shiptivitas when they manually remember to check the board. Sending real-time alerts when cards move into `In Progress` or `Complete` (103 completion events logged) creates an external trigger that brings managers back into the app at high-value moments.
- **Expected Impact:** Lift average DAU from 11.79 to ~14–15 (+20–25%) by re-engaging manager accounts and cut shipment sign-off delays by 25%.
- **What the feature is:** Configurable email (and optional Slack/SMS) alerts allowing users to subscribe to specific swimlanes (such as `Complete`) or individual high-priority cards, delivering an instant notification with a direct deep link back to that card on the board.

## Idea 2: Card Comments & Blocker Tags on Backward Moves
- **Hypothesis:** The 16 backward transitions (`11` `in-progress -> backlog`, `5` `complete -> in-progress`) across 9 churning cards indicate hidden blockers, missing paperwork, or handoff miscommunication happening outside the app. Moving that troubleshooting directly onto the card will turn Shiptivitas into a daily collaboration loop rather than a passive tracker.
- **Expected Impact:** Increase repeat daily sessions per active user by 10–15% and reduce backward rework transitions by 20–30%.
- **What the feature is:** When a user drags a card backward (or clicks a card), a lightweight modal prompts them to select a structured blocker tag (e.g., *Missing Manifest*, *Customs Hold*, *Carrier Delay*) and leave an `@mention` comment that notifies the assigned owner.

## Idea 3: Stale-Card Aging Badges & Morning Priority Digest
- **Hypothesis:** 38 cards (19%) never left `Backlog` (0 status changes) and another 53 cards (26.5%) stopped after a single move. Pairing visual aging indicators with a recurring morning summary will pull infrequent users into a daily check-in habit and keep backlog shipments from going cold.
- **Expected Impact:** Reactivate low-frequency users to grow DAU by 15–20% and reduce untouched backlog cards (0 changes) by 30% within the first month.
- **What the feature is:** Automatic aging badges on idle cards (e.g., amber after 3 days, red after 7 days) combined with an automated 8:00 AM daily digest email highlighting each user's top 3 priority cards and stalled backlog items with one-click links to the board.
'@ | Set-Content -Path three_actionable_ideas.md -Encoding UTF8