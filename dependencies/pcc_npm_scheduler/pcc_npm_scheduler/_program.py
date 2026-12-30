# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_scheduler._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_scheduler import _values as _storage
from pcc_js.runtime._support import _Context, _default_context
from pcc_npm_scheduler.units.cjs import scheduler_production_2e709c0aca as unit_8baf62ccd05b
from pcc_npm_scheduler.units import index_aab6fc176b as unit_cbdf01c61677
from pcc_js.runtime._program import _initialize as initialize_pcc_js
from pcc_node_runtime.runtime._program import _initialize as initialize_pcc_node_runtime
def _initialize_globals(state):
    with state._heap.frame(state, ()) as _roots:
        pass
        value_1 = _roots.keep(None)
        state.global____npm_cache_packages_8eea2b7c2988908c3c_017cb66a92 = _Cell(value_1, True)
        state._global_roots.append(state.global____npm_cache_packages_8eea2b7c2988908c3c_017cb66a92)
        value_2 = _roots.keep(None)
        state.global____npm_cache_packages_8eea2b7c2988908c3c_dbfb6b3aa5 = _Cell(value_2, True)
        state._global_roots.append(state.global____npm_cache_packages_8eea2b7c2988908c3c_dbfb6b3aa5)
        value_3 = unit_cbdf01c61677.fn____npm_cache_packages_8eea2b7c2988908c3c_14a2c620ec(state)
        _roots.operands[-1].append(value_3)
        state.global____npm_cache_packages_8eea2b7c2988908c3c_017cb66a92.value = value_3
        value_4 = unit_8baf62ccd05b.fn____npm_cache_packages_8eea2b7c2988908c3c_c0847c2958(state)
        _roots.operands[-1].append(value_4)
        state.global____npm_cache_packages_8eea2b7c2988908c3c_dbfb6b3aa5.value = value_4

def _initialize(state):
    with state._lock:
        state._require_open()
        if "pcc_npm_scheduler" in state._packages: return
        if "pcc_npm_scheduler" in state._package_errors: raise state._package_errors["pcc_npm_scheduler"]
        initialize_pcc_js(state)
        initialize_pcc_node_runtime(state)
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
