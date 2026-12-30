# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_react._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_react import _values as _storage
from pcc_js.runtime._support import _Context, _default_context
from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_a as unit_4f305b13f833
from pcc_npm_react.units import jsx_runtime_f863ed3915 as unit_54c15ed27d95
from pcc_npm_react.units.cjs import react_jsx_runtime_production_97a428cc02 as unit_9eca2a810969
from pcc_npm_react.units import index_10445c2f51 as unit_c0be01d7a087
from pcc_js.runtime._program import _initialize as initialize_pcc_js
from pcc_node_runtime.runtime._program import _initialize as initialize_pcc_node_runtime
def _initialize_globals(state):
    with state._heap.frame(state, ()) as _roots:
        pass
        value_1 = _roots.keep(None)
        state.global____npm_cache_packages_40d85676dee7ae0556_612a012219 = _Cell(value_1, True)
        state._global_roots.append(state.global____npm_cache_packages_40d85676dee7ae0556_612a012219)
        value_2 = _roots.keep(None)
        state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3 = _Cell(value_2, True)
        state._global_roots.append(state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3)
        value_3 = _roots.keep(None)
        state.global____npm_cache_packages_40d85676dee7ae0556_0b88fa393f = _Cell(value_3, True)
        state._global_roots.append(state.global____npm_cache_packages_40d85676dee7ae0556_0b88fa393f)
        value_4 = _roots.keep(None)
        state.global____npm_cache_packages_40d85676dee7ae0556_51b73e8781 = _Cell(value_4, True)
        state._global_roots.append(state.global____npm_cache_packages_40d85676dee7ae0556_51b73e8781)
        value_5 = _roots.keep(None)
        state.global____npm_cache_packages_40d85676dee7ae0556_2278e13c96 = _Cell(value_5, True)
        state._global_roots.append(state.global____npm_cache_packages_40d85676dee7ae0556_2278e13c96)
        value_6 = _roots.keep(None)
        state.global____npm_cache_packages_40d85676dee7ae0556_69ced0467b = _Cell(value_6, True)
        state._global_roots.append(state.global____npm_cache_packages_40d85676dee7ae0556_69ced0467b)
        value_7 = unit_54c15ed27d95.fn____npm_cache_packages_40d85676dee7ae0556_bcc7f3c54a(state)
        _roots.operands[-1].append(value_7)
        state.global____npm_cache_packages_40d85676dee7ae0556_612a012219.value = value_7
        value_8 = unit_54c15ed27d95.fn____npm_cache_packages_40d85676dee7ae0556_cb83ab060a(state)
        _roots.operands[-1].append(value_8)
        state.global____npm_cache_packages_40d85676dee7ae0556_0b488082c3.value = value_8
        value_9 = unit_c0be01d7a087.fn____npm_cache_packages_40d85676dee7ae0556_51d561ecf5(state)
        _roots.operands[-1].append(value_9)
        state.global____npm_cache_packages_40d85676dee7ae0556_0b88fa393f.value = value_9
        value_10 = unit_c0be01d7a087.fn____npm_cache_packages_40d85676dee7ae0556_1e339d8159(state)
        _roots.operands[-1].append(value_10)
        state.global____npm_cache_packages_40d85676dee7ae0556_51b73e8781.value = value_10
        value_11 = unit_9eca2a810969.fn____npm_cache_packages_40d85676dee7ae0556_6fc3cc0202(state)
        _roots.operands[-1].append(value_11)
        state.global____npm_cache_packages_40d85676dee7ae0556_2278e13c96.value = value_11
        value_12 = unit_4f305b13f833.fn____npm_cache_packages_40d85676dee7ae0556_037955074f(state)
        _roots.operands[-1].append(value_12)
        state.global____npm_cache_packages_40d85676dee7ae0556_69ced0467b.value = value_12

def _initialize(state):
    with state._lock:
        state._require_open()
        if "pcc_npm_react" in state._packages: return
        if "pcc_npm_react" in state._package_errors: raise state._package_errors["pcc_npm_react"]
        initialize_pcc_js(state)
        initialize_pcc_node_runtime(state)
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
