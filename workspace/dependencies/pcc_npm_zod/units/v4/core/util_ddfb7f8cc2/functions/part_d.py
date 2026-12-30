# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_a80bac80fc = False
def fn____npm_cache_packages_e149b34141797f1bdf_a80bac80fc(state, local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1, local_t2p_l11_3de17e38ad_2):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a80bac80fc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a80bac80fc, unit_4d89f1d7a209, unit_a87369164ae0, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a80bac80fc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_7 as unit_a87369164ae0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a80bac80fc = True
    with state._heap.frame(state, (local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1, local_t2p_l11_3de17e38ad_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(1.0)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("(schema) => schema")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                def value_9():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_ccbfbc9564(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_9()
                    return _Function(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_ccbfbc9564, invoke, clone, state._function_code(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_ccbfbc9564), (state, ))
                value_10 = _roots.keep(value_9())
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_4, value_5, value_6, value_7, value_8, value_11)
                _stmt_stack[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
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
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_13)
                return value_13
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8260244e7e = False
def fn____npm_cache_packages_e149b34141797f1bdf_8260244e7e(state, local_t2p_l520_24a0ed1c81_0, local_t2p_l521_fb7dbd9e24_1, local_t2p_l522_60f1e343f3_2, local_t2p_l523_dc52ff6926_3, local_t2p_l524_fe15ee999e_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8260244e7e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8260244e7e, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_a4969f2b5aad, unit_a6ebd21cccb4, unit_ac73ed8aef22, unit_b64f2ca93958, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8260244e7e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_f as unit_a4969f2b5aad
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_a as unit_b64f2ca93958
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8260244e7e = True
    with state._heap.frame(state, (local_t2p_l520_24a0ed1c81_0, local_t2p_l521_fb7dbd9e24_1, local_t2p_l522_60f1e343f3_2, local_t2p_l523_dc52ff6926_3, local_t2p_l524_fe15ee999e_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("currDef")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l525_a3d70e171d_8 = value_8
                _roots.scopes[-1].append(local_t2p_l525_a3d70e171d_8)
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
                value_10 = _Cell("checks")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l526_573d1a5220_12 = value_12
                _roots.scopes[-1].append(local_t2p_l526_573d1a5220_12)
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
                value_14 = _Cell("hasChecks")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l527_e0c5459c24_16 = value_16
                _roots.scopes[-1].append(local_t2p_l527_e0c5459c24_16)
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
                value_18 = _Cell("omitted")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(False)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l528_c499f3437c_20 = value_20
                _roots.scopes[-1].append(local_t2p_l528_c499f3437c_20)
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
                value_22 = _Cell("newShape")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l529_e1ecbfe862_24 = value_24
                _roots.scopes[-1].append(local_t2p_l529_e1ecbfe862_24)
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
                value_26 = local_t2p_l525_a3d70e171d_8
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l523_dc52ff6926_3.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("_zod")
                _stmt_stack[-1].append(value_30)
                value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("def")
                _stmt_stack[-1].append(value_33)
                value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_27, value_35)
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
                value_37 = local_t2p_l526_573d1a5220_12
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l525_a3d70e171d_8
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("checks")
                _stmt_stack[-1].append(value_43)
                value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_42, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_38, value_45)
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
                value_47 = local_t2p_l527_e0c5459c24_16
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l526_573d1a5220_12
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50)
                        _stmt_stack[-1].append(value_51)
                        local_t2p_l530_ba9203539e_51 = value_51
                        _roots.scopes[-1].append(local_t2p_l530_ba9203539e_51)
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
                    value_53 = local_t2p_l530_ba9203539e_51
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_54)
                    if value_55:
                        value_57 = local_t2p_l526_573d1a5220_12
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell("length")
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_60, value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = 0.0
                        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_64,))
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell("Gt")
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_63, value_66, value_67)
                        value_69 = value_68
                        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_69,))
                        _stmt_stack[-1].append(value_70)
                        value_56 = value_70
                    else:
                        value_71 = local_t2p_l530_ba9203539e_51
                        value_56 = value_71
                    value_72 = _roots.keep(value_56)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_48, value_73)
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
                value_75 = local_t2p_l527_e0c5459c24_16
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_78)
                if value_79:
                    _stmt_stack.append([])
                    try:
                        value_80 = _Cell("Error")
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(True)
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_80, value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        with _roots.heap.scope_context:
                            try:
                                value_84 = ".omit() cannot be used on object schemas containing refinements"
                                value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
                                value_86 = _Cell(value_85)
                                value_87 = _Vector([value_86], 1)
                                local_t2p_l531_fc838e851f_87 = _roots.bind(_Cell(value_87))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_89 = _roots.keep(local_t2p_l531_fc838e851f_87)
                            value_90 = value_89
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_83, value_91)
                        _stmt_stack[-1].append(value_92)
                        raise _Thrown("_exception_e18b50ad06c684", value_92, True)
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
                value_93 = local_t2p_l528_c499f3437c_20
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell("Set")
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(True)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_95, value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_99 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:14948")
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell("maskedKeys")
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(2.0)
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell("function maskedKeys(schema, mask) {\n    const raw = sourceShape(schema);\n    const keys = [];\n    // `for...in` skips symbols, so a symbol in the mask would select nothing\n    for (const key of Reflect.ownKeys(mask)) {\n        if (!Object.getOwnPropertyDescriptor(raw, key)?.enumerable) {\n            throw new Error(`Unrecognized key: \"${String(key)}\"`);\n        }\n        if (mask[key])\n            keys.push(key);\n    }\n    return keys;\n}")
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(True)
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(True)
                        _stmt_stack[-1].append(value_104)
                        def value_105():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_b5b01f3552(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_105()
                            return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_b5b01f3552, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_b5b01f3552), (state, ))
                        value_106 = _roots.keep(value_105())
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_99, value_100, value_101, value_102, value_103, value_104, value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        with _roots.heap.scope_context:
                            try:
                                value_112 = local_t2p_l523_dc52ff6926_3.get()
                                value_113 = _Cell(value_112)
                                value_114 = local_t2p_l524_fe15ee999e_4.get()
                                value_115 = _Cell(value_114)
                                value_116 = _Vector([value_113, value_115], 2)
                                local_t2p_l532_691e756ac2_116 = _roots.bind(_Cell(value_116))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_118 = _roots.keep(local_t2p_l532_691e756ac2_116)
                            value_119 = value_118
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell("maskedKeys")
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell(True)
                        _stmt_stack[-1].append(value_122)
                        value_123 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_109, value_111, value_120, value_121, value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = _Cell(value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = _roots.keep(_Vector([value_124], 1))
                        local_t2p_l533_ecda6dd5e5_125 = _roots.bind(_Cell(value_125))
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
                    value_127 = _roots.keep(local_t2p_l533_ecda6dd5e5_125)
                    value_128 = value_127
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_98, value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_94, value_131)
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
                value_133 = local_t2p_l529_e1ecbfe862_24
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_135 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_135)
                        local_t2p_l534_4bfc2a95c8_135 = value_135
                        _roots.scopes[-1].append(local_t2p_l534_4bfc2a95c8_135)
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
                    value_137 = local_t2p_l534_4bfc2a95c8_135
                    value_138 = value_137
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_134, value_139)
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
                value_141 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:5562")
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell("mirrorShape")
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(4.0)
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell("function mirrorShape(target, source, keys, wrap) {\n    const raw = sourceShape(source);\n    for (const key of keys) {\n        const desc = Object.getOwnPropertyDescriptor(raw, key);\n        if (!desc.enumerable)\n            continue;\n        if (desc.get) {\n            deferProp(target, key, () => {\n                const value = source._zod.def.shape[key];\n                return wrap ? wrap(value, key) : value;\n            });\n        }\n        else\n            putProp(target, key, wrap ? wrap(desc.value, key) : desc.value);\n    }\n}")
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell(True)
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell(True)
                _stmt_stack[-1].append(value_146)
                def value_147():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_bb4091a9fd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_147()
                    return _Function(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_bb4091a9fd, invoke, clone, state._function_code(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_bb4091a9fd), (state, ))
                value_148 = _roots.keep(value_147())
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_141, value_142, value_143, value_144, value_145, value_146, value_149)
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_154 = local_t2p_l529_e1ecbfe862_24
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        value_156 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = local_t2p_l523_dc52ff6926_3.get()
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_160 = _Cell("Reflect")
                                        _stmt_stack[-1].append(value_160)
                                        value_161 = _Cell(True)
                                        _stmt_stack[-1].append(value_161)
                                        value_162 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_160, value_161)
                                        _stmt_stack[-1].append(value_162)
                                        local_t2p_l535_ce7ac7303c_162 = value_162
                                        _roots.scopes[-1].append(local_t2p_l535_ce7ac7303c_162)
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
                                        value_164 = local_t2p_l535_ce7ac7303c_162
                                        value_165 = _Cell(value_164)
                                        _stmt_stack[-1].append(value_165)
                                        value_166 = "ownKeys"
                                        value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_166,))
                                        _stmt_stack[-1].append(value_167)
                                        value_168 = _Cell(value_167)
                                        _stmt_stack[-1].append(value_168)
                                        value_169 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_165, value_168)
                                        _stmt_stack[-1].append(value_169)
                                        local_t2p_l536_9efe786c56_169 = value_169
                                        _roots.scopes[-1].append(local_t2p_l536_9efe786c56_169)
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
                                        value_171 = local_t2p_l535_ce7ac7303c_162
                                        value_172 = _Cell(value_171)
                                        _stmt_stack[-1].append(value_172)
                                        value_173 = local_t2p_l536_9efe786c56_169
                                        value_174 = _Cell(value_173)
                                        _stmt_stack[-1].append(value_174)
                                        value_175 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_172, value_174)
                                        _stmt_stack[-1].append(value_175)
                                        local_t2p_l537_b6bbef3564_175 = value_175
                                        _roots.scopes[-1].append(local_t2p_l537_b6bbef3564_175)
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
                                    value_177 = local_t2p_l537_b6bbef3564_175
                                    value_178 = _Cell(value_177)
                                    _stmt_stack[-1].append(value_178)
                                    value_179 = local_t2p_l535_ce7ac7303c_162
                                    value_180 = _Cell(value_179)
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = local_t2p_l536_9efe786c56_169
                                    value_182 = _Cell(value_181)
                                    _stmt_stack[-1].append(value_182)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_183 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:4232")
                                            _stmt_stack[-1].append(value_183)
                                            value_184 = _Cell("sourceShape")
                                            _stmt_stack[-1].append(value_184)
                                            value_185 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_185)
                                            value_186 = _Cell("function sourceShape(schema) {\n    return rawShape(schema._zod.def) ?? schema._zod.def.shape;\n}")
                                            _stmt_stack[-1].append(value_186)
                                            value_187 = _Cell(True)
                                            _stmt_stack[-1].append(value_187)
                                            value_188 = _Cell(True)
                                            _stmt_stack[-1].append(value_188)
                                            def value_189():
                                                def invoke(argument0, argument1, argument2, argument3):
                                                    return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                def clone():
                                                    return value_189()
                                                return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295), (state, ))
                                            value_190 = _roots.keep(value_189())
                                            value_191 = _Cell(value_190)
                                            _stmt_stack[-1].append(value_191)
                                            value_192 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_183, value_184, value_185, value_186, value_187, value_188, value_191)
                                            _stmt_stack[-1].append(value_192)
                                            value_193 = _Cell(value_192)
                                            _stmt_stack[-1].append(value_193)
                                            value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_194)
                                            value_195 = _Cell(value_194)
                                            _stmt_stack[-1].append(value_195)
                                            def value_196():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_197 = local_t2p_l523_dc52ff6926_3.get()
                                                        value_198 = _Cell(value_197)
                                                        value_199 = _Vector([value_198], 1)
                                                        local_t2p_l538_5b7157ca52_199 = _roots.bind(_Cell(value_199))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_201 = _roots.keep(local_t2p_l538_5b7157ca52_199)
                                                    value_202 = value_201
                                                return value_202
                                            value_203 = _roots.keep(value_196())
                                            value_204 = _Cell(value_203)
                                            _stmt_stack[-1].append(value_204)
                                            value_205 = _Cell("sourceShape")
                                            _stmt_stack[-1].append(value_205)
                                            value_206 = _Cell(True)
                                            _stmt_stack[-1].append(value_206)
                                            value_207 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_193, value_195, value_204, value_205, value_206)
                                            _stmt_stack[-1].append(value_207)
                                            value_208 = _Cell(value_207)
                                            _stmt_stack[-1].append(value_208)
                                            value_209 = _roots.keep(_Vector([value_208], 1))
                                            local_t2p_l539_8d81df9e6d_209 = _roots.bind(_Cell(value_209))
                                        value_211 = _roots.keep(local_t2p_l539_8d81df9e6d_209)
                                        value_212 = value_211
                                    value_213 = _Cell(value_212)
                                    _stmt_stack[-1].append(value_213)
                                    value_214 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_178, value_180, value_182, value_213)
                                    _stmt_stack[-1].append(value_214)
                                    value_215 = value_214
                                local_t2p_l540_bee0969299_215 = value_215
                                _roots.scopes[-1].append(local_t2p_l540_bee0969299_215)
                            _stmt_stack.append([])
                            try:
                                value_217 = local_t2p_l540_bee0969299_215
                                value_218 = _Cell(value_217)
                                _stmt_stack[-1].append(value_218)
                                value_219 = "filter"
                                value_220 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_219,))
                                _stmt_stack[-1].append(value_220)
                                value_221 = _Cell(value_220)
                                _stmt_stack[-1].append(value_221)
                                value_222 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_218, value_221)
                                _stmt_stack[-1].append(value_222)
                                local_t2p_l541_21c83f85b0_222 = value_222
                                _roots.scopes[-1].append(local_t2p_l541_21c83f85b0_222)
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
                                value_224 = local_t2p_l540_bee0969299_215
                                value_225 = _Cell(value_224)
                                _stmt_stack[-1].append(value_225)
                                value_226 = local_t2p_l541_21c83f85b0_222
                                value_227 = _Cell(value_226)
                                _stmt_stack[-1].append(value_227)
                                value_228 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_225, value_227)
                                _stmt_stack[-1].append(value_228)
                                local_t2p_l542_38d677de85_228 = value_228
                                _roots.scopes[-1].append(local_t2p_l542_38d677de85_228)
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
                            value_230 = local_t2p_l542_38d677de85_228
                            value_231 = _Cell(value_230)
                            _stmt_stack[-1].append(value_231)
                            value_232 = local_t2p_l540_bee0969299_215
                            value_233 = _Cell(value_232)
                            _stmt_stack[-1].append(value_233)
                            value_234 = local_t2p_l541_21c83f85b0_222
                            value_235 = _Cell(value_234)
                            _stmt_stack[-1].append(value_235)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_236 = _Cell("")
                                    _stmt_stack[-1].append(value_236)
                                    value_237 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_237)
                                    value_238 = _Cell("(key) => !omitted.has(key)")
                                    _stmt_stack[-1].append(value_238)
                                    value_239 = _Cell(False)
                                    _stmt_stack[-1].append(value_239)
                                    value_240 = _Cell(True)
                                    _stmt_stack[-1].append(value_240)
                                    value_241 = local_t2p_l528_c499f3437c_20
                                    value_242 = _Cell(value_241)
                                    _stmt_stack[-1].append(value_242)
                                    def value_243(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_faf22d7a5a(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_244 = capture0.get()
                                            value_245 = _Cell(value_244)
                                            return value_243(value_245)
                                        return _Function(unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_faf22d7a5a, invoke, clone, state._function_code(unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_faf22d7a5a), (state, capture0,))
                                    value_246 = _roots.keep(value_243(value_242))
                                    value_247 = _Cell(value_246)
                                    _stmt_stack[-1].append(value_247)
                                    value_248 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_236, value_237, value_238, value_239, value_240, value_247)
                                    _stmt_stack[-1].append(value_248)
                                    value_249 = _Cell(value_248)
                                    _stmt_stack[-1].append(value_249)
                                    value_250 = _roots.keep(_Vector([value_249], 1))
                                    local_t2p_l543_2f6cc98940_250 = _roots.bind(_Cell(value_250))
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
                                value_252 = _roots.keep(local_t2p_l543_2f6cc98940_250)
                                value_253 = value_252
                            value_254 = _Cell(value_253)
                            _stmt_stack[-1].append(value_254)
                            value_255 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_231, value_233, value_235, value_254)
                            _stmt_stack[-1].append(value_255)
                            value_256 = value_255
                        value_257 = _Cell(value_256)
                        _stmt_stack[-1].append(value_257)
                        value_258 = _roots.keep(_Vector([value_157, value_159, value_257], 3))
                        local_t2p_l544_4bfd037262_258 = _roots.bind(_Cell(value_258))
                    value_260 = _roots.keep(local_t2p_l544_4bfd037262_258)
                    value_261 = value_260
                value_262 = _Cell(value_261)
                _stmt_stack[-1].append(value_262)
                value_263 = _Cell("mirrorShape")
                _stmt_stack[-1].append(value_263)
                value_264 = _Cell(True)
                _stmt_stack[-1].append(value_264)
                value_265 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_151, value_153, value_262, value_263, value_264)
                _stmt_stack[-1].append(value_265)
            _stmt_stack.append([])
            try:
                value_266 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:11451")
                _stmt_stack[-1].append(value_266)
                value_267 = _Cell("clone")
                _stmt_stack[-1].append(value_267)
                value_268 = _Cell(3.0)
                _stmt_stack[-1].append(value_268)
                value_269 = _Cell("function clone(inst, def, params) {\n    const cl = new inst._zod.constr(def ?? inst._zod.def);\n    if (!def || params?.parent)\n        cl._zod.parent = inst;\n    return cl;\n}")
                _stmt_stack[-1].append(value_269)
                value_270 = _Cell(True)
                _stmt_stack[-1].append(value_270)
                value_271 = _Cell(True)
                _stmt_stack[-1].append(value_271)
                def value_272():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_d09a07a31f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_272()
                    return _Function(unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_d09a07a31f, invoke, clone, state._function_code(unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_d09a07a31f), (state, ))
                value_273 = _roots.keep(value_272())
                value_274 = _Cell(value_273)
                _stmt_stack[-1].append(value_274)
                value_275 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_266, value_267, value_268, value_269, value_270, value_271, value_274)
                _stmt_stack[-1].append(value_275)
                value_276 = _Cell(value_275)
                _stmt_stack[-1].append(value_276)
                value_277 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_277)
                value_278 = _Cell(value_277)
                _stmt_stack[-1].append(value_278)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_279 = local_t2p_l523_dc52ff6926_3.get()
                        _stmt_stack[-1].append(value_279)
                        value_280 = _Cell(value_279)
                        _stmt_stack[-1].append(value_280)
                        value_281 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:6525")
                        _stmt_stack[-1].append(value_281)
                        value_282 = _Cell("mergeDefs")
                        _stmt_stack[-1].append(value_282)
                        value_283 = _Cell(0.0)
                        _stmt_stack[-1].append(value_283)
                        value_284 = _Cell("function mergeDefs(...defs) {\n    const mergedDescriptors = {};\n    for (const def of defs) {\n        const descriptors = Object.getOwnPropertyDescriptors(def);\n        Object.assign(mergedDescriptors, descriptors);\n    }\n    return Object.defineProperties({}, mergedDescriptors);\n}")
                        _stmt_stack[-1].append(value_284)
                        value_285 = _Cell(True)
                        _stmt_stack[-1].append(value_285)
                        value_286 = _Cell(True)
                        _stmt_stack[-1].append(value_286)
                        def value_287():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_9cfeb84007(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_287()
                            return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_9cfeb84007, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_9cfeb84007), (state, ))
                        value_288 = _roots.keep(value_287())
                        value_289 = _Cell(value_288)
                        _stmt_stack[-1].append(value_289)
                        value_290 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_281, value_282, value_283, value_284, value_285, value_286, value_289)
                        _stmt_stack[-1].append(value_290)
                        value_291 = _Cell(value_290)
                        _stmt_stack[-1].append(value_291)
                        value_292 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_292)
                        value_293 = _Cell(value_292)
                        _stmt_stack[-1].append(value_293)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_294 = local_t2p_l525_a3d70e171d_8
                                value_295 = _Cell(value_294)
                                _stmt_stack[-1].append(value_295)
                                value_296 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_295)
                                _stmt_stack[-1].append(value_296)
                                value_297 = _Cell(value_296)
                                _stmt_stack[-1].append(value_297)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_298 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_298)
                                        local_t2p_l545_923cc8f8e1_298 = value_298
                                        _roots.scopes[-1].append(local_t2p_l545_923cc8f8e1_298)
                                    with _roots.heap.statement_context:
                                        value_300 = local_t2p_l545_923cc8f8e1_298
                                        value_301 = _Cell(value_300)
                                        _stmt_stack[-1].append(value_301)
                                        value_302 = _Cell("shape")
                                        _stmt_stack[-1].append(value_302)
                                        value_303 = local_t2p_l529_e1ecbfe862_24
                                        value_304 = _Cell(value_303)
                                        _stmt_stack[-1].append(value_304)
                                        value_305 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_304)
                                        _stmt_stack[-1].append(value_305)
                                        value_306 = _Cell(value_305)
                                        _stmt_stack[-1].append(value_306)
                                        value_307 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_301, value_302, value_306)
                                    with _roots.heap.statement_context:
                                        value_308 = local_t2p_l545_923cc8f8e1_298
                                        value_309 = _Cell(value_308)
                                        _stmt_stack[-1].append(value_309)
                                        value_310 = _Cell("checks")
                                        _stmt_stack[-1].append(value_310)
                                        def value_311():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_312 = _Vector([], 0)
                                                    local_t2p_l546_a6850d7b55_312 = _roots.bind(_Cell(value_312))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_314 = _roots.keep(local_t2p_l546_a6850d7b55_312)
                                                value_315 = value_314
                                            return value_315
                                        value_316 = _roots.keep(value_311())
                                        value_317 = _Cell(value_316)
                                        _stmt_stack[-1].append(value_317)
                                        value_318 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_317)
                                        _stmt_stack[-1].append(value_318)
                                        value_319 = _Cell(value_318)
                                        _stmt_stack[-1].append(value_319)
                                        value_320 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_309, value_310, value_319)
                                    value_321 = local_t2p_l545_923cc8f8e1_298
                                    value_322 = value_321
                                value_323 = _Cell(value_322)
                                _stmt_stack[-1].append(value_323)
                                value_324 = _roots.keep(_Vector([value_297, value_323], 2))
                                local_t2p_l547_9596fa1b52_324 = _roots.bind(_Cell(value_324))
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
                            value_326 = _roots.keep(local_t2p_l547_9596fa1b52_324)
                            value_327 = value_326
                        value_328 = _Cell(value_327)
                        _stmt_stack[-1].append(value_328)
                        value_329 = _Cell("mergeDefs")
                        _stmt_stack[-1].append(value_329)
                        value_330 = _Cell(True)
                        _stmt_stack[-1].append(value_330)
                        value_331 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_291, value_293, value_328, value_329, value_330)
                        _stmt_stack[-1].append(value_331)
                        value_332 = _Cell(value_331)
                        _stmt_stack[-1].append(value_332)
                        value_333 = _roots.keep(_Vector([value_280, value_332], 2))
                        local_t2p_l548_ea772ff224_333 = _roots.bind(_Cell(value_333))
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
                    value_335 = _roots.keep(local_t2p_l548_ea772ff224_333)
                    value_336 = value_335
                value_337 = _Cell(value_336)
                _stmt_stack[-1].append(value_337)
                value_338 = _Cell("clone")
                _stmt_stack[-1].append(value_338)
                value_339 = _Cell(True)
                _stmt_stack[-1].append(value_339)
                value_340 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_276, value_278, value_337, value_338, value_339)
                _stmt_stack[-1].append(value_340)
                raise _Return(value_340)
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
                value_341 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_341)
                raise _Return(value_341)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_385700f4e6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_385700f4e6(state, local_t2p_l634_a026369f9e_0, local_t2p_l635_82f0ee5a18_1, local_t2p_l636_6650c94c34_2, local_t2p_l637_47b830c661_3, local_t2p_l638_6444e06f1d_4, local_t2p_l639_d53044111a_5, local_t2p_l640_85f8367caa_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_385700f4e6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_385700f4e6, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_a4969f2b5aad, unit_a6ebd21cccb4, unit_a87369164ae0, unit_ac73ed8aef22, unit_b64f2ca93958, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_385700f4e6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_f as unit_a4969f2b5aad
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_7 as unit_a87369164ae0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_a as unit_b64f2ca93958
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_385700f4e6 = True
    with state._heap.frame(state, (local_t2p_l634_a026369f9e_0, local_t2p_l635_82f0ee5a18_1, local_t2p_l636_6650c94c34_2, local_t2p_l637_47b830c661_3, local_t2p_l638_6444e06f1d_4, local_t2p_l639_d53044111a_5, local_t2p_l640_85f8367caa_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_8 = local_t2p_l640_85f8367caa_6.get()
                        local_t2p_l641_85da2fe7a1_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l641_85da2fe7a1_8)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = local_t2p_l641_85da2fe7a1_8
                    value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_11)
                    value_12 = _storage._equal_e18b50ad06c684(value_10, value_11)
                    if value_12:
                        value_14 = "partial"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_13 = value_15
                    else:
                        value_16 = local_t2p_l641_85da2fe7a1_8
                        value_13 = value_16
                    value_17 = _roots.keep(value_13)
                local_t2p_l642_998f1173c8_17 = value_17
                _roots.scopes[-1].append(local_t2p_l642_998f1173c8_17)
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
                value_19 = _Cell("currDef")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(False)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l643_9b82357b6d_21 = value_21
                _roots.scopes[-1].append(local_t2p_l643_9b82357b6d_21)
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
                value_23 = _Cell("checks")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(False)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l644_1fb6468999_25 = value_25
                _roots.scopes[-1].append(local_t2p_l644_1fb6468999_25)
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
                value_27 = _Cell("hasChecks")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(False)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l645_e74e9d1d11_29 = value_29
                _roots.scopes[-1].append(local_t2p_l645_e74e9d1d11_29)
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
                value_31 = _Cell("selected")
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(False)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                local_t2p_l646_9f9576e58c_33 = value_33
                _roots.scopes[-1].append(local_t2p_l646_9f9576e58c_33)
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
                value_35 = _Cell("newShape")
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(False)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_35, value_36)
                _stmt_stack[-1].append(value_37)
                local_t2p_l647_f7fab69391_37 = value_37
                _roots.scopes[-1].append(local_t2p_l647_f7fab69391_37)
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
                value_39 = local_t2p_l643_9b82357b6d_21
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l638_6444e06f1d_4.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("_zod")
                _stmt_stack[-1].append(value_43)
                value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_42, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("def")
                _stmt_stack[-1].append(value_46)
                value_47 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_45, value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_40, value_48)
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
                value_50 = local_t2p_l644_1fb6468999_25
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l643_9b82357b6d_21
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell("checks")
                _stmt_stack[-1].append(value_56)
                value_57 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_55, value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_51, value_58)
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
                value_60 = local_t2p_l645_e74e9d1d11_29
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_62 = local_t2p_l644_1fb6468999_25
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63)
                        _stmt_stack[-1].append(value_64)
                        local_t2p_l648_ad779565a6_64 = value_64
                        _roots.scopes[-1].append(local_t2p_l648_ad779565a6_64)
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
                    value_66 = local_t2p_l648_ad779565a6_64
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_67)
                    if value_68:
                        value_70 = local_t2p_l644_1fb6468999_25
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell("length")
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_73, value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = 0.0
                        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_77,))
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell("Gt")
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_76, value_79, value_80)
                        value_82 = value_81
                        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_82,))
                        _stmt_stack[-1].append(value_83)
                        value_69 = value_83
                    else:
                        value_84 = local_t2p_l648_ad779565a6_64
                        value_69 = value_84
                    value_85 = _roots.keep(value_69)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_61, value_86)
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
                value_88 = local_t2p_l645_e74e9d1d11_29
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_91)
                if value_92:
                    _stmt_stack.append([])
                    try:
                        value_93 = _Cell("Error")
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(True)
                        _stmt_stack[-1].append(value_94)
                        value_95 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_93, value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_97 = "."
                                value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_97,))
                                _stmt_stack[-1].append(value_98)
                                value_99 = _Cell(value_98)
                                _stmt_stack[-1].append(value_99)
                                value_100 = local_t2p_l642_998f1173c8_17
                                value_101 = _Cell(value_100)
                                _stmt_stack[-1].append(value_101)
                                value_102 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_101)
                                _stmt_stack[-1].append(value_102)
                                value_103 = _Cell(value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = "() cannot be used on object schemas containing refinements"
                                value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
                                _stmt_stack[-1].append(value_105)
                                value_106 = _Cell(value_105)
                                _stmt_stack[-1].append(value_106)
                                value_107 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_103, value_106)
                                _stmt_stack[-1].append(value_107)
                                value_108 = _Cell(value_107)
                                _stmt_stack[-1].append(value_108)
                                value_109 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_99, value_108)
                                _stmt_stack[-1].append(value_109)
                                value_110 = _Cell(value_109)
                                _stmt_stack[-1].append(value_110)
                                value_111 = _roots.keep(_Vector([value_110], 1))
                                local_t2p_l649_05842a0753_111 = _roots.bind(_Cell(value_111))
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
                            value_113 = _roots.keep(local_t2p_l649_05842a0753_111)
                            value_114 = value_113
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_96, value_115)
                        _stmt_stack[-1].append(value_116)
                        raise _Thrown("_exception_e18b50ad06c684", value_116, True)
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
                value_117 = local_t2p_l646_9f9576e58c_33
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = local_t2p_l639_d53044111a_5.get()
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_120)
                if value_121:
                    value_123 = _Cell("Set")
                    _stmt_stack[-1].append(value_123)
                    value_124 = _Cell(True)
                    _stmt_stack[-1].append(value_124)
                    value_125 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_123, value_124)
                    _stmt_stack[-1].append(value_125)
                    value_126 = _Cell(value_125)
                    _stmt_stack[-1].append(value_126)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_127 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:14948")
                            _stmt_stack[-1].append(value_127)
                            value_128 = _Cell("maskedKeys")
                            _stmt_stack[-1].append(value_128)
                            value_129 = _Cell(2.0)
                            _stmt_stack[-1].append(value_129)
                            value_130 = _Cell("function maskedKeys(schema, mask) {\n    const raw = sourceShape(schema);\n    const keys = [];\n    // `for...in` skips symbols, so a symbol in the mask would select nothing\n    for (const key of Reflect.ownKeys(mask)) {\n        if (!Object.getOwnPropertyDescriptor(raw, key)?.enumerable) {\n            throw new Error(`Unrecognized key: \"${String(key)}\"`);\n        }\n        if (mask[key])\n            keys.push(key);\n    }\n    return keys;\n}")
                            _stmt_stack[-1].append(value_130)
                            value_131 = _Cell(True)
                            _stmt_stack[-1].append(value_131)
                            value_132 = _Cell(True)
                            _stmt_stack[-1].append(value_132)
                            def value_133():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_b5b01f3552(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_133()
                                return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_b5b01f3552, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_b5b01f3552), (state, ))
                            value_134 = _roots.keep(value_133())
                            value_135 = _Cell(value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_127, value_128, value_129, value_130, value_131, value_132, value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_138)
                            value_139 = _Cell(value_138)
                            _stmt_stack[-1].append(value_139)
                            with _roots.heap.scope_context:
                                try:
                                    value_140 = local_t2p_l638_6444e06f1d_4.get()
                                    value_141 = _Cell(value_140)
                                    value_142 = local_t2p_l639_d53044111a_5.get()
                                    value_143 = _Cell(value_142)
                                    value_144 = _Vector([value_141, value_143], 2)
                                    local_t2p_l650_18d74559bc_144 = _roots.bind(_Cell(value_144))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_146 = _roots.keep(local_t2p_l650_18d74559bc_144)
                                value_147 = value_146
                            value_148 = _Cell(value_147)
                            _stmt_stack[-1].append(value_148)
                            value_149 = _Cell("maskedKeys")
                            _stmt_stack[-1].append(value_149)
                            value_150 = _Cell(True)
                            _stmt_stack[-1].append(value_150)
                            value_151 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_137, value_139, value_148, value_149, value_150)
                            _stmt_stack[-1].append(value_151)
                            value_152 = _Cell(value_151)
                            _stmt_stack[-1].append(value_152)
                            value_153 = _roots.keep(_Vector([value_152], 1))
                            local_t2p_l651_34cfb1359f_153 = _roots.bind(_Cell(value_153))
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
                        value_155 = _roots.keep(local_t2p_l651_34cfb1359f_153)
                        value_156 = value_155
                    value_157 = _Cell(value_156)
                    _stmt_stack[-1].append(value_157)
                    value_158 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_126, value_157)
                    _stmt_stack[-1].append(value_158)
                    value_122 = value_158
                else:
                    value_159 = _Cell("undefined")
                    _stmt_stack[-1].append(value_159)
                    value_160 = _Cell(True)
                    _stmt_stack[-1].append(value_160)
                    value_161 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_159, value_160)
                    _stmt_stack[-1].append(value_161)
                    value_122 = value_161
                value_162 = _Cell(value_122)
                _stmt_stack[-1].append(value_162)
                value_163 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_118, value_162)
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
                value_164 = local_t2p_l647_f7fab69391_37
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_166 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_166)
                        local_t2p_l652_5894f26a25_166 = value_166
                        _roots.scopes[-1].append(local_t2p_l652_5894f26a25_166)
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
                    value_168 = local_t2p_l652_5894f26a25_166
                    value_169 = value_168
                value_170 = _Cell(value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_165, value_170)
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
                value_172 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:5562")
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell("mirrorShape")
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell(4.0)
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell("function mirrorShape(target, source, keys, wrap) {\n    const raw = sourceShape(source);\n    for (const key of keys) {\n        const desc = Object.getOwnPropertyDescriptor(raw, key);\n        if (!desc.enumerable)\n            continue;\n        if (desc.get) {\n            deferProp(target, key, () => {\n                const value = source._zod.def.shape[key];\n                return wrap ? wrap(value, key) : value;\n            });\n        }\n        else\n            putProp(target, key, wrap ? wrap(desc.value, key) : desc.value);\n    }\n}")
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell(True)
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell(True)
                _stmt_stack[-1].append(value_177)
                def value_178():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_bb4091a9fd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_178()
                    return _Function(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_bb4091a9fd, invoke, clone, state._function_code(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_bb4091a9fd), (state, ))
                value_179 = _roots.keep(value_178())
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_172, value_173, value_174, value_175, value_176, value_177, value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = _Cell(value_181)
                _stmt_stack[-1].append(value_182)
                value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_183)
                value_184 = _Cell(value_183)
                _stmt_stack[-1].append(value_184)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_185 = local_t2p_l647_f7fab69391_37
                        value_186 = _Cell(value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_186)
                        _stmt_stack[-1].append(value_187)
                        value_188 = _Cell(value_187)
                        _stmt_stack[-1].append(value_188)
                        value_189 = local_t2p_l638_6444e06f1d_4.get()
                        _stmt_stack[-1].append(value_189)
                        value_190 = _Cell(value_189)
                        _stmt_stack[-1].append(value_190)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_191 = _Cell("Reflect")
                                _stmt_stack[-1].append(value_191)
                                value_192 = _Cell(True)
                                _stmt_stack[-1].append(value_192)
                                value_193 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_191, value_192)
                                _stmt_stack[-1].append(value_193)
                                local_t2p_l653_07b27e793e_193 = value_193
                                _roots.scopes[-1].append(local_t2p_l653_07b27e793e_193)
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
                                value_195 = local_t2p_l653_07b27e793e_193
                                value_196 = _Cell(value_195)
                                _stmt_stack[-1].append(value_196)
                                value_197 = "ownKeys"
                                value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_197,))
                                _stmt_stack[-1].append(value_198)
                                value_199 = _Cell(value_198)
                                _stmt_stack[-1].append(value_199)
                                value_200 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_196, value_199)
                                _stmt_stack[-1].append(value_200)
                                local_t2p_l654_678a640f03_200 = value_200
                                _roots.scopes[-1].append(local_t2p_l654_678a640f03_200)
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
                                value_202 = local_t2p_l653_07b27e793e_193
                                value_203 = _Cell(value_202)
                                _stmt_stack[-1].append(value_203)
                                value_204 = local_t2p_l654_678a640f03_200
                                value_205 = _Cell(value_204)
                                _stmt_stack[-1].append(value_205)
                                value_206 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_203, value_205)
                                _stmt_stack[-1].append(value_206)
                                local_t2p_l655_353af15445_206 = value_206
                                _roots.scopes[-1].append(local_t2p_l655_353af15445_206)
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
                            value_208 = local_t2p_l655_353af15445_206
                            value_209 = _Cell(value_208)
                            _stmt_stack[-1].append(value_209)
                            value_210 = local_t2p_l653_07b27e793e_193
                            value_211 = _Cell(value_210)
                            _stmt_stack[-1].append(value_211)
                            value_212 = local_t2p_l654_678a640f03_200
                            value_213 = _Cell(value_212)
                            _stmt_stack[-1].append(value_213)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_214 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:4232")
                                    _stmt_stack[-1].append(value_214)
                                    value_215 = _Cell("sourceShape")
                                    _stmt_stack[-1].append(value_215)
                                    value_216 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = _Cell("function sourceShape(schema) {\n    return rawShape(schema._zod.def) ?? schema._zod.def.shape;\n}")
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = _Cell(True)
                                    _stmt_stack[-1].append(value_218)
                                    value_219 = _Cell(True)
                                    _stmt_stack[-1].append(value_219)
                                    def value_220():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_220()
                                        return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295), (state, ))
                                    value_221 = _roots.keep(value_220())
                                    value_222 = _Cell(value_221)
                                    _stmt_stack[-1].append(value_222)
                                    value_223 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_214, value_215, value_216, value_217, value_218, value_219, value_222)
                                    _stmt_stack[-1].append(value_223)
                                    value_224 = _Cell(value_223)
                                    _stmt_stack[-1].append(value_224)
                                    value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_225)
                                    value_226 = _Cell(value_225)
                                    _stmt_stack[-1].append(value_226)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_227 = local_t2p_l638_6444e06f1d_4.get()
                                            value_228 = _Cell(value_227)
                                            value_229 = _Vector([value_228], 1)
                                            local_t2p_l656_cd98ff9fb5_229 = _roots.bind(_Cell(value_229))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_231 = _roots.keep(local_t2p_l656_cd98ff9fb5_229)
                                        value_232 = value_231
                                    value_233 = _Cell(value_232)
                                    _stmt_stack[-1].append(value_233)
                                    value_234 = _Cell("sourceShape")
                                    _stmt_stack[-1].append(value_234)
                                    value_235 = _Cell(True)
                                    _stmt_stack[-1].append(value_235)
                                    value_236 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_224, value_226, value_233, value_234, value_235)
                                    _stmt_stack[-1].append(value_236)
                                    value_237 = _Cell(value_236)
                                    _stmt_stack[-1].append(value_237)
                                    value_238 = _roots.keep(_Vector([value_237], 1))
                                    local_t2p_l657_7d4f4a1a81_238 = _roots.bind(_Cell(value_238))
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
                                value_240 = _roots.keep(local_t2p_l657_7d4f4a1a81_238)
                                value_241 = value_240
                            value_242 = _Cell(value_241)
                            _stmt_stack[-1].append(value_242)
                            value_243 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_209, value_211, value_213, value_242)
                            _stmt_stack[-1].append(value_243)
                            value_244 = value_243
                        value_245 = _Cell(value_244)
                        _stmt_stack[-1].append(value_245)
                        with _roots.heap.scope_context:
                            try:
                                value_246 = local_t2p_l637_47b830c661_3.get()
                                local_t2p_l658_63d3135f75_246 = value_246
                                _roots.scopes[-1].append(local_t2p_l658_63d3135f75_246)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_248 = local_t2p_l658_63d3135f75_246
                            value_249 = _Cell(value_248)
                            _stmt_stack[-1].append(value_249)
                            value_250 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_249)
                            if value_250:
                                value_252 = _Cell("")
                                _stmt_stack[-1].append(value_252)
                                value_253 = _Cell(2.0)
                                _stmt_stack[-1].append(value_253)
                                value_254 = _Cell("(value, key) => (selected && !selected.has(key) ? value : new Class({ type: \"optional\", innerType: value }))")
                                _stmt_stack[-1].append(value_254)
                                value_255 = _Cell(False)
                                _stmt_stack[-1].append(value_255)
                                value_256 = _Cell(True)
                                _stmt_stack[-1].append(value_256)
                                value_257 = local_t2p_l637_47b830c661_3.get()
                                _stmt_stack[-1].append(value_257)
                                value_258 = _Cell(value_257)
                                _stmt_stack[-1].append(value_258)
                                value_259 = local_t2p_l646_9f9576e58c_33
                                value_260 = _Cell(value_259)
                                _stmt_stack[-1].append(value_260)
                                def value_261(capture0, capture1):
                                    def invoke(argument2, argument3, argument4, argument5):
                                        return unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_b984a409d9(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                    def clone():
                                        value_262 = capture0.get()
                                        value_263 = _storage._copy_e18b50ad06c684(value_262, True)
                                        value_264 = _Cell(value_263)
                                        value_265 = capture1.get()
                                        value_266 = _Cell(value_265)
                                        return value_261(value_264, value_266)
                                    return _Function(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_b984a409d9, invoke, clone, state._function_code(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_b984a409d9), (state, capture0, capture1,))
                                value_267 = _roots.keep(value_261(value_258, value_260))
                                value_268 = _Cell(value_267)
                                _stmt_stack[-1].append(value_268)
                                value_269 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_252, value_253, value_254, value_255, value_256, value_268)
                                _stmt_stack[-1].append(value_269)
                                value_251 = value_269
                            else:
                                value_270 = local_t2p_l658_63d3135f75_246
                                value_251 = value_270
                            value_271 = _roots.keep(value_251)
                        value_272 = _Cell(value_271)
                        _stmt_stack[-1].append(value_272)
                        value_273 = _roots.keep(_Vector([value_188, value_190, value_245, value_272], 4))
                        local_t2p_l659_baca5b472a_273 = _roots.bind(_Cell(value_273))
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
                    value_275 = _roots.keep(local_t2p_l659_baca5b472a_273)
                    value_276 = value_275
                value_277 = _Cell(value_276)
                _stmt_stack[-1].append(value_277)
                value_278 = _Cell("mirrorShape")
                _stmt_stack[-1].append(value_278)
                value_279 = _Cell(True)
                _stmt_stack[-1].append(value_279)
                value_280 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_182, value_184, value_277, value_278, value_279)
                _stmt_stack[-1].append(value_280)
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
                value_281 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:11451")
                _stmt_stack[-1].append(value_281)
                value_282 = _Cell("clone")
                _stmt_stack[-1].append(value_282)
                value_283 = _Cell(3.0)
                _stmt_stack[-1].append(value_283)
                value_284 = _Cell("function clone(inst, def, params) {\n    const cl = new inst._zod.constr(def ?? inst._zod.def);\n    if (!def || params?.parent)\n        cl._zod.parent = inst;\n    return cl;\n}")
                _stmt_stack[-1].append(value_284)
                value_285 = _Cell(True)
                _stmt_stack[-1].append(value_285)
                value_286 = _Cell(True)
                _stmt_stack[-1].append(value_286)
                def value_287():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_d09a07a31f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_287()
                    return _Function(unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_d09a07a31f, invoke, clone, state._function_code(unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_d09a07a31f), (state, ))
                value_288 = _roots.keep(value_287())
                value_289 = _Cell(value_288)
                _stmt_stack[-1].append(value_289)
                value_290 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_281, value_282, value_283, value_284, value_285, value_286, value_289)
                _stmt_stack[-1].append(value_290)
                value_291 = _Cell(value_290)
                _stmt_stack[-1].append(value_291)
                value_292 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_292)
                value_293 = _Cell(value_292)
                _stmt_stack[-1].append(value_293)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_294 = local_t2p_l638_6444e06f1d_4.get()
                        _stmt_stack[-1].append(value_294)
                        value_295 = _Cell(value_294)
                        _stmt_stack[-1].append(value_295)
                        value_296 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:6525")
                        _stmt_stack[-1].append(value_296)
                        value_297 = _Cell("mergeDefs")
                        _stmt_stack[-1].append(value_297)
                        value_298 = _Cell(0.0)
                        _stmt_stack[-1].append(value_298)
                        value_299 = _Cell("function mergeDefs(...defs) {\n    const mergedDescriptors = {};\n    for (const def of defs) {\n        const descriptors = Object.getOwnPropertyDescriptors(def);\n        Object.assign(mergedDescriptors, descriptors);\n    }\n    return Object.defineProperties({}, mergedDescriptors);\n}")
                        _stmt_stack[-1].append(value_299)
                        value_300 = _Cell(True)
                        _stmt_stack[-1].append(value_300)
                        value_301 = _Cell(True)
                        _stmt_stack[-1].append(value_301)
                        def value_302():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_9cfeb84007(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_302()
                            return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_9cfeb84007, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_9cfeb84007), (state, ))
                        value_303 = _roots.keep(value_302())
                        value_304 = _Cell(value_303)
                        _stmt_stack[-1].append(value_304)
                        value_305 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_296, value_297, value_298, value_299, value_300, value_301, value_304)
                        _stmt_stack[-1].append(value_305)
                        value_306 = _Cell(value_305)
                        _stmt_stack[-1].append(value_306)
                        value_307 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_307)
                        value_308 = _Cell(value_307)
                        _stmt_stack[-1].append(value_308)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_309 = local_t2p_l638_6444e06f1d_4.get()
                                _stmt_stack[-1].append(value_309)
                                value_310 = _Cell(value_309)
                                _stmt_stack[-1].append(value_310)
                                value_311 = _Cell("_zod")
                                _stmt_stack[-1].append(value_311)
                                value_312 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_310, value_311)
                                _stmt_stack[-1].append(value_312)
                                value_313 = _Cell(value_312)
                                _stmt_stack[-1].append(value_313)
                                value_314 = _Cell("def")
                                _stmt_stack[-1].append(value_314)
                                value_315 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_313, value_314)
                                _stmt_stack[-1].append(value_315)
                                value_316 = _Cell(value_315)
                                _stmt_stack[-1].append(value_316)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_317 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_317)
                                        local_t2p_l660_4f8a1c8e3f_317 = value_317
                                        _roots.scopes[-1].append(local_t2p_l660_4f8a1c8e3f_317)
                                    with _roots.heap.statement_context:
                                        value_319 = local_t2p_l660_4f8a1c8e3f_317
                                        value_320 = _Cell(value_319)
                                        _stmt_stack[-1].append(value_320)
                                        value_321 = _Cell("shape")
                                        _stmt_stack[-1].append(value_321)
                                        value_322 = local_t2p_l647_f7fab69391_37
                                        value_323 = _Cell(value_322)
                                        _stmt_stack[-1].append(value_323)
                                        value_324 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_323)
                                        _stmt_stack[-1].append(value_324)
                                        value_325 = _Cell(value_324)
                                        _stmt_stack[-1].append(value_325)
                                        value_326 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_320, value_321, value_325)
                                    with _roots.heap.statement_context:
                                        value_327 = local_t2p_l660_4f8a1c8e3f_317
                                        value_328 = _Cell(value_327)
                                        _stmt_stack[-1].append(value_328)
                                        value_329 = _Cell("checks")
                                        _stmt_stack[-1].append(value_329)
                                        def value_330():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_331 = _Vector([], 0)
                                                    local_t2p_l661_e945fede9b_331 = _roots.bind(_Cell(value_331))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_333 = _roots.keep(local_t2p_l661_e945fede9b_331)
                                                value_334 = value_333
                                            return value_334
                                        value_335 = _roots.keep(value_330())
                                        value_336 = _Cell(value_335)
                                        _stmt_stack[-1].append(value_336)
                                        value_337 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_336)
                                        _stmt_stack[-1].append(value_337)
                                        value_338 = _Cell(value_337)
                                        _stmt_stack[-1].append(value_338)
                                        value_339 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_328, value_329, value_338)
                                    value_340 = local_t2p_l660_4f8a1c8e3f_317
                                    value_341 = value_340
                                value_342 = _Cell(value_341)
                                _stmt_stack[-1].append(value_342)
                                value_343 = _roots.keep(_Vector([value_316, value_342], 2))
                                local_t2p_l662_a458eb8ed8_343 = _roots.bind(_Cell(value_343))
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
                            value_345 = _roots.keep(local_t2p_l662_a458eb8ed8_343)
                            value_346 = value_345
                        value_347 = _Cell(value_346)
                        _stmt_stack[-1].append(value_347)
                        value_348 = _Cell("mergeDefs")
                        _stmt_stack[-1].append(value_348)
                        value_349 = _Cell(True)
                        _stmt_stack[-1].append(value_349)
                        value_350 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_306, value_308, value_347, value_348, value_349)
                        _stmt_stack[-1].append(value_350)
                        value_351 = _Cell(value_350)
                        _stmt_stack[-1].append(value_351)
                        value_352 = _roots.keep(_Vector([value_295, value_351], 2))
                        local_t2p_l663_97fcd78a94_352 = _roots.bind(_Cell(value_352))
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
                    value_354 = _roots.keep(local_t2p_l663_97fcd78a94_352)
                    value_355 = value_354
                value_356 = _Cell(value_355)
                _stmt_stack[-1].append(value_356)
                value_357 = _Cell("clone")
                _stmt_stack[-1].append(value_357)
                value_358 = _Cell(True)
                _stmt_stack[-1].append(value_358)
                value_359 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_291, value_293, value_356, value_357, value_358)
                _stmt_stack[-1].append(value_359)
                raise _Return(value_359)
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
                value_360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_360)
                raise _Return(value_360)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_aae6fd58ad = False
