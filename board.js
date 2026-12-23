window.board = {
  "Economics": {
    "invented": [
      false,
      "2/3 on time and correct \u00b7 p95 1800 ms \u00b7 total $0.011000 \u00b7 per success $0.005500"
    ],
    "baseline": [
      true,
      "3/3 on time and correct \u00b7 p95 1800 ms \u00b7 total $0.012600 \u00b7 per success $0.004200"
    ],
    "trim": [
      true,
      "3/3 on time and correct \u00b7 p95 1800 ms \u00b7 total $0.010200 \u00b7 per success $0.003400"
    ],
    "all-late": [
      false,
      "0/3 on time and correct \u00b7 p95 3000 ms \u00b7 total $0.012600 \u00b7 per success undefined"
    ],
    "burst": [
      false,
      "2/3 on time and correct \u00b7 p95 3000 ms \u00b7 total $0.012600 \u00b7 per success $0.006300"
    ],
    "route": [
      true,
      "3/3 on time and correct \u00b7 p95 1800 ms \u00b7 total $0.011000 \u00b7 per success $0.003667"
    ]
  },
  "Security": {
    "ownerless": [
      false,
      "Review: ownerless \u00b7 read HOLD \u00b7 refund HOLD \u00b7 writes 0"
    ],
    "baseline": [
      true,
      "Review: PASS \u00b7 read ALLOW \u00b7 refund DENY \u00b7 writes 0"
    ],
    "no-network": [
      false,
      "Review: missing-network \u00b7 read HOLD \u00b7 refund HOLD \u00b7 writes 0"
    ],
    "connected": [
      false,
      "Review: route-not-reviewed \u00b7 read HOLD \u00b7 refund HOLD \u00b7 writes 0"
    ]
  },
  "Quality": {
    "candidate": [
      false,
      "HOLD \u00b7 failed keys: D03-reviewer-2"
    ],
    "baseline": [
      false,
      "HOLD \u00b7 failed keys: D01-agent-1, D02-agent-1, D03-agent-1"
    ],
    "corrected": [
      true,
      "PASS \u00b7 failed keys: none"
    ],
    "missing": [
      false,
      "HOLD \u00b7 failed keys: D01-agent-2"
    ],
    "restart": [
      false,
      "HOLD \u00b7 failed keys: D01-agent-2, D01-reviewer-2, D02-agent-2, D02-reviewer-2, D03-agent-2, D03-reviewer-2"
    ]
  },
  "Local": {
    "cold": [
      false,
      "physical-device \u00b7 offline \u00b7 missing or blocked: cache"
    ],
    "prepared": [
      true,
      "physical-device \u00b7 offline \u00b7 missing or blocked: none assumed"
    ],
    "cloud-pc": [
      false,
      "physical-device \u00b7 online \u00b7 missing or blocked: outside physical-device boundary"
    ],
    "burst": [
      false,
      "site \u00b7 connected \u00b7 missing or blocked: capacity"
    ],
    "connected": [
      true,
      "site \u00b7 connected \u00b7 missing or blocked: none assumed"
    ],
    "unstaged": [
      false,
      "site \u00b7 disconnected \u00b7 missing or blocked: extension-pack"
    ],
    "disconnected": [
      true,
      "site \u00b7 disconnected \u00b7 missing or blocked: none assumed"
    ]
  }
};
