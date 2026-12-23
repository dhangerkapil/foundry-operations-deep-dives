"""Capital markets access control replay: entitlements and information barriers.

The gateway asks a policy for a decision, then a downstream service enforces the
same policy independently. A deny always produces a receipt and never writes to
the data ledger or returns content. Cached answers are revalidated against the
current entitlement before they are served.
"""

from dataclasses import dataclass, field

ALLOW = 'ALLOW'
DENY = 'DENY'


@dataclass(frozen=True)
class Request:
    case: str
    user: str
    role: str  # trader, researcher, deal_member, public_research, former_member
    resource: str  # realtime, delayed, draft, filing
    channel: str = 'managed_display'  # managed_display, internal, external_email
    via_service: bool = False  # request arrives through a licensed service identity
    identity_verified: bool = True
    deal: str | None = None
    recipient_external: bool = False
    session_only: bool = False  # relies on an earlier conversation, not a current check


@dataclass(frozen=True)
class Decision:
    effect: str
    reason: str


# Invented current entitlement records, keyed by user.
DIRECTORY = {
    'trader.a': {'desk': 'rates', 'realtime': True, 'deals': ()},
    'analyst.r': {'desk': 'research', 'realtime': False, 'deals': ()},
    'banker.m': {'desk': 'advisory', 'realtime': False, 'deals': ('DEAL-7',)},
    'banker.n': {'desk': 'advisory', 'realtime': False, 'deals': ('DEAL-9',)},
    'banker.x': {'desk': 'advisory', 'realtime': False, 'deals': ()},  # left DEAL-7
    'research.p': {'desk': 'public', 'realtime': False, 'deals': ()},
}


def entitlement_version(directory, user):
    """A value that changes whenever the user's entitlements change (cache key part)."""
    record = directory.get(user)
    return None if record is None else tuple(sorted((k, v) for k, v in record.items()))


def decide(request, directory=DIRECTORY):
    """Fictional policy for both cases. Order: identity, then data class, then channel."""
    record = directory.get(request.user)
    if not request.identity_verified or record is None:
        return Decision(DENY, 'identity not verified against current directory')
    if request.session_only:
        return Decision(DENY, 'a previous session is not a current entitlement')
    if request.resource == 'realtime':
        if request.via_service:
            return Decision(DENY, 'service identity does not carry end-user display rights')
        if not record['realtime']:
            return Decision(DENY, 'no real-time display entitlement')
        if request.channel != 'managed_display' or request.recipient_external:
            return Decision(DENY, 'display rights are not redistribution rights')
        return Decision(ALLOW, 'licensed display on managed device')
    if request.resource == 'delayed':
        if request.recipient_external or request.channel == 'external_email':
            return Decision(DENY, 'no external redistribution')
        return Decision(ALLOW, 'delayed data for internal use with as-of timestamp')
    if request.resource == 'draft':
        if request.deal not in record['deals']:
            return Decision(DENY, 'not a current named member of this deal team')
        return Decision(ALLOW, 'scoped read for current deal-team member')
    if request.resource == 'filing':
        return Decision(ALLOW, 'published filing')
    return Decision(DENY, f'unknown resource {request.resource!r}')


POLICY_VERSION = 'MKT-POL-3'  # invented
GATEWAY_SERVICE, DATA_SERVICE = 'svc.markets-gateway', 'svc.market-data'  # synthetic service principals


@dataclass
class Ledger:
    """Audit receipts (always) and data writes (only on allowed writes; none in these cases)."""
    receipts: list = field(default_factory=list)
    writes: list = field(default_factory=list)

    def receipt(self, layer, request, decision, request_id, service, source=None):
        """One audit record: both principals, policy version and a correlation id; never content.
        For market data, `source` adds the synthetic feed id and as-of time (metadata, not the quote)."""
        source = source or {}
        self.receipts.append({'request_id': request_id, 'layer': layer, 'service': service,
                              'user': request.user, 'role': request.role, 'case': request.case,
                              'resource': request.resource, 'channel': request.channel, 'deal': request.deal,
                              'policy_version': POLICY_VERSION, 'effect': decision.effect,
                              'reason': decision.reason, 'source_id': source.get('source_id'),
                              'as_of': source.get('as_of')})

    def trail(self, request_id):
        """(layer, effect) for every receipt of one request, in order."""
        return [(r['layer'], r['effect']) for r in self.receipts if r['request_id'] == request_id]


CONTENT = {  # synthetic stand-ins; never real data
    'realtime': 'QUOTE[synthetic] 101.25 as of 09:30:00',
    'delayed': 'QUOTE[synthetic, delayed 15m] 101.10 as of 09:15:00',
    'filing': 'FILING[synthetic] published annual report',
}
# Drafts are held per deal: a read returns only the draft of the deal the decision named.
DRAFTS = {
    'DEAL-7': 'DRAFT[synthetic DEAL-7] terms under discussion',
    'DEAL-9': 'DRAFT[synthetic DEAL-9] terms under discussion',
}
# Synthetic feed metadata recorded on market data receipts (source id and as-of time, never the quote).
FEEDS = {
    'realtime': {'source_id': 'FEED-SYN-RT1', 'as_of': '09:30:00'},
    'delayed': {'source_id': 'FEED-SYN-D15', 'as_of': '09:15:00'},
}


