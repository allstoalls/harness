# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_clsx._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_clsx import _values as _storage
from pcc_js.runtime._support import _Context, _default_context
from pcc_npm_clsx.units.dist import clsx_08fd0e77b1 as unit_5802a2340d8b
from pcc_js.runtime._program import _initialize as initialize_pcc_js
from pcc_node_runtime.runtime._program import _initialize as initialize_pcc_node
def _initialize_globals(state):
    with state._heap.frame(state, ()) as _roots:
        pass
        value_1 = _roots.keep(None)
        state.global____tagcompiler_target_npm_catalog_eviden_cc3d3f8f82 = _Cell(value_1, True)
        state._global_roots.append(state.global____tagcompiler_target_npm_catalog_eviden_cc3d3f8f82)
        value_2 = _roots.keep(None)
        state.global____tagcompiler_target_npm_catalog_eviden_4aa34823ae = _Cell(value_2, True)
        state._global_roots.append(state.global____tagcompiler_target_npm_catalog_eviden_4aa34823ae)
        value_3 = _roots.keep(None)
        state.global____tagcompiler_target_npm_catalog_eviden_eca8a0c500 = _Cell(value_3, True)
        state._global_roots.append(state.global____tagcompiler_target_npm_catalog_eviden_eca8a0c500)
        value_4 = unit_5802a2340d8b.fn____tagcompiler_target_npm_catalog_eviden_95e8a754f9(state)
        _roots.operands[-1].append(value_4)
        state.global____tagcompiler_target_npm_catalog_eviden_cc3d3f8f82.value = value_4
        value_5 = unit_5802a2340d8b.fn____tagcompiler_target_npm_catalog_eviden_8bce23d92c(state)
        _roots.operands[-1].append(value_5)
        state.global____tagcompiler_target_npm_catalog_eviden_4aa34823ae.value = value_5
        value_6 = unit_5802a2340d8b.fn____tagcompiler_target_npm_catalog_eviden_9fbc72bde4(state)
        state.global____tagcompiler_target_npm_catalog_eviden_eca8a0c500.value = value_6

def _initialize(state):
    with state._lock:
        state._require_open()
        if "pcc_npm_clsx" in state._packages: return
        if "pcc_npm_clsx" in state._package_errors: raise state._package_errors["pcc_npm_clsx"]
        initialize_pcc_js(state)
        initialize_pcc_node(state)
        try:
            _initialize_globals(state)
        except BaseException as error:
            state._package_errors["pcc_npm_clsx"] = error
            raise
        state._packages.add("pcc_npm_clsx")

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
