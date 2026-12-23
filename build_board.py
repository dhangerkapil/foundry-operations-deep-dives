"""Build the capstone from the same deterministic functions as the terminal labs."""
import json
from pathlib import Path
import economics
import local
import quality
import security


def evidence():
    board = {'Economics': {}, 'Security': {}, 'Quality': {}, 'Local': {}}
    for name in ('invented', 'baseline', 'trim', 'all-late', 'burst', 'route'):
        r = economics.replay(economics.fixture(name))
        board['Economics'][name] = [r['gate'] == 'PASS',
            f"{r['good']}/3 on time and correct · p95 {r['p95']} ms · total {economics.money(r['total'])} · per success {economics.money(r['unit'])}"]
    for name in ('ownerless', 'baseline', 'no-network', 'connected'):
        packet, request = security.SCENARIOS[name]
        tools = security.MockTools()
        audit, _ = security.decide(packet, request, tools)
        denial, _ = security.decide(packet, security.SCENARIOS['refund'][1], tools)
        ok = audit['decision'] == 'ALLOW' and denial['decision'] == 'DENY' and not tools.ledger
        board['Security'][name] = [ok, f"Review: {audit['admission']} · read {audit['decision']} · refund {denial['decision']} · writes {len(tools.ledger)}"]
    for name in ('candidate', 'baseline', 'corrected', 'missing', 'restart'):
        result, errors = quality.assess(name, quality.replay(name))
        failed = ', '.join(errors) or 'none'
        board['Quality'][name] = [result == 'PASS', f'{result} · failed keys: {failed}']
    for name in ('cold', 'prepared', 'cloud-pc', 'burst', 'connected', 'unstaged', 'disconnected'):
        plan = local.SCENARIOS[name]
        issues = local.blockers(plan)
        board['Local'][name] = [not issues, f"{plan.boundary} · {plan.network} · missing or blocked: {', '.join(issues) or 'none assumed'}"]
    return board


def render():
    return 'window.board = ' + json.dumps(evidence(), indent=2) + ';\n'


if __name__ == '__main__':
    Path(__file__).with_name('board.js').write_text(render(), encoding='utf-8', newline='\n')
