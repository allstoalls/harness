# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_27aea1f8f4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_27aea1f8f4(state, local_t2p_l169_cfb1510321_0, local_t2p_l170_ee05324780_1, local_t2p_l171_a234491217_2, local_t2p_l172_329f1406cf_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_27aea1f8f4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_27aea1f8f4, unit_232313f05355, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_27aea1f8f4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_27aea1f8f4 = True
    with state._heap.frame(state, (local_t2p_l169_cfb1510321_0, local_t2p_l170_ee05324780_1, local_t2p_l171_a234491217_2, local_t2p_l172_329f1406cf_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l172_329f1406cf_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = 1.0
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_7,))
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_6, value_9)
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_13)
                if value_14:
                    value_16 = "element"
                    value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                    _stmt_stack[-1].append(value_17)
                    value_15 = value_17
                else:
                    value_18 = "elements"
                    value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                    _stmt_stack[-1].append(value_19)
                    value_15 = value_19
                _roots.operands[0].append(value_15)
                return value_15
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
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_20)
                return value_20
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8d95045146 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8d95045146(state, local_t2p_l1192_c7aab0fa79_0, local_t2p_l1193_dbd913d0dd_1, local_t2p_l1194_eb8a6869ea_2, local_t2p_l1195_3eea0226e0_3, local_t2p_l1196_a0afc2fcaa_4, local_t2p_l1197_7d28133d04_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8d95045146"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8d95045146, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8d95045146:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8d95045146 = True
    with state._heap.frame(state, (local_t2p_l1192_c7aab0fa79_0, local_t2p_l1193_dbd913d0dd_1, local_t2p_l1194_eb8a6869ea_2, local_t2p_l1195_3eea0226e0_3, local_t2p_l1196_a0afc2fcaa_4, local_t2p_l1197_7d28133d04_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("value")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l1198_5d4ea10ee2_9 = _roots.bind(_Cell(value_9))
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
                value_11 = _Cell("keys")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l1199_490996e109_13 = value_13
                _roots.scopes[-1].append(local_t2p_l1199_490996e109_13)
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
                value_15 = local_t2p_l1198_5d4ea10ee2_9.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1197_7d28133d04_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("value")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_21)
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
                        value_23 = local_t2p_l1198_5d4ea10ee2_9.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_26)
                        value_28 = value_27
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = "object"
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_30, value_33)
                        value_35 = not (value_34)
                        value_36 = value_35
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_36,))
                        _stmt_stack[-1].append(value_37)
                        local_t2p_l1200_450631a926_37 = _roots.bind(_Cell(value_37))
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
                        while True:
                            try:
                                value_39 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_39:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_40 = local_t2p_l1200_450631a926_37.get()
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_41)
                                    value_43 = not (value_42)
                                    if value_43:
                                        def value_44():
                                            _stmt_stack.append([])
                                            try:
                                                value_45 = local_t2p_l1198_5d4ea10ee2_9.get()
                                                _stmt_stack[-1].append(value_45)
                                                value_46 = _Cell(value_45)
                                                _stmt_stack[-1].append(value_46)
                                                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46)
                                                _stmt_stack[-1].append(value_47)
                                                value_48 = _Cell(value_47)
                                                _stmt_stack[-1].append(value_48)
                                                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                _stmt_stack[-1].append(value_49)
                                                value_50 = _Cell(value_49)
                                                _stmt_stack[-1].append(value_50)
                                                value_51 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_48, value_50)
                                                value_52 = value_51
                                                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_52,))
                                                _stmt_stack[-1].append(value_53)
                                                local_t2p_l1200_450631a926_37.value = value_53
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
                                        value_44()
                                    else:
                                        def value_54():
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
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
                                        value_54()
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
                                    value_55 = local_t2p_l1200_450631a926_37.get()
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_56)
                                    value_58 = not (value_57)
                                    if value_58:
                                        def value_59():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_60 = _Cell("Array")
                                                        _stmt_stack[-1].append(value_60)
                                                        value_61 = _Cell(True)
                                                        _stmt_stack[-1].append(value_61)
                                                        value_62 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_60, value_61)
                                                        _stmt_stack[-1].append(value_62)
                                                        local_t2p_l1201_bfcf2f5176_62 = value_62
                                                        _roots.scopes[-1].append(local_t2p_l1201_bfcf2f5176_62)
                                                    with _roots.heap.statement_context:
                                                        value_64 = local_t2p_l1201_bfcf2f5176_62
                                                        value_65 = _Cell(value_64)
                                                        _stmt_stack[-1].append(value_65)
                                                        value_66 = "isArray"
                                                        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
                                                        _stmt_stack[-1].append(value_67)
                                                        value_68 = _Cell(value_67)
                                                        _stmt_stack[-1].append(value_68)
                                                        value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_65, value_68)
                                                        _stmt_stack[-1].append(value_69)
                                                        local_t2p_l1202_1dbed34ea7_69 = value_69
                                                        _roots.scopes[-1].append(local_t2p_l1202_1dbed34ea7_69)
                                                    with _roots.heap.statement_context:
                                                        value_71 = local_t2p_l1201_bfcf2f5176_62
                                                        value_72 = _Cell(value_71)
                                                        _stmt_stack[-1].append(value_72)
                                                        value_73 = local_t2p_l1202_1dbed34ea7_69
                                                        value_74 = _Cell(value_73)
                                                        _stmt_stack[-1].append(value_74)
                                                        value_75 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_72, value_74)
                                                        _stmt_stack[-1].append(value_75)
                                                        local_t2p_l1203_39f90e2dc3_75 = value_75
                                                        _roots.scopes[-1].append(local_t2p_l1203_39f90e2dc3_75)
                                                    value_77 = local_t2p_l1203_39f90e2dc3_75
                                                    value_78 = _Cell(value_77)
                                                    _stmt_stack[-1].append(value_78)
                                                    value_79 = local_t2p_l1201_bfcf2f5176_62
                                                    value_80 = _Cell(value_79)
                                                    _stmt_stack[-1].append(value_80)
                                                    value_81 = local_t2p_l1202_1dbed34ea7_69
                                                    value_82 = _Cell(value_81)
                                                    _stmt_stack[-1].append(value_82)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_83 = local_t2p_l1198_5d4ea10ee2_9.get()
                                                            _stmt_stack[-1].append(value_83)
                                                            value_84 = _Cell(value_83)
                                                            _stmt_stack[-1].append(value_84)
                                                            value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_84)
                                                            _stmt_stack[-1].append(value_85)
                                                            value_86 = _Cell(value_85)
                                                            _stmt_stack[-1].append(value_86)
                                                            value_87 = _roots.keep(_Vector([value_86], 1))
                                                            local_t2p_l1204_5d71d4aaad_87 = _roots.bind(_Cell(value_87))
                                                        value_89 = _roots.keep(local_t2p_l1204_5d71d4aaad_87)
                                                        value_90 = value_89
                                                    value_91 = _Cell(value_90)
                                                    _stmt_stack[-1].append(value_91)
                                                    value_92 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_78, value_80, value_82, value_91)
                                                    _stmt_stack[-1].append(value_92)
                                                    value_93 = value_92
                                                local_t2p_l1200_450631a926_37.value = value_93
                                        value_59()
                                    else:
                                        def value_94():
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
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
                                        value_94()
                                _stmt_stack.append([])
                                try:
                                    raise _Break()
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
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                pass
                            except _Continue:
                                continue
                            except _Break:
                                break
                    value_95 = local_t2p_l1200_450631a926_37.get()
                    _stmt_stack[-1].append(value_95)
                    value_96 = value_95
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_97)
                if value_98:
                    _stmt_stack.append([])
                    try:
                        value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_99)
                        raise _Return(value_99)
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
                value_100 = local_t2p_l1199_490996e109_13
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_102 = _Cell("Object")
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(True)
                        _stmt_stack[-1].append(value_103)
                        value_104 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_102, value_103)
                        _stmt_stack[-1].append(value_104)
                        local_t2p_l1205_51ff5ca962_104 = value_104
                        _roots.scopes[-1].append(local_t2p_l1205_51ff5ca962_104)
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
                        value_106 = local_t2p_l1205_51ff5ca962_104
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = "getOwnPropertyNames"
                        value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_108,))
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_107, value_110)
                        _stmt_stack[-1].append(value_111)
                        local_t2p_l1206_497353d60a_111 = value_111
                        _roots.scopes[-1].append(local_t2p_l1206_497353d60a_111)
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
                        value_113 = local_t2p_l1205_51ff5ca962_104
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = local_t2p_l1206_497353d60a_111
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_114, value_116)
                        _stmt_stack[-1].append(value_117)
                        local_t2p_l1207_58134b0d4f_117 = value_117
                        _roots.scopes[-1].append(local_t2p_l1207_58134b0d4f_117)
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
                    value_119 = local_t2p_l1207_58134b0d4f_117
                    value_120 = _Cell(value_119)
                    _stmt_stack[-1].append(value_120)
                    value_121 = local_t2p_l1205_51ff5ca962_104
                    value_122 = _Cell(value_121)
                    _stmt_stack[-1].append(value_122)
                    value_123 = local_t2p_l1206_497353d60a_111
                    value_124 = _Cell(value_123)
                    _stmt_stack[-1].append(value_124)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_125 = local_t2p_l1198_5d4ea10ee2_9.get()
                            _stmt_stack[-1].append(value_125)
                            value_126 = _Cell(value_125)
                            _stmt_stack[-1].append(value_126)
                            value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_126)
                            _stmt_stack[-1].append(value_127)
                            value_128 = _Cell(value_127)
                            _stmt_stack[-1].append(value_128)
                            value_129 = _roots.keep(_Vector([value_128], 1))
                            local_t2p_l1208_bb5100fe78_129 = _roots.bind(_Cell(value_129))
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
                        value_131 = _roots.keep(local_t2p_l1208_bb5100fe78_129)
                        value_132 = value_131
                    value_133 = _Cell(value_132)
                    _stmt_stack[-1].append(value_133)
                    value_134 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_120, value_122, value_124, value_133)
                    _stmt_stack[-1].append(value_134)
                    value_135 = value_134
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_101, value_136)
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
                    _stmt_stack.append([])
                    try:
                        value_138 = local_t2p_l1193_dbd913d0dd_1.get()
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = _Cell("minProperties")
                        _stmt_stack[-1].append(value_140)
                        value_141 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_139, value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = _Cell(value_141)
                        _stmt_stack[-1].append(value_142)
                        value_143 = _Cell("undefined")
                        _stmt_stack[-1].append(value_143)
                        value_144 = _Cell(True)
                        _stmt_stack[-1].append(value_144)
                        value_145 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_143, value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = _Cell(value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_142, value_146)
                        value_148 = not (value_147)
                        value_149 = value_148
                        value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_149,))
                        _stmt_stack[-1].append(value_150)
                        local_t2p_l1209_2e2e786e38_150 = value_150
                        _roots.scopes[-1].append(local_t2p_l1209_2e2e786e38_150)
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
                    value_152 = local_t2p_l1209_2e2e786e38_150
                    value_153 = _Cell(value_152)
                    _stmt_stack[-1].append(value_153)
                    value_154 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_153)
                    if value_154:
                        value_156 = local_t2p_l1199_490996e109_13
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_157)
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = _Cell("length")
                        _stmt_stack[-1].append(value_160)
                        value_161 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_159, value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = local_t2p_l1193_dbd913d0dd_1.get()
                        _stmt_stack[-1].append(value_163)
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = _Cell("minProperties")
                        _stmt_stack[-1].append(value_165)
                        value_166 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_164, value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = _Cell(value_166)
                        _stmt_stack[-1].append(value_167)
                        value_168 = _Cell("Lt")
                        _stmt_stack[-1].append(value_168)
                        value_169 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_162, value_167, value_168)
                        value_170 = value_169
                        value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_170,))
                        _stmt_stack[-1].append(value_171)
                        value_155 = value_171
                    else:
                        value_172 = local_t2p_l1209_2e2e786e38_150
                        value_155 = value_172
                    value_173 = _roots.keep(value_155)
                value_174 = _Cell(value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_174)
                if value_175:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_176 = local_t2p_l1197_7d28133d04_5.get()
                                _stmt_stack[-1].append(value_176)
                                value_177 = _Cell(value_176)
                                _stmt_stack[-1].append(value_177)
                                value_178 = _Cell("issues")
                                _stmt_stack[-1].append(value_178)
                                value_179 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_177, value_178)
                                _stmt_stack[-1].append(value_179)
                                local_t2p_l1210_f2562269ef_179 = value_179
                                _roots.scopes[-1].append(local_t2p_l1210_f2562269ef_179)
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
                                value_181 = local_t2p_l1210_f2562269ef_179
                                value_182 = _Cell(value_181)
                                _stmt_stack[-1].append(value_182)
                                value_183 = "push"
                                value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_183,))
                                _stmt_stack[-1].append(value_184)
                                value_185 = _Cell(value_184)
                                _stmt_stack[-1].append(value_185)
                                value_186 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_182, value_185)
                                _stmt_stack[-1].append(value_186)
                                local_t2p_l1211_2004cbb1f3_186 = value_186
                                _roots.scopes[-1].append(local_t2p_l1211_2004cbb1f3_186)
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
                                value_188 = local_t2p_l1210_f2562269ef_179
                                value_189 = _Cell(value_188)
                                _stmt_stack[-1].append(value_189)
                                value_190 = local_t2p_l1211_2004cbb1f3_186
                                value_191 = _Cell(value_190)
                                _stmt_stack[-1].append(value_191)
                                value_192 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_189, value_191)
                                _stmt_stack[-1].append(value_192)
                                local_t2p_l1212_1a9f128058_192 = value_192
                                _roots.scopes[-1].append(local_t2p_l1212_1a9f128058_192)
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
                            value_194 = local_t2p_l1212_1a9f128058_192
                            value_195 = _Cell(value_194)
                            _stmt_stack[-1].append(value_195)
                            value_196 = local_t2p_l1210_f2562269ef_179
                            value_197 = _Cell(value_196)
                            _stmt_stack[-1].append(value_197)
                            value_198 = local_t2p_l1211_2004cbb1f3_186
                            value_199 = _Cell(value_198)
                            _stmt_stack[-1].append(value_199)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_200 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_200)
                                            local_t2p_l1213_2ffbcadcdd_200 = value_200
                                            _roots.scopes[-1].append(local_t2p_l1213_2ffbcadcdd_200)
                                        with _roots.heap.statement_context:
                                            value_202 = local_t2p_l1213_2ffbcadcdd_200
                                            value_203 = _Cell(value_202)
                                            _stmt_stack[-1].append(value_203)
                                            value_204 = _Cell("origin")
                                            _stmt_stack[-1].append(value_204)
                                            value_205 = "object"
                                            value_206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_205,))
                                            _stmt_stack[-1].append(value_206)
                                            value_207 = _Cell(value_206)
                                            _stmt_stack[-1].append(value_207)
                                            value_208 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_203, value_204, value_207)
                                        with _roots.heap.statement_context:
                                            value_209 = local_t2p_l1213_2ffbcadcdd_200
                                            value_210 = _Cell(value_209)
                                            _stmt_stack[-1].append(value_210)
                                            value_211 = _Cell("code")
                                            _stmt_stack[-1].append(value_211)
                                            value_212 = "too_small"
                                            value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_212,))
                                            _stmt_stack[-1].append(value_213)
                                            value_214 = _Cell(value_213)
                                            _stmt_stack[-1].append(value_214)
                                            value_215 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_210, value_211, value_214)
                                        with _roots.heap.statement_context:
                                            value_216 = local_t2p_l1213_2ffbcadcdd_200
                                            value_217 = _Cell(value_216)
                                            _stmt_stack[-1].append(value_217)
                                            value_218 = _Cell("minimum")
                                            _stmt_stack[-1].append(value_218)
                                            value_219 = local_t2p_l1193_dbd913d0dd_1.get()
                                            _stmt_stack[-1].append(value_219)
                                            value_220 = _Cell(value_219)
                                            _stmt_stack[-1].append(value_220)
                                            value_221 = _Cell("minProperties")
                                            _stmt_stack[-1].append(value_221)
                                            value_222 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_220, value_221)
                                            _stmt_stack[-1].append(value_222)
                                            value_223 = _Cell(value_222)
                                            _stmt_stack[-1].append(value_223)
                                            value_224 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_217, value_218, value_223)
                                        with _roots.heap.statement_context:
                                            value_225 = local_t2p_l1213_2ffbcadcdd_200
                                            value_226 = _Cell(value_225)
                                            _stmt_stack[-1].append(value_226)
                                            value_227 = _Cell("inclusive")
                                            _stmt_stack[-1].append(value_227)
                                            value_228 = True
                                            value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_228,))
                                            _stmt_stack[-1].append(value_229)
                                            value_230 = _Cell(value_229)
                                            _stmt_stack[-1].append(value_230)
                                            value_231 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_226, value_227, value_230)
                                        with _roots.heap.statement_context:
                                            value_232 = local_t2p_l1213_2ffbcadcdd_200
                                            value_233 = _Cell(value_232)
                                            _stmt_stack[-1].append(value_233)
                                            value_234 = _Cell("message")
                                            _stmt_stack[-1].append(value_234)
                                            value_235 = "Too small: expected object to have >="
                                            value_236 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_235,))
                                            _stmt_stack[-1].append(value_236)
                                            value_237 = _Cell(value_236)
                                            _stmt_stack[-1].append(value_237)
                                            value_238 = local_t2p_l1193_dbd913d0dd_1.get()
                                            _stmt_stack[-1].append(value_238)
                                            value_239 = _Cell(value_238)
                                            _stmt_stack[-1].append(value_239)
                                            value_240 = _Cell("minProperties")
                                            _stmt_stack[-1].append(value_240)
                                            value_241 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_239, value_240)
                                            _stmt_stack[-1].append(value_241)
                                            value_242 = _Cell(value_241)
                                            _stmt_stack[-1].append(value_242)
                                            value_243 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_242)
                                            _stmt_stack[-1].append(value_243)
                                            value_244 = _Cell(value_243)
                                            _stmt_stack[-1].append(value_244)
                                            value_245 = " properties"
                                            value_246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_245,))
                                            _stmt_stack[-1].append(value_246)
                                            value_247 = _Cell(value_246)
                                            _stmt_stack[-1].append(value_247)
                                            value_248 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_244, value_247)
                                            _stmt_stack[-1].append(value_248)
                                            value_249 = _Cell(value_248)
                                            _stmt_stack[-1].append(value_249)
                                            value_250 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_237, value_249)
                                            _stmt_stack[-1].append(value_250)
                                            value_251 = _Cell(value_250)
                                            _stmt_stack[-1].append(value_251)
                                            value_252 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_233, value_234, value_251)
                                        with _roots.heap.statement_context:
                                            value_253 = local_t2p_l1213_2ffbcadcdd_200
                                            value_254 = _Cell(value_253)
                                            _stmt_stack[-1].append(value_254)
                                            value_255 = _Cell("input")
                                            _stmt_stack[-1].append(value_255)
                                            value_256 = local_t2p_l1198_5d4ea10ee2_9.get()
                                            _stmt_stack[-1].append(value_256)
                                            value_257 = _Cell(value_256)
                                            _stmt_stack[-1].append(value_257)
                                            value_258 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_257)
                                            _stmt_stack[-1].append(value_258)
                                            value_259 = _Cell(value_258)
                                            _stmt_stack[-1].append(value_259)
                                            value_260 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_254, value_255, value_259)
                                        with _roots.heap.statement_context:
                                            value_261 = local_t2p_l1213_2ffbcadcdd_200
                                            value_262 = _Cell(value_261)
                                            _stmt_stack[-1].append(value_262)
                                            value_263 = _Cell("inst")
                                            _stmt_stack[-1].append(value_263)
                                            value_264 = local_t2p_l1192_c7aab0fa79_0.get()
                                            _stmt_stack[-1].append(value_264)
                                            value_265 = _Cell(value_264)
                                            _stmt_stack[-1].append(value_265)
                                            value_266 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_262, value_263, value_265)
                                        with _roots.heap.statement_context:
                                            value_267 = local_t2p_l1213_2ffbcadcdd_200
                                            value_268 = _Cell(value_267)
                                            _stmt_stack[-1].append(value_268)
                                            value_269 = _Cell("continue")
                                            _stmt_stack[-1].append(value_269)
                                            value_270 = True
                                            value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_270,))
                                            _stmt_stack[-1].append(value_271)
                                            value_272 = _Cell(value_271)
                                            _stmt_stack[-1].append(value_272)
                                            value_273 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_268, value_269, value_272)
                                        value_274 = local_t2p_l1213_2ffbcadcdd_200
                                        value_275 = value_274
                                    value_276 = _Cell(value_275)
                                    _stmt_stack[-1].append(value_276)
                                    value_277 = _roots.keep(_Vector([value_276], 1))
                                    local_t2p_l1214_d0c12f42cc_277 = _roots.bind(_Cell(value_277))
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
                                value_279 = _roots.keep(local_t2p_l1214_d0c12f42cc_277)
                                value_280 = value_279
                            value_281 = _Cell(value_280)
                            _stmt_stack[-1].append(value_281)
                            value_282 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_195, value_197, value_199, value_281)
                            _stmt_stack[-1].append(value_282)
                            value_283 = value_282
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_284 = local_t2p_l1193_dbd913d0dd_1.get()
                        _stmt_stack[-1].append(value_284)
                        value_285 = _Cell(value_284)
                        _stmt_stack[-1].append(value_285)
                        value_286 = _Cell("maxProperties")
                        _stmt_stack[-1].append(value_286)
                        value_287 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_285, value_286)
                        _stmt_stack[-1].append(value_287)
                        value_288 = _Cell(value_287)
                        _stmt_stack[-1].append(value_288)
                        value_289 = _Cell("undefined")
                        _stmt_stack[-1].append(value_289)
                        value_290 = _Cell(True)
                        _stmt_stack[-1].append(value_290)
                        value_291 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_289, value_290)
                        _stmt_stack[-1].append(value_291)
                        value_292 = _Cell(value_291)
                        _stmt_stack[-1].append(value_292)
                        value_293 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_288, value_292)
                        value_294 = not (value_293)
                        value_295 = value_294
                        value_296 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_295,))
                        _stmt_stack[-1].append(value_296)
                        local_t2p_l1215_3a5ab4ce02_296 = value_296
                        _roots.scopes[-1].append(local_t2p_l1215_3a5ab4ce02_296)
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
                    value_298 = local_t2p_l1215_3a5ab4ce02_296
                    value_299 = _Cell(value_298)
                    _stmt_stack[-1].append(value_299)
                    value_300 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_299)
                    if value_300:
                        value_302 = local_t2p_l1199_490996e109_13
                        value_303 = _Cell(value_302)
                        _stmt_stack[-1].append(value_303)
                        value_304 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_303)
                        _stmt_stack[-1].append(value_304)
                        value_305 = _Cell(value_304)
                        _stmt_stack[-1].append(value_305)
                        value_306 = _Cell("length")
                        _stmt_stack[-1].append(value_306)
                        value_307 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_305, value_306)
                        _stmt_stack[-1].append(value_307)
                        value_308 = _Cell(value_307)
                        _stmt_stack[-1].append(value_308)
                        value_309 = local_t2p_l1193_dbd913d0dd_1.get()
                        _stmt_stack[-1].append(value_309)
                        value_310 = _Cell(value_309)
                        _stmt_stack[-1].append(value_310)
                        value_311 = _Cell("maxProperties")
                        _stmt_stack[-1].append(value_311)
                        value_312 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_310, value_311)
                        _stmt_stack[-1].append(value_312)
                        value_313 = _Cell(value_312)
                        _stmt_stack[-1].append(value_313)
                        value_314 = _Cell("Gt")
                        _stmt_stack[-1].append(value_314)
                        value_315 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_308, value_313, value_314)
                        value_316 = value_315
                        value_317 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_316,))
                        _stmt_stack[-1].append(value_317)
                        value_301 = value_317
                    else:
                        value_318 = local_t2p_l1215_3a5ab4ce02_296
                        value_301 = value_318
                    value_319 = _roots.keep(value_301)
                value_320 = _Cell(value_319)
                _stmt_stack[-1].append(value_320)
                value_321 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_320)
                if value_321:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_322 = local_t2p_l1197_7d28133d04_5.get()
                                _stmt_stack[-1].append(value_322)
                                value_323 = _Cell(value_322)
                                _stmt_stack[-1].append(value_323)
                                value_324 = _Cell("issues")
                                _stmt_stack[-1].append(value_324)
                                value_325 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_323, value_324)
                                _stmt_stack[-1].append(value_325)
                                local_t2p_l1216_857f50a0c3_325 = value_325
                                _roots.scopes[-1].append(local_t2p_l1216_857f50a0c3_325)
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
                                value_327 = local_t2p_l1216_857f50a0c3_325
                                value_328 = _Cell(value_327)
                                _stmt_stack[-1].append(value_328)
                                value_329 = "push"
                                value_330 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_329,))
                                _stmt_stack[-1].append(value_330)
                                value_331 = _Cell(value_330)
                                _stmt_stack[-1].append(value_331)
                                value_332 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_328, value_331)
                                _stmt_stack[-1].append(value_332)
                                local_t2p_l1217_1b81d688bf_332 = value_332
                                _roots.scopes[-1].append(local_t2p_l1217_1b81d688bf_332)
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
                                value_334 = local_t2p_l1216_857f50a0c3_325
                                value_335 = _Cell(value_334)
                                _stmt_stack[-1].append(value_335)
                                value_336 = local_t2p_l1217_1b81d688bf_332
                                value_337 = _Cell(value_336)
                                _stmt_stack[-1].append(value_337)
                                value_338 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_335, value_337)
                                _stmt_stack[-1].append(value_338)
                                local_t2p_l1218_4fbac1cb27_338 = value_338
                                _roots.scopes[-1].append(local_t2p_l1218_4fbac1cb27_338)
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
                            value_340 = local_t2p_l1218_4fbac1cb27_338
                            value_341 = _Cell(value_340)
                            _stmt_stack[-1].append(value_341)
                            value_342 = local_t2p_l1216_857f50a0c3_325
                            value_343 = _Cell(value_342)
                            _stmt_stack[-1].append(value_343)
                            value_344 = local_t2p_l1217_1b81d688bf_332
                            value_345 = _Cell(value_344)
                            _stmt_stack[-1].append(value_345)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_346 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_346)
                                            local_t2p_l1219_c8cb06d6da_346 = value_346
                                            _roots.scopes[-1].append(local_t2p_l1219_c8cb06d6da_346)
                                        with _roots.heap.statement_context:
                                            value_348 = local_t2p_l1219_c8cb06d6da_346
                                            value_349 = _Cell(value_348)
                                            _stmt_stack[-1].append(value_349)
                                            value_350 = _Cell("origin")
                                            _stmt_stack[-1].append(value_350)
                                            value_351 = "object"
                                            value_352 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_351,))
                                            _stmt_stack[-1].append(value_352)
                                            value_353 = _Cell(value_352)
                                            _stmt_stack[-1].append(value_353)
                                            value_354 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_349, value_350, value_353)
                                        with _roots.heap.statement_context:
                                            value_355 = local_t2p_l1219_c8cb06d6da_346
                                            value_356 = _Cell(value_355)
                                            _stmt_stack[-1].append(value_356)
                                            value_357 = _Cell("code")
                                            _stmt_stack[-1].append(value_357)
                                            value_358 = "too_big"
                                            value_359 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_358,))
                                            _stmt_stack[-1].append(value_359)
                                            value_360 = _Cell(value_359)
                                            _stmt_stack[-1].append(value_360)
                                            value_361 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_356, value_357, value_360)
                                        with _roots.heap.statement_context:
                                            value_362 = local_t2p_l1219_c8cb06d6da_346
                                            value_363 = _Cell(value_362)
                                            _stmt_stack[-1].append(value_363)
                                            value_364 = _Cell("maximum")
                                            _stmt_stack[-1].append(value_364)
                                            value_365 = local_t2p_l1193_dbd913d0dd_1.get()
                                            _stmt_stack[-1].append(value_365)
                                            value_366 = _Cell(value_365)
                                            _stmt_stack[-1].append(value_366)
                                            value_367 = _Cell("maxProperties")
                                            _stmt_stack[-1].append(value_367)
                                            value_368 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_366, value_367)
                                            _stmt_stack[-1].append(value_368)
                                            value_369 = _Cell(value_368)
                                            _stmt_stack[-1].append(value_369)
                                            value_370 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_363, value_364, value_369)
                                        with _roots.heap.statement_context:
                                            value_371 = local_t2p_l1219_c8cb06d6da_346
                                            value_372 = _Cell(value_371)
                                            _stmt_stack[-1].append(value_372)
                                            value_373 = _Cell("inclusive")
                                            _stmt_stack[-1].append(value_373)
                                            value_374 = True
                                            value_375 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_374,))
                                            _stmt_stack[-1].append(value_375)
                                            value_376 = _Cell(value_375)
                                            _stmt_stack[-1].append(value_376)
                                            value_377 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_372, value_373, value_376)
                                        with _roots.heap.statement_context:
                                            value_378 = local_t2p_l1219_c8cb06d6da_346
                                            value_379 = _Cell(value_378)
                                            _stmt_stack[-1].append(value_379)
                                            value_380 = _Cell("message")
                                            _stmt_stack[-1].append(value_380)
                                            value_381 = "Too big: expected object to have <="
                                            value_382 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_381,))
                                            _stmt_stack[-1].append(value_382)
                                            value_383 = _Cell(value_382)
                                            _stmt_stack[-1].append(value_383)
                                            value_384 = local_t2p_l1193_dbd913d0dd_1.get()
                                            _stmt_stack[-1].append(value_384)
                                            value_385 = _Cell(value_384)
                                            _stmt_stack[-1].append(value_385)
                                            value_386 = _Cell("maxProperties")
                                            _stmt_stack[-1].append(value_386)
                                            value_387 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_385, value_386)
                                            _stmt_stack[-1].append(value_387)
                                            value_388 = _Cell(value_387)
                                            _stmt_stack[-1].append(value_388)
                                            value_389 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_388)
                                            _stmt_stack[-1].append(value_389)
                                            value_390 = _Cell(value_389)
                                            _stmt_stack[-1].append(value_390)
                                            value_391 = " properties"
                                            value_392 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_391,))
                                            _stmt_stack[-1].append(value_392)
                                            value_393 = _Cell(value_392)
                                            _stmt_stack[-1].append(value_393)
                                            value_394 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_390, value_393)
                                            _stmt_stack[-1].append(value_394)
                                            value_395 = _Cell(value_394)
                                            _stmt_stack[-1].append(value_395)
                                            value_396 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_383, value_395)
                                            _stmt_stack[-1].append(value_396)
                                            value_397 = _Cell(value_396)
                                            _stmt_stack[-1].append(value_397)
                                            value_398 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_379, value_380, value_397)
                                        with _roots.heap.statement_context:
                                            value_399 = local_t2p_l1219_c8cb06d6da_346
                                            value_400 = _Cell(value_399)
                                            _stmt_stack[-1].append(value_400)
                                            value_401 = _Cell("input")
                                            _stmt_stack[-1].append(value_401)
                                            value_402 = local_t2p_l1198_5d4ea10ee2_9.get()
                                            _stmt_stack[-1].append(value_402)
                                            value_403 = _Cell(value_402)
                                            _stmt_stack[-1].append(value_403)
                                            value_404 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_403)
                                            _stmt_stack[-1].append(value_404)
                                            value_405 = _Cell(value_404)
                                            _stmt_stack[-1].append(value_405)
                                            value_406 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_400, value_401, value_405)
                                        with _roots.heap.statement_context:
                                            value_407 = local_t2p_l1219_c8cb06d6da_346
                                            value_408 = _Cell(value_407)
                                            _stmt_stack[-1].append(value_408)
                                            value_409 = _Cell("inst")
                                            _stmt_stack[-1].append(value_409)
                                            value_410 = local_t2p_l1192_c7aab0fa79_0.get()
                                            _stmt_stack[-1].append(value_410)
                                            value_411 = _Cell(value_410)
                                            _stmt_stack[-1].append(value_411)
                                            value_412 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_408, value_409, value_411)
                                        with _roots.heap.statement_context:
                                            value_413 = local_t2p_l1219_c8cb06d6da_346
                                            value_414 = _Cell(value_413)
                                            _stmt_stack[-1].append(value_414)
                                            value_415 = _Cell("continue")
                                            _stmt_stack[-1].append(value_415)
                                            value_416 = True
                                            value_417 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_416,))
                                            _stmt_stack[-1].append(value_417)
                                            value_418 = _Cell(value_417)
                                            _stmt_stack[-1].append(value_418)
                                            value_419 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_414, value_415, value_418)
                                        value_420 = local_t2p_l1219_c8cb06d6da_346
                                        value_421 = value_420
                                    value_422 = _Cell(value_421)
                                    _stmt_stack[-1].append(value_422)
                                    value_423 = _roots.keep(_Vector([value_422], 1))
                                    local_t2p_l1220_2a7be5cfb2_423 = _roots.bind(_Cell(value_423))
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
                                value_425 = _roots.keep(local_t2p_l1220_2a7be5cfb2_423)
                                value_426 = value_425
                            value_427 = _Cell(value_426)
                            _stmt_stack[-1].append(value_427)
                            value_428 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_341, value_343, value_345, value_427)
                            _stmt_stack[-1].append(value_428)
                            value_429 = value_428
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
            with _roots.heap.statement_context:
                value_430 = local_t2p_l1193_dbd913d0dd_1.get()
                _stmt_stack[-1].append(value_430)
                value_431 = _Cell(value_430)
                _stmt_stack[-1].append(value_431)
                value_432 = _Cell("keySchema")
                _stmt_stack[-1].append(value_432)
                value_433 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_431, value_432)
                _stmt_stack[-1].append(value_433)
                value_434 = _Cell(value_433)
                _stmt_stack[-1].append(value_434)
                value_435 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_434)
                if value_435:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_436 = local_t2p_l1199_490996e109_13
                                value_437 = _Cell(value_436)
                                _stmt_stack[-1].append(value_437)
                                value_438 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_437)
                                _stmt_stack[-1].append(value_438)
                                value_439 = _Cell(value_438)
                                _stmt_stack[-1].append(value_439)
                                value_440 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_439)
                                _stmt_stack[-1].append(value_440)
                                local_t2p_l1221_e72ebc42ad_440 = _roots.bind(_Cell(value_440))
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
                                value_442 = local_t2p_l1221_e72ebc42ad_440.get()
                                _stmt_stack[-1].append(value_442)
                                value_443 = _Cell(value_442)
                                _stmt_stack[-1].append(value_443)
                                value_444 = _Cell(0.0)
                                _stmt_stack[-1].append(value_444)
                                value_445 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_443, value_444)
                                local_t2p_l1222_94c6521933_445 = value_445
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
                                value_447 = None
                                try:
                                    try:
                                        def value_449():
                                            nonlocal local_t2p_l1222_94c6521933_445
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_450 = local_t2p_l1222_94c6521933_445
                                                        value_451 = value_450 >= 0.0
                                                        value_452 = value_451
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_452:
                                                        break
                                                    try:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_453 = local_t2p_l1221_e72ebc42ad_440.get()
                                                                _stmt_stack[-1].append(value_453)
                                                                value_454 = _Cell(value_453)
                                                                _stmt_stack[-1].append(value_454)
                                                                value_455 = local_t2p_l1222_94c6521933_445
                                                                value_456 = _Cell(value_455)
                                                                _stmt_stack[-1].append(value_456)
                                                                value_457 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_454, value_456)
                                                                _stmt_stack[-1].append(value_457)
                                                                value_458 = _Cell(value_457)
                                                                _stmt_stack[-1].append(value_458)
                                                                value_459 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_133429__48b354e19b(state, value_458)
                                                                local_t2p_l1223_4ef665522d_459 = value_459
                                                            with _roots.heap.statement_context:
                                                                value_461 = _Cell("result")
                                                                _stmt_stack[-1].append(value_461)
                                                                value_462 = _Cell(False)
                                                                _stmt_stack[-1].append(value_462)
                                                                value_463 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_461, value_462)
                                                                _stmt_stack[-1].append(value_463)
                                                                local_t2p_l1224_64b0c2da61_463 = value_463
                                                                _roots.scopes[-1].append(local_t2p_l1224_64b0c2da61_463)
                                                            with _roots.heap.statement_context:
                                                                value_465 = local_t2p_l1224_64b0c2da61_463
                                                                value_466 = _Cell(value_465)
                                                                _stmt_stack[-1].append(value_466)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_467 = local_t2p_l1193_dbd913d0dd_1.get()
                                                                        _stmt_stack[-1].append(value_467)
                                                                        value_468 = _Cell(value_467)
                                                                        _stmt_stack[-1].append(value_468)
                                                                        value_469 = _Cell("keySchema")
                                                                        _stmt_stack[-1].append(value_469)
                                                                        value_470 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_468, value_469)
                                                                        _stmt_stack[-1].append(value_470)
                                                                        local_t2p_l1225_5f46dc2204_470 = value_470
                                                                        _roots.scopes[-1].append(local_t2p_l1225_5f46dc2204_470)
                                                                    with _roots.heap.statement_context:
                                                                        value_472 = local_t2p_l1225_5f46dc2204_470
                                                                        value_473 = _Cell(value_472)
                                                                        _stmt_stack[-1].append(value_473)
                                                                        value_474 = "safeParse"
                                                                        value_475 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_474,))
                                                                        _stmt_stack[-1].append(value_475)
                                                                        value_476 = _Cell(value_475)
                                                                        _stmt_stack[-1].append(value_476)
                                                                        value_477 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_473, value_476)
                                                                        _stmt_stack[-1].append(value_477)
                                                                        local_t2p_l1226_e7e65226d2_477 = value_477
                                                                        _roots.scopes[-1].append(local_t2p_l1226_e7e65226d2_477)
                                                                    with _roots.heap.statement_context:
                                                                        value_479 = local_t2p_l1225_5f46dc2204_470
                                                                        value_480 = _Cell(value_479)
                                                                        _stmt_stack[-1].append(value_480)
                                                                        value_481 = local_t2p_l1226_e7e65226d2_477
                                                                        value_482 = _Cell(value_481)
                                                                        _stmt_stack[-1].append(value_482)
                                                                        value_483 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_480, value_482)
                                                                        _stmt_stack[-1].append(value_483)
                                                                        local_t2p_l1227_ef2c531b43_483 = value_483
                                                                        _roots.scopes[-1].append(local_t2p_l1227_ef2c531b43_483)
                                                                    value_485 = local_t2p_l1227_ef2c531b43_483
                                                                    value_486 = _Cell(value_485)
                                                                    _stmt_stack[-1].append(value_486)
                                                                    value_487 = local_t2p_l1225_5f46dc2204_470
                                                                    value_488 = _Cell(value_487)
                                                                    _stmt_stack[-1].append(value_488)
                                                                    value_489 = local_t2p_l1226_e7e65226d2_477
                                                                    value_490 = _Cell(value_489)
                                                                    _stmt_stack[-1].append(value_490)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_491 = local_t2p_l1223_4ef665522d_459
                                                                            value_492 = value_491
                                                                            value_493 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_492,))
                                                                            value_494 = _Cell(value_493)
                                                                            value_495 = _Vector([value_494], 1)
                                                                            local_t2p_l1228_8a8582b8d4_495 = _roots.bind(_Cell(value_495))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_497 = _roots.keep(local_t2p_l1228_8a8582b8d4_495)
                                                                        value_498 = value_497
                                                                    value_499 = _Cell(value_498)
                                                                    _stmt_stack[-1].append(value_499)
                                                                    value_500 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_486, value_488, value_490, value_499)
                                                                    _stmt_stack[-1].append(value_500)
                                                                    value_501 = value_500
                                                                value_502 = _Cell(value_501)
                                                                _stmt_stack[-1].append(value_502)
                                                                value_503 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_466, value_502)
                                                            with _roots.heap.statement_context:
                                                                value_504 = local_t2p_l1224_64b0c2da61_463
                                                                value_505 = _Cell(value_504)
                                                                _stmt_stack[-1].append(value_505)
                                                                value_506 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_505)
                                                                _stmt_stack[-1].append(value_506)
                                                                value_507 = _Cell(value_506)
                                                                _stmt_stack[-1].append(value_507)
                                                                value_508 = _Cell("success")
                                                                _stmt_stack[-1].append(value_508)
                                                                value_509 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_507, value_508)
                                                                _stmt_stack[-1].append(value_509)
                                                                value_510 = _Cell(value_509)
                                                                _stmt_stack[-1].append(value_510)
                                                                value_511 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_510)
                                                                if value_511:
                                                                    with _roots.heap.statement_context:
                                                                        raise _Continue()
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_512 = local_t2p_l1197_7d28133d04_5.get()
                                                                        _stmt_stack[-1].append(value_512)
                                                                        value_513 = _Cell(value_512)
                                                                        _stmt_stack[-1].append(value_513)
                                                                        value_514 = _Cell("issues")
                                                                        _stmt_stack[-1].append(value_514)
                                                                        value_515 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_513, value_514)
                                                                        _stmt_stack[-1].append(value_515)
                                                                        local_t2p_l1229_d26f282504_515 = value_515
                                                                        _roots.scopes[-1].append(local_t2p_l1229_d26f282504_515)
                                                                    with _roots.heap.statement_context:
                                                                        value_517 = local_t2p_l1229_d26f282504_515
                                                                        value_518 = _Cell(value_517)
                                                                        _stmt_stack[-1].append(value_518)
                                                                        value_519 = "push"
                                                                        value_520 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_519,))
                                                                        _stmt_stack[-1].append(value_520)
                                                                        value_521 = _Cell(value_520)
                                                                        _stmt_stack[-1].append(value_521)
                                                                        value_522 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_518, value_521)
                                                                        _stmt_stack[-1].append(value_522)
                                                                        local_t2p_l1230_61b738fa33_522 = value_522
                                                                        _roots.scopes[-1].append(local_t2p_l1230_61b738fa33_522)
                                                                    with _roots.heap.statement_context:
                                                                        value_524 = local_t2p_l1229_d26f282504_515
                                                                        value_525 = _Cell(value_524)
                                                                        _stmt_stack[-1].append(value_525)
                                                                        value_526 = local_t2p_l1230_61b738fa33_522
                                                                        value_527 = _Cell(value_526)
                                                                        _stmt_stack[-1].append(value_527)
                                                                        value_528 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_525, value_527)
                                                                        _stmt_stack[-1].append(value_528)
                                                                        local_t2p_l1231_ab187d4a51_528 = value_528
                                                                        _roots.scopes[-1].append(local_t2p_l1231_ab187d4a51_528)
                                                                    value_530 = local_t2p_l1231_ab187d4a51_528
                                                                    value_531 = _Cell(value_530)
                                                                    _stmt_stack[-1].append(value_531)
                                                                    value_532 = local_t2p_l1229_d26f282504_515
                                                                    value_533 = _Cell(value_532)
                                                                    _stmt_stack[-1].append(value_533)
                                                                    value_534 = local_t2p_l1230_61b738fa33_522
                                                                    value_535 = _Cell(value_534)
                                                                    _stmt_stack[-1].append(value_535)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_536 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                                    _stmt_stack[-1].append(value_536)
                                                                                    local_t2p_l1232_a20fc405fc_536 = value_536
                                                                                    _roots.scopes[-1].append(local_t2p_l1232_a20fc405fc_536)
                                                                                with _roots.heap.statement_context:
                                                                                    value_538 = local_t2p_l1232_a20fc405fc_536
                                                                                    value_539 = _Cell(value_538)
                                                                                    _stmt_stack[-1].append(value_539)
                                                                                    value_540 = _Cell("code")
                                                                                    _stmt_stack[-1].append(value_540)
                                                                                    value_541 = "invalid_key"
                                                                                    value_542 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_541,))
                                                                                    _stmt_stack[-1].append(value_542)
                                                                                    value_543 = _Cell(value_542)
                                                                                    _stmt_stack[-1].append(value_543)
                                                                                    value_544 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_539, value_540, value_543)
                                                                                with _roots.heap.statement_context:
                                                                                    value_545 = local_t2p_l1232_a20fc405fc_536
                                                                                    value_546 = _Cell(value_545)
                                                                                    _stmt_stack[-1].append(value_546)
                                                                                    value_547 = _Cell("origin")
                                                                                    _stmt_stack[-1].append(value_547)
                                                                                    value_548 = "record"
                                                                                    value_549 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_548,))
                                                                                    _stmt_stack[-1].append(value_549)
                                                                                    value_550 = _Cell(value_549)
                                                                                    _stmt_stack[-1].append(value_550)
                                                                                    value_551 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_546, value_547, value_550)
                                                                                with _roots.heap.statement_context:
                                                                                    value_552 = local_t2p_l1232_a20fc405fc_536
                                                                                    value_553 = _Cell(value_552)
                                                                                    _stmt_stack[-1].append(value_553)
                                                                                    value_554 = _Cell("issues")
                                                                                    _stmt_stack[-1].append(value_554)
                                                                                    value_555 = local_t2p_l1224_64b0c2da61_463
                                                                                    value_556 = _Cell(value_555)
                                                                                    _stmt_stack[-1].append(value_556)
                                                                                    value_557 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_556)
                                                                                    _stmt_stack[-1].append(value_557)
                                                                                    value_558 = _Cell(value_557)
                                                                                    _stmt_stack[-1].append(value_558)
                                                                                    value_559 = _Cell("error")
                                                                                    _stmt_stack[-1].append(value_559)
                                                                                    value_560 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_558, value_559)
                                                                                    _stmt_stack[-1].append(value_560)
                                                                                    value_561 = _Cell(value_560)
                                                                                    _stmt_stack[-1].append(value_561)
                                                                                    value_562 = _Cell("issues")
                                                                                    _stmt_stack[-1].append(value_562)
                                                                                    value_563 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_561, value_562)
                                                                                    _stmt_stack[-1].append(value_563)
                                                                                    value_564 = _Cell(value_563)
                                                                                    _stmt_stack[-1].append(value_564)
                                                                                    value_565 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_553, value_554, value_564)
                                                                                with _roots.heap.statement_context:
                                                                                    value_566 = local_t2p_l1232_a20fc405fc_536
                                                                                    value_567 = _Cell(value_566)
                                                                                    _stmt_stack[-1].append(value_567)
                                                                                    value_568 = _Cell("input")
                                                                                    _stmt_stack[-1].append(value_568)
                                                                                    value_569 = local_t2p_l1223_4ef665522d_459
                                                                                    value_570 = value_569
                                                                                    value_571 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_570,))
                                                                                    _stmt_stack[-1].append(value_571)
                                                                                    value_572 = _Cell(value_571)
                                                                                    _stmt_stack[-1].append(value_572)
                                                                                    value_573 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_567, value_568, value_572)
                                                                                with _roots.heap.statement_context:
                                                                                    value_574 = local_t2p_l1232_a20fc405fc_536
                                                                                    value_575 = _Cell(value_574)
                                                                                    _stmt_stack[-1].append(value_575)
                                                                                    value_576 = _Cell("path")
                                                                                    _stmt_stack[-1].append(value_576)
                                                                                    def value_577():
                                                                                        nonlocal local_t2p_l1222_94c6521933_445, local_t2p_l1223_4ef665522d_459
                                                                                        with _roots.heap.scope_context:
                                                                                            try:
                                                                                                value_578 = local_t2p_l1223_4ef665522d_459
                                                                                                value_579 = value_578
                                                                                                value_580 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_579,))
                                                                                                value_581 = _Cell(value_580)
                                                                                                value_582 = _Vector([value_581], 1)
                                                                                                local_t2p_l1233_02930c609c_582 = _roots.bind(_Cell(value_582))
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                            value_584 = _roots.keep(local_t2p_l1233_02930c609c_582)
                                                                                            value_585 = value_584
                                                                                        return value_585
                                                                                    value_586 = _roots.keep(value_577())
                                                                                    value_587 = _Cell(value_586)
                                                                                    _stmt_stack[-1].append(value_587)
                                                                                    value_588 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_587)
                                                                                    _stmt_stack[-1].append(value_588)
                                                                                    value_589 = _Cell(value_588)
                                                                                    _stmt_stack[-1].append(value_589)
                                                                                    value_590 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_575, value_576, value_589)
                                                                                with _roots.heap.statement_context:
                                                                                    value_591 = local_t2p_l1232_a20fc405fc_536
                                                                                    value_592 = _Cell(value_591)
                                                                                    _stmt_stack[-1].append(value_592)
                                                                                    value_593 = _Cell("continue")
                                                                                    _stmt_stack[-1].append(value_593)
                                                                                    value_594 = True
                                                                                    value_595 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_594,))
                                                                                    _stmt_stack[-1].append(value_595)
                                                                                    value_596 = _Cell(value_595)
                                                                                    _stmt_stack[-1].append(value_596)
                                                                                    value_597 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_592, value_593, value_596)
                                                                                value_598 = local_t2p_l1232_a20fc405fc_536
                                                                                value_599 = value_598
                                                                            value_600 = _Cell(value_599)
                                                                            _stmt_stack[-1].append(value_600)
                                                                            value_601 = _roots.keep(_Vector([value_600], 1))
                                                                            local_t2p_l1234_31d2410eb2_601 = _roots.bind(_Cell(value_601))
                                                                        value_603 = _roots.keep(local_t2p_l1234_31d2410eb2_601)
                                                                        value_604 = value_603
                                                                    value_605 = _Cell(value_604)
                                                                    _stmt_stack[-1].append(value_605)
                                                                    value_606 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_531, value_533, value_535, value_605)
                                                                    _stmt_stack[-1].append(value_606)
                                                                    value_607 = value_606
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_608 = local_t2p_l1221_e72ebc42ad_440.get()
                                                            _stmt_stack[-1].append(value_608)
                                                            value_609 = _Cell(value_608)
                                                            _stmt_stack[-1].append(value_609)
                                                            value_610 = local_t2p_l1222_94c6521933_445
                                                            value_611 = value_610 + 1.0
                                                            value_612 = _Cell(value_611)
                                                            _stmt_stack[-1].append(value_612)
                                                            value_613 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_609, value_612)
                                                            local_t2p_l1222_94c6521933_445 = value_613
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_449()
                                    except _Thrown as value_448:
                                        if value_448.type_key == "_exception_e18b50ad06c684":
                                            with _roots.heap.scope_context:
                                                local_t2p_l1235_32a929953e_613 = _roots.bind(_Cell(value_448.value))
                                                with _roots.heap.statement_context:
                                                    value_615 = None
                                                    try:
                                                        try:
                                                            def value_617():
                                                                nonlocal local_t2p_l1222_94c6521933_445
                                                                with _roots.heap.statement_context:
                                                                    value_618 = local_t2p_l1221_e72ebc42ad_440.get()
                                                                    _stmt_stack[-1].append(value_618)
                                                                    value_619 = _Cell(value_618)
                                                                    _stmt_stack[-1].append(value_619)
                                                                    value_620 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_619)
                                                            value_617()
                                                        except _Thrown as value_616:
                                                            if value_616.type_key == "_exception_e18b50ad06c684":
                                                                with _roots.heap.scope_context:
                                                                    local_t2p_l1236_b2972e2f1a_620 = _roots.bind(_Cell(value_616.value))
                                                            else:
                                                                raise
                                                    except BaseException as value_616:
                                                        value_615 = value_616
                                                    if not isinstance(value_615, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_615):
                                                                pass
                                                        except BaseException as value_616:
                                                            value_615 = value_616
                                                    if value_615 is not None:
                                                        raise value_615
                                                _stmt_stack.append([])
                                                try:
                                                    value_622 = local_t2p_l1235_32a929953e_613.get()
                                                    _stmt_stack[-1].append(value_622)
                                                    raise _Thrown("_exception_e18b50ad06c684", value_622, True)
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
                                            raise
                                except BaseException as value_448:
                                    value_447 = value_448
                                if not isinstance(value_447, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_447):
                                            def value_623():
                                                nonlocal local_t2p_l1222_94c6521933_445
                                                _stmt_stack.append([])
                                                try:
                                                    value_624 = local_t2p_l1221_e72ebc42ad_440.get()
                                                    _stmt_stack[-1].append(value_624)
                                                    value_625 = _Cell(value_624)
                                                    _stmt_stack[-1].append(value_625)
                                                    value_626 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_625)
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
                                            value_623()
                                    except BaseException as value_448:
                                        value_447 = value_448
                                if value_447 is not None:
                                    raise value_447
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_627 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_627)
                raise _Return(value_627)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2f805a52c3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2f805a52c3(state, local_t2p_l1415_7f79b0c548_0, local_t2p_l1416_b1b9360b0e_1, local_t2p_l1417_99a0287a9e_2, local_t2p_l1418_902e7ed3e9_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2f805a52c3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2f805a52c3, unit_84a57eab5fce, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2f805a52c3:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_d as unit_84a57eab5fce
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2f805a52c3 = True
    with state._heap.frame(state, (local_t2p_l1415_7f79b0c548_0, local_t2p_l1416_b1b9360b0e_1, local_t2p_l1417_99a0287a9e_2, local_t2p_l1418_902e7ed3e9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1416_b1b9360b0e_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1418_902e7ed3e9_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1415_7f79b0c548_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1418_902e7ed3e9_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1418_902e7ed3e9_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_0820c124b2(state, value_6, value_8, value_10, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_348d55fe86 = False
def fn____npm_cache_packages_e149b34141797f1bdf_348d55fe86(state, local_t2p_l1440_c582685831_0, local_t2p_l1441_1104785d51_1, local_t2p_l1442_929abd217e_2, local_t2p_l1443_15e02f24ea_3, local_t2p_l1444_54e75e0d24_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_348d55fe86"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_348d55fe86, unit_025fc604b542, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_348d55fe86:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_5 as unit_025fc604b542
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_348d55fe86 = True
    with state._heap.frame(state, (local_t2p_l1440_c582685831_0, local_t2p_l1441_1104785d51_1, local_t2p_l1442_929abd217e_2, local_t2p_l1443_15e02f24ea_3, local_t2p_l1444_54e75e0d24_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1440_c582685831_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1444_54e75e0d24_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1441_1104785d51_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1442_929abd217e_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1444_54e75e0d24_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_025fc604b542.fn____npm_cache_packages_e149b34141797f1bdf_dd5f329b48(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6aa0b6c1c8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6aa0b6c1c8(state, local_t2p_l1449_bccc8241d6_0, local_t2p_l1450_b5967a632e_1, local_t2p_l1451_1d76c18c75_2, local_t2p_l1452_e5cf3b933a_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6aa0b6c1c8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6aa0b6c1c8, unit_84a57eab5fce, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6aa0b6c1c8:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_d as unit_84a57eab5fce
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6aa0b6c1c8 = True
    with state._heap.frame(state, (local_t2p_l1449_bccc8241d6_0, local_t2p_l1450_b5967a632e_1, local_t2p_l1451_1d76c18c75_2, local_t2p_l1452_e5cf3b933a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1450_b5967a632e_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1452_e5cf3b933a_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1449_bccc8241d6_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1452_e5cf3b933a_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1452_e5cf3b933a_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_f775d1de9f(state, value_6, value_8, value_10, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_74add46268 = False
def fn____npm_cache_packages_e149b34141797f1bdf_74add46268(state, local_t2p_l1486_be99b795f5_0, local_t2p_l1487_b1015d86fd_1, local_t2p_l1488_22110936e9_2, local_t2p_l1489_0387b22330_3, local_t2p_l1490_39ba8a5477_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_74add46268"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_74add46268, unit_4dccb6f79061, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_74add46268:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_8 as unit_4dccb6f79061
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_74add46268 = True
    with state._heap.frame(state, (local_t2p_l1486_be99b795f5_0, local_t2p_l1487_b1015d86fd_1, local_t2p_l1488_22110936e9_2, local_t2p_l1489_0387b22330_3, local_t2p_l1490_39ba8a5477_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1486_be99b795f5_0.get()
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1490_39ba8a5477_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1487_b1015d86fd_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1488_22110936e9_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1490_39ba8a5477_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_4dccb6f79061.fn____npm_cache_packages_e149b34141797f1bdf_0cd28e596f(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e730101cb5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e730101cb5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e730101cb5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e730101cb5, unit_2b3d16df7014
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e730101cb5:
        from pcc_npm_zod.units.v4.classic import from_json_schema_3cc29ff9e8 as unit_2b3d16df7014
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e730101cb5 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9049425792.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
