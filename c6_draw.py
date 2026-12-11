import os
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

# null % = 10 / 500 * 100 = 2.0  -> not > 5, so send_alert is skipped
nodes = {
    "check_quality\n(python)":   (0.10, 0.50, "#4caf50"),
    "decide\n(branch)":          (0.33, 0.50, "#4caf50"),
    "send_alert\n(bash)":        (0.58, 0.82, "#f48fb1"),
    "load_warehouse\n(bash)":    (0.58, 0.50, "#4caf50"),
    "refresh_cache\n(bash)":     (0.58, 0.18, "#4caf50"),
    "publish_report\n(python)":  (0.86, 0.50, "#4caf50"),
}
edges = [
    ("check_quality\n(python)", "decide\n(branch)"),
    ("decide\n(branch)", "send_alert\n(bash)"),
    ("decide\n(branch)", "load_warehouse\n(bash)"),
    ("decide\n(branch)", "refresh_cache\n(bash)"),
    ("send_alert\n(bash)", "publish_report\n(python)"),
    ("load_warehouse\n(bash)", "publish_report\n(python)"),
    ("refresh_cache\n(bash)", "publish_report\n(python)"),
]

w, h = 0.16, 0.13
fig, ax = plt.subplots(figsize=(12, 5.5))
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")

for a, b in edges:
    x1, y1, _ = nodes[a]
    x2, y2, _ = nodes[b]
    ax.annotate("", xy=(x2 - w / 2, y2), xytext=(x1 + w / 2, y1),
                arrowprops=dict(arrowstyle="->", lw=1.5, color="#555"))

for name, (x, y, color) in nodes.items():
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                                boxstyle="round,pad=0.01", fc=color, ec="#333"))
    ax.text(x, y, name, ha="center", va="center", fontsize=10)

ax.set_title("data_quality_gate  (schedule=None)   null % = 10/500*100 = 2.00  ->  2.00 <= 5",
             fontsize=12)
ax.text(0.5, 0.0,
        "green = success    pink = skipped (send_alert)    "
        "publish_report trigger_rule = none_failed_min_one_success",
        ha="center", fontsize=9)

plt.tight_layout()
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "c6_dag.png")
plt.savefig(out, dpi=120)
print("saved", out)
