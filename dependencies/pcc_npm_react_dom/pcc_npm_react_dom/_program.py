# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_react_dom._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_react_dom import _values as _storage
from pcc_js.runtime._support import _Context, _default_context
from pcc_npm_react_dom.units.cjs.react_dom_client_production_827595aaad.functions import part_a as unit_1dc358f7758d
from pcc_npm_react_dom.units import index_2930bff7b6 as unit_327198920797
from pcc_npm_react_dom.units import client_1be154f6fc as unit_5bb63d128905
from pcc_npm_react_dom.units.cjs import react_dom_production_870b62b2d7 as unit_6390e9711be8
from pcc_js.runtime._program import _initialize as initialize_pcc_js
from pcc_node_runtime.runtime._program import _initialize as initialize_pcc_node_runtime
from pcc_npm_react._program import _initialize as initialize_pcc_npm_react
from pcc_npm_scheduler._program import _initialize as initialize_pcc_npm_scheduler
def _initialize_globals(state):
    with state._heap.frame(state, ()) as _roots:
        pass
        value_1 = _roots.keep(None)
        state.global____npm_cache_packages_6346c0473e77961102_afea125fdf = _Cell(value_1, True)
        state._global_roots.append(state.global____npm_cache_packages_6346c0473e77961102_afea125fdf)
        value_2 = _roots.keep(None)
        state.global____npm_cache_packages_6346c0473e77961102_d4d08e3289 = _Cell(value_2, True)
        state._global_roots.append(state.global____npm_cache_packages_6346c0473e77961102_d4d08e3289)
        value_3 = _roots.keep(None)
        state.global____npm_cache_packages_6346c0473e77961102_602dec933b = _Cell(value_3, True)
        state._global_roots.append(state.global____npm_cache_packages_6346c0473e77961102_602dec933b)
        value_4 = _roots.keep(None)
        state.global____npm_cache_packages_6346c0473e77961102_a8319d08c5 = _Cell(value_4, True)
        state._global_roots.append(state.global____npm_cache_packages_6346c0473e77961102_a8319d08c5)
        value_5 = _roots.keep(None)
        state.global____npm_cache_packages_6346c0473e77961102_7a54a2384b = _Cell(value_5, True)
        state._global_roots.append(state.global____npm_cache_packages_6346c0473e77961102_7a54a2384b)
        value_6 = _roots.keep(None)
        state.global____npm_cache_packages_6346c0473e77961102_f8fd03ae40 = _Cell(value_6, True)
        state._global_roots.append(state.global____npm_cache_packages_6346c0473e77961102_f8fd03ae40)
        value_7 = unit_5bb63d128905.fn____npm_cache_packages_6346c0473e77961102_37bd499c6e(state)
        _roots.operands[-1].append(value_7)
        state.global____npm_cache_packages_6346c0473e77961102_afea125fdf.value = value_7
        value_8 = unit_5bb63d128905.fn____npm_cache_packages_6346c0473e77961102_9f9f35edaa(state)
        _roots.operands[-1].append(value_8)
        state.global____npm_cache_packages_6346c0473e77961102_d4d08e3289.value = value_8
        value_9 = unit_327198920797.fn____npm_cache_packages_6346c0473e77961102_739c630637(state)
        _roots.operands[-1].append(value_9)
        state.global____npm_cache_packages_6346c0473e77961102_602dec933b.value = value_9
        value_10 = unit_327198920797.fn____npm_cache_packages_6346c0473e77961102_f8fd463571(state)
        _roots.operands[-1].append(value_10)
        state.global____npm_cache_packages_6346c0473e77961102_a8319d08c5.value = value_10
        value_11 = unit_1dc358f7758d.fn____npm_cache_packages_6346c0473e77961102_59638c6dbc(state)
        _roots.operands[-1].append(value_11)
        state.global____npm_cache_packages_6346c0473e77961102_7a54a2384b.value = value_11
        value_12 = unit_6390e9711be8.fn____npm_cache_packages_6346c0473e77961102_9de5f19ce5(state)
        _roots.operands[-1].append(value_12)
        state.global____npm_cache_packages_6346c0473e77961102_f8fd03ae40.value = value_12

def _initialize(state):
    with state._lock:
        state._require_open()
        if "pcc_npm_react_dom" in state._packages: return
        if "pcc_npm_react_dom" in state._package_errors: raise state._package_errors["pcc_npm_react_dom"]
        initialize_pcc_js(state)
        initialize_pcc_node_runtime(state)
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
