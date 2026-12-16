"""Figures for the amicable prime-power note. Numbers are copied from Table 1 of the note
(Section 6), which the companion checker reproduces."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
INK, TEAL, AMBER, SOFT, PALE = "#103449", "#006862", "#c2780a", "#6b7f8e", "#B8CFD3"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})

rows = [  # base, initial, G, middle, tail, total, log p
    (3, 0.610, 0, 0.411, 0.043, 1.064, 1.098),
    (5, 0.604, 0, 0.411, 0.045, 1.060, 1.609),
    (7, 1.050, 0, 0.411, 0.046, 1.507, 1.945),
    (11, 0.888, 0.796, 0.618, 0.048, 2.350, 2.397),
    (13, 0.992, 0.796, 0.618, 0.048, 2.454, 2.564),
    (131, 2.661, 0.796, 1.234, 0.052, 4.743, 4.875),
]
fig, ax = plt.subplots(figsize=(8.4, 5.0), dpi=180)
labels = [f"p = {r[0]}" + (" (covers larger p)" if r[0] == 131 else "") for r in rows]
y = list(range(len(rows)))[::-1]
parts = [("primes up to the first cut", 1, INK), ("extra interval", 2, SOFT),
         ("middle range", 3, TEAL), ("tail", 4, PALE)]
for name, k, col in parts:
    left = [sum(r[j] for j in range(1, k)) for r in rows]
    ax.barh(y, [r[k] for r in rows], left=left, color=col, height=0.55, label=name)
for yi, r in zip(y, rows):
    ax.plot([r[6], r[6]], [yi - 0.38, yi + 0.38], color=AMBER, lw=2.4)
    ax.text(r[6] + 0.06, yi, f"needed {r[6]:.3f}, at most {r[5]:.3f}", va="center", fontsize=8.5, color=INK)
ax.plot([], [], color=AMBER, lw=2.4, label="log p (what the divisors would need to reach)")
ax.set_yticks(y); ax.set_yticklabels(labels)
ax.set_xlim(0, 7.2); ax.set_xlabel("upper bound for log(σ(M)/M), split by range of primes")
ax.set_title("The divisor sum of the partner always falls short of log p", loc="left", fontweight="bold", color=INK)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.legend(fontsize=8, frameon=False, loc="upper center", bbox_to_anchor=(0.45, -0.17), ncol=3)
fig.text(0.01, 0.01, "Rows from Table 1 of the note; the checker also covers every prime between 13 and 131.", fontsize=7.5, color=SOFT)
fig.tight_layout(); fig.savefig("fig1_margins.png"); plt.close(fig)

fig, ax = plt.subplots(figsize=(8.6, 2.6), dpi=180)
ax.barh([1], [4], color=PALE, height=0.5); ax.barh([0], [5001], color=TEAL, height=0.5)
ax.set_xscale("log"); ax.set_xlim(1, 6e4)
ax.set_yticks([1, 0]); ax.set_yticklabels(["Kanold (1953): a > 1400", "this note: a > 10^5000"])
ax.text(4 * 1.15, 1, "at least 4 digits", va="center", fontsize=9, color=INK)
ax.text(5001 * 1.15, 0, "at least 5,001 digits", va="center", fontsize=9, color=INK)
ax.set_xticks([1, 10, 100, 1000, 10000]); ax.set_xticklabels(["1", "10", "100", "1,000", "10,000"])
ax.set_xlabel("number of digits the exponent a must have")
ax.set_title("How large the exponent a must be in an amicable prime power p^a", loc="left", fontweight="bold", color=INK)
for s in ("top", "right"): ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig("fig2_bounds.png"); plt.close(fig)
