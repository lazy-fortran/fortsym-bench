"""Plot backend outcomes, native binding outcomes and delegate ablation from a campaign's compact-evidence.json."""
import json, sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

run = Path(sys.argv[1])
ev = json.loads((run / "compact-evidence.json").read_text())
obs = ev["observations"]

statuses = ["completed", "partial", "unsupported", "timeout", "error"]
colours = ["#0072b2", "#56b4e9", "#e69f00", "#d55e00", "#999999"]
backends = obs["backend_order"]
fig, ax = plt.subplots(figsize=(7, 2.8))
for b_i, b in enumerate(backends):
    left = 0
    for s, c in zip(statuses, colours):
        n = obs["execution_scripts"][b][s]
        ax.barh(b_i, n, left=left, color=c, label=s if b_i == 0 else None)
        left += n
ax.set_yticks(range(len(backends)), backends)
ax.invert_yaxis()
ax.set_xlabel(f"scripts (of {obs['scripts']})")
ax.set_title("Process status per backend")
ax.legend(ncol=5, fontsize=8, loc="upper center", bbox_to_anchor=(0.5, -0.3))
fig.tight_layout(); fig.savefig(run / "backend-status.png", dpi=150); plt.close(fig)

out = {k: v for k, v in obs["native_binding_outcomes"].items() if v}
fig, ax = plt.subplots(figsize=(6, 2.6))
ax.barh(list(out), list(out.values()), color="#0072b2")
for i, v in enumerate(out.values()): ax.text(v, i, f" {v}", va="center", fontsize=8)
ax.invert_yaxis(); ax.set_xlabel("named results"); ax.margins(x=0.12)
ax.set_title("fortsym against the reference backends")
fig.tight_layout(); fig.savefig(run / "binding-outcomes.png", dpi=150); plt.close(fig)

var = obs["variants"]
names = list(var)
fig, ax = plt.subplots(figsize=(7, 3.4))
y = range(len(names))
for off, key, c in [(-0.25, "lost", "#d55e00"), (0, "gained", "#009e73"), (0.25, "changed_text", "#e69f00")]:
    ax.barh([i + off for i in y], [var[n][key] for n in names], height=0.25, color=c, label=key.replace("_", " "))
ax.set_yticks(list(y), [n.removesuffix("-off") + " off" for n in names])
ax.invert_yaxis(); ax.set_xlabel("named results relative to the full configuration")
ax.set_title("Effect of disabling one delegate")
ax.legend(fontsize=8, ncol=3, loc="upper center", bbox_to_anchor=(0.5, -0.25))
fig.tight_layout(); fig.savefig(run / "delegate-ablation.png", dpi=150); plt.close(fig)
