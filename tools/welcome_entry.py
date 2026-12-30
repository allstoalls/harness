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


# These methods have active parent services. Account login requires a
# separate account watcher and browser integration.
PARENT_METHODS = ('analytics', 'analyticsEnabled', 'takeNotice', 'saveApiKey', 'skip')


def original_operations(js, backend, enter, argv):
    """Supply the live service references captured at the upstream window call."""
    undefined = js.core('jsUndefined')

    def save(value):
        if js.core('jsTypeof', value) != 'string':
            raise TypeError('Expected a string for the welcome backend')
        ok = backend.save(js.core('jsToString', value))
        return js.object(ok=js.core('jsBoolean', ok is True))

    def enter_workspace(*_):
        enter()
        return undefined

    client = undefined if backend is None else js.object(save=js.callback('save', 1, save))
    process = js.object(argv=js.array(js.core('jsString', item) for item in argv))
    return js.invoke('harness._translated', 'bindings/window.ts', 'originalWindowOperations',
                     client, js.object(host=client), js.callback('enterWorkspace', 0, enter_workspace),
                     undefined, undefined, undefined, undefined, process, role='main')


def render(backend, enter, argv):
    """Run the generated desktop renderer with its original preload and handlers."""
    from pcc_electron.services import document_services
    from harness._translated import Program

    with document_services(PARENT_METHODS, lambda js: original_operations(js, backend, enter, argv)) as state:
        return Program(state).run()
