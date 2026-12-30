"""Bindings between the original translated desktop entry and its native owner."""


def needs_welcome(calls, startup):
    """Call the upstream predicate in the main realm with Host-owned facts."""
    flags = ('loggedIn', 'hasApiKey')
    if not all(type(startup.get(name)) is bool for name in flags):
        raise ValueError('Missing desktop authentication state')
    state = calls.object(**{name: calls.core('jsBoolean', startup[name]) for name in flags})
    value = calls.invoke('harness._translated', 'apps/desktop/src/welcome-api.ts',
                         'needsWelcome', state, role='main')
    if calls.core('jsTypeof', value) != 'boolean':
        raise ValueError('Invalid desktop entry decision')
    return calls.core('jsTruthy', value)


def initial_window(backend):
    """Select the first window from an original welcome backend session."""
    from pcc_js.linked import linked_calls
    startup = backend.read()
    with linked_calls() as calls:
        return 'welcome' if needs_welcome(calls, startup) else 'workspace'
