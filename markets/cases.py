"""Register of the nine capital markets cases shared with the browser clinics.

Keys and titles mirror ``scenarios.js``; test_cases.py checks they stay in step.
Operational fixtures live in each track module, keyed by these case keys.
"""

CAPITAL_MARKETS = {
    'surveillance': ('economics', 'Capital markets · trade surveillance triage'),
    'breaks': ('economics', 'Capital markets · post-trade breaks'),
    'research': ('economics', 'Capital markets · overnight research'),
    'entitlements': ('security', 'Capital markets · market data entitlements'),
    'barrier': ('security', 'Capital markets · deal-team information barriers'),
    'actions': ('quality', 'Capital markets · corporate actions'),
    'margin': ('quality', 'Capital markets · collateral call review'),
    'floor': ('local', 'Capital markets · trading-floor voice notes'),
    'clearing': ('local', 'Capital markets · clearing-site continuity'),
}

TRACKS = ('economics', 'security', 'quality', 'local')


def for_track(track):
    """Case keys for one track, in register order."""
    if track not in TRACKS:
        raise ValueError(f'unknown track {track!r}')
    return [key for key, (owner, _) in CAPITAL_MARKETS.items() if owner == track]