def fn____npm_cache_packages_e149b34141797f1bdf_aae6fd58ad(state, local_t2p_l760_affd952862_0, local_t2p_l761_f1fa3d661f_1, local_t2p_l762_958dc011ef_2, local_t2p_l763_8a8c0ae1d2_3, local_t2p_l764_cc48d4c60a_4, local_t2p_l765_375e29e749_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_aae6fd58ad"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_aae6fd58ad, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_aae6fd58ad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_aae6fd58ad = True
    with state._heap.frame(state, (local_t2p_l760_affd952862_0, local_t2p_l761_f1fa3d661f_1, local_t2p_l762_958dc011ef_2, local_t2p_l763_8a8c0ae1d2_3, local_t2p_l764_cc48d4c60a_4, local_t2p_l765_375e29e749_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("_a")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l766_b9767ceb6a_9 = _roots.bind(_Cell(value_9))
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
                value_11 = local_t2p_l766_b9767ceb6a_9.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_14)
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
                value_16 = _Cell("traits")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l767_4e0b331f2b_18 = value_18
                _roots.scopes[-1].append(local_t2p_l767_4e0b331f2b_18)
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
                value_20 = _Cell("schemaError")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l768_78a200b398_22 = _roots.bind(_Cell(value_22))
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
                value_24 = _Cell("message")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(False)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l769_9461ad846f_26 = value_26
                _roots.scopes[-1].append(local_t2p_l769_9461ad846f_26)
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
                value_28 = _Cell("full")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(False)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l770_844ab64cac_30 = _roots.bind(_Cell(value_30))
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
                value_32 = local_t2p_l767_4e0b331f2b_18
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l763_8a8c0ae1d2_3.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell("inst")
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_35, value_36)
                        _stmt_stack[-1].append(value_37)
                        local_t2p_l771_ef86241590_37 = value_37
                        _roots.scopes[-1].append(local_t2p_l771_ef86241590_37)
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
                    value_39 = local_t2p_l771_ef86241590_37
                    value_40 = value_39.tag
                    value_41 = value_40 == 0
                    value_42 = value_41
                    if not value_41:
                        value_43 = local_t2p_l771_ef86241590_37
                        value_44 = value_43.tag
                        value_45 = value_44 == 1
                        value_42 = value_45
                    if value_42:
                        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_47)
                        value_46 = value_47
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_48 = local_t2p_l771_ef86241590_37
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell("_zod")
                                _stmt_stack[-1].append(value_50)
                                value_51 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_49, value_50)
                                _stmt_stack[-1].append(value_51)
                                local_t2p_l772_01e028b4d2_51 = value_51
                                _roots.scopes[-1].append(local_t2p_l772_01e028b4d2_51)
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
                            value_53 = local_t2p_l772_01e028b4d2_51
                            value_54 = value_53.tag
                            value_55 = value_54 == 0
                            value_56 = value_55
                            if not value_55:
                                value_57 = local_t2p_l772_01e028b4d2_51
                                value_58 = value_57.tag
                                value_59 = value_58 == 1
                                value_56 = value_59
                            if value_56:
                                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_61)
                                value_60 = value_61
                            else:
                                value_62 = local_t2p_l772_01e028b4d2_51
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = _Cell("traits")
                                _stmt_stack[-1].append(value_64)
                                value_65 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_63, value_64)
                                _stmt_stack[-1].append(value_65)
                                value_60 = value_65
                            value_66 = _roots.keep(value_60)
                        value_46 = value_66
                    value_67 = _roots.keep(value_46)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_33, value_68)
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
                        value_70 = local_t2p_l767_4e0b331f2b_18
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71)
                        _stmt_stack[-1].append(value_72)
                        local_t2p_l773_25a2d54c13_72 = value_72
                        _roots.scopes[-1].append(local_t2p_l773_25a2d54c13_72)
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
                    value_74 = local_t2p_l773_25a2d54c13_72
                    value_75 = value_74.tag
                    value_76 = value_75 == 0
                    value_77 = value_76
                    if not value_76:
                        value_78 = local_t2p_l773_25a2d54c13_72
                        value_79 = value_78.tag
                        value_80 = value_79 == 1
                        value_77 = value_80
                    if value_77:
                        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_82)
                        value_81 = value_82
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_83 = local_t2p_l773_25a2d54c13_72
                                local_t2p_l774_f1bfee5ad1_83 = value_83
                                _roots.scopes[-1].append(local_t2p_l774_f1bfee5ad1_83)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_85 = local_t2p_l774_f1bfee5ad1_83
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = "has"
                                value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
                                _stmt_stack[-1].append(value_88)
                                value_89 = _Cell(value_88)
                                _stmt_stack[-1].append(value_89)
                                value_90 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_86, value_89)
                                _stmt_stack[-1].append(value_90)
                                local_t2p_l775_706758f197_90 = value_90
                                _roots.scopes[-1].append(local_t2p_l775_706758f197_90)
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
                                value_92 = local_t2p_l774_f1bfee5ad1_83
                                value_93 = _Cell(value_92)
                                _stmt_stack[-1].append(value_93)
                                value_94 = local_t2p_l775_706758f197_90
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_93, value_95)
                                _stmt_stack[-1].append(value_96)
                                local_t2p_l776_8a3d472d54_96 = value_96
                                _roots.scopes[-1].append(local_t2p_l776_8a3d472d54_96)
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
                            value_98 = local_t2p_l776_8a3d472d54_96
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = local_t2p_l774_f1bfee5ad1_83
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = local_t2p_l775_706758f197_90
                            value_103 = _Cell(value_102)
                            _stmt_stack[-1].append(value_103)
                            with _roots.heap.scope_context:
                                try:
                                    value_104 = "$ZodType"
                                    value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
                                    value_106 = _Cell(value_105)
                                    value_107 = _Vector([value_106], 1)
                                    local_t2p_l777_73013fae5a_107 = _roots.bind(_Cell(value_107))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_109 = _roots.keep(local_t2p_l777_73013fae5a_107)
                                value_110 = value_109
                            value_111 = _Cell(value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_99, value_101, value_103, value_111)
                            _stmt_stack[-1].append(value_112)
                            value_113 = value_112
                        value_81 = value_113
                    value_114 = _roots.keep(value_81)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_115)
                if value_116:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_117 = local_t2p_l767_4e0b331f2b_18
                                value_118 = _Cell(value_117)
                                _stmt_stack[-1].append(value_118)
                                value_119 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_118)
                                _stmt_stack[-1].append(value_119)
                                local_t2p_l778_53aa33fb10_119 = value_119
                                _roots.scopes[-1].append(local_t2p_l778_53aa33fb10_119)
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
                                value_121 = local_t2p_l778_53aa33fb10_119
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = "has"
                                value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_123,))
                                _stmt_stack[-1].append(value_124)
                                value_125 = _Cell(value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_122, value_125)
                                _stmt_stack[-1].append(value_126)
                                local_t2p_l779_c8c1da2317_126 = value_126
                                _roots.scopes[-1].append(local_t2p_l779_c8c1da2317_126)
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
                                value_128 = local_t2p_l778_53aa33fb10_119
                                value_129 = _Cell(value_128)
                                _stmt_stack[-1].append(value_129)
                                value_130 = local_t2p_l779_c8c1da2317_126
                                value_131 = _Cell(value_130)
                                _stmt_stack[-1].append(value_131)
                                value_132 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_129, value_131)
                                _stmt_stack[-1].append(value_132)
                                local_t2p_l780_fbfd6948bc_132 = value_132
                                _roots.scopes[-1].append(local_t2p_l780_fbfd6948bc_132)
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
                            value_134 = local_t2p_l780_fbfd6948bc_132
                            value_135 = _Cell(value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = local_t2p_l778_53aa33fb10_119
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = local_t2p_l779_c8c1da2317_126
                            value_139 = _Cell(value_138)
                            _stmt_stack[-1].append(value_139)
                            with _roots.heap.scope_context:
                                try:
                                    value_140 = "$ZodCheck"
                                    value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_140,))
                                    value_142 = _Cell(value_141)
                                    value_143 = _Vector([value_142], 1)
                                    local_t2p_l781_c47e86511d_143 = _roots.bind(_Cell(value_143))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_145 = _roots.keep(local_t2p_l781_c47e86511d_143)
                                value_146 = value_145
                            value_147 = _Cell(value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_135, value_137, value_139, value_147)
                            _stmt_stack[-1].append(value_148)
                            value_149 = value_148
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_150)
                        if value_151:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_152():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_153 = local_t2p_l763_8a8c0ae1d2_3.get()
                                                        local_t2p_l782_9fb05ece17_153 = value_153
                                                        _roots.scopes[-1].append(local_t2p_l782_9fb05ece17_153)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_155 = local_t2p_l766_b9767ceb6a_9.get()
                                                        _stmt_stack[-1].append(value_155)
                                                        value_156 = _Cell(value_155)
                                                        _stmt_stack[-1].append(value_156)
                                                        value_157 = local_t2p_l782_9fb05ece17_153
                                                        value_158 = _Cell(value_157)
                                                        _stmt_stack[-1].append(value_158)
                                                        value_159 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_156, value_158)
                                                    value_160 = local_t2p_l782_9fb05ece17_153
                                                    value_161 = value_160
                                                value_162 = _roots.keep(value_161)
                                            return value_162
                                        value_163 = _roots.keep(value_152())
                                        value_164 = _Cell(value_163)
                                        _stmt_stack[-1].append(value_164)
                                        value_165 = _Cell("schema")
                                        _stmt_stack[-1].append(value_165)
                                        value_166 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_164, value_165)
                                        _stmt_stack[-1].append(value_166)
                                        local_t2p_l783_2669cbf378_166 = value_166
                                        _roots.scopes[-1].append(local_t2p_l783_2669cbf378_166)
                                    value_168 = local_t2p_l783_2669cbf378_166
                                    value_169 = value_168.tag
                                    value_170 = value_169 == 0
                                    value_171 = value_170
                                    if not value_170:
                                        value_172 = local_t2p_l783_2669cbf378_166
                                        value_173 = value_172.tag
                                        value_174 = value_173 == 1
                                        value_171 = value_174
                                    if value_171:
                                        def value_176():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_177 = local_t2p_l766_b9767ceb6a_9.get()
                                                    _stmt_stack[-1].append(value_177)
                                                    value_178 = _Cell(value_177)
                                                    _stmt_stack[-1].append(value_178)
                                                    value_179 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_178)
                                                    _stmt_stack[-1].append(value_179)
                                                    local_t2p_l784_c1f4f6aa18_179 = value_179
                                                    _roots.scopes[-1].append(local_t2p_l784_c1f4f6aa18_179)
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
                                                    value_181 = "schema"
                                                    value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_181,))
                                                    local_t2p_l785_e1d90031cb_182 = value_182
                                                    _roots.scopes[-1].append(local_t2p_l785_e1d90031cb_182)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_184 = local_t2p_l763_8a8c0ae1d2_3.get()
                                                        _stmt_stack[-1].append(value_184)
                                                        value_185 = _Cell(value_184)
                                                        _stmt_stack[-1].append(value_185)
                                                        value_186 = _Cell("inst")
                                                        _stmt_stack[-1].append(value_186)
                                                        value_187 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_185, value_186)
                                                        _stmt_stack[-1].append(value_187)
                                                        local_t2p_l786_6ad99cade3_187 = value_187
                                                        _roots.scopes[-1].append(local_t2p_l786_6ad99cade3_187)
                                                    with _roots.heap.statement_context:
                                                        value_189 = local_t2p_l784_c1f4f6aa18_179
                                                        value_190 = _Cell(value_189)
                                                        _stmt_stack[-1].append(value_190)
                                                        value_191 = local_t2p_l785_e1d90031cb_182
                                                        value_192 = _Cell(value_191)
                                                        _stmt_stack[-1].append(value_192)
                                                        value_193 = local_t2p_l786_6ad99cade3_187
                                                        value_194 = _Cell(value_193)
                                                        _stmt_stack[-1].append(value_194)
                                                        value_195 = _Cell(True)
                                                        _stmt_stack[-1].append(value_195)
                                                        value_196 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_190, value_192, value_194, value_195)
                                                    value_197 = local_t2p_l786_6ad99cade3_187
                                                    value_198 = value_197
                                                value_199 = _roots.keep(value_198)
                                            return value_199
                                        value_200 = _roots.keep(value_176())
                                        value_175 = value_200
                                    else:
                                        value_201 = local_t2p_l783_2669cbf378_166
                                        value_175 = value_201
                                    value_202 = _roots.keep(value_175)
                        else:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_203 = local_t2p_l763_8a8c0ae1d2_3.get()
                                        local_t2p_l787_046bc2e8f1_203 = value_203
                                        _roots.scopes[-1].append(local_t2p_l787_046bc2e8f1_203)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_205 = "schema"
                                        value_206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_205,))
                                        local_t2p_l788_cc7389185a_206 = value_206
                                        _roots.scopes[-1].append(local_t2p_l788_cc7389185a_206)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_208 = local_t2p_l763_8a8c0ae1d2_3.get()
                                            _stmt_stack[-1].append(value_208)
                                            value_209 = _Cell(value_208)
                                            _stmt_stack[-1].append(value_209)
                                            value_210 = _Cell("inst")
                                            _stmt_stack[-1].append(value_210)
                                            value_211 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_209, value_210)
                                            _stmt_stack[-1].append(value_211)
                                            local_t2p_l789_b9b5eeef75_211 = value_211
                                            _roots.scopes[-1].append(local_t2p_l789_b9b5eeef75_211)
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
                                            value_213 = local_t2p_l787_046bc2e8f1_203
                                            value_214 = _Cell(value_213)
                                            _stmt_stack[-1].append(value_214)
                                            value_215 = local_t2p_l788_cc7389185a_206
                                            value_216 = _Cell(value_215)
                                            _stmt_stack[-1].append(value_216)
                                            value_217 = local_t2p_l789_b9b5eeef75_211
                                            value_218 = _Cell(value_217)
                                            _stmt_stack[-1].append(value_218)
                                            value_219 = _Cell(True)
                                            _stmt_stack[-1].append(value_219)
                                            value_220 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_214, value_216, value_218, value_219)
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
                                        value_221 = local_t2p_l789_b9b5eeef75_211
                                        value_222 = value_221
                                    value_223 = _roots.keep(value_222)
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
                value_224 = local_t2p_l768_78a200b398_22.get()
                _stmt_stack[-1].append(value_224)
                value_225 = _Cell(value_224)
                _stmt_stack[-1].append(value_225)
                value_226 = local_t2p_l763_8a8c0ae1d2_3.get()
                _stmt_stack[-1].append(value_226)
                value_227 = _Cell(value_226)
                _stmt_stack[-1].append(value_227)
                value_228 = _Cell("schema")
                _stmt_stack[-1].append(value_228)
                value_229 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_227, value_228)
                _stmt_stack[-1].append(value_229)
                value_230 = _Cell(value_229)
                _stmt_stack[-1].append(value_230)
                value_231 = local_t2p_l763_8a8c0ae1d2_3.get()
                _stmt_stack[-1].append(value_231)
                value_232 = _Cell(value_231)
                _stmt_stack[-1].append(value_232)
                value_233 = _Cell("inst")
                _stmt_stack[-1].append(value_233)
                value_234 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_232, value_233)
                _stmt_stack[-1].append(value_234)
                value_235 = _Cell(value_234)
                _stmt_stack[-1].append(value_235)
                value_236 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_230, value_235)
                value_237 = not (value_236)
                value_238 = value_237
                value_239 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_238,))
                _stmt_stack[-1].append(value_239)
                value_240 = _Cell(value_239)
                _stmt_stack[-1].append(value_240)
                value_241 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_240)
                if value_241:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_243 = local_t2p_l763_8a8c0ae1d2_3.get()
                            _stmt_stack[-1].append(value_243)
                            value_244 = _Cell(value_243)
                            _stmt_stack[-1].append(value_244)
                            value_245 = _Cell("schema")
                            _stmt_stack[-1].append(value_245)
                            value_246 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_244, value_245)
                            _stmt_stack[-1].append(value_246)
                            local_t2p_l790_c854a6275b_246 = value_246
                            _roots.scopes[-1].append(local_t2p_l790_c854a6275b_246)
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
                        value_248 = local_t2p_l790_c854a6275b_246
                        value_249 = value_248.tag
                        value_250 = value_249 == 0
                        value_251 = value_250
                        if not value_250:
                            value_252 = local_t2p_l790_c854a6275b_246
                            value_253 = value_252.tag
                            value_254 = value_253 == 1
                            value_251 = value_254
                        if value_251:
                            value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_256)
                            value_255 = value_256
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_257 = local_t2p_l790_c854a6275b_246
                                    value_258 = _Cell(value_257)
                                    _stmt_stack[-1].append(value_258)
                                    value_259 = _Cell("_zod")
                                    _stmt_stack[-1].append(value_259)
                                    value_260 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_258, value_259)
                                    _stmt_stack[-1].append(value_260)
                                    value_261 = _Cell(value_260)
                                    _stmt_stack[-1].append(value_261)
                                    value_262 = _Cell("def")
                                    _stmt_stack[-1].append(value_262)
                                    value_263 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_261, value_262)
                                    _stmt_stack[-1].append(value_263)
                                    local_t2p_l791_77a3dcc44d_263 = value_263
                                    _roots.scopes[-1].append(local_t2p_l791_77a3dcc44d_263)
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
                                value_265 = local_t2p_l791_77a3dcc44d_263
                                value_266 = value_265.tag
                                value_267 = value_266 == 0
                                value_268 = value_267
                                if not value_267:
                                    value_269 = local_t2p_l791_77a3dcc44d_263
                                    value_270 = value_269.tag
                                    value_271 = value_270 == 1
                                    value_268 = value_271
                                if value_268:
                                    value_273 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_273)
                                    value_272 = value_273
                                else:
                                    value_274 = local_t2p_l791_77a3dcc44d_263
                                    value_275 = _Cell(value_274)
                                    _stmt_stack[-1].append(value_275)
                                    value_276 = _Cell("error")
                                    _stmt_stack[-1].append(value_276)
                                    value_277 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_275, value_276)
                                    _stmt_stack[-1].append(value_277)
                                    value_272 = value_277
                                value_278 = _roots.keep(value_272)
                            value_255 = value_278
                        value_279 = _roots.keep(value_255)
                    value_242 = value_279
                else:
                    value_280 = _Cell("undefined")
                    _stmt_stack[-1].append(value_280)
                    value_281 = _Cell(True)
                    _stmt_stack[-1].append(value_281)
                    value_282 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_280, value_281)
                    _stmt_stack[-1].append(value_282)
                    value_242 = value_282
                value_283 = _Cell(value_242)
                _stmt_stack[-1].append(value_283)
                value_284 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_225, value_283)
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
                value_285 = local_t2p_l769_9461ad846f_26
                value_286 = _Cell(value_285)
                _stmt_stack[-1].append(value_286)
                value_287 = local_t2p_l763_8a8c0ae1d2_3.get()
                _stmt_stack[-1].append(value_287)
                value_288 = _Cell(value_287)
                _stmt_stack[-1].append(value_288)
                value_289 = _Cell("message")
                _stmt_stack[-1].append(value_289)
                value_290 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_288, value_289)
                _stmt_stack[-1].append(value_290)
                value_291 = _Cell(value_290)
                _stmt_stack[-1].append(value_291)
                value_292 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_291)
                if value_292:
                    value_294 = local_t2p_l763_8a8c0ae1d2_3.get()
                    _stmt_stack[-1].append(value_294)
                    value_295 = _Cell(value_294)
                    _stmt_stack[-1].append(value_295)
                    value_296 = _Cell("message")
                    _stmt_stack[-1].append(value_296)
                    value_297 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_295, value_296)
                    _stmt_stack[-1].append(value_297)
                    value_293 = value_297
                else:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_298 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:20249")
                            _stmt_stack[-1].append(value_298)
                            value_299 = _Cell("unwrapMessage")
                            _stmt_stack[-1].append(value_299)
                            value_300 = _Cell(1.0)
                            _stmt_stack[-1].append(value_300)
                            value_301 = _Cell("function unwrapMessage(message) {\n    return typeof message === \"string\" ? message : message?.message;\n}")
                            _stmt_stack[-1].append(value_301)
                            value_302 = _Cell(True)
                            _stmt_stack[-1].append(value_302)
                            value_303 = _Cell(True)
                            _stmt_stack[-1].append(value_303)
                            def value_304():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return fn____npm_cache_packages_e149b34141797f1bdf_10abad603a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_304()
                                return _Function(fn____npm_cache_packages_e149b34141797f1bdf_10abad603a, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_10abad603a), (state, ))
                            value_305 = _roots.keep(value_304())
                            value_306 = _Cell(value_305)
                            _stmt_stack[-1].append(value_306)
                            value_307 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_298, value_299, value_300, value_301, value_302, value_303, value_306)
                            _stmt_stack[-1].append(value_307)
                            value_308 = _Cell(value_307)
                            _stmt_stack[-1].append(value_308)
                            value_309 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_309)
                            value_310 = _Cell(value_309)
                            _stmt_stack[-1].append(value_310)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_311 = local_t2p_l763_8a8c0ae1d2_3.get()
                                            _stmt_stack[-1].append(value_311)
                                            value_312 = _Cell(value_311)
                                            _stmt_stack[-1].append(value_312)
                                            value_313 = _Cell("inst")
                                            _stmt_stack[-1].append(value_313)
                                            value_314 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_312, value_313)
                                            _stmt_stack[-1].append(value_314)
                                            local_t2p_l792_e80decd9ae_314 = _roots.bind(_Cell(value_314))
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
                                        value_316 = local_t2p_l792_e80decd9ae_314.get()
                                        _stmt_stack[-1].append(value_316)
                                        value_317 = value_316.tag
                                        value_318 = value_317 == 0
                                        value_319 = value_318
                                        if not value_318:
                                            value_320 = local_t2p_l792_e80decd9ae_314.get()
                                            _stmt_stack[-1].append(value_320)
                                            value_321 = value_320.tag
                                            value_322 = value_321 == 1
                                            value_319 = value_322
                                        if value_319:
                                            value_324 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_324)
                                            value_323 = value_324
                                        else:
                                            def value_325():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_326 = local_t2p_l792_e80decd9ae_314.get()
                                                        _stmt_stack[-1].append(value_326)
                                                        value_327 = _Cell(value_326)
                                                        _stmt_stack[-1].append(value_327)
                                                        value_328 = _Cell("_zod")
                                                        _stmt_stack[-1].append(value_328)
                                                        value_329 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_327, value_328)
                                                        _stmt_stack[-1].append(value_329)
                                                        value_330 = _Cell(value_329)
                                                        _stmt_stack[-1].append(value_330)
                                                        value_331 = _Cell("def")
                                                        _stmt_stack[-1].append(value_331)
                                                        value_332 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_330, value_331)
                                                        _stmt_stack[-1].append(value_332)
                                                        local_t2p_l793_344a959441_332 = value_332
                                                        _roots.scopes[-1].append(local_t2p_l793_344a959441_332)
                                                    value_334 = local_t2p_l793_344a959441_332
                                                    value_335 = value_334.tag
                                                    value_336 = value_335 == 0
                                                    value_337 = value_336
                                                    if not value_336:
                                                        value_338 = local_t2p_l793_344a959441_332
                                                        value_339 = value_338.tag
                                                        value_340 = value_339 == 1
                                                        value_337 = value_340
                                                    if value_337:
                                                        value_342 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_342)
                                                        value_341 = value_342
                                                    else:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_343 = local_t2p_l793_344a959441_332
                                                                local_t2p_l794_27b0d47a26_343 = value_343
                                                                _roots.scopes[-1].append(local_t2p_l794_27b0d47a26_343)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_345 = local_t2p_l794_27b0d47a26_343
                                                                value_346 = _Cell(value_345)
                                                                _stmt_stack[-1].append(value_346)
                                                                value_347 = "error"
                                                                value_348 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_347,))
                                                                _stmt_stack[-1].append(value_348)
                                                                value_349 = _Cell(value_348)
                                                                _stmt_stack[-1].append(value_349)
                                                                value_350 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_346, value_349)
                                                                _stmt_stack[-1].append(value_350)
                                                                local_t2p_l795_04ea3e215e_350 = value_350
                                                                _roots.scopes[-1].append(local_t2p_l795_04ea3e215e_350)
                                                            with _roots.heap.statement_context:
                                                                value_352 = local_t2p_l794_27b0d47a26_343
                                                                value_353 = _Cell(value_352)
                                                                _stmt_stack[-1].append(value_353)
                                                                value_354 = local_t2p_l795_04ea3e215e_350
                                                                value_355 = _Cell(value_354)
                                                                _stmt_stack[-1].append(value_355)
                                                                value_356 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_353, value_355)
                                                                _stmt_stack[-1].append(value_356)
                                                                local_t2p_l796_5bc983b448_356 = value_356
                                                                _roots.scopes[-1].append(local_t2p_l796_5bc983b448_356)
                                                            value_358 = local_t2p_l796_5bc983b448_356
                                                            value_359 = value_358.tag
                                                            value_360 = value_359 == 0
                                                            value_361 = value_360
                                                            if not value_360:
                                                                value_362 = local_t2p_l796_5bc983b448_356
                                                                value_363 = value_362.tag
                                                                value_364 = value_363 == 1
                                                                value_361 = value_364
                                                            if value_361:
                                                                value_366 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_366)
                                                                value_365 = value_366
                                                            else:
                                                                value_367 = local_t2p_l796_5bc983b448_356
                                                                value_368 = _Cell(value_367)
                                                                _stmt_stack[-1].append(value_368)
                                                                value_369 = local_t2p_l794_27b0d47a26_343
                                                                value_370 = _Cell(value_369)
                                                                _stmt_stack[-1].append(value_370)
                                                                value_371 = local_t2p_l795_04ea3e215e_350
                                                                value_372 = _Cell(value_371)
                                                                _stmt_stack[-1].append(value_372)
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_373 = local_t2p_l763_8a8c0ae1d2_3.get()
                                                                        value_374 = _Cell(value_373)
                                                                        value_375 = _Vector([value_374], 1)
                                                                        local_t2p_l797_4bfa0013d6_375 = _roots.bind(_Cell(value_375))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_377 = _roots.keep(local_t2p_l797_4bfa0013d6_375)
                                                                    value_378 = value_377
                                                                value_379 = _Cell(value_378)
                                                                _stmt_stack[-1].append(value_379)
                                                                value_380 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_368, value_370, value_372, value_379)
                                                                _stmt_stack[-1].append(value_380)
                                                                value_365 = value_380
                                                            value_381 = _roots.keep(value_365)
                                                        value_341 = value_381
                                                    value_382 = _roots.keep(value_341)
                                                return value_382
                                            value_383 = _roots.keep(value_325())
                                            value_323 = value_383
                                        value_384 = _roots.keep(value_323)
                                    value_385 = _Cell(value_384)
                                    _stmt_stack[-1].append(value_385)
                                    value_386 = _roots.keep(_Vector([value_385], 1))
                                    local_t2p_l798_4cfe301086_386 = _roots.bind(_Cell(value_386))
                                value_388 = _roots.keep(local_t2p_l798_4cfe301086_386)
                                value_389 = value_388
                            value_390 = _Cell(value_389)
                            _stmt_stack[-1].append(value_390)
                            value_391 = _Cell("unwrapMessage")
                            _stmt_stack[-1].append(value_391)
                            value_392 = _Cell(True)
                            _stmt_stack[-1].append(value_392)
                            value_393 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_308, value_310, value_390, value_391, value_392)
                            _stmt_stack[-1].append(value_393)
                            local_t2p_l799_63244c57b8_393 = _roots.bind(_Cell(value_393))
                        with _roots.heap.statement_context:
                            while True:
                                try:
                                    value_395 = True
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                if not value_395:
                                    break
                                try:
                                    with _roots.heap.statement_context:
                                        value_396 = local_t2p_l799_63244c57b8_393.get()
                                        _stmt_stack[-1].append(value_396)
                                        value_397 = value_396.tag
                                        value_398 = value_397 == 0
                                        value_399 = value_398
                                        if not value_398:
                                            value_400 = local_t2p_l799_63244c57b8_393.get()
                                            _stmt_stack[-1].append(value_400)
                                            value_401 = value_400.tag
                                            value_402 = value_401 == 1
                                            value_399 = value_402
                                        if value_399:
                                            def value_403():
                                                with _roots.heap.statement_context:
                                                    value_404 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:20249")
                                                    _stmt_stack[-1].append(value_404)
                                                    value_405 = _Cell("unwrapMessage")
                                                    _stmt_stack[-1].append(value_405)
                                                    value_406 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_406)
                                                    value_407 = _Cell("function unwrapMessage(message) {\n    return typeof message === \"string\" ? message : message?.message;\n}")
                                                    _stmt_stack[-1].append(value_407)
                                                    value_408 = _Cell(True)
                                                    _stmt_stack[-1].append(value_408)
                                                    value_409 = _Cell(True)
                                                    _stmt_stack[-1].append(value_409)
                                                    def value_410():
                                                        def invoke(argument0, argument1, argument2, argument3):
                                                            return fn____npm_cache_packages_e149b34141797f1bdf_10abad603a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                        def clone():
                                                            return value_410()
                                                        return _Function(fn____npm_cache_packages_e149b34141797f1bdf_10abad603a, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_10abad603a), (state, ))
                                                    value_411 = _roots.keep(value_410())
                                                    value_412 = _Cell(value_411)
                                                    _stmt_stack[-1].append(value_412)
                                                    value_413 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_404, value_405, value_406, value_407, value_408, value_409, value_412)
                                                    _stmt_stack[-1].append(value_413)
                                                    value_414 = _Cell(value_413)
                                                    _stmt_stack[-1].append(value_414)
                                                    value_415 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_415)
                                                    value_416 = _Cell(value_415)
                                                    _stmt_stack[-1].append(value_416)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_417 = local_t2p_l768_78a200b398_22.get()
                                                                    _stmt_stack[-1].append(value_417)
                                                                    value_418 = _Cell(value_417)
                                                                    _stmt_stack[-1].append(value_418)
                                                                    value_419 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_418)
                                                                    _stmt_stack[-1].append(value_419)
                                                                    local_t2p_l800_01416cdfca_419 = value_419
                                                                    _roots.scopes[-1].append(local_t2p_l800_01416cdfca_419)
                                                                value_421 = local_t2p_l800_01416cdfca_419
                                                                value_422 = value_421.tag
                                                                value_423 = value_422 == 0
                                                                value_424 = value_423
                                                                if not value_423:
                                                                    value_425 = local_t2p_l800_01416cdfca_419
                                                                    value_426 = value_425.tag
                                                                    value_427 = value_426 == 1
                                                                    value_424 = value_427
                                                                if value_424:
                                                                    value_429 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_429)
                                                                    value_428 = value_429
                                                                else:
                                                                    value_430 = local_t2p_l800_01416cdfca_419
                                                                    value_431 = _Cell(value_430)
                                                                    _stmt_stack[-1].append(value_431)
                                                                    value_432 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_432)
                                                                    value_433 = _Cell(value_432)
                                                                    _stmt_stack[-1].append(value_433)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_434 = local_t2p_l763_8a8c0ae1d2_3.get()
                                                                            value_435 = _Cell(value_434)
                                                                            value_436 = _Vector([value_435], 1)
                                                                            local_t2p_l801_04995216b3_436 = _roots.bind(_Cell(value_436))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_438 = _roots.keep(local_t2p_l801_04995216b3_436)
                                                                        value_439 = value_438
                                                                    value_440 = _Cell(value_439)
                                                                    _stmt_stack[-1].append(value_440)
                                                                    value_441 = _Cell("schemaError")
                                                                    _stmt_stack[-1].append(value_441)
                                                                    value_442 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_442)
                                                                    value_443 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_431, value_433, value_440, value_441, value_442)
                                                                    _stmt_stack[-1].append(value_443)
                                                                    value_428 = value_443
                                                                value_444 = _roots.keep(value_428)
                                                            value_445 = _Cell(value_444)
                                                            _stmt_stack[-1].append(value_445)
                                                            value_446 = _roots.keep(_Vector([value_445], 1))
                                                            local_t2p_l802_ff0ab0d4d6_446 = _roots.bind(_Cell(value_446))
                                                        value_448 = _roots.keep(local_t2p_l802_ff0ab0d4d6_446)
                                                        value_449 = value_448
                                                    value_450 = _Cell(value_449)
                                                    _stmt_stack[-1].append(value_450)
                                                    value_451 = _Cell("unwrapMessage")
                                                    _stmt_stack[-1].append(value_451)
                                                    value_452 = _Cell(True)
                                                    _stmt_stack[-1].append(value_452)
                                                    value_453 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_414, value_416, value_450, value_451, value_452)
                                                    _stmt_stack[-1].append(value_453)
                                                    local_t2p_l799_63244c57b8_393.value = value_453
                                            value_403()
                                        else:
                                            def value_454():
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
                                            value_454()
                                    with _roots.heap.statement_context:
                                        value_455 = local_t2p_l799_63244c57b8_393.get()
                                        _stmt_stack[-1].append(value_455)
                                        value_456 = value_455.tag
                                        value_457 = value_456 == 0
                                        value_458 = value_457
                                        if not value_457:
                                            value_459 = local_t2p_l799_63244c57b8_393.get()
                                            _stmt_stack[-1].append(value_459)
                                            value_460 = value_459.tag
                                            value_461 = value_460 == 1
                                            value_458 = value_461
                                        if value_458:
                                            def value_462():
                                                with _roots.heap.statement_context:
                                                    value_463 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:20249")
                                                    _stmt_stack[-1].append(value_463)
                                                    value_464 = _Cell("unwrapMessage")
                                                    _stmt_stack[-1].append(value_464)
                                                    value_465 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_465)
                                                    value_466 = _Cell("function unwrapMessage(message) {\n    return typeof message === \"string\" ? message : message?.message;\n}")
                                                    _stmt_stack[-1].append(value_466)
                                                    value_467 = _Cell(True)
                                                    _stmt_stack[-1].append(value_467)
                                                    value_468 = _Cell(True)
                                                    _stmt_stack[-1].append(value_468)
                                                    def value_469():
                                                        def invoke(argument0, argument1, argument2, argument3):
                                                            return fn____npm_cache_packages_e149b34141797f1bdf_10abad603a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                        def clone():
                                                            return value_469()
                                                        return _Function(fn____npm_cache_packages_e149b34141797f1bdf_10abad603a, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_10abad603a), (state, ))
                                                    value_470 = _roots.keep(value_469())
                                                    value_471 = _Cell(value_470)
                                                    _stmt_stack[-1].append(value_471)
                                                    value_472 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_463, value_464, value_465, value_466, value_467, value_468, value_471)
                                                    _stmt_stack[-1].append(value_472)
                                                    value_473 = _Cell(value_472)
                                                    _stmt_stack[-1].append(value_473)
                                                    value_474 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_474)
                                                    value_475 = _Cell(value_474)
                                                    _stmt_stack[-1].append(value_475)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_476 = local_t2p_l764_cc48d4c60a_4.get()
                                                                    local_t2p_l803_d977491218_476 = value_476
                                                                    _roots.scopes[-1].append(local_t2p_l803_d977491218_476)
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_478 = local_t2p_l803_d977491218_476
                                                                value_479 = value_478.tag
                                                                value_480 = value_479 == 0
                                                                value_481 = value_480
                                                                if not value_480:
                                                                    value_482 = local_t2p_l803_d977491218_476
                                                                    value_483 = value_482.tag
                                                                    value_484 = value_483 == 1
                                                                    value_481 = value_484
                                                                if value_481:
                                                                    value_486 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_486)
                                                                    value_485 = value_486
                                                                else:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_487 = local_t2p_l803_d977491218_476
                                                                            local_t2p_l804_35ac0914a3_487 = value_487
                                                                            _roots.scopes[-1].append(local_t2p_l804_35ac0914a3_487)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.statement_context:
                                                                            value_489 = local_t2p_l804_35ac0914a3_487
                                                                            value_490 = _Cell(value_489)
                                                                            _stmt_stack[-1].append(value_490)
                                                                            value_491 = "error"
                                                                            value_492 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_491,))
                                                                            _stmt_stack[-1].append(value_492)
                                                                            value_493 = _Cell(value_492)
                                                                            _stmt_stack[-1].append(value_493)
                                                                            value_494 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_490, value_493)
                                                                            _stmt_stack[-1].append(value_494)
                                                                            local_t2p_l805_7b21692dbc_494 = value_494
                                                                            _roots.scopes[-1].append(local_t2p_l805_7b21692dbc_494)
                                                                        with _roots.heap.statement_context:
                                                                            value_496 = local_t2p_l804_35ac0914a3_487
                                                                            value_497 = _Cell(value_496)
                                                                            _stmt_stack[-1].append(value_497)
                                                                            value_498 = local_t2p_l805_7b21692dbc_494
                                                                            value_499 = _Cell(value_498)
                                                                            _stmt_stack[-1].append(value_499)
                                                                            value_500 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_497, value_499)
                                                                            _stmt_stack[-1].append(value_500)
                                                                            local_t2p_l806_16615175a1_500 = value_500
                                                                            _roots.scopes[-1].append(local_t2p_l806_16615175a1_500)
                                                                        value_502 = local_t2p_l806_16615175a1_500
                                                                        value_503 = value_502.tag
                                                                        value_504 = value_503 == 0
                                                                        value_505 = value_504
                                                                        if not value_504:
                                                                            value_506 = local_t2p_l806_16615175a1_500
                                                                            value_507 = value_506.tag
                                                                            value_508 = value_507 == 1
                                                                            value_505 = value_508
                                                                        if value_505:
                                                                            value_510 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_510)
                                                                            value_509 = value_510
                                                                        else:
                                                                            value_511 = local_t2p_l806_16615175a1_500
                                                                            value_512 = _Cell(value_511)
                                                                            _stmt_stack[-1].append(value_512)
                                                                            value_513 = local_t2p_l804_35ac0914a3_487
                                                                            value_514 = _Cell(value_513)
                                                                            _stmt_stack[-1].append(value_514)
                                                                            value_515 = local_t2p_l805_7b21692dbc_494
                                                                            value_516 = _Cell(value_515)
                                                                            _stmt_stack[-1].append(value_516)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_517 = local_t2p_l763_8a8c0ae1d2_3.get()
                                                                                    value_518 = _Cell(value_517)
                                                                                    value_519 = _Vector([value_518], 1)
                                                                                    local_t2p_l807_11a7516021_519 = _roots.bind(_Cell(value_519))
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_521 = _roots.keep(local_t2p_l807_11a7516021_519)
                                                                                value_522 = value_521
                                                                            value_523 = _Cell(value_522)
                                                                            _stmt_stack[-1].append(value_523)
                                                                            value_524 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_512, value_514, value_516, value_523)
                                                                            _stmt_stack[-1].append(value_524)
                                                                            value_509 = value_524
                                                                        value_525 = _roots.keep(value_509)
                                                                    value_485 = value_525
                                                                value_526 = _roots.keep(value_485)
                                                            value_527 = _Cell(value_526)
                                                            _stmt_stack[-1].append(value_527)
                                                            value_528 = _roots.keep(_Vector([value_527], 1))
                                                            local_t2p_l808_fcfd6368a8_528 = _roots.bind(_Cell(value_528))
                                                        value_530 = _roots.keep(local_t2p_l808_fcfd6368a8_528)
                                                        value_531 = value_530
                                                    value_532 = _Cell(value_531)
                                                    _stmt_stack[-1].append(value_532)
                                                    value_533 = _Cell("unwrapMessage")
                                                    _stmt_stack[-1].append(value_533)
                                                    value_534 = _Cell(True)
                                                    _stmt_stack[-1].append(value_534)
                                                    value_535 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_473, value_475, value_532, value_533, value_534)
                                                    _stmt_stack[-1].append(value_535)
                                                    local_t2p_l799_63244c57b8_393.value = value_535
                                            value_462()
                                        else:
                                            def value_536():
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
                                            value_536()
                                    with _roots.heap.statement_context:
                                        value_537 = local_t2p_l799_63244c57b8_393.get()
                                        _stmt_stack[-1].append(value_537)
                                        value_538 = value_537.tag
                                        value_539 = value_538 == 0
                                        value_540 = value_539
                                        if not value_539:
                                            value_541 = local_t2p_l799_63244c57b8_393.get()
                                            _stmt_stack[-1].append(value_541)
                                            value_542 = value_541.tag
                                            value_543 = value_542 == 1
                                            value_540 = value_543
                                        if value_540:
                                            def value_544():
                                                with _roots.heap.statement_context:
                                                    value_545 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:20249")
                                                    _stmt_stack[-1].append(value_545)
                                                    value_546 = _Cell("unwrapMessage")
                                                    _stmt_stack[-1].append(value_546)
                                                    value_547 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_547)
                                                    value_548 = _Cell("function unwrapMessage(message) {\n    return typeof message === \"string\" ? message : message?.message;\n}")
                                                    _stmt_stack[-1].append(value_548)
                                                    value_549 = _Cell(True)
                                                    _stmt_stack[-1].append(value_549)
                                                    value_550 = _Cell(True)
                                                    _stmt_stack[-1].append(value_550)
                                                    def value_551():
                                                        def invoke(argument0, argument1, argument2, argument3):
                                                            return fn____npm_cache_packages_e149b34141797f1bdf_10abad603a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                        def clone():
                                                            return value_551()
                                                        return _Function(fn____npm_cache_packages_e149b34141797f1bdf_10abad603a, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_10abad603a), (state, ))
                                                    value_552 = _roots.keep(value_551())
                                                    value_553 = _Cell(value_552)
                                                    _stmt_stack[-1].append(value_553)
                                                    value_554 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_545, value_546, value_547, value_548, value_549, value_550, value_553)
                                                    _stmt_stack[-1].append(value_554)
                                                    value_555 = _Cell(value_554)
                                                    _stmt_stack[-1].append(value_555)
                                                    value_556 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_556)
                                                    value_557 = _Cell(value_556)
                                                    _stmt_stack[-1].append(value_557)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_558 = local_t2p_l765_375e29e749_5.get()
                                                                    local_t2p_l809_89e6ac0d34_558 = value_558
                                                                    _roots.scopes[-1].append(local_t2p_l809_89e6ac0d34_558)
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_560 = local_t2p_l809_89e6ac0d34_558
                                                                    value_561 = _Cell(value_560)
                                                                    _stmt_stack[-1].append(value_561)
                                                                    value_562 = "customError"
                                                                    value_563 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_562,))
                                                                    _stmt_stack[-1].append(value_563)
                                                                    value_564 = _Cell(value_563)
                                                                    _stmt_stack[-1].append(value_564)
                                                                    value_565 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_561, value_564)
                                                                    _stmt_stack[-1].append(value_565)
                                                                    local_t2p_l810_81e3dd0f30_565 = value_565
                                                                    _roots.scopes[-1].append(local_t2p_l810_81e3dd0f30_565)
                                                                with _roots.heap.statement_context:
                                                                    value_567 = local_t2p_l809_89e6ac0d34_558
                                                                    value_568 = _Cell(value_567)
                                                                    _stmt_stack[-1].append(value_568)
                                                                    value_569 = local_t2p_l810_81e3dd0f30_565
                                                                    value_570 = _Cell(value_569)
                                                                    _stmt_stack[-1].append(value_570)
                                                                    value_571 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_568, value_570)
                                                                    _stmt_stack[-1].append(value_571)
                                                                    local_t2p_l811_dbc73851c1_571 = value_571
                                                                    _roots.scopes[-1].append(local_t2p_l811_dbc73851c1_571)
                                                                value_573 = local_t2p_l811_dbc73851c1_571
                                                                value_574 = value_573.tag
                                                                value_575 = value_574 == 0
                                                                value_576 = value_575
                                                                if not value_575:
                                                                    value_577 = local_t2p_l811_dbc73851c1_571
                                                                    value_578 = value_577.tag
                                                                    value_579 = value_578 == 1
                                                                    value_576 = value_579
                                                                if value_576:
                                                                    value_581 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_581)
                                                                    value_580 = value_581
                                                                else:
                                                                    value_582 = local_t2p_l811_dbc73851c1_571
                                                                    value_583 = _Cell(value_582)
                                                                    _stmt_stack[-1].append(value_583)
                                                                    value_584 = local_t2p_l809_89e6ac0d34_558
                                                                    value_585 = _Cell(value_584)
                                                                    _stmt_stack[-1].append(value_585)
                                                                    value_586 = local_t2p_l810_81e3dd0f30_565
                                                                    value_587 = _Cell(value_586)
                                                                    _stmt_stack[-1].append(value_587)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_588 = local_t2p_l763_8a8c0ae1d2_3.get()
                                                                            value_589 = _Cell(value_588)
                                                                            value_590 = _Vector([value_589], 1)
                                                                            local_t2p_l812_8be75d12a9_590 = _roots.bind(_Cell(value_590))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_592 = _roots.keep(local_t2p_l812_8be75d12a9_590)
                                                                        value_593 = value_592
                                                                    value_594 = _Cell(value_593)
                                                                    _stmt_stack[-1].append(value_594)
                                                                    value_595 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_583, value_585, value_587, value_594)
                                                                    _stmt_stack[-1].append(value_595)
                                                                    value_580 = value_595
                                                                value_596 = _roots.keep(value_580)
                                                            value_597 = _Cell(value_596)
                                                            _stmt_stack[-1].append(value_597)
                                                            value_598 = _roots.keep(_Vector([value_597], 1))
                                                            local_t2p_l813_c80be2be52_598 = _roots.bind(_Cell(value_598))
                                                        value_600 = _roots.keep(local_t2p_l813_c80be2be52_598)
                                                        value_601 = value_600
                                                    value_602 = _Cell(value_601)
                                                    _stmt_stack[-1].append(value_602)
                                                    value_603 = _Cell("unwrapMessage")
                                                    _stmt_stack[-1].append(value_603)
                                                    value_604 = _Cell(True)
                                                    _stmt_stack[-1].append(value_604)
                                                    value_605 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_555, value_557, value_602, value_603, value_604)
                                                    _stmt_stack[-1].append(value_605)
                                                    local_t2p_l799_63244c57b8_393.value = value_605
                                            value_544()
                                        else:
                                            def value_606():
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
                                            value_606()
                                    with _roots.heap.statement_context:
                                        value_607 = local_t2p_l799_63244c57b8_393.get()
                                        _stmt_stack[-1].append(value_607)
                                        value_608 = value_607.tag
                                        value_609 = value_608 == 0
                                        value_610 = value_609
                                        if not value_609:
                                            value_611 = local_t2p_l799_63244c57b8_393.get()
                                            _stmt_stack[-1].append(value_611)
                                            value_612 = value_611.tag
                                            value_613 = value_612 == 1
                                            value_610 = value_613
                                        if value_610:
                                            def value_614():
                                                with _roots.heap.statement_context:
                                                    value_615 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:20249")
                                                    _stmt_stack[-1].append(value_615)
                                                    value_616 = _Cell("unwrapMessage")
                                                    _stmt_stack[-1].append(value_616)
                                                    value_617 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_617)
                                                    value_618 = _Cell("function unwrapMessage(message) {\n    return typeof message === \"string\" ? message : message?.message;\n}")
                                                    _stmt_stack[-1].append(value_618)
                                                    value_619 = _Cell(True)
                                                    _stmt_stack[-1].append(value_619)
                                                    value_620 = _Cell(True)
                                                    _stmt_stack[-1].append(value_620)
                                                    def value_621():
                                                        def invoke(argument0, argument1, argument2, argument3):
                                                            return fn____npm_cache_packages_e149b34141797f1bdf_10abad603a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                        def clone():
                                                            return value_621()
                                                        return _Function(fn____npm_cache_packages_e149b34141797f1bdf_10abad603a, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_10abad603a), (state, ))
                                                    value_622 = _roots.keep(value_621())
                                                    value_623 = _Cell(value_622)
                                                    _stmt_stack[-1].append(value_623)
                                                    value_624 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_615, value_616, value_617, value_618, value_619, value_620, value_623)
                                                    _stmt_stack[-1].append(value_624)
                                                    value_625 = _Cell(value_624)
                                                    _stmt_stack[-1].append(value_625)
                                                    value_626 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_626)
                                                    value_627 = _Cell(value_626)
                                                    _stmt_stack[-1].append(value_627)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_628 = local_t2p_l765_375e29e749_5.get()
                                                                    local_t2p_l814_96e50a172b_628 = value_628
                                                                    _roots.scopes[-1].append(local_t2p_l814_96e50a172b_628)
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_630 = local_t2p_l814_96e50a172b_628
                                                                    value_631 = _Cell(value_630)
                                                                    _stmt_stack[-1].append(value_631)
                                                                    value_632 = "localeError"
                                                                    value_633 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_632,))
                                                                    _stmt_stack[-1].append(value_633)
                                                                    value_634 = _Cell(value_633)
                                                                    _stmt_stack[-1].append(value_634)
                                                                    value_635 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_631, value_634)
                                                                    _stmt_stack[-1].append(value_635)
                                                                    local_t2p_l815_2b5c5f8886_635 = value_635
                                                                    _roots.scopes[-1].append(local_t2p_l815_2b5c5f8886_635)
                                                                with _roots.heap.statement_context:
                                                                    value_637 = local_t2p_l814_96e50a172b_628
                                                                    value_638 = _Cell(value_637)
                                                                    _stmt_stack[-1].append(value_638)
                                                                    value_639 = local_t2p_l815_2b5c5f8886_635
                                                                    value_640 = _Cell(value_639)
                                                                    _stmt_stack[-1].append(value_640)
                                                                    value_641 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_638, value_640)
                                                                    _stmt_stack[-1].append(value_641)
                                                                    local_t2p_l816_7a38bb7514_641 = value_641
                                                                    _roots.scopes[-1].append(local_t2p_l816_7a38bb7514_641)
                                                                value_643 = local_t2p_l816_7a38bb7514_641
                                                                value_644 = value_643.tag
                                                                value_645 = value_644 == 0
                                                                value_646 = value_645
                                                                if not value_645:
                                                                    value_647 = local_t2p_l816_7a38bb7514_641
                                                                    value_648 = value_647.tag
                                                                    value_649 = value_648 == 1
                                                                    value_646 = value_649
                                                                if value_646:
                                                                    value_651 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_651)
                                                                    value_650 = value_651
                                                                else:
                                                                    value_652 = local_t2p_l816_7a38bb7514_641
                                                                    value_653 = _Cell(value_652)
                                                                    _stmt_stack[-1].append(value_653)
                                                                    value_654 = local_t2p_l814_96e50a172b_628
                                                                    value_655 = _Cell(value_654)
                                                                    _stmt_stack[-1].append(value_655)
                                                                    value_656 = local_t2p_l815_2b5c5f8886_635
                                                                    value_657 = _Cell(value_656)
                                                                    _stmt_stack[-1].append(value_657)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_658 = local_t2p_l763_8a8c0ae1d2_3.get()
                                                                            value_659 = _Cell(value_658)
                                                                            value_660 = _Vector([value_659], 1)
                                                                            local_t2p_l817_3c945fe32a_660 = _roots.bind(_Cell(value_660))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_662 = _roots.keep(local_t2p_l817_3c945fe32a_660)
                                                                        value_663 = value_662
                                                                    value_664 = _Cell(value_663)
                                                                    _stmt_stack[-1].append(value_664)
                                                                    value_665 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_653, value_655, value_657, value_664)
                                                                    _stmt_stack[-1].append(value_665)
                                                                    value_650 = value_665
                                                                value_666 = _roots.keep(value_650)
                                                            value_667 = _Cell(value_666)
                                                            _stmt_stack[-1].append(value_667)
                                                            value_668 = _roots.keep(_Vector([value_667], 1))
                                                            local_t2p_l818_9c61db4393_668 = _roots.bind(_Cell(value_668))
                                                        value_670 = _roots.keep(local_t2p_l818_9c61db4393_668)
                                                        value_671 = value_670
                                                    value_672 = _Cell(value_671)
                                                    _stmt_stack[-1].append(value_672)
                                                    value_673 = _Cell("unwrapMessage")
                                                    _stmt_stack[-1].append(value_673)
                                                    value_674 = _Cell(True)
                                                    _stmt_stack[-1].append(value_674)
                                                    value_675 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_625, value_627, value_672, value_673, value_674)
                                                    _stmt_stack[-1].append(value_675)
                                                    local_t2p_l799_63244c57b8_393.value = value_675
                                            value_614()
                                        else:
                                            def value_676():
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
                                            value_676()
                                    _stmt_stack.append([])
                                    try:
                                        value_677 = local_t2p_l799_63244c57b8_393.get()
                                        _stmt_stack[-1].append(value_677)
                                        value_678 = value_677.tag
                                        value_679 = value_678 == 0
                                        value_680 = value_679
                                        if not value_679:
                                            value_681 = local_t2p_l799_63244c57b8_393.get()
                                            _stmt_stack[-1].append(value_681)
                                            value_682 = value_681.tag
                                            value_683 = value_682 == 1
                                            value_680 = value_683
                                        if value_680:
                                            def value_684():
                                                try:
                                                    value_685 = "Invalid input"
                                                    value_686 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_685,))
                                                    local_t2p_l799_63244c57b8_393.value = value_686
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_684()
                                        else:
                                            def value_687():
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
                                            value_687()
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
                        value_688 = local_t2p_l799_63244c57b8_393.get()
                        _stmt_stack[-1].append(value_688)
                        value_689 = value_688
                    value_293 = value_689
                value_690 = _Cell(value_293)
                _stmt_stack[-1].append(value_690)
                value_691 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_286, value_690)
            _stmt_stack.append([])
            try:
                value_692 = local_t2p_l770_844ab64cac_30.get()
                _stmt_stack[-1].append(value_692)
                value_693 = _Cell(value_692)
                _stmt_stack[-1].append(value_693)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_694 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_694)
                        local_t2p_l819_ac1b72ef0e_694 = value_694
                        _roots.scopes[-1].append(local_t2p_l819_ac1b72ef0e_694)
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
                    value_696 = local_t2p_l819_ac1b72ef0e_694
                    value_697 = value_696
                value_698 = _Cell(value_697)
                _stmt_stack[-1].append(value_698)
                value_699 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_693, value_698)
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
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_700 = _Cell("Object")
                                _stmt_stack[-1].append(value_700)
                                value_701 = _Cell(True)
                                _stmt_stack[-1].append(value_701)
                                value_702 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_700, value_701)
                                _stmt_stack[-1].append(value_702)
                                local_t2p_l820_155c17c366_702 = value_702
                                _roots.scopes[-1].append(local_t2p_l820_155c17c366_702)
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
                                value_704 = local_t2p_l820_155c17c366_702
                                value_705 = _Cell(value_704)
                                _stmt_stack[-1].append(value_705)
                                value_706 = "keys"
                                value_707 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_706,))
                                _stmt_stack[-1].append(value_707)
                                value_708 = _Cell(value_707)
                                _stmt_stack[-1].append(value_708)
                                value_709 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_705, value_708)
                                _stmt_stack[-1].append(value_709)
                                local_t2p_l821_1fd1a58e33_709 = value_709
                                _roots.scopes[-1].append(local_t2p_l821_1fd1a58e33_709)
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
                                value_711 = local_t2p_l820_155c17c366_702
                                value_712 = _Cell(value_711)
                                _stmt_stack[-1].append(value_712)
                                value_713 = local_t2p_l821_1fd1a58e33_709
                                value_714 = _Cell(value_713)
                                _stmt_stack[-1].append(value_714)
                                value_715 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_712, value_714)
                                _stmt_stack[-1].append(value_715)
                                local_t2p_l822_2e65f76d5d_715 = value_715
                                _roots.scopes[-1].append(local_t2p_l822_2e65f76d5d_715)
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
                            value_717 = local_t2p_l822_2e65f76d5d_715
                            value_718 = _Cell(value_717)
                            _stmt_stack[-1].append(value_718)
                            value_719 = local_t2p_l820_155c17c366_702
                            value_720 = _Cell(value_719)
                            _stmt_stack[-1].append(value_720)
                            value_721 = local_t2p_l821_1fd1a58e33_709
                            value_722 = _Cell(value_721)
                            _stmt_stack[-1].append(value_722)
                            with _roots.heap.scope_context:
                                try:
                                    value_723 = local_t2p_l763_8a8c0ae1d2_3.get()
                                    value_724 = _Cell(value_723)
                                    value_725 = _Vector([value_724], 1)
                                    local_t2p_l823_f61a35aebc_725 = _roots.bind(_Cell(value_725))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_727 = _roots.keep(local_t2p_l823_f61a35aebc_725)
                                value_728 = value_727
                            value_729 = _Cell(value_728)
                            _stmt_stack[-1].append(value_729)
                            value_730 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_718, value_720, value_722, value_729)
                            _stmt_stack[-1].append(value_730)
                            value_731 = value_730
                        value_732 = _Cell(value_731)
                        _stmt_stack[-1].append(value_732)
                        value_733 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_732)
                        _stmt_stack[-1].append(value_733)
                        local_t2p_l824_24222d541b_733 = _roots.bind(_Cell(value_733))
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
                        value_735 = local_t2p_l824_24222d541b_733.get()
                        _stmt_stack[-1].append(value_735)
                        value_736 = _Cell(value_735)
                        _stmt_stack[-1].append(value_736)
                        value_737 = _Cell(0.0)
                        _stmt_stack[-1].append(value_737)
                        value_738 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_736, value_737)
                        local_t2p_l825_ee2860b1a6_738 = value_738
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
                        value_740 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_742 = local_t2p_l825_ee2860b1a6_738
                                            value_743 = value_742 >= 0.0
                                            value_744 = value_743
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_744:
                                            break
                                        try:
                                            def value_745():
                                                nonlocal local_t2p_l825_ee2860b1a6_738
                                                _stmt_stack.append([])
                                                try:
                                                    value_746 = local_t2p_l824_24222d541b_733.get()
                                                    _stmt_stack[-1].append(value_746)
                                                    value_747 = _Cell(value_746)
                                                    _stmt_stack[-1].append(value_747)
                                                    value_748 = local_t2p_l825_ee2860b1a6_738
                                                    value_749 = _Cell(value_748)
                                                    _stmt_stack[-1].append(value_749)
                                                    value_750 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_747, value_749)
                                                    _stmt_stack[-1].append(value_750)
                                                    value_751 = _Cell(value_750)
                                                    _stmt_stack[-1].append(value_751)
                                                    value_752 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_133429__48b354e19b(state, value_751)
                                                    local_t2p_l826_eb84f48600_752 = value_752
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
                                                        with _roots.heap.statement_context:
                                                            value_754 = local_t2p_l826_eb84f48600_752
                                                            value_755 = value_754
                                                            value_756 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_755,))
                                                            _stmt_stack[-1].append(value_756)
                                                            value_757 = _Cell(value_756)
                                                            _stmt_stack[-1].append(value_757)
                                                            value_758 = "inst"
                                                            value_759 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_758,))
                                                            _stmt_stack[-1].append(value_759)
                                                            value_760 = _Cell(value_759)
                                                            _stmt_stack[-1].append(value_760)
                                                            value_761 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_757, value_760)
                                                            value_762 = value_761
                                                            value_763 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_762,))
                                                            _stmt_stack[-1].append(value_763)
                                                            local_t2p_l827_cb9fe9de61_763 = _roots.bind(_Cell(value_763))
                                                        with _roots.heap.statement_context:
                                                            while True:
                                                                try:
                                                                    value_765 = True
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                if not value_765:
                                                                    break
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_766 = local_t2p_l827_cb9fe9de61_763.get()
                                                                        _stmt_stack[-1].append(value_766)
                                                                        value_767 = _Cell(value_766)
                                                                        _stmt_stack[-1].append(value_767)
                                                                        value_768 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_767)
                                                                        value_769 = not (value_768)
                                                                        if value_769:
                                                                            with _roots.heap.statement_context:
                                                                                value_770 = local_t2p_l826_eb84f48600_752
                                                                                value_771 = value_770
                                                                                value_772 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_771,))
                                                                                _stmt_stack[-1].append(value_772)
                                                                                value_773 = _Cell(value_772)
                                                                                _stmt_stack[-1].append(value_773)
                                                                                value_774 = "schema"
                                                                                value_775 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_774,))
                                                                                _stmt_stack[-1].append(value_775)
                                                                                value_776 = _Cell(value_775)
                                                                                _stmt_stack[-1].append(value_776)
                                                                                value_777 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_773, value_776)
                                                                                value_778 = value_777
                                                                                value_779 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_778,))
                                                                                _stmt_stack[-1].append(value_779)
                                                                                local_t2p_l827_cb9fe9de61_763.value = value_779
                                                                        else:
                                                                            with _roots.heap.statement_context:
                                                                                raise _Break()
                                                                    with _roots.heap.statement_context:
                                                                        value_780 = local_t2p_l827_cb9fe9de61_763.get()
                                                                        _stmt_stack[-1].append(value_780)
                                                                        value_781 = _Cell(value_780)
                                                                        _stmt_stack[-1].append(value_781)
                                                                        value_782 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_781)
                                                                        value_783 = not (value_782)
                                                                        if value_783:
                                                                            with _roots.heap.statement_context:
                                                                                value_784 = local_t2p_l826_eb84f48600_752
                                                                                value_785 = value_784
                                                                                value_786 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_785,))
                                                                                _stmt_stack[-1].append(value_786)
                                                                                value_787 = _Cell(value_786)
                                                                                _stmt_stack[-1].append(value_787)
                                                                                value_788 = "continue"
                                                                                value_789 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_788,))
                                                                                _stmt_stack[-1].append(value_789)
                                                                                value_790 = _Cell(value_789)
                                                                                _stmt_stack[-1].append(value_790)
                                                                                value_791 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_787, value_790)
                                                                                value_792 = value_791
                                                                                value_793 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_792,))
                                                                                _stmt_stack[-1].append(value_793)
                                                                                local_t2p_l827_cb9fe9de61_763.value = value_793
                                                                        else:
                                                                            with _roots.heap.statement_context:
                                                                                raise _Break()
                                                                    with _roots.heap.statement_context:
                                                                        value_794 = local_t2p_l827_cb9fe9de61_763.get()
                                                                        _stmt_stack[-1].append(value_794)
                                                                        value_795 = _Cell(value_794)
                                                                        _stmt_stack[-1].append(value_795)
                                                                        value_796 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_795)
                                                                        value_797 = not (value_796)
                                                                        if value_797:
                                                                            with _roots.heap.statement_context:
                                                                                value_798 = local_t2p_l826_eb84f48600_752
                                                                                value_799 = value_798
                                                                                value_800 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_799,))
                                                                                _stmt_stack[-1].append(value_800)
                                                                                value_801 = _Cell(value_800)
                                                                                _stmt_stack[-1].append(value_801)
                                                                                value_802 = "input"
                                                                                value_803 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_802,))
                                                                                _stmt_stack[-1].append(value_803)
                                                                                value_804 = _Cell(value_803)
                                                                                _stmt_stack[-1].append(value_804)
                                                                                value_805 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_801, value_804)
                                                                                value_806 = value_805
                                                                                value_807 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_806,))
                                                                                _stmt_stack[-1].append(value_807)
                                                                                local_t2p_l827_cb9fe9de61_763.value = value_807
                                                                        else:
                                                                            with _roots.heap.statement_context:
                                                                                raise _Break()
                                                                    with _roots.heap.statement_context:
                                                                        value_808 = local_t2p_l827_cb9fe9de61_763.get()
                                                                        _stmt_stack[-1].append(value_808)
                                                                        value_809 = _Cell(value_808)
                                                                        _stmt_stack[-1].append(value_809)
                                                                        value_810 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_809)
                                                                        value_811 = not (value_810)
                                                                        if value_811:
                                                                            with _roots.heap.statement_context:
                                                                                value_812 = local_t2p_l826_eb84f48600_752
                                                                                value_813 = value_812
                                                                                value_814 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_813,))
                                                                                _stmt_stack[-1].append(value_814)
                                                                                value_815 = _Cell(value_814)
                                                                                _stmt_stack[-1].append(value_815)
                                                                                value_816 = "__proto__"
                                                                                value_817 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_816,))
                                                                                _stmt_stack[-1].append(value_817)
                                                                                value_818 = _Cell(value_817)
                                                                                _stmt_stack[-1].append(value_818)
                                                                                value_819 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_815, value_818)
                                                                                value_820 = value_819
                                                                                value_821 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_820,))
                                                                                _stmt_stack[-1].append(value_821)
                                                                                local_t2p_l827_cb9fe9de61_763.value = value_821
                                                                        else:
                                                                            with _roots.heap.statement_context:
                                                                                raise _Break()
                                                                    with _roots.heap.statement_context:
                                                                        raise _Break()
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
                                                        value_822 = local_t2p_l827_cb9fe9de61_763.get()
                                                        _stmt_stack[-1].append(value_822)
                                                        value_823 = value_822
                                                    value_824 = _Cell(value_823)
                                                    _stmt_stack[-1].append(value_824)
                                                    value_825 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_824)
                                                    if value_825:
                                                        with _roots.heap.statement_context:
                                                            raise _Continue()
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_826 = local_t2p_l770_844ab64cac_30.get()
                                                            _stmt_stack[-1].append(value_826)
                                                            value_827 = _Cell(value_826)
                                                            _stmt_stack[-1].append(value_827)
                                                            value_828 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_827)
                                                            _stmt_stack[-1].append(value_828)
                                                            local_t2p_l828_23cbb029ff_828 = value_828
                                                            _roots.scopes[-1].append(local_t2p_l828_23cbb029ff_828)
                                                        try:
                                                            value_830 = local_t2p_l826_eb84f48600_752
                                                            value_831 = value_830
                                                            value_832 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_831,))
                                                            local_t2p_l829_99e41982d7_832 = value_832
                                                            _roots.scopes[-1].append(local_t2p_l829_99e41982d7_832)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_834 = local_t2p_l763_8a8c0ae1d2_3.get()
                                                                _stmt_stack[-1].append(value_834)
                                                                value_835 = _Cell(value_834)
                                                                _stmt_stack[-1].append(value_835)
                                                                value_836 = local_t2p_l826_eb84f48600_752
                                                                value_837 = value_836
                                                                value_838 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_837,))
                                                                _stmt_stack[-1].append(value_838)
                                                                value_839 = _Cell(value_838)
                                                                _stmt_stack[-1].append(value_839)
                                                                value_840 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_835, value_839)
                                                                _stmt_stack[-1].append(value_840)
                                                                local_t2p_l830_503ec3ddf1_840 = value_840
                                                                _roots.scopes[-1].append(local_t2p_l830_503ec3ddf1_840)
                                                            with _roots.heap.statement_context:
                                                                value_842 = local_t2p_l828_23cbb029ff_828
                                                                value_843 = _Cell(value_842)
                                                                _stmt_stack[-1].append(value_843)
                                                                value_844 = local_t2p_l829_99e41982d7_832
                                                                value_845 = _Cell(value_844)
                                                                _stmt_stack[-1].append(value_845)
                                                                value_846 = local_t2p_l830_503ec3ddf1_840
                                                                value_847 = _Cell(value_846)
                                                                _stmt_stack[-1].append(value_847)
                                                                value_848 = _Cell(True)
                                                                _stmt_stack[-1].append(value_848)
                                                                value_849 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_843, value_845, value_847, value_848)
                                                            value_850 = local_t2p_l830_503ec3ddf1_840
                                                            value_851 = value_850
                                                        value_852 = _roots.keep(value_851)
                                            value_745()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_853():
                                                nonlocal local_t2p_l825_ee2860b1a6_738
                                                _stmt_stack.append([])
                                                try:
                                                    value_854 = local_t2p_l824_24222d541b_733.get()
                                                    _stmt_stack[-1].append(value_854)
                                                    value_855 = _Cell(value_854)
                                                    _stmt_stack[-1].append(value_855)
                                                    value_856 = local_t2p_l825_ee2860b1a6_738
                                                    value_857 = value_856 + 1.0
                                                    value_858 = _Cell(value_857)
                                                    _stmt_stack[-1].append(value_858)
                                                    value_859 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_855, value_858)
                                                    local_t2p_l825_ee2860b1a6_738 = value_859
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
                                            value_853()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_741:
                                if value_741.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l831_ccd751c3fb_859 = _roots.bind(_Cell(value_741.value))
                                        with _roots.heap.statement_context:
                                            value_861 = None
                                            try:
                                                try:
                                                    def value_863():
                                                        nonlocal local_t2p_l825_ee2860b1a6_738
                                                        with _roots.heap.statement_context:
                                                            value_864 = local_t2p_l824_24222d541b_733.get()
                                                            _stmt_stack[-1].append(value_864)
                                                            value_865 = _Cell(value_864)
                                                            _stmt_stack[-1].append(value_865)
                                                            value_866 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_865)
                                                    value_863()
                                                except _Thrown as value_862:
                                                    if value_862.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l832_11000a4a39_866 = _roots.bind(_Cell(value_862.value))
                                                    else:
                                                        raise
                                            except BaseException as value_862:
                                                value_861 = value_862
                                            if not isinstance(value_861, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_861):
                                                        pass
                                                except BaseException as value_862:
                                                    value_861 = value_862
                                            if value_861 is not None:
                                                raise value_861
                                        _stmt_stack.append([])
                                        try:
                                            value_868 = local_t2p_l831_ccd751c3fb_859.get()
                                            _stmt_stack[-1].append(value_868)
                                            raise _Thrown("_exception_e18b50ad06c684", value_868, True)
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
                        except BaseException as value_741:
                            value_740 = value_741
                        if not isinstance(value_740, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_740):
                                    _stmt_stack.append([])
                                    try:
                                        value_869 = local_t2p_l824_24222d541b_733.get()
                                        _stmt_stack[-1].append(value_869)
                                        value_870 = _Cell(value_869)
                                        _stmt_stack[-1].append(value_870)
                                        value_871 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_870)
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
                            except BaseException as value_741:
                                value_740 = value_741
                        if value_740 is not None:
                            raise value_740
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_872 = local_t2p_l770_844ab64cac_30.get()
                        _stmt_stack[-1].append(value_872)
                        value_873 = _Cell(value_872)
                        _stmt_stack[-1].append(value_873)
                        value_874 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_873)
                        _stmt_stack[-1].append(value_874)
                        value_875 = _Cell(value_874)
                        _stmt_stack[-1].append(value_875)
                        value_876 = _Cell("path")
                        _stmt_stack[-1].append(value_876)
                        value_877 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_875, value_876)
                        _stmt_stack[-1].append(value_877)
                        local_t2p_l833_1647a4a6e9_877 = value_877
                        _roots.scopes[-1].append(local_t2p_l833_1647a4a6e9_877)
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
                    value_879 = local_t2p_l833_1647a4a6e9_877
                    value_880 = value_879.tag
                    value_881 = value_880 == 0
                    value_882 = value_881
                    if not value_881:
                        value_883 = local_t2p_l833_1647a4a6e9_877
                        value_884 = value_883.tag
                        value_885 = value_884 == 1
                        value_882 = value_885
                    if value_882:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_887 = local_t2p_l770_844ab64cac_30.get()
                                _stmt_stack[-1].append(value_887)
                                value_888 = _Cell(value_887)
                                _stmt_stack[-1].append(value_888)
                                value_889 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_888)
                                _stmt_stack[-1].append(value_889)
                                local_t2p_l834_20f6b72b5c_889 = value_889
                                _roots.scopes[-1].append(local_t2p_l834_20f6b72b5c_889)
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
                                value_891 = "path"
                                value_892 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_891,))
                                local_t2p_l835_11a38ffe53_892 = value_892
                                _roots.scopes[-1].append(local_t2p_l835_11a38ffe53_892)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_894 = _Vector([], 0)
                                            local_t2p_l836_70b0063153_894 = _roots.bind(_Cell(value_894))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_896 = _roots.keep(local_t2p_l836_70b0063153_894)
                                        value_897 = value_896
                                    value_898 = _Cell(value_897)
                                    _stmt_stack[-1].append(value_898)
                                    value_899 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_898)
                                    _stmt_stack[-1].append(value_899)
                                    local_t2p_l837_b176fe1916_899 = value_899
                                    _roots.scopes[-1].append(local_t2p_l837_b176fe1916_899)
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
                                    value_901 = local_t2p_l834_20f6b72b5c_889
                                    value_902 = _Cell(value_901)
                                    _stmt_stack[-1].append(value_902)
                                    value_903 = local_t2p_l835_11a38ffe53_892
                                    value_904 = _Cell(value_903)
                                    _stmt_stack[-1].append(value_904)
                                    value_905 = local_t2p_l837_b176fe1916_899
                                    value_906 = _Cell(value_905)
                                    _stmt_stack[-1].append(value_906)
                                    value_907 = _Cell(True)
                                    _stmt_stack[-1].append(value_907)
                                    value_908 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_902, value_904, value_906, value_907)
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
                                value_909 = local_t2p_l837_b176fe1916_899
                                value_910 = value_909
                            value_911 = _roots.keep(value_910)
                        value_886 = value_911
                    else:
                        value_912 = local_t2p_l833_1647a4a6e9_877
                        value_886 = value_912
                    value_913 = _roots.keep(value_886)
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
                        value_914 = local_t2p_l770_844ab64cac_30.get()
                        _stmt_stack[-1].append(value_914)
                        value_915 = _Cell(value_914)
                        _stmt_stack[-1].append(value_915)
                        value_916 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_915)
                        _stmt_stack[-1].append(value_916)
                        local_t2p_l838_d87e7a1018_916 = value_916
                        _roots.scopes[-1].append(local_t2p_l838_d87e7a1018_916)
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
                        value_918 = "message"
                        value_919 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_918,))
                        local_t2p_l839_a396722b54_919 = value_919
                        _roots.scopes[-1].append(local_t2p_l839_a396722b54_919)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_921 = local_t2p_l769_9461ad846f_26
                            value_922 = _Cell(value_921)
                            _stmt_stack[-1].append(value_922)
                            value_923 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_922)
                            _stmt_stack[-1].append(value_923)
                            local_t2p_l840_306f836722_923 = value_923
                            _roots.scopes[-1].append(local_t2p_l840_306f836722_923)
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
                            value_925 = local_t2p_l838_d87e7a1018_916
                            value_926 = _Cell(value_925)
                            _stmt_stack[-1].append(value_926)
                            value_927 = local_t2p_l839_a396722b54_919
                            value_928 = _Cell(value_927)
                            _stmt_stack[-1].append(value_928)
                            value_929 = local_t2p_l840_306f836722_923
                            value_930 = _Cell(value_929)
                            _stmt_stack[-1].append(value_930)
                            value_931 = _Cell(True)
                            _stmt_stack[-1].append(value_931)
                            value_932 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_926, value_928, value_930, value_931)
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
                        value_933 = local_t2p_l840_306f836722_923
                        value_934 = value_933
                    value_935 = _roots.keep(value_934)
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
                    try:
                        value_936 = local_t2p_l764_cc48d4c60a_4.get()
                        local_t2p_l841_64d3f155f0_936 = value_936
                        _roots.scopes[-1].append(local_t2p_l841_64d3f155f0_936)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_938 = local_t2p_l841_64d3f155f0_936
                    value_939 = value_938.tag
                    value_940 = value_939 == 0
                    value_941 = value_940
                    if not value_940:
                        value_942 = local_t2p_l841_64d3f155f0_936
                        value_943 = value_942.tag
                        value_944 = value_943 == 1
                        value_941 = value_944
                    if value_941:
                        value_946 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_946)
                        value_945 = value_946
                    else:
                        value_947 = local_t2p_l841_64d3f155f0_936
                        value_948 = _Cell(value_947)
                        _stmt_stack[-1].append(value_948)
                        value_949 = _Cell("reportInput")
                        _stmt_stack[-1].append(value_949)
                        value_950 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_948, value_949)
                        _stmt_stack[-1].append(value_950)
                        value_945 = value_950
                    value_951 = _roots.keep(value_945)
                value_952 = _Cell(value_951)
                _stmt_stack[-1].append(value_952)
                value_953 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_952)
                if value_953:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_954 = local_t2p_l770_844ab64cac_30.get()
                                _stmt_stack[-1].append(value_954)
                                value_955 = _Cell(value_954)
                                _stmt_stack[-1].append(value_955)
                                value_956 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_955)
                                _stmt_stack[-1].append(value_956)
                                local_t2p_l842_6642327029_956 = value_956
                                _roots.scopes[-1].append(local_t2p_l842_6642327029_956)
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
                                value_958 = "input"
                                value_959 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_958,))
                                local_t2p_l843_fa5e63dcb0_959 = value_959
                                _roots.scopes[-1].append(local_t2p_l843_fa5e63dcb0_959)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_961 = local_t2p_l763_8a8c0ae1d2_3.get()
                                    _stmt_stack[-1].append(value_961)
                                    value_962 = _Cell(value_961)
                                    _stmt_stack[-1].append(value_962)
                                    value_963 = _Cell("input")
                                    _stmt_stack[-1].append(value_963)
                                    value_964 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_962, value_963)
                                    _stmt_stack[-1].append(value_964)
                                    local_t2p_l844_629c53ca5e_964 = value_964
                                    _roots.scopes[-1].append(local_t2p_l844_629c53ca5e_964)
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
                                    value_966 = local_t2p_l842_6642327029_956
                                    value_967 = _Cell(value_966)
                                    _stmt_stack[-1].append(value_967)
                                    value_968 = local_t2p_l843_fa5e63dcb0_959
                                    value_969 = _Cell(value_968)
                                    _stmt_stack[-1].append(value_969)
                                    value_970 = local_t2p_l844_629c53ca5e_964
                                    value_971 = _Cell(value_970)
                                    _stmt_stack[-1].append(value_971)
                                    value_972 = _Cell(True)
                                    _stmt_stack[-1].append(value_972)
                                    value_973 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_967, value_969, value_971, value_972)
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
                                value_974 = local_t2p_l844_629c53ca5e_964
                                value_975 = value_974
                            value_976 = _roots.keep(value_975)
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
                value_977 = local_t2p_l770_844ab64cac_30.get()
                _stmt_stack[-1].append(value_977)
                value_978 = _Cell(value_977)
                _stmt_stack[-1].append(value_978)
                value_979 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_978)
                _stmt_stack[-1].append(value_979)
                raise _Return(value_979)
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
                value_980 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_980)
                raise _Return(value_980)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_29442ea059 = False
