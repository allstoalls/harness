# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_react_dom._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_react_dom import _values as _storage
from pcc_js.runtime._support import _Context, _default_context
from pcc_npm_react_dom.units import client_9a27efcd6e as unit_13f76788c06e
from pcc_npm_react_dom.units.cjs.react_dom_production_min_1ee9c7518e.functions import part_6 as unit_195b27400923
from pcc_npm_react_dom.units import index_908de47456 as unit_9da36fc45090
from pcc_js.runtime._program import _initialize as initialize_pcc_js
from pcc_node_runtime.runtime._program import _initialize as initialize_pcc_node
from pcc_npm_react._program import _initialize as initialize_pcc_npm_react
from pcc_npm_scheduler._program import _initialize as initialize_pcc_npm_scheduler
def _initialize_globals(state):
    with state._heap.frame(state, ()) as _roots:
        pass
        value_1 = _roots.keep(None)
        state.global____tagcompiler_target_npm_catalog_eviden_bc65f0667a = _Cell(value_1, True)
        state._global_roots.append(state.global____tagcompiler_target_npm_catalog_eviden_bc65f0667a)
        value_2 = _roots.keep(None)
        state.global____tagcompiler_target_npm_catalog_eviden_a8ebcf09b0 = _Cell(value_2, True)
        state._global_roots.append(state.global____tagcompiler_target_npm_catalog_eviden_a8ebcf09b0)
        value_3 = _roots.keep(None)
        state.global____tagcompiler_target_npm_catalog_eviden_48949e3825 = _Cell(value_3, True)
        state._global_roots.append(state.global____tagcompiler_target_npm_catalog_eviden_48949e3825)
        value_4 = _roots.keep(None)
        state.global____tagcompiler_target_npm_catalog_eviden_8b6bd7ec3c = _Cell(value_4, True)
        state._global_roots.append(state.global____tagcompiler_target_npm_catalog_eviden_8b6bd7ec3c)
        value_5 = _roots.keep(None)
        state.global____tagcompiler_target_npm_catalog_eviden_b9c2b78769 = _Cell(value_5, True)
        state._global_roots.append(state.global____tagcompiler_target_npm_catalog_eviden_b9c2b78769)
        value_6 = unit_13f76788c06e.fn____tagcompiler_target_npm_catalog_eviden_1591f7733c(state)
        _roots.operands[-1].append(value_6)
        state.global____tagcompiler_target_npm_catalog_eviden_bc65f0667a.value = value_6
        value_7 = unit_13f76788c06e.fn____tagcompiler_target_npm_catalog_eviden_51d9ec66ae(state)
        _roots.operands[-1].append(value_7)
        state.global____tagcompiler_target_npm_catalog_eviden_a8ebcf09b0.value = value_7
        value_8 = unit_9da36fc45090.fn____tagcompiler_target_npm_catalog_eviden_628e2c5e2c(state)
        _roots.operands[-1].append(value_8)
        state.global____tagcompiler_target_npm_catalog_eviden_48949e3825.value = value_8
        value_9 = unit_9da36fc45090.fn____tagcompiler_target_npm_catalog_eviden_4ecd53bbdd(state)
        _roots.operands[-1].append(value_9)
        state.global____tagcompiler_target_npm_catalog_eviden_8b6bd7ec3c.value = value_9
        value_10 = unit_195b27400923.fn____tagcompiler_target_npm_catalog_eviden_22b6528e84(state)
        _roots.operands[-1].append(value_10)
        state.global____tagcompiler_target_npm_catalog_eviden_b9c2b78769.value = value_10

def _initialize(state):
    with state._lock:
        state._require_open()
        if "pcc_npm_react_dom" in state._packages: return
        if "pcc_npm_react_dom" in state._package_errors: raise state._package_errors["pcc_npm_react_dom"]
        initialize_pcc_js(state)
        initialize_pcc_node(state)
        initialize_pcc_npm_react(state)
        initialize_pcc_npm_scheduler(state)
        try:
            _initialize_globals(state)
        except BaseException as error:
            state._package_errors["pcc_npm_react_dom"] = error
            raise
        state._packages.add("pcc_npm_react_dom")

class Program:
    def __init__(self, context=None, *, entry_mode=None):
        self.context = _Context(False if entry_mode is None else entry_mode) if context is None else context
        if not isinstance(self.context, _Context): raise TypeError('incompatible execution context')
        if entry_mode is not None and self.context._entry_mode != entry_mode: raise ValueError('context entry role differs')
        with self.context._lock:
            _initialize(self.context)

    def close(self):
        self.context.close()

    def __enter__(self):
        self.context._require_open()
        return self

    def __exit__(self, *ignored):
        self.close()

    def call(self, name, *args):
        state = self.context
        with state._lock:
            state._require_open()
            raise KeyError(name)

    def run(self):
        return None