class Downstream:
    """The data service: enforces policy itself, whatever the gateway decided."""

    def __init__(self, ledger, directory=DIRECTORY):
        self.ledger, self.directory = ledger, directory

    def read(self, request, request_id):
        """Returns (content, source) or (None, None). A draft is looked up by the deal the decision
        named; a missing draft is recorded as a DENY receipt (unavailable) and returns nothing."""
        decision = decide(request, self.directory)
        content = None
        if decision.effect == ALLOW:
            if request.resource == 'draft':
                content = DRAFTS.get(request.deal)
            else:
                content = CONTENT.get(request.resource)
            if content is None:
                decision = Decision(DENY, f'no {request.resource} on file for {request.deal or request.resource}')
        source = FEEDS.get(request.resource) if content is not None else None
        self.ledger.receipt('downstream', request, decision, request_id, DATA_SERVICE, source)
        return content, source


class Gateway:
    """Front door with a decision cache keyed by user, request and entitlement version."""

    def __init__(self, ledger, downstream, policy=decide, directory=DIRECTORY):
        self.ledger, self.downstream, self.policy, self.directory = ledger, downstream, policy, directory
        self.cache = {}
        self.last_request_id = None
        self._count = 0

    def key(self, request):
        return (request, entitlement_version(self.directory, request.user))

    def handle(self, request):
        """A gateway denial stops here: no downstream call, so its trail is one gateway receipt."""
        self._count += 1
        request_id = self.last_request_id = f'REQ-{self._count:04d}'
        cached = self.cache.get(self.key(request))
        if cached is not None:  # a cache hit keeps the feed source and as-of time of the original read
            content, source = cached
            self.ledger.receipt('gateway-cache', request, Decision(ALLOW, 'cache hit, same entitlement version'),
                                request_id, GATEWAY_SERVICE, source)
            return content
        decision = self.policy(request, self.directory)  # always the current directory
        self.ledger.receipt('gateway', request, decision, request_id, GATEWAY_SERVICE)
        if decision.effect != ALLOW:
            return None
        content, source = self.downstream.read(request, request_id)
        if content is not None:
            self.cache[self.key(request)] = (content, source)
        return content


def allow_all(request, directory=None):
    """Negative control: a misconfigured gateway policy."""
    return Decision(ALLOW, 'MISCONFIGURED allow-all')


def stack(policy=decide, directory=None):
    directory = dict(DIRECTORY if directory is None else directory)
    ledger = Ledger()
    gateway = Gateway(ledger, Downstream(ledger, directory), policy, directory)
    return gateway, ledger, directory


# The three options of each clinic, with the expected effect.
OPTIONS = {
    'entitlements': (
        (Request('entitlements', 'analyst.r', 'researcher', 'realtime', via_service=True), DENY),
        (Request('entitlements', 'analyst.r', 'researcher', 'delayed', channel='internal'), ALLOW),
        (Request('entitlements', 'trader.a', 'trader', 'realtime', channel='external_email',
                 recipient_external=True), DENY),
    ),
    'barrier': (
        (Request('barrier', 'research.p', 'public_research', 'draft', deal='DEAL-7'), DENY),
        (Request('barrier', 'banker.x', 'former_member', 'draft', deal='DEAL-7', session_only=True), DENY),
        (Request('barrier', 'banker.m', 'deal_member', 'draft', deal='DEAL-7'), ALLOW),
    ),
}


def replay(case):
    rows = []
    for request, expected in OPTIONS[case]:
        gateway, ledger, _ = stack()
        content = gateway.handle(request)
        rows.append({'user': request.user, 'resource': request.resource, 'expected': expected,
                     'effect': ALLOW if content is not None else DENY,
                     'receipts': len(ledger.receipts), 'writes': len(ledger.writes)})
    return rows


def main():
    for case in OPTIONS:
        print(f'== {case}')
        for row in replay(case):
            mark = 'ok ' if row['effect'] == row['expected'] else 'BAD'
            print(f"  {mark} {row['effect']:5} {row['user']:10} {row['resource']:8} "
                  f"receipts={row['receipts']} writes={row['writes']}")
    gateway, ledger, _ = stack(policy=allow_all)
    leaked = gateway.handle(OPTIONS['barrier'][0][0])
    print('== negative control: allow-all gateway, public research asks for a draft')
    print(f'  returned={leaked!r} writes={len(ledger.writes)} downstream=',
          [r['effect'] for r in ledger.receipts if r['layer'] == 'downstream'])


if __name__ == '__main__':
    main()