def fn____npm_cache_packages_e149b34141797f1bdf_29442ea059(state, local_t2p_l1073_d3f4cd62d8_0, local_t2p_l1074_a84142884e_1, local_t2p_l1075_ffeb29e619_2, local_t2p_l1076_f52cbb6b74_3, local_t2p_l1077_62f6da52b6_4, local_t2p_l1078_67d9741ce8_5, local_t2p_l1079_9cc8432b89_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_29442ea059"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_29442ea059, unit_3d0c4d3b503e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_29442ea059:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_29442ea059 = True
    with state._heap.frame(state, (local_t2p_l1073_d3f4cd62d8_0, local_t2p_l1074_a84142884e_1, local_t2p_l1075_ffeb29e619_2, local_t2p_l1076_f52cbb6b74_3, local_t2p_l1077_62f6da52b6_4, local_t2p_l1078_67d9741ce8_5, local_t2p_l1079_9cc8432b89_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_8 = local_t2p_l1079_9cc8432b89_6.get()
                        local_t2p_l1080_1e6d6bb388_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l1080_1e6d6bb388_8)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = local_t2p_l1080_1e6d6bb388_8
                    value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_11)
                    value_12 = _storage._equal_e18b50ad06c684(value_10, value_11)
                    if value_12:
                        value_14 = True
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_13 = value_15
                    else:
                        value_16 = local_t2p_l1080_1e6d6bb388_8
                        value_13 = value_16
                    value_17 = _roots.keep(value_13)
                local_t2p_l1081_3a73078b19_17 = value_17
                _roots.scopes[-1].append(local_t2p_l1081_3a73078b19_17)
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
                        value_19 = _Cell("Object")
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(True)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_19, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l1082_f5e6d694dc_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l1082_f5e6d694dc_21)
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
                        value_23 = local_t2p_l1082_f5e6d694dc_21
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = "defineProperty"
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_24, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l1083_5432959034_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l1083_5432959034_28)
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
                        value_30 = local_t2p_l1082_f5e6d694dc_21
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l1083_5432959034_28
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_31, value_33)
                        _stmt_stack[-1].append(value_34)
                        local_t2p_l1084_e30b5e190e_34 = value_34
                        _roots.scopes[-1].append(local_t2p_l1084_e30b5e190e_34)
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
                    value_36 = local_t2p_l1084_e30b5e190e_34
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = local_t2p_l1082_f5e6d694dc_21
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = local_t2p_l1083_5432959034_28
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_42 = local_t2p_l1076_f52cbb6b74_3.get()
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = local_t2p_l1077_62f6da52b6_4.get()
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_46 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_46)
                                    local_t2p_l1085_1218bcd9c5_46 = value_46
                                    _roots.scopes[-1].append(local_t2p_l1085_1218bcd9c5_46)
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
                                    value_48 = local_t2p_l1085_1218bcd9c5_46
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell("configurable")
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = True
                                    value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_51,))
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_49, value_50, value_53)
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
                                    value_55 = local_t2p_l1085_1218bcd9c5_46
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell("writable")
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = True
                                    value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_58,))
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_56, value_57, value_60)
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
                                    value_62 = local_t2p_l1085_1218bcd9c5_46
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell("enumerable")
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = local_t2p_l1081_3a73078b19_17
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_63, value_64, value_66)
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
                                    value_68 = local_t2p_l1085_1218bcd9c5_46
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell("value")
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = local_t2p_l1078_67d9741ce8_5.get()
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_69, value_70, value_72)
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
                                value_74 = local_t2p_l1085_1218bcd9c5_46
                                value_75 = value_74
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = _roots.keep(_Vector([value_43, value_45, value_76], 3))
                            local_t2p_l1086_57a3be4a1d_77 = _roots.bind(_Cell(value_77))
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
                        value_79 = _roots.keep(local_t2p_l1086_57a3be4a1d_77)
                        value_80 = value_79
                    value_81 = _Cell(value_80)
                    _stmt_stack[-1].append(value_81)
                    value_82 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_37, value_39, value_41, value_81)
                    _stmt_stack[-1].append(value_82)
                    value_83 = value_82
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
                value_84 = local_t2p_l1078_67d9741ce8_5.get()
                _roots.operands[0].append(value_84)
                return value_84
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_85)
                return value_85
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2045fb5bbc = False
def fn____npm_cache_packages_e149b34141797f1bdf_2045fb5bbc(state, local_t2p_l1311_97e8d11cca_0, local_t2p_l1312_27ee713011_1, local_t2p_l1313_2e9ecc8816_2, local_t2p_l1314_037bf3f312_3, local_t2p_l1315_6d85839cc5_4, local_t2p_l1316_94b83c0777_5, local_t2p_l1317_65ba9e4b78_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2045fb5bbc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2045fb5bbc, unit_3d0c4d3b503e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2045fb5bbc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2045fb5bbc = True
    with state._heap.frame(state, (local_t2p_l1311_97e8d11cca_0, local_t2p_l1312_27ee713011_1, local_t2p_l1313_2e9ecc8816_2, local_t2p_l1314_037bf3f312_3, local_t2p_l1315_6d85839cc5_4, local_t2p_l1316_94b83c0777_5, local_t2p_l1317_65ba9e4b78_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = _Cell("Object")
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(True)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l1318_7602cd944c_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l1318_7602cd944c_10)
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
                        value_12 = local_t2p_l1318_7602cd944c_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "defineProperty"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l1319_8e6c12d567_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l1319_8e6c12d567_17)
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
                        value_19 = local_t2p_l1318_7602cd944c_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l1319_8e6c12d567_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l1320_0e63055124_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l1320_0e63055124_23)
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
                    value_25 = local_t2p_l1320_0e63055124_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l1318_7602cd944c_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l1319_8e6c12d567_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_31 = local_t2p_l1311_97e8d11cca_0.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l1312_27ee713011_1.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_35 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_35)
                                    local_t2p_l1321_25514f801d_35 = value_35
                                    _roots.scopes[-1].append(local_t2p_l1321_25514f801d_35)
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
                                    value_37 = local_t2p_l1321_25514f801d_35
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell("value")
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l1317_65ba9e4b78_6.get()
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_38, value_39, value_41)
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
                                value_43 = local_t2p_l1321_25514f801d_35
                                value_44 = value_43
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _roots.keep(_Vector([value_32, value_34, value_45], 3))
                            local_t2p_l1322_756a391089_46 = _roots.bind(_Cell(value_46))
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
                        value_48 = _roots.keep(local_t2p_l1322_756a391089_46)
                        value_49 = value_48
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = value_51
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
                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_53)
                return value_53
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_42460dcec2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_42460dcec2(state, local_t2p_l1323_d093f98300_0, local_t2p_l1324_4e4b2a8f03_1, local_t2p_l1325_1b71715160_2, local_t2p_l1326_d8536add1b_3, local_t2p_l1327_535037eea0_4, local_t2p_l1328_df27689e03_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_42460dcec2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_42460dcec2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_42460dcec2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_42460dcec2 = True
    with state._heap.frame(state, (local_t2p_l1323_d093f98300_0, local_t2p_l1324_4e4b2a8f03_1, local_t2p_l1325_1b71715160_2, local_t2p_l1326_d8536add1b_3, local_t2p_l1327_535037eea0_4, local_t2p_l1328_df27689e03_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1323_d093f98300_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1324_4e4b2a8f03_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1328_df27689e03_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1325_1b71715160_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1326_d8536add1b_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1327_535037eea0_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1328_df27689e03_5.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = fn____npm_cache_packages_e149b34141797f1bdf_2045fb5bbc(state, value_8, value_10, value_12, value_14, value_16, value_18, value_23)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_30f012ce94 = False
def fn____npm_cache_packages_e149b34141797f1bdf_30f012ce94(state, local_t2p_l1346_ad29a86e6d_0, local_t2p_l1347_9a48aa4f2f_1, local_t2p_l1348_742556e8e3_2, local_t2p_l1349_ff749b0420_3, local_t2p_l1350_ddfdc68450_4, local_t2p_l1351_23c3010850_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_30f012ce94"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_30f012ce94, unit_377699ecef4b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_30f012ce94:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_2 as unit_377699ecef4b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_30f012ce94 = True
    with state._heap.frame(state, (local_t2p_l1346_ad29a86e6d_0, local_t2p_l1347_9a48aa4f2f_1, local_t2p_l1348_742556e8e3_2, local_t2p_l1349_ff749b0420_3, local_t2p_l1350_ddfdc68450_4, local_t2p_l1351_23c3010850_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1346_ad29a86e6d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1347_9a48aa4f2f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1351_23c3010850_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1348_742556e8e3_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1349_ff749b0420_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1350_ddfdc68450_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_8a2672bd63(state, value_8, value_10, value_12, value_14, value_16, value_18)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_24e2cf58bd = False
def fn____npm_cache_packages_e149b34141797f1bdf_24e2cf58bd(state, local_t2p_l1409_8ad94046d1_0, local_t2p_l1410_94bf5acd57_1, local_t2p_l1411_4909ad9f3c_2, local_t2p_l1412_ae748a23bd_3, local_t2p_l1413_db7f8324f5_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_24e2cf58bd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_24e2cf58bd, unit_a4969f2b5aad, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_24e2cf58bd:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_f as unit_a4969f2b5aad
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_24e2cf58bd = True
    with state._heap.frame(state, (local_t2p_l1409_8ad94046d1_0, local_t2p_l1410_94bf5acd57_1, local_t2p_l1411_4909ad9f3c_2, local_t2p_l1412_ae748a23bd_3, local_t2p_l1413_db7f8324f5_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1409_8ad94046d1_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1413_db7f8324f5_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1410_94bf5acd57_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1411_4909ad9f3c_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1413_db7f8324f5_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_78fe5d520b(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6e12045ee9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6e12045ee9(state, local_t2p_l1508_b6b480bde9_0, local_t2p_l1509_b53483743d_1, local_t2p_l1510_6138a3bfe8_2, local_t2p_l1511_ccf4a2c3c8_3, local_t2p_l1512_9bdb08a4b7_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6e12045ee9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e12045ee9, unit_4412a4f85fff
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e12045ee9:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_c as unit_4412a4f85fff
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e12045ee9 = True
    with state._heap.frame(state, (local_t2p_l1508_b6b480bde9_0, local_t2p_l1509_b53483743d_1, local_t2p_l1510_6138a3bfe8_2, local_t2p_l1511_ccf4a2c3c8_3, local_t2p_l1512_9bdb08a4b7_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1508_b6b480bde9_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1512_9bdb08a4b7_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1509_b53483743d_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1510_6138a3bfe8_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_3a5e6fbf59(state, value_7, value_9, value_11, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8c528b754e = False
def fn____npm_cache_packages_e149b34141797f1bdf_8c528b754e(state, local_t2p_l1663_6fcafa651f_0, local_t2p_l1664_c9faccc141_1, local_t2p_l1665_b144d6a97b_2, local_t2p_l1666_30135c028e_3, local_t2p_l1667_c06ade3d60_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8c528b754e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c528b754e, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c528b754e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c528b754e = True
    with state._heap.frame(state, (local_t2p_l1663_6fcafa651f_0, local_t2p_l1664_c9faccc141_1, local_t2p_l1665_b144d6a97b_2, local_t2p_l1666_30135c028e_3, local_t2p_l1667_c06ade3d60_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l1663_6fcafa651f_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = local_t2p_l1667_c06ade3d60_4.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_7, value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("_zod")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell("optin")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_14, value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell("undefined")
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(True)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_18, value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_17, value_21)
                        value_23 = not (value_22)
                        value_24 = value_23
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_24,))
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l1668_37c393edcf_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l1668_37c393edcf_25)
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
                    value_27 = local_t2p_l1668_37c393edcf_25
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_28)
                    if value_29:
                        value_31 = local_t2p_l1663_6fcafa651f_0.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l1667_c06ade3d60_4.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_32, value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell("_zod")
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_36, value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell("optout")
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_39, value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = "optional"
                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_42, value_45)
                        value_47 = value_46
                        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_47,))
                        _stmt_stack[-1].append(value_48)
                        value_30 = value_48
                    else:
                        value_49 = local_t2p_l1668_37c393edcf_25
                        value_30 = value_49
                    value_50 = _roots.keep(value_30)
                _roots.operands[0].append(value_50)
                return value_50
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
                value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_51)
                return value_51
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ae15129cf3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ae15129cf3(state, local_t2p_l1713_0e73cc2573_0, local_t2p_l1714_0656b8ade9_1, local_t2p_l1715_87f095d5a5_2, local_t2p_l1716_01c8f5e0f8_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ae15129cf3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ae15129cf3, unit_377699ecef4b, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ae15129cf3:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_2 as unit_377699ecef4b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ae15129cf3 = True
    with state._heap.frame(state, (local_t2p_l1713_0e73cc2573_0, local_t2p_l1714_0656b8ade9_1, local_t2p_l1715_87f095d5a5_2, local_t2p_l1716_01c8f5e0f8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1714_0656b8ade9_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1716_01c8f5e0f8_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1713_0e73cc2573_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1716_01c8f5e0f8_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1716_01c8f5e0f8_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_92d2e75cc8(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_10abad603a = False
def fn____npm_cache_packages_e149b34141797f1bdf_10abad603a(state, local_t2p_l1792_aca0c38372_0, local_t2p_l1793_b2f3ee854f_1, local_t2p_l1794_f965f68674_2, local_t2p_l1795_d9fa071600_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_10abad603a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_10abad603a, unit_ad57b99a2732, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_10abad603a:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_5 as unit_ad57b99a2732
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_10abad603a = True
    with state._heap.frame(state, (local_t2p_l1792_aca0c38372_0, local_t2p_l1793_b2f3ee854f_1, local_t2p_l1794_f965f68674_2, local_t2p_l1795_d9fa071600_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1793_b2f3ee854f_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1795_d9fa071600_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1792_aca0c38372_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1795_d9fa071600_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_baee30a663(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_24103c60f1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_24103c60f1(state, local_t2p_l1908_5cafaa0419_0, local_t2p_l1909_ee6cc7fb0c_1, local_t2p_l1910_b534dde5ce_2, local_t2p_l1911_b649cd1f4c_3, local_t2p_l1912_3acad03da0_4, local_t2p_l1913_c6d270a1f2_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_24103c60f1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_24103c60f1, unit_a4969f2b5aad
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_24103c60f1:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_f as unit_a4969f2b5aad
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_24103c60f1 = True
    with state._heap.frame(state, (local_t2p_l1908_5cafaa0419_0, local_t2p_l1909_ee6cc7fb0c_1, local_t2p_l1910_b534dde5ce_2, local_t2p_l1911_b649cd1f4c_3, local_t2p_l1912_3acad03da0_4, local_t2p_l1913_c6d270a1f2_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1908_5cafaa0419_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1909_ee6cc7fb0c_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1913_c6d270a1f2_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1910_b534dde5ce_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1911_b649cd1f4c_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1912_3acad03da0_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_38852b367e(state, value_8, value_10, value_12, value_14, value_16, value_18)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6f4a8393aa = False
def fn____npm_cache_packages_e149b34141797f1bdf_6f4a8393aa(state, local_t2p_l1935_873eb7d470_0, local_t2p_l1936_768769824c_1, local_t2p_l1937_6f7a999de9_2, local_t2p_l1938_52ba017917_3, local_t2p_l1939_9246affe1b_4, local_t2p_l1940_2435d75da1_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6f4a8393aa"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f4a8393aa, unit_232313f05355, unit_27fa1200fdb8, unit_3d0c4d3b503e, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f4a8393aa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f4a8393aa = True
    with state._heap.frame(state, (local_t2p_l1935_873eb7d470_0, local_t2p_l1936_768769824c_1, local_t2p_l1937_6f7a999de9_2, local_t2p_l1938_52ba017917_3, local_t2p_l1939_9246affe1b_4, local_t2p_l1940_2435d75da1_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("outer")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l1941_e81d1b1fb1_9 = _roots.bind(_Cell(value_9))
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
                        value_11 = _Cell("Object")
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(True)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l1942_30afcc0432_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l1942_30afcc0432_13)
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
                        value_15 = local_t2p_l1942_30afcc0432_13
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = "defineProperty"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_16, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l1943_6e28042bce_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l1943_6e28042bce_20)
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
                        value_22 = local_t2p_l1942_30afcc0432_13
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l1943_6e28042bce_20
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_23, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l1944_e286f8afbd_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l1944_e286f8afbd_26)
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
                    value_28 = local_t2p_l1944_e286f8afbd_26
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l1942_30afcc0432_13
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l1943_6e28042bce_20
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_34 = local_t2p_l1940_2435d75da1_5.get()
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = local_t2p_l1935_873eb7d470_0.get()
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = state.global____npm_cache_packages_e149b34141797f1bdf_8ac071e138.get()
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell("breaker")
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_39, value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _roots.keep(_Vector([value_35, value_37, value_42], 3))
                            local_t2p_l1945_c177fcdab3_43 = _roots.bind(_Cell(value_43))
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
                        value_45 = _roots.keep(local_t2p_l1945_c177fcdab3_43)
                        value_46 = value_45
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_29, value_31, value_33, value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = value_48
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
                value_50 = local_t2p_l1941_e81d1b1fb1_9.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = state.global____npm_cache_packages_e149b34141797f1bdf_e3860b7509.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell("broke")
                _stmt_stack[-1].append(value_54)
                value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_53, value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_51, value_56)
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
                            value_58 = False
                            value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_58,))
                            local_t2p_l1946_3867da3718_59 = value_59
                            _roots.scopes[-1].append(local_t2p_l1946_3867da3718_59)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_61 = state.global____npm_cache_packages_e149b34141797f1bdf_e3860b7509.get()
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = local_t2p_l1946_3867da3718_59
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(False)
                            _stmt_stack[-1].append(value_65)
                            value_66 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleAssign_8091____8a03ad5090(state, value_62, value_64, value_65)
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
                        value_67 = local_t2p_l1946_3867da3718_59
                        value_68 = value_67
                    value_69 = _roots.keep(value_68)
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
                value_70 = None
                try:
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_72 = _Cell("value")
                                _stmt_stack[-1].append(value_72)
                                value_73 = _Cell(False)
                                _stmt_stack[-1].append(value_73)
                                value_74 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_72, value_73)
                                _stmt_stack[-1].append(value_74)
                                local_t2p_l1947_7d23d56ec0_74 = _roots.bind(_Cell(value_74))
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
                                value_76 = local_t2p_l1947_7d23d56ec0_74.get()
                                _stmt_stack[-1].append(value_76)
                                value_77 = _Cell(value_76)
                                _stmt_stack[-1].append(value_77)
                                value_78 = local_t2p_l1936_768769824c_1.get()
                                _stmt_stack[-1].append(value_78)
                                value_79 = _Cell(value_78)
                                _stmt_stack[-1].append(value_79)
                                value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_80)
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                with _roots.heap.scope_context:
                                    try:
                                        value_82 = local_t2p_l1940_2435d75da1_5.get()
                                        value_83 = _Cell(value_82)
                                        value_84 = _Vector([value_83], 1)
                                        local_t2p_l1948_3a6e1f72a0_84 = _roots.bind(_Cell(value_84))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_86 = _roots.keep(local_t2p_l1948_3a6e1f72a0_84)
                                    value_87 = value_86
                                value_88 = _Cell(value_87)
                                _stmt_stack[-1].append(value_88)
                                value_89 = _Cell("compute")
                                _stmt_stack[-1].append(value_89)
                                value_90 = _Cell(True)
                                _stmt_stack[-1].append(value_90)
                                value_91 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_79, value_81, value_88, value_89, value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = _Cell(value_91)
                                _stmt_stack[-1].append(value_92)
                                value_93 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_77, value_92)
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
                                value_94 = state.global____npm_cache_packages_e149b34141797f1bdf_e3860b7509.get()
                                _stmt_stack[-1].append(value_94)
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = _Cell("broke")
                                _stmt_stack[-1].append(value_96)
                                value_97 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_95, value_96)
                                _stmt_stack[-1].append(value_97)
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_98)
                                if value_99:
                                    _stmt_stack.append([])
                                    try:
                                        value_100 = local_t2p_l1940_2435d75da1_5.get()
                                        _stmt_stack[-1].append(value_100)
                                        value_101 = _Cell(value_100)
                                        _stmt_stack[-1].append(value_101)
                                        value_102 = local_t2p_l1935_873eb7d470_0.get()
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = _Cell(value_102)
                                        _stmt_stack[-1].append(value_103)
                                        value_104 = _Cell(True)
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101(state, value_101, value_103, value_104)
                                        value_106 = value_105
                                        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_106,))
                                        _stmt_stack[-1].append(value_107)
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
                                    with _roots.heap.statement_context:
                                        def value_108():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_109 = _Cell("Object")
                                                    _stmt_stack[-1].append(value_109)
                                                    value_110 = _Cell(True)
                                                    _stmt_stack[-1].append(value_110)
                                                    value_111 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_109, value_110)
                                                    _stmt_stack[-1].append(value_111)
                                                    local_t2p_l1949_63bca7a4ee_111 = value_111
                                                    _roots.scopes[-1].append(local_t2p_l1949_63bca7a4ee_111)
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
                                                    value_113 = local_t2p_l1949_63bca7a4ee_111
                                                    value_114 = _Cell(value_113)
                                                    _stmt_stack[-1].append(value_114)
                                                    value_115 = "defineProperty"
                                                    value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_115,))
                                                    _stmt_stack[-1].append(value_116)
                                                    value_117 = _Cell(value_116)
                                                    _stmt_stack[-1].append(value_117)
                                                    value_118 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_114, value_117)
                                                    _stmt_stack[-1].append(value_118)
                                                    local_t2p_l1950_d33c759ad1_118 = value_118
                                                    _roots.scopes[-1].append(local_t2p_l1950_d33c759ad1_118)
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
                                                    value_120 = local_t2p_l1949_63bca7a4ee_111
                                                    value_121 = _Cell(value_120)
                                                    _stmt_stack[-1].append(value_121)
                                                    value_122 = local_t2p_l1950_d33c759ad1_118
                                                    value_123 = _Cell(value_122)
                                                    _stmt_stack[-1].append(value_123)
                                                    value_124 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_121, value_123)
                                                    _stmt_stack[-1].append(value_124)
                                                    local_t2p_l1951_7cd0ef6037_124 = value_124
                                                    _roots.scopes[-1].append(local_t2p_l1951_7cd0ef6037_124)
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
                                                value_126 = local_t2p_l1951_7cd0ef6037_124
                                                value_127 = _Cell(value_126)
                                                _stmt_stack[-1].append(value_127)
                                                value_128 = local_t2p_l1949_63bca7a4ee_111
                                                value_129 = _Cell(value_128)
                                                _stmt_stack[-1].append(value_129)
                                                value_130 = local_t2p_l1950_d33c759ad1_118
                                                value_131 = _Cell(value_130)
                                                _stmt_stack[-1].append(value_131)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_132 = local_t2p_l1940_2435d75da1_5.get()
                                                        _stmt_stack[-1].append(value_132)
                                                        value_133 = _Cell(value_132)
                                                        _stmt_stack[-1].append(value_133)
                                                        value_134 = local_t2p_l1935_873eb7d470_0.get()
                                                        _stmt_stack[-1].append(value_134)
                                                        value_135 = _Cell(value_134)
                                                        _stmt_stack[-1].append(value_135)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_136 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                _stmt_stack[-1].append(value_136)
                                                                local_t2p_l1952_f207d3ada9_136 = value_136
                                                                _roots.scopes[-1].append(local_t2p_l1952_f207d3ada9_136)
                                                            with _roots.heap.statement_context:
                                                                value_138 = local_t2p_l1952_f207d3ada9_136
                                                                value_139 = _Cell(value_138)
                                                                _stmt_stack[-1].append(value_139)
                                                                value_140 = _Cell("configurable")
                                                                _stmt_stack[-1].append(value_140)
                                                                value_141 = True
                                                                value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_141,))
                                                                _stmt_stack[-1].append(value_142)
                                                                value_143 = _Cell(value_142)
                                                                _stmt_stack[-1].append(value_143)
                                                                value_144 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_139, value_140, value_143)
                                                            with _roots.heap.statement_context:
                                                                value_145 = local_t2p_l1952_f207d3ada9_136
                                                                value_146 = _Cell(value_145)
                                                                _stmt_stack[-1].append(value_146)
                                                                value_147 = _Cell("writable")
                                                                _stmt_stack[-1].append(value_147)
                                                                value_148 = True
                                                                value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_148,))
                                                                _stmt_stack[-1].append(value_149)
                                                                value_150 = _Cell(value_149)
                                                                _stmt_stack[-1].append(value_150)
                                                                value_151 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_146, value_147, value_150)
                                                            with _roots.heap.statement_context:
                                                                value_152 = local_t2p_l1952_f207d3ada9_136
                                                                value_153 = _Cell(value_152)
                                                                _stmt_stack[-1].append(value_153)
                                                                value_154 = _Cell("value")
                                                                _stmt_stack[-1].append(value_154)
                                                                value_155 = local_t2p_l1947_7d23d56ec0_74.get()
                                                                _stmt_stack[-1].append(value_155)
                                                                value_156 = _Cell(value_155)
                                                                _stmt_stack[-1].append(value_156)
                                                                value_157 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_156)
                                                                _stmt_stack[-1].append(value_157)
                                                                value_158 = _Cell(value_157)
                                                                _stmt_stack[-1].append(value_158)
                                                                value_159 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_153, value_154, value_158)
                                                            value_160 = local_t2p_l1952_f207d3ada9_136
                                                            value_161 = value_160
                                                        value_162 = _Cell(value_161)
                                                        _stmt_stack[-1].append(value_162)
                                                        value_163 = _roots.keep(_Vector([value_133, value_135, value_162], 3))
                                                        local_t2p_l1953_75368baa4c_163 = _roots.bind(_Cell(value_163))
                                                    value_165 = _roots.keep(local_t2p_l1953_75368baa4c_163)
                                                    value_166 = value_165
                                                value_167 = _Cell(value_166)
                                                _stmt_stack[-1].append(value_167)
                                                value_168 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_127, value_129, value_131, value_167)
                                                _stmt_stack[-1].append(value_168)
                                                value_169 = value_168
                                            return value_169
                                        value_170 = _roots.keep(value_108())
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_171():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_172 = state.global____npm_cache_packages_e149b34141797f1bdf_e3860b7509.get()
                                                        _stmt_stack[-1].append(value_172)
                                                        value_173 = _Cell(value_172)
                                                        _stmt_stack[-1].append(value_173)
                                                        value_174 = _Cell("broke")
                                                        _stmt_stack[-1].append(value_174)
                                                        value_175 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_173, value_174)
                                                        _stmt_stack[-1].append(value_175)
                                                        local_t2p_l1954_9e156839e7_175 = value_175
                                                        _roots.scopes[-1].append(local_t2p_l1954_9e156839e7_175)
                                                    value_177 = local_t2p_l1954_9e156839e7_175
                                                    value_178 = _Cell(value_177)
                                                    _stmt_stack[-1].append(value_178)
                                                    value_179 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_178)
                                                    if value_179:
                                                        value_181 = local_t2p_l1954_9e156839e7_175
                                                        value_180 = value_181
                                                    else:
                                                        value_182 = local_t2p_l1941_e81d1b1fb1_9.get()
                                                        _stmt_stack[-1].append(value_182)
                                                        value_183 = _Cell(value_182)
                                                        _stmt_stack[-1].append(value_183)
                                                        value_184 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_183)
                                                        _stmt_stack[-1].append(value_184)
                                                        value_180 = value_184
                                                    value_185 = _roots.keep(value_180)
                                                return value_185
                                            value_186 = _roots.keep(value_171())
                                            local_t2p_l1955_a305959a88_186 = value_186
                                            _roots.scopes[-1].append(local_t2p_l1955_a305959a88_186)
                                        _stmt_stack.append([])
                                        try:
                                            value_188 = state.global____npm_cache_packages_e149b34141797f1bdf_e3860b7509.get()
                                            _stmt_stack[-1].append(value_188)
                                            value_189 = _Cell(value_188)
                                            _stmt_stack[-1].append(value_189)
                                            value_190 = local_t2p_l1955_a305959a88_186
                                            value_191 = _Cell(value_190)
                                            _stmt_stack[-1].append(value_191)
                                            value_192 = _Cell(False)
                                            _stmt_stack[-1].append(value_192)
                                            value_193 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleAssign_8091____8a03ad5090(state, value_189, value_191, value_192)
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
                                        value_194 = local_t2p_l1955_a305959a88_186
                                        value_195 = value_194
                                    value_196 = _roots.keep(value_195)
                            _stmt_stack.append([])
                            try:
                                value_197 = local_t2p_l1947_7d23d56ec0_74.get()
                                _stmt_stack[-1].append(value_197)
                                value_198 = _Cell(value_197)
                                _stmt_stack[-1].append(value_198)
                                value_199 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_198)
                                _stmt_stack[-1].append(value_199)
                                raise _Return(value_199)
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
                    except _Thrown as value_71:
                        if value_71.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l1956_42b7cc1990_199 = _roots.bind(_Cell(value_71.value))
                                _stmt_stack.append([])
                                try:
                                    value_201 = local_t2p_l1940_2435d75da1_5.get()
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = _Cell(value_201)
                                    _stmt_stack[-1].append(value_202)
                                    value_203 = local_t2p_l1935_873eb7d470_0.get()
                                    _stmt_stack[-1].append(value_203)
                                    value_204 = _Cell(value_203)
                                    _stmt_stack[-1].append(value_204)
                                    value_205 = _Cell(True)
                                    _stmt_stack[-1].append(value_205)
                                    value_206 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101(state, value_202, value_204, value_205)
                                    value_207 = value_206
                                    value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_207,))
                                    _stmt_stack[-1].append(value_208)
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
                                        def value_209():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_210 = state.global____npm_cache_packages_e149b34141797f1bdf_e3860b7509.get()
                                                            _stmt_stack[-1].append(value_210)
                                                            value_211 = _Cell(value_210)
                                                            _stmt_stack[-1].append(value_211)
                                                            value_212 = _Cell("broke")
                                                            _stmt_stack[-1].append(value_212)
                                                            value_213 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_211, value_212)
                                                            _stmt_stack[-1].append(value_213)
                                                            local_t2p_l1957_1d4b5b89c9_213 = value_213
                                                            _roots.scopes[-1].append(local_t2p_l1957_1d4b5b89c9_213)
                                                        value_215 = local_t2p_l1957_1d4b5b89c9_213
                                                        value_216 = _Cell(value_215)
                                                        _stmt_stack[-1].append(value_216)
                                                        value_217 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_216)
                                                        if value_217:
                                                            value_219 = local_t2p_l1957_1d4b5b89c9_213
                                                            value_218 = value_219
                                                        else:
                                                            value_220 = local_t2p_l1941_e81d1b1fb1_9.get()
                                                            _stmt_stack[-1].append(value_220)
                                                            value_221 = _Cell(value_220)
                                                            _stmt_stack[-1].append(value_221)
                                                            value_222 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_221)
                                                            _stmt_stack[-1].append(value_222)
                                                            value_218 = value_222
                                                        value_223 = _roots.keep(value_218)
                                                    local_t2p_l1958_64a041347a_223 = value_223
                                                    _roots.scopes[-1].append(local_t2p_l1958_64a041347a_223)
                                                _stmt_stack.append([])
                                                try:
                                                    value_225 = state.global____npm_cache_packages_e149b34141797f1bdf_e3860b7509.get()
                                                    _stmt_stack[-1].append(value_225)
                                                    value_226 = _Cell(value_225)
                                                    _stmt_stack[-1].append(value_226)
                                                    value_227 = local_t2p_l1958_64a041347a_223
                                                    value_228 = _Cell(value_227)
                                                    _stmt_stack[-1].append(value_228)
                                                    value_229 = _Cell(False)
                                                    _stmt_stack[-1].append(value_229)
                                                    value_230 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleAssign_8091____8a03ad5090(state, value_226, value_228, value_229)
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
                                                value_231 = local_t2p_l1958_64a041347a_223
                                                value_232 = value_231
                                            return value_232
                                        value_233 = _roots.keep(value_209())
                                        value_234 = value_233
                                _stmt_stack.append([])
                                try:
                                    value_235 = local_t2p_l1956_42b7cc1990_199.get()
                                    _stmt_stack[-1].append(value_235)
                                    raise _Thrown("_exception_e18b50ad06c684", value_235, True)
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
                except BaseException as value_71:
                    value_70 = value_71
                if not isinstance(value_70, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_70):
                            pass
                    except BaseException as value_71:
                        value_70 = value_71
                if value_70 is not None:
                    raise value_70
            _stmt_stack.append([])
            try:
                value_236 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_236)
                raise _Return(value_236)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7d7f0f7e81 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7d7f0f7e81(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7d7f0f7e81"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7d7f0f7e81, unit_8bbb157562b1, unit_a87369164ae0
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7d7f0f7e81:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_7 as unit_a87369164ae0
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7d7f0f7e81 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:9203")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("shallowClone")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function shallowClone(o) {\n    if (isPlainObject(o))\n        return { ...o };\n    if (Array.isArray(o))\n        return [...o];\n    if (o instanceof Map)\n        return new Map(o);\n    if (o instanceof Set)\n        return new Set(o);\n    return o;\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_2db01e9a38(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_2db01e9a38, invoke, clone, state._function_code(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_2db01e9a38), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_55be979fb9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_55be979fb9(state, local_t2p_l2124_0126ad29f4_0, local_t2p_l2125_8e365ce96a_1, local_t2p_l2126_883c1cfee5_2, local_t2p_l2127_9e69c2e225_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_55be979fb9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_55be979fb9, unit_46f88973b4bb, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_55be979fb9:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_6 as unit_46f88973b4bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_55be979fb9 = True
    with state._heap.frame(state, (local_t2p_l2124_0126ad29f4_0, local_t2p_l2125_8e365ce96a_1, local_t2p_l2126_883c1cfee5_2, local_t2p_l2127_9e69c2e225_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2125_8e365ce96a_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2127_9e69c2e225_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2124_0126ad29f4_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2127_9e69c2e225_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_46f88973b4bb.fn____npm_cache_packages_e149b34141797f1bdf_09b1cf052b(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_72e0ca369d = False
def fn____npm_cache_packages_e149b34141797f1bdf_72e0ca369d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_72e0ca369d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_72e0ca369d, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_72e0ca369d:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_72e0ca369d = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_e163909798.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e324494b88 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e324494b88(state, local_t2p_l2144_a848b50348_0, local_t2p_l2145_586903718d_1, local_t2p_l2146_336636d9f4_2, local_t2p_l2147_f4b405b5bc_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e324494b88"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e324494b88, unit_377699ecef4b, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e324494b88:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_2 as unit_377699ecef4b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e324494b88 = True
    with state._heap.frame(state, (local_t2p_l2144_a848b50348_0, local_t2p_l2145_586903718d_1, local_t2p_l2146_336636d9f4_2, local_t2p_l2147_f4b405b5bc_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2145_586903718d_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2147_f4b405b5bc_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2144_a848b50348_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2147_f4b405b5bc_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2147_f4b405b5bc_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_19d95ccf9c(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_59b4a6e09f = False
def fn____npm_cache_packages_e149b34141797f1bdf_59b4a6e09f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_59b4a6e09f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_59b4a6e09f, unit_8bbb157562b1, unit_ad57b99a2732
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_59b4a6e09f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_5 as unit_ad57b99a2732
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_59b4a6e09f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:19329")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("aborted")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function aborted(x, startIndex = 0) {\n    if (x.aborted === true)\n        return true;\n    for (let i = startIndex; i < x.issues.length; i++) {\n        if (x.issues[i]?.continue !== true) {\n            return true;\n        }\n    }\n    return false;\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_e60219a637(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_e60219a637, invoke, clone, state._function_code(unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_e60219a637), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3ebe8216ad = False
def fn____npm_cache_packages_e149b34141797f1bdf_3ebe8216ad(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3ebe8216ad"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ebe8216ad, unit_8bbb157562b1, unit_a87369164ae0
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ebe8216ad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_7 as unit_a87369164ae0
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ebe8216ad = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:24029")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("getLengthableOrigin")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function getLengthableOrigin(input) {\n    if (Array.isArray(input))\n        return \"array\";\n    if (typeof input === \"string\")\n        return \"string\";\n    return \"unknown\";\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_21d87e4e56(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_21d87e4e56, invoke, clone, state._function_code(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_21d87e4e56), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_35339b15c3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_35339b15c3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_35339b15c3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_35339b15c3, unit_8bbb157562b1, unit_a4969f2b5aad
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_35339b15c3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_f as unit_a4969f2b5aad
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_35339b15c3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:25353")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("base64ToUint8Array")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function base64ToUint8Array(base64) {\n    const binaryString = atob(base64);\n    const bytes = new Uint8Array(binaryString.length);\n    for (let i = 0; i < binaryString.length; i++) {\n        bytes[i] = binaryString.charCodeAt(i);\n    }\n    return bytes;\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_c23430f173(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_c23430f173, invoke, clone, state._function_code(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_c23430f173), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d7a3b5bbca = False
def fn____npm_cache_packages_e149b34141797f1bdf_d7a3b5bbca(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d7a3b5bbca"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7a3b5bbca, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7a3b5bbca:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7a3b5bbca = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("CONSTANT_CATCH")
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
