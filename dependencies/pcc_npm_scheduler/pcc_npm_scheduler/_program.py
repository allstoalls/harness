# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_scheduler._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_scheduler import _values as _storage
from pcc_js.runtime._support import _Context, _default_context
from pcc_npm_scheduler.units.cjs import scheduler_production_min_34323e0960 as unit_d7d74690eefc
from pcc_npm_scheduler.units import index_646799c733 as unit_ff006f3c205c
from pcc_js.runtime._program import _initialize as initialize_pcc_js
from pcc_node_runtime.runtime._program import _initialize as initialize_pcc_node
def _initialize_globals(state):
    with state._heap.frame(state, ()) as _roots:
        pass
        value_1 = _roots.keep(None)
        state.global____tagcompiler_target_npm_catalog_eviden_bd9b3f0889 = _Cell(value_1, True)
        state._global_roots.append(state.global____tagcompiler_target_npm_catalog_eviden_bd9b3f0889)
        value_2 = _roots.keep(None)
        state.global____tagcompiler_target_npm_catalog_eviden_cbc7fbb80d = _Cell(value_2, True)
        state._global_roots.append(state.global____tagcompiler_target_npm_catalog_eviden_cbc7fbb80d)
        value_3 = unit_ff006f3c205c.fn____tagcompiler_target_npm_catalog_eviden_2e432f5c46(state)
        _roots.operands[-1].append(value_3)
        state.global____tagcompiler_target_npm_catalog_eviden_bd9b3f0889.value = value_3
        value_4 = unit_d7d74690eefc.fn____tagcompiler_target_npm_catalog_eviden_7b957c0232(state)
        _roots.operands[-1].append(value_4)
        state.global____tagcompiler_target_npm_catalog_eviden_cbc7fbb80d.value = value_4

def _initialize(state):
    with state._lock:
        state._require_open()
        if "pcc_npm_scheduler" in state._packages: return
        if "pcc_npm_scheduler" in state._package_errors: raise state._package_errors["pcc_npm_scheduler"]
        initialize_pcc_js(state)
        initialize_pcc_node(state)
        try:
            _initialize_globals(state)
        except BaseException as error:
            state._package_errors["pcc_npm_scheduler"] = error
            raise
        state._packages.add("pcc_npm_scheduler")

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
