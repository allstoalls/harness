# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_771173f2ab = False
def fn____npm_cache_packages_e149b34141797f1bdf_771173f2ab(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_771173f2ab"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_771173f2ab, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_771173f2ab:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_771173f2ab = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_6990b5af50.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1be4451525 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1be4451525(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1be4451525"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1be4451525, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1be4451525:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1be4451525 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c6fcf2d5a4.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_edf488dcdd = False
def fn____npm_cache_packages_e149b34141797f1bdf_edf488dcdd(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_edf488dcdd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_edf488dcdd, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_edf488dcdd:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_edf488dcdd = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_1ee61f8119.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ca58fdc4e2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ca58fdc4e2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ca58fdc4e2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ca58fdc4e2, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ca58fdc4e2:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ca58fdc4e2 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_76f3c3ab7c.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_91c086f3c1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_91c086f3c1(state, local_t2p_l142_7614050236_0, local_t2p_l143_6d81c35155_1, local_t2p_l144_afba9a0f90_2, local_t2p_l145_0cd52f4c23_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_91c086f3c1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_91c086f3c1, unit_7a76fddd24ed, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_91c086f3c1:
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_0 as unit_7a76fddd24ed
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_91c086f3c1 = True
    with state._heap.frame(state, (local_t2p_l142_7614050236_0, local_t2p_l143_6d81c35155_1, local_t2p_l144_afba9a0f90_2, local_t2p_l145_0cd52f4c23_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l143_6d81c35155_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l145_0cd52f4c23_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l142_7614050236_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l145_0cd52f4c23_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_7a76fddd24ed.fn____npm_cache_packages_e149b34141797f1bdf_68426825a9(state, value_6, value_8, value_10, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_34c74ff07e = False
def fn____npm_cache_packages_e149b34141797f1bdf_34c74ff07e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_34c74ff07e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_34c74ff07e, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_34c74ff07e:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_34c74ff07e = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_34f33eb323.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_75ff2390cd = False
def fn____npm_cache_packages_e149b34141797f1bdf_75ff2390cd(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_75ff2390cd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_75ff2390cd, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_75ff2390cd:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_75ff2390cd = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_2cd0fe8dea.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a584d2f710 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a584d2f710(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a584d2f710"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a584d2f710, unit_0fd696333616, unit_2ebef5f2b51b, unit_5f1acd6a945c, unit_8426754d5d26, unit_9e33e257110f, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a584d2f710:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_7 as unit_2ebef5f2b51b
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_e as unit_8426754d5d26
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_f as unit_9e33e257110f
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a584d2f710 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_2ebef5f2b51b.fn____npm_cache_packages_e149b34141797f1bdf_32e5f79880(state)
                    def clone():
                        return value_3()
                    return _Function(unit_2ebef5f2b51b.fn____npm_cache_packages_e149b34141797f1bdf_32e5f79880, invoke, clone, state._function_code(unit_2ebef5f2b51b.fn____npm_cache_packages_e149b34141797f1bdf_32e5f79880), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return unit_9e33e257110f.fn____npm_cache_packages_e149b34141797f1bdf_aaeed721e2(state)
                    def clone():
                        return value_6()
                    return _Function(unit_9e33e257110f.fn____npm_cache_packages_e149b34141797f1bdf_aaeed721e2, invoke, clone, state._function_code(unit_9e33e257110f.fn____npm_cache_packages_e149b34141797f1bdf_aaeed721e2), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_2, value_5, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return unit_8426754d5d26.fn____npm_cache_packages_e149b34141797f1bdf_a332b65a58(state)
                    def clone():
                        return value_12()
                    return _Function(unit_8426754d5d26.fn____npm_cache_packages_e149b34141797f1bdf_a332b65a58, invoke, clone, state._function_code(unit_8426754d5d26.fn____npm_cache_packages_e149b34141797f1bdf_a332b65a58), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return unit_2ebef5f2b51b.fn____npm_cache_packages_e149b34141797f1bdf_ef83a9ca1d(state)
                    def clone():
                        return value_15()
                    return _Function(unit_2ebef5f2b51b.fn____npm_cache_packages_e149b34141797f1bdf_ef83a9ca1d, invoke, clone, state._function_code(unit_2ebef5f2b51b.fn____npm_cache_packages_e149b34141797f1bdf_ef83a9ca1d), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_11, value_14, value_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6c26c1ca8c = False
def fn____npm_cache_packages_e149b34141797f1bdf_6c26c1ca8c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6c26c1ca8c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6c26c1ca8c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6c26c1ca8c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6c26c1ca8c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("email")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8bc04879f9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8bc04879f9(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8bc04879f9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8bc04879f9, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8bc04879f9:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8bc04879f9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("rfc5322Email")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_98d56786dc = False
def fn____npm_cache_packages_e149b34141797f1bdf_98d56786dc(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_98d56786dc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_98d56786dc, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_98d56786dc:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_98d56786dc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("iban")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e34d6189d0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e34d6189d0(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e34d6189d0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e34d6189d0, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e34d6189d0:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e34d6189d0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("number")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1cb1b54041 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1cb1b54041(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1cb1b54041"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1cb1b54041, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1cb1b54041:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1cb1b54041 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l0_f2d30b3280_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l0_f2d30b3280_1)
                    value_4 = value_3
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_5)
                _stmt_stack[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
