# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_72eae002a3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_72eae002a3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_72eae002a3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_72eae002a3, unit_0d95b9352a6d, unit_30358faf9bf1, unit_5f1acd6a945c, unit_662d43ae8737, unit_8b34cb6ffd73
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_72eae002a3:
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_2 as unit_0d95b9352a6d
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_0 as unit_30358faf9bf1
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_5 as unit_662d43ae8737
        from pcc_npm_zod.units.v4.core import memoizer_1af7200af7 as unit_8b34cb6ffd73
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_72eae002a3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodCyclicError")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global____npm_cache_packages_e149b34141797f1bdf_3ee6bd47ec.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("$ZodCyclicError_48")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return unit_0d95b9352a6d.fn____npm_cache_packages_e149b34141797f1bdf_6bcccf9efb(state)
                    def clone():
                        return value_5()
                    return _Function(unit_0d95b9352a6d.fn____npm_cache_packages_e149b34141797f1bdf_6bcccf9efb, invoke, clone, state._function_code(unit_0d95b9352a6d.fn____npm_cache_packages_e149b34141797f1bdf_6bcccf9efb), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("isRecursiveSchema")
                _stmt_stack[-1].append(value_10)
                value_11 = state.global____npm_cache_packages_e149b34141797f1bdf_3ee6bd47ec.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("isRecursiveSchema_6434")
                _stmt_stack[-1].append(value_13)
                def value_14():
                    def invoke():
                        return unit_30358faf9bf1.fn____npm_cache_packages_e149b34141797f1bdf_70e79ea8ae(state)
                    def clone():
                        return value_14()
                    return _Function(unit_30358faf9bf1.fn____npm_cache_packages_e149b34141797f1bdf_70e79ea8ae, invoke, clone, state._function_code(unit_30358faf9bf1.fn____npm_cache_packages_e149b34141797f1bdf_70e79ea8ae), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_10, value_12, value_13, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("memoizer")
                _stmt_stack[-1].append(value_19)
                value_20 = state.global____npm_cache_packages_e149b34141797f1bdf_3ee6bd47ec.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("memoizer_12241")
                _stmt_stack[-1].append(value_22)
                def value_23():
                    def invoke():
                        return unit_662d43ae8737.fn____npm_cache_packages_e149b34141797f1bdf_d3b04aa5f0(state)
                    def clone():
                        return value_23()
                    return _Function(unit_662d43ae8737.fn____npm_cache_packages_e149b34141797f1bdf_d3b04aa5f0, invoke, clone, state._function_code(unit_662d43ae8737.fn____npm_cache_packages_e149b34141797f1bdf_d3b04aa5f0), (state, ))
                value_24 = _roots.keep(value_23())
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_19, value_21, value_22, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("isBackEdge")
                _stmt_stack[-1].append(value_28)
                value_29 = state.global____npm_cache_packages_e149b34141797f1bdf_3ee6bd47ec.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("isBackEdge_12369")
                _stmt_stack[-1].append(value_31)
                def value_32():
                    def invoke():
                        return unit_662d43ae8737.fn____npm_cache_packages_e149b34141797f1bdf_a00d832a09(state)
                    def clone():
                        return value_32()
                    return _Function(unit_662d43ae8737.fn____npm_cache_packages_e149b34141797f1bdf_a00d832a09, invoke, clone, state._function_code(unit_662d43ae8737.fn____npm_cache_packages_e149b34141797f1bdf_a00d832a09), (state, ))
                value_33 = _roots.keep(value_32())
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_28, value_30, value_31, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _roots.keep(_Vector([value_9, value_18, value_27, value_36], 4))
                local_t2p_l161_56399994a4_37 = _roots.bind(_Cell(value_37))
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
            try:
                value_39 = local_t2p_l161_56399994a4_37
                _roots.operands[0].append(value_39)
                return value_39
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e2a69deb56 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e2a69deb56(state, local_t2p_l246_0cb76d6b74_0, local_t2p_l247_8ba40fafca_1, local_t2p_l248_babe08786a_2, local_t2p_l249_fdaedc4341_3, local_t2p_l250_56655f14ae_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e2a69deb56"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2a69deb56, unit_232313f05355, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2a69deb56:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2a69deb56 = True
    with state._heap.frame(state, (local_t2p_l246_0cb76d6b74_0, local_t2p_l247_8ba40fafca_1, local_t2p_l248_babe08786a_2, local_t2p_l249_fdaedc4341_3, local_t2p_l250_56655f14ae_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l250_56655f14ae_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l246_0cb76d6b74_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("Gt")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_7, value_11, value_12)
                value_14 = value_13
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_16)
                if value_17:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                try:
                                    value_18 = local_t2p_l250_56655f14ae_4.get()
                                    local_t2p_l251_ee109d0e5e_18 = value_18
                                    _roots.scopes[-1].append(local_t2p_l251_ee109d0e5e_18)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_20 = local_t2p_l246_0cb76d6b74_0.get()
                                    _stmt_stack[-1].append(value_20)
                                    value_21 = _Cell(value_20)
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = local_t2p_l251_ee109d0e5e_18
                                    value_23 = _Cell(value_22)
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_21, value_23)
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
                                value_25 = local_t2p_l251_ee109d0e5e_18
                                value_26 = value_25
                            value_27 = _roots.keep(value_26)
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
                else:
                    pass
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
            try:
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_28)
                return value_28
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_773dc35768 = False
def fn____npm_cache_packages_e149b34141797f1bdf_773dc35768(state, local_t2p_l336_38fbb941ca_0, local_t2p_l337_e2a8cb9c5b_1, local_t2p_l338_73e917c1d2_2, local_t2p_l339_697156627f_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_773dc35768"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_773dc35768, unit_9be7310ff9d5, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_773dc35768:
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_c as unit_9be7310ff9d5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_773dc35768 = True
    with state._heap.frame(state, (local_t2p_l336_38fbb941ca_0, local_t2p_l337_e2a8cb9c5b_1, local_t2p_l338_73e917c1d2_2, local_t2p_l339_697156627f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l339_697156627f_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l336_38fbb941ca_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l337_e2a8cb9c5b_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l338_73e917c1d2_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l339_697156627f_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_9be7310ff9d5.fn____npm_cache_packages_e149b34141797f1bdf_21ea0864d9(state, value_6, value_8, value_10, value_12, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d34a614abc = False
def fn____npm_cache_packages_e149b34141797f1bdf_d34a614abc(state, local_t2p_l366_a68c10f84e_0, local_t2p_l367_14d9630820_1, local_t2p_l368_362cc58a57_2, local_t2p_l369_94f30f14f9_3, local_t2p_l370_2b87c65c33_4, local_t2p_l371_6ecd3c440e_5, local_t2p_l372_e9c71ca793_6, local_t2p_l373_fd1ef3ff75_7, local_t2p_l374_9ec5c4477e_8, local_t2p_l375_d66d67585e_9, local_t2p_l376_fb16f85676_10, local_t2p_l377_3c3776ac74_11):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d34a614abc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d34a614abc, unit_0901f13d1704, unit_232313f05355, unit_2b68c174cbd6, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5ab74dba4ee6, unit_7b3fe7ddb961, unit_8b34cb6ffd73, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cad46ea5357d, unit_d79bc5f7d0bd, unit_dc97b9edc751, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d34a614abc:
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_b as unit_0901f13d1704
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_7 as unit_2b68c174cbd6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_1 as unit_5ab74dba4ee6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core import memoizer_1af7200af7 as unit_8b34cb6ffd73
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_d as unit_cad46ea5357d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_3 as unit_dc97b9edc751
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d34a614abc = True
    with state._heap.frame(state, (local_t2p_l366_a68c10f84e_0, local_t2p_l367_14d9630820_1, local_t2p_l368_362cc58a57_2, local_t2p_l369_94f30f14f9_3, local_t2p_l370_2b87c65c33_4, local_t2p_l371_6ecd3c440e_5, local_t2p_l372_e9c71ca793_6, local_t2p_l373_fd1ef3ff75_7, local_t2p_l374_9ec5c4477e_8, local_t2p_l375_d66d67585e_9, local_t2p_l376_fb16f85676_10, local_t2p_l377_3c3776ac74_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = _Cell("input")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l378_4cbf8bf8ea_15 = value_15
                _roots.scopes[-1].append(local_t2p_l378_4cbf8bf8ea_15)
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
                value_17 = _Cell("state")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l379_bc5cb47596_19 = _roots.bind(_Cell(value_19))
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
                value_21 = _Cell("bucket")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(True)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l380_2a14d53fa9_23 = value_23
                _roots.scopes[-1].append(local_t2p_l380_2a14d53fa9_23)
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
                value_25 = _Cell("hit")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(False)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                local_t2p_l381_1f63369ed3_27 = _roots.bind(_Cell(value_27))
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
                value_29 = _Cell("depth")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(False)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                local_t2p_l382_eec980ca0d_31 = value_31
                _roots.scopes[-1].append(local_t2p_l382_eec980ca0d_31)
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
                value_33 = _Cell("result")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(False)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                local_t2p_l383_c3ad26a57c_35 = _roots.bind(_Cell(value_35))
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
                value_37 = _Cell("entry")
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(False)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_37, value_38)
                _stmt_stack[-1].append(value_39)
                local_t2p_l384_0b8bfe78f7_39 = value_39
                _roots.scopes[-1].append(local_t2p_l384_0b8bfe78f7_39)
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
            with _roots.heap.statement_context:
                value_41 = local_t2p_l367_14d9630820_1.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell("undefined")
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(True)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_45, value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_44, value_48)
                value_50 = value_49
                value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_50,))
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_52)
                if value_53:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_54 = _Cell("walked")
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(False)
                            _stmt_stack[-1].append(value_55)
                            value_56 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_54, value_55)
                            _stmt_stack[-1].append(value_56)
                            local_t2p_l385_56d5c46ce1_56 = value_56
                            _roots.scopes[-1].append(local_t2p_l385_56d5c46ce1_56)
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
                            value_58 = local_t2p_l385_56d5c46ce1_56
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_memoizer_js:996")
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell("isRecursive")
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(3.0)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell("function isRecursive(inst, stack, resolve) {\n    const cached = recursive.get(inst);\n    if (cached !== undefined)\n        return cached ? PROVEN : NONE;\n    // Relative to the walk in progress, so not cached.\n    if (stack.has(inst))\n        return PROVEN;\n    stack.add(inst);\n    let result = NONE;\n    const check = (child) => {\n        if (result !== PROVEN && child?._zod) {\n            const answer = isRecursive(child, stack, resolve);\n            if (answer > result)\n                result = answer;\n        }\n    };\n    // `Reflect.ownKeys` rather than `Object.keys`, so a cycle through a declared symbol key is still seen\n    const shape = (sh, spread) => {\n        let answer = NONE;\n        for (const key of Reflect.ownKeys(sh)) {\n            const desc = Object.getOwnPropertyDescriptor(sh, key);\n            // an object resolves its shape by spread, so a key it does not enumerate is never parsed; `z.properties` reads every own key and so keeps them all\n            if (spread && !desc.enumerable)\n                continue;\n            // resolving runs user code, and a factory mints a fresh subtree per read, so an edge the walk can't follow counts as a cycle\n            const child = desc.get ? ASSUMED : desc.value?._zod ? isRecursive(desc.value, stack, resolve) : NONE;\n            if (child > answer)\n                answer = child;\n        }\n        return answer;\n    };\n    const merge = (answer) => {\n        if (answer > result)\n            result = answer;\n    };\n    const def = inst._zod.def;\n    const kind = def.type;\n    switch (kind) {\n        case \"object\": {\n            const raw = util.rawShape(def);\n            // a def with no raw shape answers `shape` from an accessor of its own, and running that can mint a whole fresh subtree\n            merge(raw ? shape(raw, true) : ASSUMED);\n            check(def.catchall);\n            break;\n        }\n        case \"array\":\n            check(def.element);\n            break;\n        case \"tuple\":\n            for (const el of def.items)\n                check(el);\n            check(def.rest);\n            break;\n        case \"record\":\n        case \"map\":\n            check(def.keyType);\n            check(def.valueType);\n            break;\n        case \"set\":\n            check(def.valueType);\n            break;\n        case \"union\":\n            for (const el of def.options)\n                check(el);\n            break;\n        case \"intersection\":\n            check(def.left);\n            check(def.right);\n            break;\n        case \"optional\":\n        case \"nullable\":\n        case \"default\":\n        case \"prefault\":\n        case \"catch\":\n        case \"readonly\":\n        case \"nonoptional\":\n        case \"promise\":\n        case \"success\":\n            check(def.innerType);\n            break;\n        case \"pipe\":\n            check(def.in);\n            check(def.out);\n            break;\n        case \"function\":\n            check(def.input);\n            check(def.output);\n            break;\n        // `$ZodLazy` caches its inner on the def, so a resolved edge is followed exactly\n        case \"lazy\": {\n            const inner = def._cachedInner ?? (resolve ? inst._zod.innerType : undefined);\n            // walked with resolution off: one hop sees past the deferral, and a lazy that yields only another unresolved lazy is generative, so it stops there\n            merge(inner ? isRecursive(inner, stack, false) : ASSUMED);\n            break;\n        }\n        // a leaf by choice: `parts` are regex fragments, not data positions\n        case \"template_literal\":\n        // leaves\n        case \"string\":\n        case \"number\":\n        case \"int\":\n        case \"boolean\":\n        case \"bigint\":\n        case \"symbol\":\n        case \"undefined\":\n        case \"null\":\n        case \"void\":\n        case \"never\":\n        case \"any\":\n        case \"unknown\":\n        case \"date\":\n        case \"nan\":\n        case \"enum\":\n        case \"literal\":\n        case \"file\":\n        case \"transform\":\n        case \"custom\":\n            break;\n        default: {\n            // a new built-in kind becomes a compile error here\n            kind;\n            // a user-defined kind can still hold children, and only its author knows where, so fall back to scanning the def — skipping accessors, since reading one can run user code\n            for (const key in def) {\n                const desc = Object.getOwnPropertyDescriptor(def, key);\n                if (!desc || desc.get)\n                    continue;\n                const value = desc.value;\n                if (!value || typeof value !== \"object\")\n                    continue;\n                if (value._zod)\n                    check(value);\n                else if (Array.isArray(value))\n                    for (const el of value)\n                        check(el);\n            }\n        }\n    }\n    stack.delete(inst);\n    return settle(inst, result);\n}")
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell(True)
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(True)
                            _stmt_stack[-1].append(value_65)
                            def value_66():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_f463f8a4a7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_66()
                                return _Function(unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_f463f8a4a7, invoke, clone, state._function_code(unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_f463f8a4a7), (state, ))
                            value_67 = _roots.keep(value_66())
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_60, value_61, value_62, value_63, value_64, value_65, value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_73 = local_t2p_l366_a68c10f84e_0.get()
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell("Set")
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell(True)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_75, value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell(value_77)
                                    _stmt_stack[-1].append(value_78)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_79 = _Vector([], 0)
                                            local_t2p_l386_24bcf44e94_79 = _roots.bind(_Cell(value_79))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_81 = _roots.keep(local_t2p_l386_24bcf44e94_79)
                                        value_82 = value_81
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_78, value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = False
                                    value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_86,))
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = _roots.keep(_Vector([value_74, value_85, value_88], 3))
                                    local_t2p_l387_4172b1a838_89 = _roots.bind(_Cell(value_89))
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
                                value_91 = _roots.keep(local_t2p_l387_4172b1a838_89)
                                value_92 = value_91
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = _Cell("isRecursive")
                            _stmt_stack[-1].append(value_94)
                            value_95 = _Cell(True)
                            _stmt_stack[-1].append(value_95)
                            value_96 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_70, value_72, value_93, value_94, value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = _Cell(value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_59, value_97)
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
                        with _roots.heap.statement_context:
                            value_99 = local_t2p_l385_56d5c46ce1_56
                            value_100 = _Cell(value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = state.global____npm_cache_packages_e149b34141797f1bdf_39a64324ee.get()
                            _stmt_stack[-1].append(value_103)
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = _Cell("NONE")
                            _stmt_stack[-1].append(value_105)
                            value_106 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_104, value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = _Cell(value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_102, value_107)
                            value_109 = value_108
                            value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_109,))
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_111)
                            if value_112:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_113 = local_t2p_l366_a68c10f84e_0.get()
                                            _stmt_stack[-1].append(value_113)
                                            value_114 = _Cell(value_113)
                                            _stmt_stack[-1].append(value_114)
                                            value_115 = _Cell("_zod")
                                            _stmt_stack[-1].append(value_115)
                                            value_116 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_114, value_115)
                                            _stmt_stack[-1].append(value_116)
                                            local_t2p_l388_6f31287587_116 = _roots.bind(_Cell(value_116))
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
                                        try:
                                            value_118 = "parse"
                                            value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_118,))
                                            local_t2p_l389_3da7494dc8_119 = _roots.bind(_Cell(value_119))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_121():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_122 = local_t2p_l371_6ecd3c440e_5.get()
                                                    _stmt_stack[-1].append(value_122)
                                                    value_123 = _Cell(value_122)
                                                    _stmt_stack[-1].append(value_123)
                                                    value_124 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_123)
                                                    _stmt_stack[-1].append(value_124)
                                                    local_t2p_l390_a7b6cdc305_124 = value_124
                                                    _roots.scopes[-1].append(local_t2p_l390_a7b6cdc305_124)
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
                                                    value_126 = local_t2p_l388_6f31287587_116.get()
                                                    _stmt_stack[-1].append(value_126)
                                                    value_127 = _Cell(value_126)
                                                    _stmt_stack[-1].append(value_127)
                                                    value_128 = local_t2p_l389_3da7494dc8_119.get()
                                                    _stmt_stack[-1].append(value_128)
                                                    value_129 = _Cell(value_128)
                                                    _stmt_stack[-1].append(value_129)
                                                    value_130 = local_t2p_l390_a7b6cdc305_124
                                                    value_131 = _Cell(value_130)
                                                    _stmt_stack[-1].append(value_131)
                                                    value_132 = _Cell(True)
                                                    _stmt_stack[-1].append(value_132)
                                                    value_133 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_127, value_129, value_131, value_132)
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
                                                value_134 = local_t2p_l390_a7b6cdc305_124
                                                value_135 = value_134
                                            return value_135
                                        value_136 = _roots.keep(value_121())
                                        value_137 = value_136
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
                                with _roots.heap.statement_context:
                                    value_138 = local_t2p_l366_a68c10f84e_0.get()
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = _Cell(value_138)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = _Cell("_zod")
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_139, value_140)
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = _Cell(value_141)
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = _Cell("run")
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_142, value_143)
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = _Cell(value_144)
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = local_t2p_l372_e9c71ca793_6.get()
                                    _stmt_stack[-1].append(value_146)
                                    value_147 = _Cell(value_146)
                                    _stmt_stack[-1].append(value_147)
                                    value_148 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_147)
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = _Cell(value_148)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_145, value_149)
                                    value_151 = value_150
                                    value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_151,))
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = _Cell(value_152)
                                    _stmt_stack[-1].append(value_153)
                                    value_154 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_153)
                                    if value_154:
                                        def value_155():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_156 = local_t2p_l366_a68c10f84e_0.get()
                                                        _stmt_stack[-1].append(value_156)
                                                        value_157 = _Cell(value_156)
                                                        _stmt_stack[-1].append(value_157)
                                                        value_158 = _Cell("_zod")
                                                        _stmt_stack[-1].append(value_158)
                                                        value_159 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_157, value_158)
                                                        _stmt_stack[-1].append(value_159)
                                                        local_t2p_l391_0a6d4143c5_159 = value_159
                                                        _roots.scopes[-1].append(local_t2p_l391_0a6d4143c5_159)
                                                    try:
                                                        value_161 = "run"
                                                        value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_161,))
                                                        local_t2p_l392_0156687b58_162 = value_162
                                                        _roots.scopes[-1].append(local_t2p_l392_0156687b58_162)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_164 = local_t2p_l371_6ecd3c440e_5.get()
                                                            _stmt_stack[-1].append(value_164)
                                                            value_165 = _Cell(value_164)
                                                            _stmt_stack[-1].append(value_165)
                                                            value_166 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_165)
                                                            _stmt_stack[-1].append(value_166)
                                                            local_t2p_l393_684f42a4bb_166 = value_166
                                                            _roots.scopes[-1].append(local_t2p_l393_684f42a4bb_166)
                                                        with _roots.heap.statement_context:
                                                            value_168 = local_t2p_l391_0a6d4143c5_159
                                                            value_169 = _Cell(value_168)
                                                            _stmt_stack[-1].append(value_169)
                                                            value_170 = local_t2p_l392_0156687b58_162
                                                            value_171 = _Cell(value_170)
                                                            _stmt_stack[-1].append(value_171)
                                                            value_172 = local_t2p_l393_684f42a4bb_166
                                                            value_173 = _Cell(value_172)
                                                            _stmt_stack[-1].append(value_173)
                                                            value_174 = _Cell(True)
                                                            _stmt_stack[-1].append(value_174)
                                                            value_175 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_169, value_171, value_173, value_174)
                                                        value_176 = local_t2p_l393_684f42a4bb_166
                                                        value_177 = value_176
                                                    value_178 = _roots.keep(value_177)
                                        value_155()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_179 = local_t2p_l371_6ecd3c440e_5.get()
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = _Cell(value_179)
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_180)
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = _Cell(value_181)
                                    _stmt_stack[-1].append(value_182)
                                    value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = _Cell(value_183)
                                    _stmt_stack[-1].append(value_184)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_185 = local_t2p_l376_fb16f85676_10.get()
                                            value_186 = _Cell(value_185)
                                            value_187 = local_t2p_l377_3c3776ac74_11.get()
                                            value_188 = _Cell(value_187)
                                            value_189 = _Vector([value_186, value_188], 2)
                                            local_t2p_l394_ee865972b1_189 = _roots.bind(_Cell(value_189))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_191 = _roots.keep(local_t2p_l394_ee865972b1_189)
                                        value_192 = value_191
                                    value_193 = _Cell(value_192)
                                    _stmt_stack[-1].append(value_193)
                                    value_194 = _Cell("base")
                                    _stmt_stack[-1].append(value_194)
                                    value_195 = _Cell(True)
                                    _stmt_stack[-1].append(value_195)
                                    value_196 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_182, value_184, value_193, value_194, value_195)
                                    _stmt_stack[-1].append(value_196)
                                    _roots.operands[0].append(value_196)
                                    return value_196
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
                            else:
                                pass
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_197 = local_t2p_l385_56d5c46ce1_56
                                    value_198 = _Cell(value_197)
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_198)
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = _Cell(value_199)
                                    _stmt_stack[-1].append(value_200)
                                    value_201 = state.global____npm_cache_packages_e149b34141797f1bdf_7c7ebd1d91.get()
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = _Cell(value_201)
                                    _stmt_stack[-1].append(value_202)
                                    value_203 = _Cell("PROVEN")
                                    _stmt_stack[-1].append(value_203)
                                    value_204 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_202, value_203)
                                    _stmt_stack[-1].append(value_204)
                                    value_205 = _Cell(value_204)
                                    _stmt_stack[-1].append(value_205)
                                    value_206 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_200, value_205)
                                    value_207 = value_206
                                    value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_207,))
                                    _stmt_stack[-1].append(value_208)
                                    local_t2p_l395_a63f6b0a08_208 = value_208
                                    _roots.scopes[-1].append(local_t2p_l395_a63f6b0a08_208)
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
                                value_210 = local_t2p_l395_a63f6b0a08_208
                                value_211 = _Cell(value_210)
                                _stmt_stack[-1].append(value_211)
                                value_212 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_211)
                                if value_212:
                                    value_214 = local_t2p_l395_a63f6b0a08_208
                                    value_213 = value_214
                                else:
                                    value_215 = local_t2p_l368_362cc58a57_2.get()
                                    _stmt_stack[-1].append(value_215)
                                    value_216 = _Cell(value_215)
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_216)
                                    _stmt_stack[-1].append(value_217)
                                    value_213 = value_217
                                value_218 = _roots.keep(value_213)
                            value_219 = _Cell(value_218)
                            _stmt_stack[-1].append(value_219)
                            value_220 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_219)
                            if value_220:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        def value_221():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_222 = True
                                                    value_223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_222,))
                                                    local_t2p_l396_9ca710b6bd_223 = value_223
                                                    _roots.scopes[-1].append(local_t2p_l396_9ca710b6bd_223)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_225 = local_t2p_l367_14d9630820_1.get()
                                                    _stmt_stack[-1].append(value_225)
                                                    value_226 = _Cell(value_225)
                                                    _stmt_stack[-1].append(value_226)
                                                    value_227 = local_t2p_l396_9ca710b6bd_223
                                                    value_228 = _Cell(value_227)
                                                    _stmt_stack[-1].append(value_228)
                                                    value_229 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_226, value_228)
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
                                                value_230 = local_t2p_l396_9ca710b6bd_223
                                                value_231 = value_230
                                            return value_231
                                        value_232 = _roots.keep(value_221())
                                        value_233 = value_232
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
                            else:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        def value_234():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_235 = True
                                                    value_236 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_235,))
                                                    local_t2p_l397_42544d1d8d_236 = value_236
                                                    _roots.scopes[-1].append(local_t2p_l397_42544d1d8d_236)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_238 = local_t2p_l368_362cc58a57_2.get()
                                                    _stmt_stack[-1].append(value_238)
                                                    value_239 = _Cell(value_238)
                                                    _stmt_stack[-1].append(value_239)
                                                    value_240 = local_t2p_l397_42544d1d8d_236
                                                    value_241 = _Cell(value_240)
                                                    _stmt_stack[-1].append(value_241)
                                                    value_242 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_239, value_241)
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
                                                value_243 = local_t2p_l397_42544d1d8d_236
                                                value_244 = value_243
                                            return value_244
                                        value_245 = _roots.keep(value_234())
                                        value_246 = value_245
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
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_247 = local_t2p_l378_4cbf8bf8ea_15
                value_248 = _Cell(value_247)
                _stmt_stack[-1].append(value_248)
                value_249 = local_t2p_l376_fb16f85676_10.get()
                _stmt_stack[-1].append(value_249)
                value_250 = _Cell(value_249)
                _stmt_stack[-1].append(value_250)
                value_251 = _Cell("value")
                _stmt_stack[-1].append(value_251)
                value_252 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_250, value_251)
                _stmt_stack[-1].append(value_252)
                value_253 = _Cell(value_252)
                _stmt_stack[-1].append(value_253)
                value_254 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_248, value_253)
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
                value_255 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_memoizer_js:401")
                _stmt_stack[-1].append(value_255)
                value_256 = _Cell("isRef")
                _stmt_stack[-1].append(value_256)
                value_257 = _Cell(1.0)
                _stmt_stack[-1].append(value_257)
                value_258 = _Cell("function isRef(value) {\n    return value !== null && typeof value === \"object\";\n}")
                _stmt_stack[-1].append(value_258)
                value_259 = _Cell(True)
                _stmt_stack[-1].append(value_259)
                value_260 = _Cell(True)
                _stmt_stack[-1].append(value_260)
                def value_261():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_dc97b9edc751.fn____npm_cache_packages_e149b34141797f1bdf_94e06c4ff4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_261()
                    return _Function(unit_dc97b9edc751.fn____npm_cache_packages_e149b34141797f1bdf_94e06c4ff4, invoke, clone, state._function_code(unit_dc97b9edc751.fn____npm_cache_packages_e149b34141797f1bdf_94e06c4ff4), (state, ))
                value_262 = _roots.keep(value_261())
                value_263 = _Cell(value_262)
                _stmt_stack[-1].append(value_263)
                value_264 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_255, value_256, value_257, value_258, value_259, value_260, value_263)
                _stmt_stack[-1].append(value_264)
                value_265 = _Cell(value_264)
                _stmt_stack[-1].append(value_265)
                value_266 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_266)
                value_267 = _Cell(value_266)
                _stmt_stack[-1].append(value_267)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_268 = local_t2p_l378_4cbf8bf8ea_15
                        value_269 = _Cell(value_268)
                        _stmt_stack[-1].append(value_269)
                        value_270 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_269)
                        _stmt_stack[-1].append(value_270)
                        value_271 = _Cell(value_270)
                        _stmt_stack[-1].append(value_271)
                        value_272 = _roots.keep(_Vector([value_271], 1))
                        local_t2p_l398_6356d2a8f4_272 = _roots.bind(_Cell(value_272))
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
                    value_274 = _roots.keep(local_t2p_l398_6356d2a8f4_272)
                    value_275 = value_274
                value_276 = _Cell(value_275)
                _stmt_stack[-1].append(value_276)
                value_277 = _Cell("isRef")
                _stmt_stack[-1].append(value_277)
                value_278 = _Cell(True)
                _stmt_stack[-1].append(value_278)
                value_279 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_265, value_267, value_276, value_277, value_278)
                _stmt_stack[-1].append(value_279)
                value_280 = _Cell(value_279)
                _stmt_stack[-1].append(value_280)
                value_281 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_280)
                value_282 = not (value_281)
                value_283 = value_282
                value_284 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_283,))
                _stmt_stack[-1].append(value_284)
                value_285 = _Cell(value_284)
                _stmt_stack[-1].append(value_285)
                value_286 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_285)
                if value_286:
                    _stmt_stack.append([])
                    try:
                        value_287 = local_t2p_l371_6ecd3c440e_5.get()
                        _stmt_stack[-1].append(value_287)
                        value_288 = _Cell(value_287)
                        _stmt_stack[-1].append(value_288)
                        value_289 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_288)
                        _stmt_stack[-1].append(value_289)
                        value_290 = _Cell(value_289)
                        _stmt_stack[-1].append(value_290)
                        value_291 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_291)
                        value_292 = _Cell(value_291)
                        _stmt_stack[-1].append(value_292)
                        with _roots.heap.scope_context:
                            try:
                                value_293 = local_t2p_l376_fb16f85676_10.get()
                                value_294 = _Cell(value_293)
                                value_295 = local_t2p_l377_3c3776ac74_11.get()
                                value_296 = _Cell(value_295)
                                value_297 = _Vector([value_294, value_296], 2)
                                local_t2p_l399_3667e9a70a_297 = _roots.bind(_Cell(value_297))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_299 = _roots.keep(local_t2p_l399_3667e9a70a_297)
                            value_300 = value_299
                        value_301 = _Cell(value_300)
                        _stmt_stack[-1].append(value_301)
                        value_302 = _Cell("base")
                        _stmt_stack[-1].append(value_302)
                        value_303 = _Cell(True)
                        _stmt_stack[-1].append(value_303)
                        value_304 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_290, value_292, value_301, value_302, value_303)
                        _stmt_stack[-1].append(value_304)
                        _roots.operands[0].append(value_304)
                        return value_304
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
                else:
                    pass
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
                value_305 = local_t2p_l379_bc5cb47596_19.get()
                _stmt_stack[-1].append(value_305)
                value_306 = _Cell(value_305)
                _stmt_stack[-1].append(value_306)
                value_307 = local_t2p_l377_3c3776ac74_11.get()
                _stmt_stack[-1].append(value_307)
                value_308 = _Cell(value_307)
                _stmt_stack[-1].append(value_308)
                value_309 = state.global____npm_cache_packages_e149b34141797f1bdf_8b7296fc35.get()
                _stmt_stack[-1].append(value_309)
                value_310 = _Cell(value_309)
                _stmt_stack[-1].append(value_310)
                value_311 = _Cell("STATE")
                _stmt_stack[-1].append(value_311)
                value_312 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_310, value_311)
                _stmt_stack[-1].append(value_312)
                value_313 = _Cell(value_312)
                _stmt_stack[-1].append(value_313)
                value_314 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_308, value_313)
                _stmt_stack[-1].append(value_314)
                value_315 = _Cell(value_314)
                _stmt_stack[-1].append(value_315)
                value_316 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_306, value_315)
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
            with _roots.heap.statement_context:
                value_317 = local_t2p_l379_bc5cb47596_19.get()
                _stmt_stack[-1].append(value_317)
                value_318 = _Cell(value_317)
                _stmt_stack[-1].append(value_318)
                value_319 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_318)
                _stmt_stack[-1].append(value_319)
                value_320 = _Cell(value_319)
                _stmt_stack[-1].append(value_320)
                value_321 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_320)
                value_322 = not (value_321)
                value_323 = value_322
                value_324 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_323,))
                _stmt_stack[-1].append(value_324)
                value_325 = _Cell(value_324)
                _stmt_stack[-1].append(value_325)
                value_326 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_325)
                if value_326:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_327 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_327)
                                            local_t2p_l400_502dc902b0_327 = value_327
                                            _roots.scopes[-1].append(local_t2p_l400_502dc902b0_327)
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
                                        with _roots.heap.statement_context:
                                            value_329 = local_t2p_l400_502dc902b0_327
                                            value_330 = _Cell(value_329)
                                            _stmt_stack[-1].append(value_330)
                                            value_331 = _Cell("buckets")
                                            _stmt_stack[-1].append(value_331)
                                            value_332 = _Cell("WeakMap")
                                            _stmt_stack[-1].append(value_332)
                                            value_333 = _Cell(True)
                                            _stmt_stack[-1].append(value_333)
                                            value_334 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_332, value_333)
                                            _stmt_stack[-1].append(value_334)
                                            value_335 = _Cell(value_334)
                                            _stmt_stack[-1].append(value_335)
                                            def value_336():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_337 = _Vector([], 0)
                                                        local_t2p_l401_708029a851_337 = _roots.bind(_Cell(value_337))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_339 = _roots.keep(local_t2p_l401_708029a851_337)
                                                    value_340 = value_339
                                                return value_340
                                            value_341 = _roots.keep(value_336())
                                            value_342 = _Cell(value_341)
                                            _stmt_stack[-1].append(value_342)
                                            value_343 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_335, value_342)
                                            _stmt_stack[-1].append(value_343)
                                            value_344 = _Cell(value_343)
                                            _stmt_stack[-1].append(value_344)
                                            value_345 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_330, value_331, value_344)
                                        _stmt_stack.append([])
                                        try:
                                            value_346 = local_t2p_l400_502dc902b0_327
                                            value_347 = _Cell(value_346)
                                            _stmt_stack[-1].append(value_347)
                                            value_348 = _Cell("backEdges")
                                            _stmt_stack[-1].append(value_348)
                                            value_349 = _Cell("undefined")
                                            _stmt_stack[-1].append(value_349)
                                            value_350 = _Cell(True)
                                            _stmt_stack[-1].append(value_350)
                                            value_351 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_349, value_350)
                                            _stmt_stack[-1].append(value_351)
                                            value_352 = _Cell(value_351)
                                            _stmt_stack[-1].append(value_352)
                                            value_353 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_347, value_348, value_352)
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
                                        value_354 = local_t2p_l400_502dc902b0_327
                                        value_355 = value_354
                                    local_t2p_l402_f15f260e94_355 = value_355
                                    _roots.scopes[-1].append(local_t2p_l402_f15f260e94_355)
                                _stmt_stack.append([])
                                try:
                                    value_357 = local_t2p_l379_bc5cb47596_19.get()
                                    _stmt_stack[-1].append(value_357)
                                    value_358 = _Cell(value_357)
                                    _stmt_stack[-1].append(value_358)
                                    value_359 = local_t2p_l402_f15f260e94_355
                                    value_360 = _Cell(value_359)
                                    _stmt_stack[-1].append(value_360)
                                    value_361 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_358, value_360)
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
                                value_362 = local_t2p_l402_f15f260e94_355
                                value_363 = value_362
                            value_364 = _roots.keep(value_363)
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_365 = local_t2p_l377_3c3776ac74_11.get()
                                local_t2p_l403_6b35d8057f_365 = value_365
                                _roots.scopes[-1].append(local_t2p_l403_6b35d8057f_365)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_367 = state.global____npm_cache_packages_e149b34141797f1bdf_8b7296fc35.get()
                                _stmt_stack[-1].append(value_367)
                                value_368 = _Cell(value_367)
                                _stmt_stack[-1].append(value_368)
                                value_369 = _Cell("STATE")
                                _stmt_stack[-1].append(value_369)
                                value_370 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_368, value_369)
                                _stmt_stack[-1].append(value_370)
                                local_t2p_l404_5f22ac6c13_370 = value_370
                                _roots.scopes[-1].append(local_t2p_l404_5f22ac6c13_370)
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
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_372 = local_t2p_l379_bc5cb47596_19.get()
                                    _stmt_stack[-1].append(value_372)
                                    value_373 = _Cell(value_372)
                                    _stmt_stack[-1].append(value_373)
                                    value_374 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_373)
                                    _stmt_stack[-1].append(value_374)
                                    local_t2p_l405_1e5446f27f_374 = value_374
                                    _roots.scopes[-1].append(local_t2p_l405_1e5446f27f_374)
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
                                    value_376 = local_t2p_l403_6b35d8057f_365
                                    value_377 = _Cell(value_376)
                                    _stmt_stack[-1].append(value_377)
                                    value_378 = local_t2p_l404_5f22ac6c13_370
                                    value_379 = _Cell(value_378)
                                    _stmt_stack[-1].append(value_379)
                                    value_380 = local_t2p_l405_1e5446f27f_374
                                    value_381 = _Cell(value_380)
                                    _stmt_stack[-1].append(value_381)
                                    value_382 = _Cell(True)
                                    _stmt_stack[-1].append(value_382)
                                    value_383 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_377, value_379, value_381, value_382)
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
                                value_384 = local_t2p_l405_1e5446f27f_374
                                value_385 = value_384
                            value_386 = _roots.keep(value_385)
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
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_387 = local_t2p_l380_2a14d53fa9_23
                value_388 = _Cell(value_387)
                _stmt_stack[-1].append(value_388)
                value_389 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_389)
                value_390 = _Cell(value_389)
                _stmt_stack[-1].append(value_390)
                value_391 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_388, value_390)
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
                value_392 = local_t2p_l369_94f30f14f9_3.get()
                _stmt_stack[-1].append(value_392)
                value_393 = _Cell(value_392)
                _stmt_stack[-1].append(value_393)
                value_394 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_393)
                _stmt_stack[-1].append(value_394)
                value_395 = _Cell(value_394)
                _stmt_stack[-1].append(value_395)
                value_396 = local_t2p_l377_3c3776ac74_11.get()
                _stmt_stack[-1].append(value_396)
                value_397 = _Cell(value_396)
                _stmt_stack[-1].append(value_397)
                value_398 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_395, value_397)
                value_399 = value_398
                value_400 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_399,))
                _stmt_stack[-1].append(value_400)
                value_401 = _Cell(value_400)
                _stmt_stack[-1].append(value_401)
                value_402 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_401)
                if value_402:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_403 = local_t2p_l370_2b87c65c33_4.get()
                                    _stmt_stack[-1].append(value_403)
                                    value_404 = _Cell(value_403)
                                    _stmt_stack[-1].append(value_404)
                                    value_405 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_404)
                                    _stmt_stack[-1].append(value_405)
                                    local_t2p_l406_d8306e591d_405 = value_405
                                    _roots.scopes[-1].append(local_t2p_l406_d8306e591d_405)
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
                                    value_407 = local_t2p_l380_2a14d53fa9_23
                                    value_408 = _Cell(value_407)
                                    _stmt_stack[-1].append(value_408)
                                    value_409 = local_t2p_l406_d8306e591d_405
                                    value_410 = _Cell(value_409)
                                    _stmt_stack[-1].append(value_410)
                                    value_411 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_408, value_410)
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
                                value_412 = local_t2p_l406_d8306e591d_405
                                value_413 = value_412
                            value_414 = _roots.keep(value_413)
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
                else:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_415 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_memoizer_js:6661")
                                    _stmt_stack[-1].append(value_415)
                                    value_416 = _Cell("bucketFor")
                                    _stmt_stack[-1].append(value_416)
                                    value_417 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_417)
                                    value_418 = _Cell("function bucketFor(state, inst) {\n    let bucket = state.buckets.get(inst);\n    if (!bucket) {\n        bucket = new WeakMap();\n        state.buckets.set(inst, bucket);\n    }\n    return bucket;\n}")
                                    _stmt_stack[-1].append(value_418)
                                    value_419 = _Cell(True)
                                    _stmt_stack[-1].append(value_419)
                                    value_420 = _Cell(True)
                                    _stmt_stack[-1].append(value_420)
                                    def value_421():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_0901f13d1704.fn____npm_cache_packages_e149b34141797f1bdf_df8ba44224(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_421()
                                        return _Function(unit_0901f13d1704.fn____npm_cache_packages_e149b34141797f1bdf_df8ba44224, invoke, clone, state._function_code(unit_0901f13d1704.fn____npm_cache_packages_e149b34141797f1bdf_df8ba44224), (state, ))
                                    value_422 = _roots.keep(value_421())
                                    value_423 = _Cell(value_422)
                                    _stmt_stack[-1].append(value_423)
                                    value_424 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_415, value_416, value_417, value_418, value_419, value_420, value_423)
                                    _stmt_stack[-1].append(value_424)
                                    value_425 = _Cell(value_424)
                                    _stmt_stack[-1].append(value_425)
                                    value_426 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_426)
                                    value_427 = _Cell(value_426)
                                    _stmt_stack[-1].append(value_427)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_428 = local_t2p_l379_bc5cb47596_19.get()
                                            _stmt_stack[-1].append(value_428)
                                            value_429 = _Cell(value_428)
                                            _stmt_stack[-1].append(value_429)
                                            value_430 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_429)
                                            _stmt_stack[-1].append(value_430)
                                            value_431 = _Cell(value_430)
                                            _stmt_stack[-1].append(value_431)
                                            value_432 = local_t2p_l366_a68c10f84e_0.get()
                                            _stmt_stack[-1].append(value_432)
                                            value_433 = _Cell(value_432)
                                            _stmt_stack[-1].append(value_433)
                                            value_434 = _roots.keep(_Vector([value_431, value_433], 2))
                                            local_t2p_l407_abe4c55afc_434 = _roots.bind(_Cell(value_434))
                                        value_436 = _roots.keep(local_t2p_l407_abe4c55afc_434)
                                        value_437 = value_436
                                    value_438 = _Cell(value_437)
                                    _stmt_stack[-1].append(value_438)
                                    value_439 = _Cell("bucketFor")
                                    _stmt_stack[-1].append(value_439)
                                    value_440 = _Cell(True)
                                    _stmt_stack[-1].append(value_440)
                                    value_441 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_425, value_427, value_438, value_439, value_440)
                                    _stmt_stack[-1].append(value_441)
                                    local_t2p_l408_0278637f05_441 = value_441
                                    _roots.scopes[-1].append(local_t2p_l408_0278637f05_441)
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
                                    value_443 = local_t2p_l380_2a14d53fa9_23
                                    value_444 = _Cell(value_443)
                                    _stmt_stack[-1].append(value_444)
                                    value_445 = local_t2p_l408_0278637f05_441
                                    value_446 = _Cell(value_445)
                                    _stmt_stack[-1].append(value_446)
                                    value_447 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_444, value_446)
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
                                value_448 = local_t2p_l408_0278637f05_441
                                value_449 = value_448
                            value_450 = _roots.keep(value_449)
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
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                try:
                                    value_451 = local_t2p_l377_3c3776ac74_11.get()
                                    local_t2p_l409_9f61996219_451 = value_451
                                    _roots.scopes[-1].append(local_t2p_l409_9f61996219_451)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_453 = local_t2p_l369_94f30f14f9_3.get()
                                    _stmt_stack[-1].append(value_453)
                                    value_454 = _Cell(value_453)
                                    _stmt_stack[-1].append(value_454)
                                    value_455 = local_t2p_l409_9f61996219_451
                                    value_456 = _Cell(value_455)
                                    _stmt_stack[-1].append(value_456)
                                    value_457 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_454, value_456)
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
                                value_458 = local_t2p_l409_9f61996219_451
                                value_459 = value_458
                            value_460 = _roots.keep(value_459)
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
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_461 = local_t2p_l380_2a14d53fa9_23
                                    value_462 = _Cell(value_461)
                                    _stmt_stack[-1].append(value_462)
                                    value_463 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_462)
                                    _stmt_stack[-1].append(value_463)
                                    local_t2p_l410_988862de5b_463 = value_463
                                    _roots.scopes[-1].append(local_t2p_l410_988862de5b_463)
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
                                    value_465 = local_t2p_l370_2b87c65c33_4.get()
                                    _stmt_stack[-1].append(value_465)
                                    value_466 = _Cell(value_465)
                                    _stmt_stack[-1].append(value_466)
                                    value_467 = local_t2p_l410_988862de5b_463
                                    value_468 = _Cell(value_467)
                                    _stmt_stack[-1].append(value_468)
                                    value_469 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_466, value_468)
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
                                value_470 = local_t2p_l410_988862de5b_463
                                value_471 = value_470
                            value_472 = _roots.keep(value_471)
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
                value_473 = local_t2p_l381_1f63369ed3_27.get()
                _stmt_stack[-1].append(value_473)
                value_474 = _Cell(value_473)
                _stmt_stack[-1].append(value_474)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_475 = local_t2p_l380_2a14d53fa9_23
                        value_476 = _Cell(value_475)
                        _stmt_stack[-1].append(value_476)
                        value_477 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_476)
                        _stmt_stack[-1].append(value_477)
                        local_t2p_l411_d1da75cbbd_477 = value_477
                        _roots.scopes[-1].append(local_t2p_l411_d1da75cbbd_477)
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
                        value_479 = local_t2p_l411_d1da75cbbd_477
                        value_480 = _Cell(value_479)
                        _stmt_stack[-1].append(value_480)
                        value_481 = "get"
                        value_482 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_481,))
                        _stmt_stack[-1].append(value_482)
                        value_483 = _Cell(value_482)
                        _stmt_stack[-1].append(value_483)
                        value_484 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_480, value_483)
                        _stmt_stack[-1].append(value_484)
                        local_t2p_l412_d6f2a82f83_484 = value_484
                        _roots.scopes[-1].append(local_t2p_l412_d6f2a82f83_484)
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
                        value_486 = local_t2p_l411_d1da75cbbd_477
                        value_487 = _Cell(value_486)
                        _stmt_stack[-1].append(value_487)
                        value_488 = local_t2p_l412_d6f2a82f83_484
                        value_489 = _Cell(value_488)
                        _stmt_stack[-1].append(value_489)
                        value_490 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_487, value_489)
                        _stmt_stack[-1].append(value_490)
                        local_t2p_l413_db0194291d_490 = value_490
                        _roots.scopes[-1].append(local_t2p_l413_db0194291d_490)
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
                    value_492 = local_t2p_l413_db0194291d_490
                    value_493 = _Cell(value_492)
                    _stmt_stack[-1].append(value_493)
                    value_494 = local_t2p_l411_d1da75cbbd_477
                    value_495 = _Cell(value_494)
                    _stmt_stack[-1].append(value_495)
                    value_496 = local_t2p_l412_d6f2a82f83_484
                    value_497 = _Cell(value_496)
                    _stmt_stack[-1].append(value_497)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_498 = local_t2p_l378_4cbf8bf8ea_15
                            value_499 = _Cell(value_498)
                            _stmt_stack[-1].append(value_499)
                            value_500 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_499)
                            _stmt_stack[-1].append(value_500)
                            value_501 = _Cell(value_500)
                            _stmt_stack[-1].append(value_501)
                            value_502 = _roots.keep(_Vector([value_501], 1))
                            local_t2p_l414_2e85eb511f_502 = _roots.bind(_Cell(value_502))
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
                        value_504 = _roots.keep(local_t2p_l414_2e85eb511f_502)
                        value_505 = value_504
                    value_506 = _Cell(value_505)
                    _stmt_stack[-1].append(value_506)
                    value_507 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_493, value_495, value_497, value_506)
                    _stmt_stack[-1].append(value_507)
                    value_508 = value_507
                value_509 = _Cell(value_508)
                _stmt_stack[-1].append(value_509)
                value_510 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_474, value_509)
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
            with _roots.heap.statement_context:
                value_511 = local_t2p_l381_1f63369ed3_27.get()
                _stmt_stack[-1].append(value_511)
                value_512 = _Cell(value_511)
                _stmt_stack[-1].append(value_512)
                value_513 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_512)
                _stmt_stack[-1].append(value_513)
                value_514 = _Cell(value_513)
                _stmt_stack[-1].append(value_514)
                value_515 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_514)
                if value_515:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_516 = local_t2p_l376_fb16f85676_10.get()
                                local_t2p_l415_301f0c8f2d_516 = value_516
                                _roots.scopes[-1].append(local_t2p_l415_301f0c8f2d_516)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_518 = "value"
                                value_519 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_518,))
                                local_t2p_l416_80449e707c_519 = value_519
                                _roots.scopes[-1].append(local_t2p_l416_80449e707c_519)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_521 = local_t2p_l381_1f63369ed3_27.get()
                                    _stmt_stack[-1].append(value_521)
                                    value_522 = _Cell(value_521)
                                    _stmt_stack[-1].append(value_522)
                                    value_523 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_522)
                                    _stmt_stack[-1].append(value_523)
                                    value_524 = _Cell(value_523)
                                    _stmt_stack[-1].append(value_524)
                                    value_525 = _Cell("value")
                                    _stmt_stack[-1].append(value_525)
                                    value_526 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_524, value_525)
                                    _stmt_stack[-1].append(value_526)
                                    local_t2p_l417_d86c330bbb_526 = value_526
                                    _roots.scopes[-1].append(local_t2p_l417_d86c330bbb_526)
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
                                    value_528 = local_t2p_l415_301f0c8f2d_516
                                    value_529 = _Cell(value_528)
                                    _stmt_stack[-1].append(value_529)
                                    value_530 = local_t2p_l416_80449e707c_519
                                    value_531 = _Cell(value_530)
                                    _stmt_stack[-1].append(value_531)
                                    value_532 = local_t2p_l417_d86c330bbb_526
                                    value_533 = _Cell(value_532)
                                    _stmt_stack[-1].append(value_533)
                                    value_534 = _Cell(True)
                                    _stmt_stack[-1].append(value_534)
                                    value_535 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_529, value_531, value_533, value_534)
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
                                value_536 = local_t2p_l417_d86c330bbb_526
                                value_537 = value_536
                            value_538 = _roots.keep(value_537)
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
                    with _roots.heap.statement_context:
                        value_539 = local_t2p_l381_1f63369ed3_27.get()
                        _stmt_stack[-1].append(value_539)
                        value_540 = _Cell(value_539)
                        _stmt_stack[-1].append(value_540)
                        value_541 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_540)
                        _stmt_stack[-1].append(value_541)
                        value_542 = _Cell(value_541)
                        _stmt_stack[-1].append(value_542)
                        value_543 = _Cell("issues")
                        _stmt_stack[-1].append(value_543)
                        value_544 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_542, value_543)
                        _stmt_stack[-1].append(value_544)
                        value_545 = _Cell(value_544)
                        _stmt_stack[-1].append(value_545)
                        value_546 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_545)
                        if value_546:
                            with _roots.heap.statement_context:
                                value_547 = local_t2p_l381_1f63369ed3_27.get()
                                _stmt_stack[-1].append(value_547)
                                value_548 = _Cell(value_547)
                                _stmt_stack[-1].append(value_548)
                                value_549 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_548)
                                _stmt_stack[-1].append(value_549)
                                value_550 = _Cell(value_549)
                                _stmt_stack[-1].append(value_550)
                                value_551 = _Cell("issues")
                                _stmt_stack[-1].append(value_551)
                                value_552 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_550, value_551)
                                _stmt_stack[-1].append(value_552)
                                value_553 = _Cell(value_552)
                                _stmt_stack[-1].append(value_553)
                                value_554 = _Cell("length")
                                _stmt_stack[-1].append(value_554)
                                value_555 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_553, value_554)
                                _stmt_stack[-1].append(value_555)
                                value_556 = _Cell(value_555)
                                _stmt_stack[-1].append(value_556)
                                value_557 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_556)
                                if value_557:
                                    with _roots.heap.statement_context:
                                        def value_558():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_559 = local_t2p_l376_fb16f85676_10.get()
                                                    _stmt_stack[-1].append(value_559)
                                                    value_560 = _Cell(value_559)
                                                    _stmt_stack[-1].append(value_560)
                                                    value_561 = _Cell("issues")
                                                    _stmt_stack[-1].append(value_561)
                                                    value_562 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_560, value_561)
                                                    _stmt_stack[-1].append(value_562)
                                                    local_t2p_l418_86f5d81ddc_562 = value_562
                                                    _roots.scopes[-1].append(local_t2p_l418_86f5d81ddc_562)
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
                                                    value_564 = local_t2p_l418_86f5d81ddc_562
                                                    value_565 = _Cell(value_564)
                                                    _stmt_stack[-1].append(value_565)
                                                    value_566 = "push"
                                                    value_567 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_566,))
                                                    _stmt_stack[-1].append(value_567)
                                                    value_568 = _Cell(value_567)
                                                    _stmt_stack[-1].append(value_568)
                                                    value_569 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_565, value_568)
                                                    _stmt_stack[-1].append(value_569)
                                                    local_t2p_l419_2e543eb58d_569 = value_569
                                                    _roots.scopes[-1].append(local_t2p_l419_2e543eb58d_569)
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
                                                    value_571 = local_t2p_l418_86f5d81ddc_562
                                                    value_572 = _Cell(value_571)
                                                    _stmt_stack[-1].append(value_572)
                                                    value_573 = local_t2p_l419_2e543eb58d_569
                                                    value_574 = _Cell(value_573)
                                                    _stmt_stack[-1].append(value_574)
                                                    value_575 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_572, value_574)
                                                    _stmt_stack[-1].append(value_575)
                                                    local_t2p_l420_2323411c5e_575 = value_575
                                                    _roots.scopes[-1].append(local_t2p_l420_2323411c5e_575)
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
                                                value_577 = local_t2p_l420_2323411c5e_575
                                                value_578 = _Cell(value_577)
                                                _stmt_stack[-1].append(value_578)
                                                value_579 = local_t2p_l418_86f5d81ddc_562
                                                value_580 = _Cell(value_579)
                                                _stmt_stack[-1].append(value_580)
                                                value_581 = local_t2p_l419_2e543eb58d_569
                                                value_582 = _Cell(value_581)
                                                _stmt_stack[-1].append(value_582)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_583 = _Vector([], 0)
                                                        local_t2p_l421_8683cd7679_583 = _roots.bind(_Cell(value_583))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_585 = _roots.keep(local_t2p_l421_8683cd7679_583)
                                                        value_586 = _Cell(value_585)
                                                        _stmt_stack[-1].append(value_586)
                                                        value_587 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_memoizer_js:574")
                                                        _stmt_stack[-1].append(value_587)
                                                        value_588 = _Cell("cloneIssues")
                                                        _stmt_stack[-1].append(value_588)
                                                        value_589 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_589)
                                                        value_590 = _Cell("function cloneIssues(issues) {\n    return issues.map((iss) => (iss.path ? { ...iss, path: iss.path.slice() } : { ...iss }));\n}")
                                                        _stmt_stack[-1].append(value_590)
                                                        value_591 = _Cell(True)
                                                        _stmt_stack[-1].append(value_591)
                                                        value_592 = _Cell(True)
                                                        _stmt_stack[-1].append(value_592)
                                                        def value_593():
                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                return unit_5ab74dba4ee6.fn____npm_cache_packages_e149b34141797f1bdf_5720b69d24(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                            def clone():
                                                                return value_593()
                                                            return _Function(unit_5ab74dba4ee6.fn____npm_cache_packages_e149b34141797f1bdf_5720b69d24, invoke, clone, state._function_code(unit_5ab74dba4ee6.fn____npm_cache_packages_e149b34141797f1bdf_5720b69d24), (state, ))
                                                        value_594 = _roots.keep(value_593())
                                                        value_595 = _Cell(value_594)
                                                        _stmt_stack[-1].append(value_595)
                                                        value_596 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_587, value_588, value_589, value_590, value_591, value_592, value_595)
                                                        _stmt_stack[-1].append(value_596)
                                                        value_597 = _Cell(value_596)
                                                        _stmt_stack[-1].append(value_597)
                                                        value_598 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_598)
                                                        value_599 = _Cell(value_598)
                                                        _stmt_stack[-1].append(value_599)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_600 = local_t2p_l381_1f63369ed3_27.get()
                                                                _stmt_stack[-1].append(value_600)
                                                                value_601 = _Cell(value_600)
                                                                _stmt_stack[-1].append(value_601)
                                                                value_602 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_601)
                                                                _stmt_stack[-1].append(value_602)
                                                                value_603 = _Cell(value_602)
                                                                _stmt_stack[-1].append(value_603)
                                                                value_604 = _Cell("issues")
                                                                _stmt_stack[-1].append(value_604)
                                                                value_605 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_603, value_604)
                                                                _stmt_stack[-1].append(value_605)
                                                                value_606 = _Cell(value_605)
                                                                _stmt_stack[-1].append(value_606)
                                                                value_607 = _roots.keep(_Vector([value_606], 1))
                                                                local_t2p_l422_e0d8907585_607 = _roots.bind(_Cell(value_607))
                                                            value_609 = _roots.keep(local_t2p_l422_e0d8907585_607)
                                                            value_610 = value_609
                                                        value_611 = _Cell(value_610)
                                                        _stmt_stack[-1].append(value_611)
                                                        value_612 = _Cell("cloneIssues")
                                                        _stmt_stack[-1].append(value_612)
                                                        value_613 = _Cell(True)
                                                        _stmt_stack[-1].append(value_613)
                                                        value_614 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_597, value_599, value_611, value_612, value_613)
                                                        _stmt_stack[-1].append(value_614)
                                                        value_615 = _Cell(value_614)
                                                        _stmt_stack[-1].append(value_615)
                                                        value_616 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_586, value_615)
                                                    value_617 = _roots.keep(local_t2p_l421_8683cd7679_583)
                                                    value_618 = value_617
                                                value_619 = _Cell(value_618)
                                                _stmt_stack[-1].append(value_619)
                                                value_620 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_578, value_580, value_582, value_619)
                                                _stmt_stack[-1].append(value_620)
                                                value_621 = value_620
                                            return value_621
                                        value_622 = _roots.keep(value_558())
                                else:
                                    pass
                        else:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_623 = local_t2p_l376_fb16f85676_10.get()
                                        local_t2p_l423_fc274b76e1_623 = value_623
                                        _roots.scopes[-1].append(local_t2p_l423_fc274b76e1_623)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_625 = "memo"
                                        value_626 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_625,))
                                        local_t2p_l424_7b20a309d4_626 = value_626
                                        _roots.scopes[-1].append(local_t2p_l424_7b20a309d4_626)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        try:
                                            value_628 = True
                                            value_629 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_628,))
                                            local_t2p_l425_ecf64a3b95_629 = value_629
                                            _roots.scopes[-1].append(local_t2p_l425_ecf64a3b95_629)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_631 = local_t2p_l423_fc274b76e1_623
                                            value_632 = _Cell(value_631)
                                            _stmt_stack[-1].append(value_632)
                                            value_633 = local_t2p_l424_7b20a309d4_626
                                            value_634 = _Cell(value_633)
                                            _stmt_stack[-1].append(value_634)
                                            value_635 = local_t2p_l425_ecf64a3b95_629
                                            value_636 = _Cell(value_635)
                                            _stmt_stack[-1].append(value_636)
                                            value_637 = _Cell(True)
                                            _stmt_stack[-1].append(value_637)
                                            value_638 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_632, value_634, value_636, value_637)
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
                                        value_639 = local_t2p_l425_ecf64a3b95_629
                                        value_640 = value_639
                                    value_641 = _roots.keep(value_640)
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
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_642 = local_t2p_l379_bc5cb47596_19.get()
                                        _stmt_stack[-1].append(value_642)
                                        value_643 = _Cell(value_642)
                                        _stmt_stack[-1].append(value_643)
                                        value_644 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_643)
                                        _stmt_stack[-1].append(value_644)
                                        value_645 = _Cell(value_644)
                                        _stmt_stack[-1].append(value_645)
                                        value_646 = _Cell("backEdges")
                                        _stmt_stack[-1].append(value_646)
                                        value_647 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_645, value_646)
                                        _stmt_stack[-1].append(value_647)
                                        local_t2p_l426_7af04a8f4d_647 = value_647
                                        _roots.scopes[-1].append(local_t2p_l426_7af04a8f4d_647)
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
                                    value_649 = local_t2p_l426_7af04a8f4d_647
                                    value_650 = value_649.tag
                                    value_651 = value_650 == 0
                                    value_652 = value_651
                                    if not value_651:
                                        value_653 = local_t2p_l426_7af04a8f4d_647
                                        value_654 = value_653.tag
                                        value_655 = value_654 == 1
                                        value_652 = value_655
                                    if value_652:
                                        def value_657():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_658 = local_t2p_l379_bc5cb47596_19.get()
                                                    _stmt_stack[-1].append(value_658)
                                                    value_659 = _Cell(value_658)
                                                    _stmt_stack[-1].append(value_659)
                                                    value_660 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_659)
                                                    _stmt_stack[-1].append(value_660)
                                                    local_t2p_l427_7597dba74e_660 = value_660
                                                    _roots.scopes[-1].append(local_t2p_l427_7597dba74e_660)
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
                                                try:
                                                    value_662 = "backEdges"
                                                    value_663 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_662,))
                                                    local_t2p_l428_bb839307d8_663 = value_663
                                                    _roots.scopes[-1].append(local_t2p_l428_bb839307d8_663)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_665 = _Cell("WeakSet")
                                                        _stmt_stack[-1].append(value_665)
                                                        value_666 = _Cell(True)
                                                        _stmt_stack[-1].append(value_666)
                                                        value_667 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_665, value_666)
                                                        _stmt_stack[-1].append(value_667)
                                                        value_668 = _Cell(value_667)
                                                        _stmt_stack[-1].append(value_668)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_669 = _Vector([], 0)
                                                                local_t2p_l429_566fb868c4_669 = _roots.bind(_Cell(value_669))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_671 = _roots.keep(local_t2p_l429_566fb868c4_669)
                                                            value_672 = value_671
                                                        value_673 = _Cell(value_672)
                                                        _stmt_stack[-1].append(value_673)
                                                        value_674 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_668, value_673)
                                                        _stmt_stack[-1].append(value_674)
                                                        local_t2p_l430_688a88d892_674 = value_674
                                                        _roots.scopes[-1].append(local_t2p_l430_688a88d892_674)
                                                    with _roots.heap.statement_context:
                                                        value_676 = local_t2p_l427_7597dba74e_660
                                                        value_677 = _Cell(value_676)
                                                        _stmt_stack[-1].append(value_677)
                                                        value_678 = local_t2p_l428_bb839307d8_663
                                                        value_679 = _Cell(value_678)
                                                        _stmt_stack[-1].append(value_679)
                                                        value_680 = local_t2p_l430_688a88d892_674
                                                        value_681 = _Cell(value_680)
                                                        _stmt_stack[-1].append(value_681)
                                                        value_682 = _Cell(True)
                                                        _stmt_stack[-1].append(value_682)
                                                        value_683 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_677, value_679, value_681, value_682)
                                                    value_684 = local_t2p_l430_688a88d892_674
                                                    value_685 = value_684
                                                value_686 = _roots.keep(value_685)
                                            return value_686
                                        value_687 = _roots.keep(value_657())
                                        value_656 = value_687
                                    else:
                                        value_688 = local_t2p_l426_7af04a8f4d_647
                                        value_656 = value_688
                                    value_689 = _roots.keep(value_656)
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_690 = local_t2p_l379_bc5cb47596_19.get()
                                        _stmt_stack[-1].append(value_690)
                                        value_691 = _Cell(value_690)
                                        _stmt_stack[-1].append(value_691)
                                        value_692 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_691)
                                        _stmt_stack[-1].append(value_692)
                                        value_693 = _Cell(value_692)
                                        _stmt_stack[-1].append(value_693)
                                        value_694 = _Cell("backEdges")
                                        _stmt_stack[-1].append(value_694)
                                        value_695 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_693, value_694)
                                        _stmt_stack[-1].append(value_695)
                                        local_t2p_l431_a3c7a6ae7b_695 = value_695
                                        _roots.scopes[-1].append(local_t2p_l431_a3c7a6ae7b_695)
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
                                        value_697 = local_t2p_l431_a3c7a6ae7b_695
                                        value_698 = _Cell(value_697)
                                        _stmt_stack[-1].append(value_698)
                                        value_699 = "add"
                                        value_700 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_699,))
                                        _stmt_stack[-1].append(value_700)
                                        value_701 = _Cell(value_700)
                                        _stmt_stack[-1].append(value_701)
                                        value_702 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_698, value_701)
                                        _stmt_stack[-1].append(value_702)
                                        local_t2p_l432_a407c87dff_702 = value_702
                                        _roots.scopes[-1].append(local_t2p_l432_a407c87dff_702)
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
                                        value_704 = local_t2p_l431_a3c7a6ae7b_695
                                        value_705 = _Cell(value_704)
                                        _stmt_stack[-1].append(value_705)
                                        value_706 = local_t2p_l432_a407c87dff_702
                                        value_707 = _Cell(value_706)
                                        _stmt_stack[-1].append(value_707)
                                        value_708 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_705, value_707)
                                        _stmt_stack[-1].append(value_708)
                                        local_t2p_l433_9754cc4ce1_708 = value_708
                                        _roots.scopes[-1].append(local_t2p_l433_9754cc4ce1_708)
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
                                    value_710 = local_t2p_l433_9754cc4ce1_708
                                    value_711 = _Cell(value_710)
                                    _stmt_stack[-1].append(value_711)
                                    value_712 = local_t2p_l431_a3c7a6ae7b_695
                                    value_713 = _Cell(value_712)
                                    _stmt_stack[-1].append(value_713)
                                    value_714 = local_t2p_l432_a407c87dff_702
                                    value_715 = _Cell(value_714)
                                    _stmt_stack[-1].append(value_715)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_716 = local_t2p_l381_1f63369ed3_27.get()
                                            _stmt_stack[-1].append(value_716)
                                            value_717 = _Cell(value_716)
                                            _stmt_stack[-1].append(value_717)
                                            value_718 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_717)
                                            _stmt_stack[-1].append(value_718)
                                            value_719 = _Cell(value_718)
                                            _stmt_stack[-1].append(value_719)
                                            value_720 = _Cell("value")
                                            _stmt_stack[-1].append(value_720)
                                            value_721 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_719, value_720)
                                            _stmt_stack[-1].append(value_721)
                                            value_722 = _Cell(value_721)
                                            _stmt_stack[-1].append(value_722)
                                            value_723 = _roots.keep(_Vector([value_722], 1))
                                            local_t2p_l434_82ee72bd7a_723 = _roots.bind(_Cell(value_723))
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
                                        value_725 = _roots.keep(local_t2p_l434_82ee72bd7a_723)
                                        value_726 = value_725
                                    value_727 = _Cell(value_726)
                                    _stmt_stack[-1].append(value_727)
                                    value_728 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_711, value_713, value_715, value_727)
                                    _stmt_stack[-1].append(value_728)
                                    value_729 = value_728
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
                    try:
                        value_730 = local_t2p_l376_fb16f85676_10.get()
                        _roots.operands[0].append(value_730)
                        return value_730
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_731 = local_t2p_l380_2a14d53fa9_23
                            value_732 = _Cell(value_731)
                            _stmt_stack[-1].append(value_732)
                            value_733 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_732)
                            _stmt_stack[-1].append(value_733)
                            local_t2p_l435_db9aa165d2_733 = value_733
                            _roots.scopes[-1].append(local_t2p_l435_db9aa165d2_733)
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
                            value_735 = state.global____npm_cache_packages_e149b34141797f1bdf_6552f6bd2f.get()
                            _stmt_stack[-1].append(value_735)
                            value_736 = _Cell(value_735)
                            _stmt_stack[-1].append(value_736)
                            value_737 = local_t2p_l435_db9aa165d2_733
                            value_738 = _Cell(value_737)
                            _stmt_stack[-1].append(value_738)
                            value_739 = _Cell(False)
                            _stmt_stack[-1].append(value_739)
                            value_740 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleAssign_8091____8a03ad5090(state, value_736, value_738, value_739)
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
                        value_741 = local_t2p_l435_db9aa165d2_733
                        value_742 = value_741
                    value_743 = _roots.keep(value_742)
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
                value_744 = local_t2p_l382_eec980ca0d_31
                value_745 = _Cell(value_744)
                _stmt_stack[-1].append(value_745)
                value_746 = state.global____npm_cache_packages_e149b34141797f1bdf_bc46d7bcad.get()
                _stmt_stack[-1].append(value_746)
                value_747 = _Cell(value_746)
                _stmt_stack[-1].append(value_747)
                value_748 = _Cell("open")
                _stmt_stack[-1].append(value_748)
                value_749 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_747, value_748)
                _stmt_stack[-1].append(value_749)
                value_750 = _Cell(value_749)
                _stmt_stack[-1].append(value_750)
                value_751 = _Cell("length")
                _stmt_stack[-1].append(value_751)
                value_752 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_750, value_751)
                _stmt_stack[-1].append(value_752)
                value_753 = _Cell(value_752)
                _stmt_stack[-1].append(value_753)
                value_754 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_745, value_753)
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
                value_755 = local_t2p_l383_c3ad26a57c_35.get()
                _stmt_stack[-1].append(value_755)
                value_756 = _Cell(value_755)
                _stmt_stack[-1].append(value_756)
                value_757 = local_t2p_l371_6ecd3c440e_5.get()
                _stmt_stack[-1].append(value_757)
                value_758 = _Cell(value_757)
                _stmt_stack[-1].append(value_758)
                value_759 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_758)
                _stmt_stack[-1].append(value_759)
                value_760 = _Cell(value_759)
                _stmt_stack[-1].append(value_760)
                value_761 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_761)
                value_762 = _Cell(value_761)
                _stmt_stack[-1].append(value_762)
                with _roots.heap.scope_context:
                    try:
                        value_763 = local_t2p_l376_fb16f85676_10.get()
                        value_764 = _Cell(value_763)
                        value_765 = local_t2p_l377_3c3776ac74_11.get()
                        value_766 = _Cell(value_765)
                        value_767 = _Vector([value_764, value_766], 2)
                        local_t2p_l436_f9299e6a57_767 = _roots.bind(_Cell(value_767))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_769 = _roots.keep(local_t2p_l436_f9299e6a57_767)
                    value_770 = value_769
                value_771 = _Cell(value_770)
                _stmt_stack[-1].append(value_771)
                value_772 = _Cell("base")
                _stmt_stack[-1].append(value_772)
                value_773 = _Cell(True)
                _stmt_stack[-1].append(value_773)
                value_774 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_760, value_762, value_771, value_772, value_773)
                _stmt_stack[-1].append(value_774)
                value_775 = _Cell(value_774)
                _stmt_stack[-1].append(value_775)
                value_776 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_756, value_775)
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
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_777 = _Cell("undefined")
                            _stmt_stack[-1].append(value_777)
                            value_778 = _Cell(True)
                            _stmt_stack[-1].append(value_778)
                            value_779 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_777, value_778)
                            _stmt_stack[-1].append(value_779)
                            local_t2p_l437_889804e607_779 = value_779
                            _roots.scopes[-1].append(local_t2p_l437_889804e607_779)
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
                            value_781 = state.global____npm_cache_packages_e149b34141797f1bdf_6552f6bd2f.get()
                            _stmt_stack[-1].append(value_781)
                            value_782 = _Cell(value_781)
                            _stmt_stack[-1].append(value_782)
                            value_783 = local_t2p_l437_889804e607_779
                            value_784 = _Cell(value_783)
                            _stmt_stack[-1].append(value_784)
                            value_785 = _Cell(False)
                            _stmt_stack[-1].append(value_785)
                            value_786 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleAssign_8091____8a03ad5090(state, value_782, value_784, value_785)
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
                        value_787 = local_t2p_l437_889804e607_779
                        value_788 = value_787
                    value_789 = _roots.keep(value_788)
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
                value_790 = local_t2p_l384_0b8bfe78f7_39
                value_791 = _Cell(value_790)
                _stmt_stack[-1].append(value_791)
                value_792 = state.global____npm_cache_packages_e149b34141797f1bdf_bc46d7bcad.get()
                _stmt_stack[-1].append(value_792)
                value_793 = _Cell(value_792)
                _stmt_stack[-1].append(value_793)
                value_794 = _Cell("open")
                _stmt_stack[-1].append(value_794)
                value_795 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_793, value_794)
                _stmt_stack[-1].append(value_795)
                value_796 = _Cell(value_795)
                _stmt_stack[-1].append(value_796)
                value_797 = _Cell("length")
                _stmt_stack[-1].append(value_797)
                value_798 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_796, value_797)
                _stmt_stack[-1].append(value_798)
                value_799 = _Cell(value_798)
                _stmt_stack[-1].append(value_799)
                value_800 = local_t2p_l382_eec980ca0d_31
                value_801 = _Cell(value_800)
                _stmt_stack[-1].append(value_801)
                value_802 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_801)
                _stmt_stack[-1].append(value_802)
                value_803 = _Cell(value_802)
                _stmt_stack[-1].append(value_803)
                value_804 = _Cell("Gt")
                _stmt_stack[-1].append(value_804)
                value_805 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_799, value_803, value_804)
                value_806 = value_805
                value_807 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_806,))
                _stmt_stack[-1].append(value_807)
                value_808 = _Cell(value_807)
                _stmt_stack[-1].append(value_808)
                value_809 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_808)
                if value_809:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_811 = state.global____npm_cache_packages_e149b34141797f1bdf_bc46d7bcad.get()
                            _stmt_stack[-1].append(value_811)
                            value_812 = _Cell(value_811)
                            _stmt_stack[-1].append(value_812)
                            value_813 = _Cell("open")
                            _stmt_stack[-1].append(value_813)
                            value_814 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_812, value_813)
                            _stmt_stack[-1].append(value_814)
                            local_t2p_l438_aa2616c465_814 = value_814
                            _roots.scopes[-1].append(local_t2p_l438_aa2616c465_814)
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
                            value_816 = local_t2p_l438_aa2616c465_814
                            value_817 = _Cell(value_816)
                            _stmt_stack[-1].append(value_817)
                            value_818 = "pop"
                            value_819 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_818,))
                            _stmt_stack[-1].append(value_819)
                            value_820 = _Cell(value_819)
                            _stmt_stack[-1].append(value_820)
                            value_821 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_817, value_820)
                            _stmt_stack[-1].append(value_821)
                            local_t2p_l439_3c123da189_821 = value_821
                            _roots.scopes[-1].append(local_t2p_l439_3c123da189_821)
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
                            value_823 = local_t2p_l438_aa2616c465_814
                            value_824 = _Cell(value_823)
                            _stmt_stack[-1].append(value_824)
                            value_825 = local_t2p_l439_3c123da189_821
                            value_826 = _Cell(value_825)
                            _stmt_stack[-1].append(value_826)
                            value_827 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_824, value_826)
                            _stmt_stack[-1].append(value_827)
                            local_t2p_l440_8d797c0d3a_827 = value_827
                            _roots.scopes[-1].append(local_t2p_l440_8d797c0d3a_827)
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
                        value_829 = local_t2p_l440_8d797c0d3a_827
                        value_830 = _Cell(value_829)
                        _stmt_stack[-1].append(value_830)
                        value_831 = local_t2p_l438_aa2616c465_814
                        value_832 = _Cell(value_831)
                        _stmt_stack[-1].append(value_832)
                        value_833 = local_t2p_l439_3c123da189_821
                        value_834 = _Cell(value_833)
                        _stmt_stack[-1].append(value_834)
                        with _roots.heap.scope_context:
                            try:
                                value_835 = _Vector([], 0)
                                local_t2p_l441_8510a59661_835 = _roots.bind(_Cell(value_835))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_837 = _roots.keep(local_t2p_l441_8510a59661_835)
                            value_838 = value_837
                        value_839 = _Cell(value_838)
                        _stmt_stack[-1].append(value_839)
                        value_840 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_830, value_832, value_834, value_839)
                        _stmt_stack[-1].append(value_840)
                        value_841 = value_840
                    value_810 = value_841
                else:
                    value_842 = _Cell("undefined")
                    _stmt_stack[-1].append(value_842)
                    value_843 = _Cell(True)
                    _stmt_stack[-1].append(value_843)
                    value_844 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_842, value_843)
                    _stmt_stack[-1].append(value_844)
                    value_810 = value_844
                value_845 = _Cell(value_810)
                _stmt_stack[-1].append(value_845)
                value_846 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_791, value_845)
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
                value_847 = local_t2p_l383_c3ad26a57c_35.get()
                _stmt_stack[-1].append(value_847)
                value_848 = _Cell(value_847)
                _stmt_stack[-1].append(value_848)
                value_849 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_848)
                _stmt_stack[-1].append(value_849)
                value_850 = _Cell(value_849)
                _stmt_stack[-1].append(value_850)
                value_851 = _Cell("Promise")
                _stmt_stack[-1].append(value_851)
                value_852 = _Cell(True)
                _stmt_stack[-1].append(value_852)
                value_853 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_851, value_852)
                _stmt_stack[-1].append(value_853)
                value_854 = _Cell(value_853)
                _stmt_stack[-1].append(value_854)
                value_855 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_850, value_854)
                value_856 = value_855
                value_857 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_856,))
                _stmt_stack[-1].append(value_857)
                value_858 = _Cell(value_857)
                _stmt_stack[-1].append(value_858)
                value_859 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_858)
                if value_859:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_860 = local_t2p_l383_c3ad26a57c_35.get()
                                _stmt_stack[-1].append(value_860)
                                value_861 = _Cell(value_860)
                                _stmt_stack[-1].append(value_861)
                                value_862 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_861)
                                _stmt_stack[-1].append(value_862)
                                local_t2p_l442_981916214f_862 = value_862
                                _roots.scopes[-1].append(local_t2p_l442_981916214f_862)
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
                                value_864 = local_t2p_l442_981916214f_862
                                value_865 = _Cell(value_864)
                                _stmt_stack[-1].append(value_865)
                                value_866 = "then"
                                value_867 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_866,))
                                _stmt_stack[-1].append(value_867)
                                value_868 = _Cell(value_867)
                                _stmt_stack[-1].append(value_868)
                                value_869 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_865, value_868)
                                _stmt_stack[-1].append(value_869)
                                local_t2p_l443_7cdff1acde_869 = value_869
                                _roots.scopes[-1].append(local_t2p_l443_7cdff1acde_869)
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
                                value_871 = local_t2p_l442_981916214f_862
                                value_872 = _Cell(value_871)
                                _stmt_stack[-1].append(value_872)
                                value_873 = local_t2p_l443_7cdff1acde_869
                                value_874 = _Cell(value_873)
                                _stmt_stack[-1].append(value_874)
                                value_875 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_872, value_874)
                                _stmt_stack[-1].append(value_875)
                                local_t2p_l444_0c7325cf67_875 = value_875
                                _roots.scopes[-1].append(local_t2p_l444_0c7325cf67_875)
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
                            value_877 = local_t2p_l444_0c7325cf67_875
                            value_878 = _Cell(value_877)
                            _stmt_stack[-1].append(value_878)
                            value_879 = local_t2p_l442_981916214f_862
                            value_880 = _Cell(value_879)
                            _stmt_stack[-1].append(value_880)
                            value_881 = local_t2p_l443_7cdff1acde_869
                            value_882 = _Cell(value_881)
                            _stmt_stack[-1].append(value_882)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_883 = _Cell("")
                                    _stmt_stack[-1].append(value_883)
                                    value_884 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_884)
                                    value_885 = _Cell("(r) => {\n                        if (entry)\n                            entry.issues = r.issues.length ? cloneIssues(r.issues) : NO_ISSUES;\n                        return r;\n                    }")
                                    _stmt_stack[-1].append(value_885)
                                    value_886 = _Cell(False)
                                    _stmt_stack[-1].append(value_886)
                                    value_887 = _Cell(True)
                                    _stmt_stack[-1].append(value_887)
                                    value_888 = local_t2p_l384_0b8bfe78f7_39
                                    value_889 = _Cell(value_888)
                                    _stmt_stack[-1].append(value_889)
                                    def value_890(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_cad46ea5357d.fn____npm_cache_packages_e149b34141797f1bdf_6af560f31a(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_891 = capture0.get()
                                            value_892 = _Cell(value_891)
                                            return value_890(value_892)
                                        return _Function(unit_cad46ea5357d.fn____npm_cache_packages_e149b34141797f1bdf_6af560f31a, invoke, clone, state._function_code(unit_cad46ea5357d.fn____npm_cache_packages_e149b34141797f1bdf_6af560f31a), (state, capture0,))
                                    value_893 = _roots.keep(value_890(value_889))
                                    value_894 = _Cell(value_893)
                                    _stmt_stack[-1].append(value_894)
                                    value_895 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_883, value_884, value_885, value_886, value_887, value_894)
                                    _stmt_stack[-1].append(value_895)
                                    value_896 = _Cell(value_895)
                                    _stmt_stack[-1].append(value_896)
                                    value_897 = _roots.keep(_Vector([value_896], 1))
                                    local_t2p_l445_8af2c7bced_897 = _roots.bind(_Cell(value_897))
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
                                value_899 = _roots.keep(local_t2p_l445_8af2c7bced_897)
                                value_900 = value_899
                            value_901 = _Cell(value_900)
                            _stmt_stack[-1].append(value_901)
                            value_902 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_878, value_880, value_882, value_901)
                            _stmt_stack[-1].append(value_902)
                            value_903 = value_902
                        _roots.operands[0].append(value_903)
                        return value_903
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
                else:
                    pass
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
                value_904 = local_t2p_l384_0b8bfe78f7_39
                value_905 = _Cell(value_904)
                _stmt_stack[-1].append(value_905)
                value_906 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_905)
                _stmt_stack[-1].append(value_906)
                value_907 = _Cell(value_906)
                _stmt_stack[-1].append(value_907)
                value_908 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_907)
                if value_908:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_909 = local_t2p_l384_0b8bfe78f7_39
                                value_910 = _Cell(value_909)
                                _stmt_stack[-1].append(value_910)
                                value_911 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_910)
                                _stmt_stack[-1].append(value_911)
                                local_t2p_l446_a340583acc_911 = value_911
                                _roots.scopes[-1].append(local_t2p_l446_a340583acc_911)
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
                            try:
                                value_913 = "issues"
                                value_914 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_913,))
                                local_t2p_l447_55e12650b7_914 = value_914
                                _roots.scopes[-1].append(local_t2p_l447_55e12650b7_914)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_916 = local_t2p_l383_c3ad26a57c_35.get()
                                    _stmt_stack[-1].append(value_916)
                                    value_917 = _Cell(value_916)
                                    _stmt_stack[-1].append(value_917)
                                    value_918 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_917)
                                    _stmt_stack[-1].append(value_918)
                                    value_919 = _Cell(value_918)
                                    _stmt_stack[-1].append(value_919)
                                    value_920 = _Cell("issues")
                                    _stmt_stack[-1].append(value_920)
                                    value_921 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_919, value_920)
                                    _stmt_stack[-1].append(value_921)
                                    value_922 = _Cell(value_921)
                                    _stmt_stack[-1].append(value_922)
                                    value_923 = _Cell("length")
                                    _stmt_stack[-1].append(value_923)
                                    value_924 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_922, value_923)
                                    _stmt_stack[-1].append(value_924)
                                    value_925 = _Cell(value_924)
                                    _stmt_stack[-1].append(value_925)
                                    value_926 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_925)
                                    if value_926:
                                        value_928 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_memoizer_js:574")
                                        _stmt_stack[-1].append(value_928)
                                        value_929 = _Cell("cloneIssues")
                                        _stmt_stack[-1].append(value_929)
                                        value_930 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_930)
                                        value_931 = _Cell("function cloneIssues(issues) {\n    return issues.map((iss) => (iss.path ? { ...iss, path: iss.path.slice() } : { ...iss }));\n}")
                                        _stmt_stack[-1].append(value_931)
                                        value_932 = _Cell(True)
                                        _stmt_stack[-1].append(value_932)
                                        value_933 = _Cell(True)
                                        _stmt_stack[-1].append(value_933)
                                        def value_934():
                                            def invoke(argument0, argument1, argument2, argument3):
                                                return unit_5ab74dba4ee6.fn____npm_cache_packages_e149b34141797f1bdf_5720b69d24(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                            def clone():
                                                return value_934()
                                            return _Function(unit_5ab74dba4ee6.fn____npm_cache_packages_e149b34141797f1bdf_5720b69d24, invoke, clone, state._function_code(unit_5ab74dba4ee6.fn____npm_cache_packages_e149b34141797f1bdf_5720b69d24), (state, ))
                                        value_935 = _roots.keep(value_934())
                                        value_936 = _Cell(value_935)
                                        _stmt_stack[-1].append(value_936)
                                        value_937 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_928, value_929, value_930, value_931, value_932, value_933, value_936)
                                        _stmt_stack[-1].append(value_937)
                                        value_938 = _Cell(value_937)
                                        _stmt_stack[-1].append(value_938)
                                        value_939 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_939)
                                        value_940 = _Cell(value_939)
                                        _stmt_stack[-1].append(value_940)
                                        def value_941():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_942 = local_t2p_l383_c3ad26a57c_35.get()
                                                    _stmt_stack[-1].append(value_942)
                                                    value_943 = _Cell(value_942)
                                                    _stmt_stack[-1].append(value_943)
                                                    value_944 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_943)
                                                    _stmt_stack[-1].append(value_944)
                                                    value_945 = _Cell(value_944)
                                                    _stmt_stack[-1].append(value_945)
                                                    value_946 = _Cell("issues")
                                                    _stmt_stack[-1].append(value_946)
                                                    value_947 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_945, value_946)
                                                    _stmt_stack[-1].append(value_947)
                                                    value_948 = _Cell(value_947)
                                                    _stmt_stack[-1].append(value_948)
                                                    value_949 = _roots.keep(_Vector([value_948], 1))
                                                    local_t2p_l448_5962b1b3fa_949 = _roots.bind(_Cell(value_949))
                                                value_951 = _roots.keep(local_t2p_l448_5962b1b3fa_949)
                                                value_952 = value_951
                                            return value_952
                                        value_953 = _roots.keep(value_941())
                                        value_954 = _Cell(value_953)
                                        _stmt_stack[-1].append(value_954)
                                        value_955 = _Cell("cloneIssues")
                                        _stmt_stack[-1].append(value_955)
                                        value_956 = _Cell(True)
                                        _stmt_stack[-1].append(value_956)
                                        value_957 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_938, value_940, value_954, value_955, value_956)
                                        _stmt_stack[-1].append(value_957)
                                        value_927 = value_957
                                    else:
                                        value_958 = state.global____npm_cache_packages_e149b34141797f1bdf_8bfef3d2e9.get()
                                        _stmt_stack[-1].append(value_958)
                                        value_959 = _Cell(value_958)
                                        _stmt_stack[-1].append(value_959)
                                        value_960 = _Cell("NO_ISSUES")
                                        _stmt_stack[-1].append(value_960)
                                        value_961 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_959, value_960)
                                        _stmt_stack[-1].append(value_961)
                                        value_927 = value_961
                                    local_t2p_l449_a4336b834a_961 = value_927
                                    _roots.scopes[-1].append(local_t2p_l449_a4336b834a_961)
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
                                    value_963 = local_t2p_l446_a340583acc_911
                                    value_964 = _Cell(value_963)
                                    _stmt_stack[-1].append(value_964)
                                    value_965 = local_t2p_l447_55e12650b7_914
                                    value_966 = _Cell(value_965)
                                    _stmt_stack[-1].append(value_966)
                                    value_967 = local_t2p_l449_a4336b834a_961
                                    value_968 = _Cell(value_967)
                                    _stmt_stack[-1].append(value_968)
                                    value_969 = _Cell(True)
                                    _stmt_stack[-1].append(value_969)
                                    value_970 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_964, value_966, value_968, value_969)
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
                                value_971 = local_t2p_l449_a4336b834a_961
                                value_972 = value_971
                            value_973 = _roots.keep(value_972)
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
                else:
                    pass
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
                value_974 = local_t2p_l383_c3ad26a57c_35.get()
                _stmt_stack[-1].append(value_974)
                value_975 = _Cell(value_974)
                _stmt_stack[-1].append(value_975)
                value_976 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_975)
                _stmt_stack[-1].append(value_976)
                _roots.operands[0].append(value_976)
                return value_976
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
            try:
                value_977 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_977)
                return value_977
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3db7d6d4ae = False
def fn____npm_cache_packages_e149b34141797f1bdf_3db7d6d4ae(state, local_t2p_l510_f728cb540b_0, local_t2p_l511_fda375da5f_1, local_t2p_l512_06d1e42187_2, local_t2p_l513_e75f8ec5d5_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3db7d6d4ae"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3db7d6d4ae, unit_7f73d511dcbf, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3db7d6d4ae:
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_9 as unit_7f73d511dcbf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3db7d6d4ae = True
    with state._heap.frame(state, (local_t2p_l510_f728cb540b_0, local_t2p_l511_fda375da5f_1, local_t2p_l512_06d1e42187_2, local_t2p_l513_e75f8ec5d5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l511_fda375da5f_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l513_e75f8ec5d5_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l510_f728cb540b_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l513_e75f8ec5d5_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_7f73d511dcbf.fn____npm_cache_packages_e149b34141797f1bdf_1cc304c85a(state, value_6, value_8, value_10, value_15)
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
