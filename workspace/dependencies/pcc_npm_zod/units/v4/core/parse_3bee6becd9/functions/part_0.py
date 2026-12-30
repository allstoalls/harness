# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_28f0725488 = False
def fn____npm_cache_packages_e149b34141797f1bdf_28f0725488(state, local_t2p_l80_57d75c6e32_0, local_t2p_l81_ac80d6242e_1, local_t2p_l82_620cd159b2_2, local_t2p_l83_8862fa430a_3, local_t2p_l84_b80febd6a6_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_28f0725488"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_28f0725488, unit_aec0e51b2d6e, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_28f0725488:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_3 as unit_aec0e51b2d6e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_28f0725488 = True
    with state._heap.frame(state, (local_t2p_l80_57d75c6e32_0, local_t2p_l81_ac80d6242e_1, local_t2p_l82_620cd159b2_2, local_t2p_l83_8862fa430a_3, local_t2p_l84_b80febd6a6_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l80_57d75c6e32_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l84_b80febd6a6_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l81_ac80d6242e_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l82_620cd159b2_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l84_b80febd6a6_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_aec0e51b2d6e.fn____npm_cache_packages_e149b34141797f1bdf_6579084ba4(state, value_7, value_9, value_11, value_13, value_18)
                _stmt_stack[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_01cdc5b622 = False
def fn____npm_cache_packages_e149b34141797f1bdf_01cdc5b622(state, local_t2p_l140_e536a2cffc_0, local_t2p_l141_870182163f_1, local_t2p_l142_7614050236_2) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_01cdc5b622"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_01cdc5b622, unit_a28d0c353178, unit_ac73ed8aef22, unit_aec0e51b2d6e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_01cdc5b622:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_3 as unit_aec0e51b2d6e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_01cdc5b622 = True
    with state._heap.frame(state, (local_t2p_l140_e536a2cffc_0, local_t2p_l141_870182163f_1, local_t2p_l142_7614050236_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l142_7614050236_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l142_7614050236_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("result_1191")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("value")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_13)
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
                value_15 = local_t2p_l142_7614050236_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l140_e536a2cffc_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l141_870182163f_1.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1):
                    def invoke(argument2):
                        return unit_aec0e51b2d6e.fn____npm_cache_packages_e149b34141797f1bdf_1c597ed479(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _storage._copy_e18b50ad06c684(value_22, True)
                        value_24 = _Cell(value_23)
                        value_25 = capture1.get()
                        value_26 = _Cell(value_25)
                        return value_21(value_24, value_26)
                    return _Function(unit_aec0e51b2d6e.fn____npm_cache_packages_e149b34141797f1bdf_1c597ed479, invoke, clone, state._function_code(unit_aec0e51b2d6e.fn____npm_cache_packages_e149b34141797f1bdf_1c597ed479), (state, capture0, capture1,))
                value_27 = _roots.keep(value_21(value_18, value_20))
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_16, value_28)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_790e8d9f1a = False
def fn____npm_cache_packages_e149b34141797f1bdf_790e8d9f1a(state, local_t2p_l161_56399994a4_0, local_t2p_l162_8080691cd2_1, local_t2p_l163_2b47db7f96_2, local_t2p_l164_eedf7b2887_3, local_t2p_l165_e9f40e69ab_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_790e8d9f1a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_790e8d9f1a, unit_05c5b9600a1d, unit_27fa1200fdb8, unit_5f1acd6a945c, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_790e8d9f1a:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_790e8d9f1a = True
    with state._heap.frame(state, (local_t2p_l161_56399994a4_0, local_t2p_l162_8080691cd2_1, local_t2p_l163_2b47db7f96_2, local_t2p_l164_eedf7b2887_3, local_t2p_l165_e9f40e69ab_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l166_17780fbaaa_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l166_17780fbaaa_8)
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
                        value_10 = local_t2p_l166_17780fbaaa_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "finalizeIssue"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l167_539316a31d_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l167_539316a31d_15)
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
                        value_17 = local_t2p_l166_17780fbaaa_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l167_539316a31d_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l168_b0cb593167_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l168_b0cb593167_21)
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
                    value_23 = local_t2p_l168_b0cb593167_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l166_17780fbaaa_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l167_539316a31d_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_29 = local_t2p_l165_e9f40e69ab_4.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l161_56399994a4_0.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_35 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    local_t2p_l169_cfb1510321_37 = value_37
                                    _roots.scopes[-1].append(local_t2p_l169_cfb1510321_37)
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
                                    value_39 = local_t2p_l169_cfb1510321_37
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = "config"
                                    value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_40, value_43)
                                    _stmt_stack[-1].append(value_44)
                                    local_t2p_l170_ee05324780_44 = value_44
                                    _roots.scopes[-1].append(local_t2p_l170_ee05324780_44)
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
                                    value_46 = local_t2p_l169_cfb1510321_37
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = local_t2p_l170_ee05324780_44
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_47, value_49)
                                    _stmt_stack[-1].append(value_50)
                                    local_t2p_l171_a234491217_50 = value_50
                                    _roots.scopes[-1].append(local_t2p_l171_a234491217_50)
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
                                value_52 = local_t2p_l171_a234491217_50
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = local_t2p_l169_cfb1510321_37
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = local_t2p_l170_ee05324780_44
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                with _roots.heap.scope_context:
                                    try:
                                        value_58 = _Vector([], 0)
                                        local_t2p_l172_329f1406cf_58 = _roots.bind(_Cell(value_58))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_60 = _roots.keep(local_t2p_l172_329f1406cf_58)
                                    value_61 = value_60
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_53, value_55, value_57, value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = value_63
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = _roots.keep(_Vector([value_30, value_34, value_65], 3))
                            local_t2p_l173_06567c6827_66 = _roots.bind(_Cell(value_66))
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
                        value_68 = _roots.keep(local_t2p_l173_06567c6827_66)
                        value_69 = value_68
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    value_71 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = value_71
                _roots.operands[0].append(value_72)
                return value_72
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6d3c7f0668 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6d3c7f0668(state, local_t2p_l198_da5bf2b888_0, local_t2p_l199_7c77063e68_1, local_t2p_l200_41909c15b8_2) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6d3c7f0668"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d3c7f0668, unit_9d4e3b4a2f2b, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d3c7f0668:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_8 as unit_9d4e3b4a2f2b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d3c7f0668 = True
    with state._heap.frame(state, (local_t2p_l198_da5bf2b888_0, local_t2p_l199_7c77063e68_1, local_t2p_l200_41909c15b8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l200_41909c15b8_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l200_41909c15b8_2.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l201_6cec617665_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l201_6cec617665_8)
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
                        value_10 = local_t2p_l200_41909c15b8_2.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("result_1191")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l201_6cec617665_8
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_14, value_16)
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
                    value_18 = local_t2p_l201_6cec617665_8
                    value_19 = value_18
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_20)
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
                value_22 = local_t2p_l200_41909c15b8_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l198_da5bf2b888_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l199_7c77063e68_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                def value_28(capture0, capture1):
                    def invoke(argument2):
                        return unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_a038639ede(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_29 = capture0.get()
                        value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                        value_31 = _Cell(value_30)
                        value_32 = capture1.get()
                        value_33 = _Cell(value_32)
                        return value_28(value_31, value_33)
                    return _Function(unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_a038639ede, invoke, clone, state._function_code(unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_a038639ede), (state, capture0, capture1,))
                value_34 = _roots.keep(value_28(value_25, value_27))
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_23, value_35)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_18e025a355 = False
def fn____npm_cache_packages_e149b34141797f1bdf_18e025a355(state, local_t2p_l252_8ef0626be3_0, local_t2p_l253_976a7ba71d_1, local_t2p_l254_9eb1c5a67d_2) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_18e025a355"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_18e025a355, unit_a28d0c353178, unit_aec0e51b2d6e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_18e025a355:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_3 as unit_aec0e51b2d6e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_18e025a355 = True
    with state._heap.frame(state, (local_t2p_l252_8ef0626be3_0, local_t2p_l253_976a7ba71d_1, local_t2p_l254_9eb1c5a67d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l254_9eb1c5a67d_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l254_9eb1c5a67d_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("@t2:async:1082:1087:parameterInput")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_10)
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
                value_12 = local_t2p_l254_9eb1c5a67d_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l252_8ef0626be3_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l253_976a7ba71d_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_aec0e51b2d6e.fn____npm_cache_packages_e149b34141797f1bdf_3ed4c2cca7(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                        value_21 = _Cell(value_20)
                        value_22 = capture1.get()
                        value_23 = _Cell(value_22)
                        return value_18(value_21, value_23)
                    return _Function(unit_aec0e51b2d6e.fn____npm_cache_packages_e149b34141797f1bdf_3ed4c2cca7, invoke, clone, state._function_code(unit_aec0e51b2d6e.fn____npm_cache_packages_e149b34141797f1bdf_3ed4c2cca7), (state, capture0, capture1,))
                value_24 = _roots.keep(value_18(value_15, value_17))
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_25)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f4f9225ee3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f4f9225ee3(state, local_t2p_l300_5837fcac6d_0, local_t2p_l301_ffbfeb1fe0_1, local_t2p_l302_10e8864d93_2, local_t2p_l303_3e82642130_3, local_t2p_l304_f7bf752b09_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f4f9225ee3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f4f9225ee3, unit_02428befb117, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f4f9225ee3:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_a as unit_02428befb117
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f4f9225ee3 = True
    with state._heap.frame(state, (local_t2p_l300_5837fcac6d_0, local_t2p_l301_ffbfeb1fe0_1, local_t2p_l302_10e8864d93_2, local_t2p_l303_3e82642130_3, local_t2p_l304_f7bf752b09_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l300_5837fcac6d_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l304_f7bf752b09_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l301_ffbfeb1fe0_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l302_10e8864d93_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l304_f7bf752b09_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l304_f7bf752b09_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l304_f7bf752b09_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(2.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_ed7b2b3493(state, value_7, value_9, value_11, value_13, value_18, value_23, value_28)
                _stmt_stack[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7e55e8776a = False
def fn____npm_cache_packages_e149b34141797f1bdf_7e55e8776a(state, local_t2p_l309_1a90556cb8_0, local_t2p_l310_3975a271aa_1, local_t2p_l311_53ad2dc0e0_2, local_t2p_l312_ab6f8b126c_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7e55e8776a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7e55e8776a, unit_aec0e51b2d6e, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7e55e8776a:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_3 as unit_aec0e51b2d6e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7e55e8776a = True
    with state._heap.frame(state, (local_t2p_l309_1a90556cb8_0, local_t2p_l310_3975a271aa_1, local_t2p_l311_53ad2dc0e0_2, local_t2p_l312_ab6f8b126c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l312_ab6f8b126c_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l309_1a90556cb8_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l310_3975a271aa_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l312_ab6f8b126c_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_aec0e51b2d6e.fn____npm_cache_packages_e149b34141797f1bdf_047d04fb69(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8991815dc2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8991815dc2(state, local_t2p_l531_fc838e851f_0, local_t2p_l532_691e756ac2_1, local_t2p_l533_ecda6dd5e5_2, local_t2p_l534_4bfc2a95c8_3, local_t2p_l535_ce7ac7303c_4, local_t2p_l536_9efe786c56_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8991815dc2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8991815dc2, unit_c5fed1039dd5, unit_e3124f21a6ed
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8991815dc2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_2 as unit_e3124f21a6ed
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8991815dc2 = True
    with state._heap.frame(state, (local_t2p_l531_fc838e851f_0, local_t2p_l532_691e756ac2_1, local_t2p_l533_ecda6dd5e5_2, local_t2p_l534_4bfc2a95c8_3, local_t2p_l535_ce7ac7303c_4, local_t2p_l536_9efe786c56_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l531_fc838e851f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l532_691e756ac2_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l536_9efe786c56_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l533_ecda6dd5e5_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l534_4bfc2a95c8_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l536_9efe786c56_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l536_9efe786c56_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l536_9efe786c56_5.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(2.0)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l536_9efe786c56_5.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(3.0)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_e3124f21a6ed.fn____npm_cache_packages_e149b34141797f1bdf_fc36d9c395(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26, value_31, value_36)
                _stmt_stack[-1].append(value_37)
                _roots.operands[0].append(value_37)
                return value_37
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6f8036f4fd = False
def fn____npm_cache_packages_e149b34141797f1bdf_6f8036f4fd(state, local_t2p_l727_e2574c6b2b_0, local_t2p_l728_caa1846780_1) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6f8036f4fd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f8036f4fd, unit_a28d0c353178, unit_fb5019f0c468
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f8036f4fd:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_4 as unit_fb5019f0c468
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f8036f4fd = True
    with state._heap.frame(state, (local_t2p_l727_e2574c6b2b_0, local_t2p_l728_caa1846780_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l728_caa1846780_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("ctx_7828")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l728_caa1846780_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, value_5, value_9)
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
                value_11 = local_t2p_l728_caa1846780_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l727_e2574c6b2b_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_641576b4bb(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _storage._copy_e18b50ad06c684(value_16, True)
                        value_18 = _Cell(value_17)
                        return value_15(value_18)
                    return _Function(unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_641576b4bb, invoke, clone, state._function_code(unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_641576b4bb), (state, capture0,))
                value_19 = _roots.keep(value_15(value_14))
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_440fefb8e2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_440fefb8e2(state, local_t2p_l735_f2e3b34d93_0, local_t2p_l736_ceda6febf0_1) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_440fefb8e2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_440fefb8e2, unit_a1cb8cd74ab7, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_440fefb8e2:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_b as unit_a1cb8cd74ab7
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_440fefb8e2 = True
    with state._heap.frame(state, (local_t2p_l735_f2e3b34d93_0, local_t2p_l736_ceda6febf0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l736_ceda6febf0_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("_ctx_7807")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l736_ceda6febf0_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, value_5, value_9)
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
                value_11 = local_t2p_l736_ceda6febf0_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l735_f2e3b34d93_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_a1cb8cd74ab7.fn____npm_cache_packages_e149b34141797f1bdf_0dc2fe66ef(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _storage._copy_e18b50ad06c684(value_16, True)
                        value_18 = _Cell(value_17)
                        return value_15(value_18)
                    return _Function(unit_a1cb8cd74ab7.fn____npm_cache_packages_e149b34141797f1bdf_0dc2fe66ef, invoke, clone, state._function_code(unit_a1cb8cd74ab7.fn____npm_cache_packages_e149b34141797f1bdf_0dc2fe66ef), (state, capture0,))
                value_19 = _roots.keep(value_15(value_14))
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_20)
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
