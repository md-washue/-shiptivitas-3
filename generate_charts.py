import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("shiptivity.db")

# --- PART 1: Daily Active Users Before vs. After 2018-06-02 ---
q_dau = """
SELECT
    DATE(login_timestamp, 'unixepoch') AS login_date,
    CASE
        WHEN DATE(login_timestamp, 'unixepoch') < '2018-06-02' THEN 'Before Feature'
        ELSE 'After Feature'
    END AS period,
    COUNT(DISTINCT user_id) AS daily_active_users
FROM login_history
GROUP BY login_date
ORDER BY login_date;
"""
df_dau = pd.read_sql_query(q_dau, conn)
df_dau["login_date"] = pd.to_datetime(df_dau["login_date"])

before_df = df_dau[df_dau["period"] == "Before Feature"]
after_df = df_dau[df_dau["period"] == "After Feature"]
before_avg = before_df["daily_active_users"].mean()
after_avg = after_df["daily_active_users"].mean()
pct_lift = ((after_avg - before_avg) / before_avg) * 100

print("=== PART 1: DAILY ACTIVE USERS SUMMARY ===")
print(f"Before 2018-06-02: {before_avg:.2f} avg DAU across {len(before_df)} active days")
print(f"After  2018-06-02: {after_avg:.2f} avg DAU across {len(after_df)} active days")
print(f"Change: +{pct_lift:.1f}%\n")

# Graph 1: DAU Before vs. After Feature Release
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5), gridspec_kw={"width_ratios": [3, 1]})

ax1.plot(before_df["login_date"], before_df["daily_active_users"], color="#6c757d", alpha=0.8, label="Before Launch (Daily)")
ax1.plot(after_df["login_date"], after_df["daily_active_users"], color="#1f77b4", alpha=0.85, label="After Launch (Daily)")
ax1.axvline(pd.to_datetime("2018-06-02"), color="#d62728", linestyle="--", linewidth=1.8, label="Kanban Launch (2018-06-02)")
ax1.axhline(before_avg, xmax=0.33, color="#343a40", linestyle=":", linewidth=2, label=f"Before Avg ({before_avg:.2f})")
ax1.axhline(after_avg, xmin=0.33, color="#0d47a1", linestyle=":", linewidth=2, label=f"After Avg ({after_avg:.2f})")
ax1.set_title("Daily Active Users Over Time (Before vs. After Kanban Release)")
ax1.set_xlabel("Date")
ax1.set_ylabel("Unique Daily Active Users")
ax1.legend(loc="upper left", fontsize=8)
ax1.grid(True, alpha=0.3)

bars = ax2.bar(["Before\n(< 2018-06-02)", "After\n(>= 2018-06-02)"], [before_avg, after_avg], color=["#6c757d", "#1f77b4"], width=0.55)
ax2.set_title("Average DAU Comparison")
ax2.set_ylabel("Avg Daily Active Users")
ax2.grid(axis="y", alpha=0.3)
for bar in bars:
    h = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width() / 2, h + 0.3, f"{h:.2f}", ha="center", fontweight="bold")

plt.tight_layout()
plt.savefig("graph1_dau_before_after.png", dpi=200)
plt.close()

# --- PART 2: Status Changes by Card ---
q_cards = """
SELECT
    c.id AS card_id,
    c.name AS card_name,
    c.status AS current_status,
    COUNT(cch.id) AS status_changes
FROM card c
LEFT JOIN card_change_history cch
    ON c.id = cch.cardID
    AND cch.oldStatus IS NOT NULL
    AND cch.oldStatus != cch.newStatus
GROUP BY c.id, c.name, c.status
ORDER BY status_changes DESC, c.id ASC;
"""
df_cards = pd.read_sql_query(q_cards, conn)

q_transitions = """
SELECT oldStatus || ' -> ' || newStatus AS transition, COUNT(*) AS count
FROM card_change_history
WHERE oldStatus IS NOT NULL AND oldStatus != newStatus
GROUP BY transition
ORDER BY count DESC;
"""
df_trans = pd.read_sql_query(q_transitions, conn)

print("=== PART 2: STATUS CHANGES SUMMARY ===")
print("Distribution of status changes per card:")
print(df_cards["status_changes"].value_counts().sort_index().to_string())
print("\nTop 10 cards with most status changes:")
print(df_cards.head(10).to_string(index=False))
print("\nStatus transition breakdown:")
print(df_trans.to_string(index=False))

# Graph 2: Status Changes by Card (All Cards + Distribution)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5), gridspec_kw={"width_ratios": [2.2, 1]})

df_sorted_id = df_cards.sort_values("card_id")
ax1.bar(df_sorted_id["card_id"], df_sorted_id["status_changes"], color="#2ca02c", width=0.8)
ax1.set_title("Number of Status Changes by Card ID (Cards 1–200)")
ax1.set_xlabel("Card ID")
ax1.set_ylabel("Number of Status Changes")
ax1.grid(axis="y", alpha=0.3)

dist = df_cards["status_changes"].value_counts().sort_index()
bars2 = ax2.bar(dist.index.astype(str), dist.values, color="#17a2b8", width=0.6)
ax2.set_title("Cards Grouped by Total Status Changes")
ax2.set_xlabel("Total Status Changes")
ax2.set_ylabel("Number of Cards")
ax2.grid(axis="y", alpha=0.3)
for bar in bars2:
    h = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width() / 2, h + 1, f"{int(h)}", ha="center", fontweight="bold")

plt.tight_layout()
plt.savefig("graph2_status_changes_by_card.png", dpi=200)
plt.close()

conn.close()
print("\nSaved: graph1_dau_before_after.png and graph2_status_changes_by_card.png")
