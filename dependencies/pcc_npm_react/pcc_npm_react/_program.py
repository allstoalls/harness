# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_react._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_react import _values as _storage
from pcc_js.runtime._support import _Context, _default_context
from pcc_npm_react.units import jsx_runtime_1d47d8bc14 as unit_054bbff41b18
from pcc_npm_react.units.cjs import react_jsx_runtime_production_min_9188cfff0f as unit_08fec52e17d6
from pcc_npm_react.units import index_20291878a4 as unit_4a03cfac8309
from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_c as unit_b937c6a42e19
from pcc_js.runtime._program import _initialize as initialize_pcc_js
from pcc_node_runtime.runtime._program import _initialize as initialize_pcc_node
def _initialize_globals(state):
    with state._heap.frame(state, ()) as _roots:
        pass
        value_1 = _roots.keep(None)
        state.global____tagcompiler_target_npm_catalog_eviden_7e7370417d = _Cell(value_1, True)
        state._global_roots.append(state.global____tagcompiler_target_npm_catalog_eviden_7e7370417d)
        value_2 = _roots.keep(None)
        state.global____tagcompiler_target_npm_catalog_eviden_1e2880fe9a = _Cell(value_2, True)
        state._global_roots.append(state.global____tagcompiler_target_npm_catalog_eviden_1e2880fe9a)
        value_3 = _roots.keep(None)
        state.global____tagcompiler_target_npm_catalog_eviden_bb1e2abc31 = _Cell(value_3, True)
        state._global_roots.append(state.global____tagcompiler_target_npm_catalog_eviden_bb1e2abc31)
        value_4 = _roots.keep(None)
        state.global____tagcompiler_target_npm_catalog_eviden_dbfd15c1bd = _Cell(value_4, True)
        state._global_roots.append(state.global____tagcompiler_target_npm_catalog_eviden_dbfd15c1bd)
        value_5 = _roots.keep(None)
        state.global____tagcompiler_target_npm_catalog_eviden_a57e997369 = _Cell(value_5, True)
        state._global_roots.append(state.global____tagcompiler_target_npm_catalog_eviden_a57e997369)
        value_6 = _roots.keep(None)
        state.global____tagcompiler_target_npm_catalog_eviden_dd9d5cd82a = _Cell(value_6, True)
        state._global_roots.append(state.global____tagcompiler_target_npm_catalog_eviden_dd9d5cd82a)
        value_7 = unit_054bbff41b18.fn____tagcompiler_target_npm_catalog_eviden_d7e4e3ac2d(state)
        _roots.operands[-1].append(value_7)
        state.global____tagcompiler_target_npm_catalog_eviden_7e7370417d.value = value_7
        value_8 = unit_054bbff41b18.fn____tagcompiler_target_npm_catalog_eviden_c1292c23c3(state)
        _roots.operands[-1].append(value_8)
        state.global____tagcompiler_target_npm_catalog_eviden_1e2880fe9a.value = value_8
        value_9 = unit_4a03cfac8309.fn____tagcompiler_target_npm_catalog_eviden_0174823eb8(state)
        _roots.operands[-1].append(value_9)
        state.global____tagcompiler_target_npm_catalog_eviden_bb1e2abc31.value = value_9
        value_10 = unit_4a03cfac8309.fn____tagcompiler_target_npm_catalog_eviden_4ce3e30442(state)
        _roots.operands[-1].append(value_10)
        state.global____tagcompiler_target_npm_catalog_eviden_dbfd15c1bd.value = value_10
        value_11 = unit_08fec52e17d6.fn____tagcompiler_target_npm_catalog_eviden_53aec9993b(state)
        _roots.operands[-1].append(value_11)
        state.global____tagcompiler_target_npm_catalog_eviden_a57e997369.value = value_11
        value_12 = unit_b937c6a42e19.fn____tagcompiler_target_npm_catalog_eviden_1e6c8f6c41(state)
        _roots.operands[-1].append(value_12)
        state.global____tagcompiler_target_npm_catalog_eviden_dd9d5cd82a.value = value_12

def _initialize(state):
    with state._lock:
        state._require_open()
        if "pcc_npm_react" in state._packages: return
        if "pcc_npm_react" in state._package_errors: raise state._package_errors["pcc_npm_react"]
        initialize_pcc_js(state)
        initialize_pcc_node(state)
        try:
            _initialize_globals(state)
        except BaseException as error:
            state._package_errors["pcc_npm_react"] = error
            raise
        state._packages.add("pcc_npm_react")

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
