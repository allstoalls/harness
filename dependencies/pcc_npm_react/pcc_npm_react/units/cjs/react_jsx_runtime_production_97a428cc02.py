# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_react._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_react import _values as _storage
_linked_fn____npm_cache_packages_40d85676dee7ae0556_97aada9d2c = False
def fn____npm_cache_packages_40d85676dee7ae0556_97aada9d2c(state, local_t2p_l37420_f7cc732ac7_0) -> None:
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_97aada9d2c"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_97aada9d2c, unit_1896989b8128, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_97aada9d2c:
        from pcc_node_runtime.runtime.units.runtime_source.commonjs_843e2d6de5.functions import part_7 as unit_1896989b8128
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_97aada9d2c = True
    with state._heap.frame(state, (local_t2p_l37420_f7cc732ac7_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l37420_f7cc732ac7_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("exports")
                _stmt_stack[-1].append(value_4)
                value_5 = unit_1896989b8128.fn_t2p_rt_commonjs_ts_jsCommonJsParameter_1_50a50dddc5(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                local_t2p_l37421_13f721c58d_5 = value_5
                _roots.scopes[-1].append(local_t2p_l37421_13f721c58d_5)
            except (_Return, _Thrown) as _stmt_error:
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
                value_7 = local_t2p_l37420_f7cc732ac7_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("require")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_1896989b8128.fn_t2p_rt_commonjs_ts_jsCommonJsParameter_1_50a50dddc5(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l37422_c605257bc3_10 = value_10
                _roots.scopes[-1].append(local_t2p_l37422_c605257bc3_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l37420_f7cc732ac7_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("module")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_1896989b8128.fn_t2p_rt_commonjs_ts_jsCommonJsParameter_1_50a50dddc5(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l37423_78f5a007b3_15 = value_15
                _roots.scopes[-1].append(local_t2p_l37423_78f5a007b3_15)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = _Cell("jsxProd")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l37424_758ff9e91e_19 = value_19
                _roots.scopes[-1].append(local_t2p_l37424_758ff9e91e_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l37424_758ff9e91e_19
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_24)
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = _Cell("REACT_ELEMENT_TYPE")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(True)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                local_t2p_l37425_be9794e92e_28 = value_28
                _roots.scopes[-1].append(local_t2p_l37425_be9794e92e_28)
            except (_Return, _Thrown) as _stmt_error:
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
                value_30 = local_t2p_l37425_be9794e92e_28
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_31, value_33)
            except (_Return, _Thrown) as _stmt_error:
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
                value_35 = _Cell("REACT_FRAGMENT_TYPE")
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(True)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_35, value_36)
                _stmt_stack[-1].append(value_37)
                local_t2p_l37426_a76f846a8e_37 = value_37
                _roots.scopes[-1].append(local_t2p_l37426_a76f846a8e_37)
            except (_Return, _Thrown) as _stmt_error:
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
                value_39 = local_t2p_l37426_a76f846a8e_37
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_40, value_42)
            except (_Return, _Thrown) as _stmt_error:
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
                value_44 = local_t2p_l37420_f7cc732ac7_0.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_1896989b8128.fn_t2p_rt_commonjs_ts_jsCommonJsReceiver_11_2f126911b8(state, value_45)
                _stmt_stack[-1].append(value_46)
                local_t2p_l37427_4ff61b022f_46 = value_46
                _roots.scopes[-1].append(local_t2p_l37427_4ff61b022f_46)
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = local_t2p_l37424_758ff9e91e_19
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("jsxProd")
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(3.0)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell("")
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(True)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(True)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l37425_be9794e92e_28
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                def value_57(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn____npm_cache_packages_40d85676dee7ae0556_c95ed5a68e(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_58 = capture0.get()
                        value_59 = _Cell(value_58)
                        return value_57(value_59)
                    return _Function(fn____npm_cache_packages_40d85676dee7ae0556_c95ed5a68e, invoke, clone, state._function_code(fn____npm_cache_packages_40d85676dee7ae0556_c95ed5a68e), (state, capture0,))
                value_60 = _roots.keep(value_57(value_56))
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_50, value_51, value_52, value_53, value_54, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_49, value_63)
            except (_Return, _Thrown) as _stmt_error:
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
                value_65 = local_t2p_l37425_be9794e92e_28
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_67 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(True)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_67, value_68)
                        _stmt_stack[-1].append(value_69)
                        local_t2p_l37428_324ac2c838_69 = value_69
                        _roots.scopes[-1].append(local_t2p_l37428_324ac2c838_69)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_71 = local_t2p_l37428_324ac2c838_69
                        value_72 = _storage._copy_722c8d56560652(value_71, False)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = "for"
                        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_73, value_76)
                        _stmt_stack[-1].append(value_77)
                        local_t2p_l37429_7792254b00_77 = value_77
                        _roots.scopes[-1].append(local_t2p_l37429_7792254b00_77)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_79 = local_t2p_l37428_324ac2c838_69
                        value_80 = _storage._copy_722c8d56560652(value_79, False)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = local_t2p_l37429_7792254b00_77
                        value_83 = _storage._copy_722c8d56560652(value_82, False)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_81, value_84)
                        _stmt_stack[-1].append(value_85)
                        local_t2p_l37430_161f8937cb_85 = value_85
                        _roots.scopes[-1].append(local_t2p_l37430_161f8937cb_85)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_87 = local_t2p_l37430_161f8937cb_85
                    value_88 = _storage._copy_722c8d56560652(value_87, False)
                    _stmt_stack[-1].append(value_88)
                    value_89 = _Cell(value_88)
                    _stmt_stack[-1].append(value_89)
                    value_90 = local_t2p_l37428_324ac2c838_69
                    value_91 = _storage._copy_722c8d56560652(value_90, False)
                    _stmt_stack[-1].append(value_91)
                    value_92 = _Cell(value_91)
                    _stmt_stack[-1].append(value_92)
                    value_93 = local_t2p_l37429_7792254b00_77
                    value_94 = _storage._copy_722c8d56560652(value_93, False)
                    _stmt_stack[-1].append(value_94)
                    value_95 = _Cell(value_94)
                    _stmt_stack[-1].append(value_95)
                    with _roots.heap.scope_context:
                        try:
                            value_96 = "react.transitional.element"
                            value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_96,))
                            value_98 = _Cell(value_97)
                            value_99 = _Vector([value_98], 1)
                            local_t2p_l37431_aad1409aa3_99 = _roots.bind(_Cell(value_99))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_101 = _roots.keep(local_t2p_l37431_aad1409aa3_99)
                        value_102 = value_101
                    value_103 = _Cell(value_102)
                    _stmt_stack[-1].append(value_103)
                    value_104 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_89, value_92, value_95, value_103)
                    _stmt_stack[-1].append(value_104)
                    value_105 = value_104
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_66, value_106)
            except (_Return, _Thrown) as _stmt_error:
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
                value_108 = local_t2p_l37426_a76f846a8e_37
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_110 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(True)
                        _stmt_stack[-1].append(value_111)
                        value_112 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_110, value_111)
                        _stmt_stack[-1].append(value_112)
                        local_t2p_l37432_eabfd06556_112 = value_112
                        _roots.scopes[-1].append(local_t2p_l37432_eabfd06556_112)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_114 = local_t2p_l37432_eabfd06556_112
                        value_115 = _storage._copy_722c8d56560652(value_114, False)
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = "for"
                        value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_117,))
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_116, value_119)
                        _stmt_stack[-1].append(value_120)
                        local_t2p_l37433_ab90dcd162_120 = value_120
                        _roots.scopes[-1].append(local_t2p_l37433_ab90dcd162_120)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_122 = local_t2p_l37432_eabfd06556_112
                        value_123 = _storage._copy_722c8d56560652(value_122, False)
                        _stmt_stack[-1].append(value_123)
                        value_124 = _Cell(value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = local_t2p_l37433_ab90dcd162_120
                        value_126 = _storage._copy_722c8d56560652(value_125, False)
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_124, value_127)
                        _stmt_stack[-1].append(value_128)
                        local_t2p_l37434_6aa46976cd_128 = value_128
                        _roots.scopes[-1].append(local_t2p_l37434_6aa46976cd_128)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_130 = local_t2p_l37434_6aa46976cd_128
                    value_131 = _storage._copy_722c8d56560652(value_130, False)
                    _stmt_stack[-1].append(value_131)
                    value_132 = _Cell(value_131)
                    _stmt_stack[-1].append(value_132)
                    value_133 = local_t2p_l37432_eabfd06556_112
                    value_134 = _storage._copy_722c8d56560652(value_133, False)
                    _stmt_stack[-1].append(value_134)
                    value_135 = _Cell(value_134)
                    _stmt_stack[-1].append(value_135)
                    value_136 = local_t2p_l37433_ab90dcd162_120
                    value_137 = _storage._copy_722c8d56560652(value_136, False)
                    _stmt_stack[-1].append(value_137)
                    value_138 = _Cell(value_137)
                    _stmt_stack[-1].append(value_138)
                    with _roots.heap.scope_context:
                        try:
                            value_139 = "react.fragment"
                            value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_139,))
                            value_141 = _Cell(value_140)
                            value_142 = _Vector([value_141], 1)
                            local_t2p_l37435_3e116d7f64_142 = _roots.bind(_Cell(value_142))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_144 = _roots.keep(local_t2p_l37435_3e116d7f64_142)
                        value_145 = value_144
                    value_146 = _Cell(value_145)
                    _stmt_stack[-1].append(value_146)
                    value_147 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_132, value_135, value_138, value_146)
                    _stmt_stack[-1].append(value_147)
                    value_148 = value_147
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_109, value_149)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_151 = local_t2p_l37421_13f721c58d_5
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell("exports")
                        _stmt_stack[-1].append(value_153)
                        value_154 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_152, value_153)
                        _stmt_stack[-1].append(value_154)
                        local_t2p_l37436_12d818696c_154 = value_154
                        _roots.scopes[-1].append(local_t2p_l37436_12d818696c_154)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_156 = "Fragment"
                        value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_156,))
                        local_t2p_l37437_23d0406bf1_157 = value_157
                        _roots.scopes[-1].append(local_t2p_l37437_23d0406bf1_157)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_159 = local_t2p_l37426_a76f846a8e_37
                            value_160 = _Cell(value_159)
                            _stmt_stack[-1].append(value_160)
                            value_161 = _Cell("REACT_FRAGMENT_TYPE")
                            _stmt_stack[-1].append(value_161)
                            value_162 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_160, value_161)
                            _stmt_stack[-1].append(value_162)
                            local_t2p_l37438_ae804f13dc_162 = value_162
                            _roots.scopes[-1].append(local_t2p_l37438_ae804f13dc_162)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_164 = local_t2p_l37436_12d818696c_154
                            value_165 = _storage._copy_722c8d56560652(value_164, False)
                            _stmt_stack[-1].append(value_165)
                            value_166 = _Cell(value_165)
                            _stmt_stack[-1].append(value_166)
                            value_167 = local_t2p_l37437_23d0406bf1_157
                            value_168 = _storage._copy_722c8d56560652(value_167, False)
                            _stmt_stack[-1].append(value_168)
                            value_169 = _Cell(value_168)
                            _stmt_stack[-1].append(value_169)
                            value_170 = local_t2p_l37438_ae804f13dc_162
                            value_171 = _storage._copy_722c8d56560652(value_170, False)
                            _stmt_stack[-1].append(value_171)
                            value_172 = _Cell(value_171)
                            _stmt_stack[-1].append(value_172)
                            value_173 = _Cell(True)
                            _stmt_stack[-1].append(value_173)
                            value_174 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_166, value_169, value_172, value_173)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_175 = local_t2p_l37438_ae804f13dc_162
                        value_176 = _storage._copy_722c8d56560652(value_175, False)
                        _stmt_stack[-1].append(value_176)
                        value_177 = value_176
                    value_178 = _roots.keep(value_177)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_179 = local_t2p_l37421_13f721c58d_5
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        value_181 = _Cell("exports")
                        _stmt_stack[-1].append(value_181)
                        value_182 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_180, value_181)
                        _stmt_stack[-1].append(value_182)
                        local_t2p_l37439_d442203af8_182 = value_182
                        _roots.scopes[-1].append(local_t2p_l37439_d442203af8_182)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_184 = "jsx"
                        value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_184,))
                        local_t2p_l37440_6a76b870ef_185 = value_185
                        _roots.scopes[-1].append(local_t2p_l37440_6a76b870ef_185)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_187 = local_t2p_l37424_758ff9e91e_19
                            value_188 = _Cell(value_187)
                            _stmt_stack[-1].append(value_188)
                            value_189 = _Cell("jsxProd")
                            _stmt_stack[-1].append(value_189)
                            value_190 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_188, value_189)
                            _stmt_stack[-1].append(value_190)
                            local_t2p_l37441_3494669082_190 = value_190
                            _roots.scopes[-1].append(local_t2p_l37441_3494669082_190)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_192 = local_t2p_l37439_d442203af8_182
                            value_193 = _storage._copy_722c8d56560652(value_192, False)
                            _stmt_stack[-1].append(value_193)
                            value_194 = _Cell(value_193)
                            _stmt_stack[-1].append(value_194)
                            value_195 = local_t2p_l37440_6a76b870ef_185
                            value_196 = _storage._copy_722c8d56560652(value_195, False)
                            _stmt_stack[-1].append(value_196)
                            value_197 = _Cell(value_196)
                            _stmt_stack[-1].append(value_197)
                            value_198 = local_t2p_l37441_3494669082_190
                            value_199 = _storage._copy_722c8d56560652(value_198, False)
                            _stmt_stack[-1].append(value_199)
                            value_200 = _Cell(value_199)
                            _stmt_stack[-1].append(value_200)
                            value_201 = _Cell(True)
                            _stmt_stack[-1].append(value_201)
                            value_202 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_194, value_197, value_200, value_201)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_203 = local_t2p_l37441_3494669082_190
                        value_204 = _storage._copy_722c8d56560652(value_203, False)
                        _stmt_stack[-1].append(value_204)
                        value_205 = value_204
                    value_206 = _roots.keep(value_205)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_207 = local_t2p_l37421_13f721c58d_5
                        value_208 = _Cell(value_207)
                        _stmt_stack[-1].append(value_208)
                        value_209 = _Cell("exports")
                        _stmt_stack[-1].append(value_209)
                        value_210 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_208, value_209)
                        _stmt_stack[-1].append(value_210)
                        local_t2p_l37442_9ad488f66a_210 = value_210
                        _roots.scopes[-1].append(local_t2p_l37442_9ad488f66a_210)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_212 = "jsxs"
                        value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_212,))
                        local_t2p_l37443_65a4e8a922_213 = value_213
                        _roots.scopes[-1].append(local_t2p_l37443_65a4e8a922_213)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_215 = local_t2p_l37424_758ff9e91e_19
                            value_216 = _Cell(value_215)
                            _stmt_stack[-1].append(value_216)
                            value_217 = _Cell("jsxProd")
                            _stmt_stack[-1].append(value_217)
                            value_218 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_216, value_217)
                            _stmt_stack[-1].append(value_218)
                            local_t2p_l37444_cb531d1fe4_218 = value_218
                            _roots.scopes[-1].append(local_t2p_l37444_cb531d1fe4_218)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_220 = local_t2p_l37442_9ad488f66a_210
                            value_221 = _storage._copy_722c8d56560652(value_220, False)
                            _stmt_stack[-1].append(value_221)
                            value_222 = _Cell(value_221)
                            _stmt_stack[-1].append(value_222)
                            value_223 = local_t2p_l37443_65a4e8a922_213
                            value_224 = _storage._copy_722c8d56560652(value_223, False)
                            _stmt_stack[-1].append(value_224)
                            value_225 = _Cell(value_224)
                            _stmt_stack[-1].append(value_225)
                            value_226 = local_t2p_l37444_cb531d1fe4_218
                            value_227 = _storage._copy_722c8d56560652(value_226, False)
                            _stmt_stack[-1].append(value_227)
                            value_228 = _Cell(value_227)
                            _stmt_stack[-1].append(value_228)
                            value_229 = _Cell(True)
                            _stmt_stack[-1].append(value_229)
                            value_230 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_222, value_225, value_228, value_229)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_231 = local_t2p_l37444_cb531d1fe4_218
                        value_232 = _storage._copy_722c8d56560652(value_231, False)
                        _stmt_stack[-1].append(value_232)
                        value_233 = value_232
                    value_234 = _roots.keep(value_233)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_af86e3e990 = False
def fn____npm_cache_packages_40d85676dee7ae0556_af86e3e990(state) -> None:
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_af86e3e990"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_af86e3e990, unit_1f271f698ddc
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_af86e3e990:
        from pcc_node_runtime.runtime.units.runtime_source.commonjs_843e2d6de5.functions import part_f as unit_1f271f698ddc
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_af86e3e990 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_40d85676dee7ae0556_2278e13c96.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_1f271f698ddc.fn_t2p_rt_commonjs_ts_jsCommonJsRequire_650_ef80759165(state, value_2)
                _stmt_stack[-1].append(value_3)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_f9c09e4e6a = False
def fn____npm_cache_packages_40d85676dee7ae0556_f9c09e4e6a(state, local_t2p_l37445_5e6a85cdcf_0):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_f9c09e4e6a"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_f9c09e4e6a, unit_6aa0769f0a9b
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_f9c09e4e6a:
        from pcc_node_runtime.runtime.units.runtime_source.commonjs_843e2d6de5.functions import part_4 as unit_6aa0769f0a9b
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_f9c09e4e6a = True
    with state._heap.frame(state, (local_t2p_l37445_5e6a85cdcf_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l37445_5e6a85cdcf_0.get()
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_6aa0769f0a9b.fn_t2p_rt_commonjs_ts_jsCommonJsUnresolved__b673cfbc27(state, value_3)
                _stmt_stack[-1].append(value_4)
                _roots.operands[0].append(value_4)
                return value_4
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_651bdb5148 = False
def fn____npm_cache_packages_40d85676dee7ae0556_651bdb5148(state, local_t2p_l37446_0ba27372ff_0):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_651bdb5148"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_651bdb5148, unit_1f271f698ddc
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_651bdb5148:
        from pcc_node_runtime.runtime.units.runtime_source.commonjs_843e2d6de5.functions import part_f as unit_1f271f698ddc
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_651bdb5148 = True
    with state._heap.frame(state, (local_t2p_l37446_0ba27372ff_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                def value_2():
                    def invoke(argument0):
                        return fn____npm_cache_packages_40d85676dee7ae0556_f9c09e4e6a(state, _Cell(argument0))
                    def clone():
                        return value_2()
                    return _Function(fn____npm_cache_packages_40d85676dee7ae0556_f9c09e4e6a, invoke, clone, state._function_code(fn____npm_cache_packages_40d85676dee7ae0556_f9c09e4e6a), (state, ))
                value_3 = _roots.keep(value_2())
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("function require(path) {\n    return mod.require(path);\n  }")
                _stmt_stack[-1].append(value_5)
                value_6 = unit_1f271f698ddc.fn_t2p_rt_commonjs_ts_jsCommonJsMakeRequire_5d00fbe0a8(state, value_4, value_5)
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_9f3451cb92 = False
def fn____npm_cache_packages_40d85676dee7ae0556_9f3451cb92(state, local_t2p_l37447_895f7e43b1_0, local_t2p_l37448_530f7307cd_1, local_t2p_l37449_806f1eeeb8_2, local_t2p_l37450_5ec650e27c_3, local_t2p_l37451_2b63eb1e9b_4, local_t2p_l37452_987833548c_5, local_t2p_l37453_7dbb701879_6, local_t2p_l37454_638693fcd5_7):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_9f3451cb92"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_9f3451cb92, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_9f3451cb92:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_9f3451cb92 = True
    with state._heap.frame(state, (local_t2p_l37447_895f7e43b1_0, local_t2p_l37448_530f7307cd_1, local_t2p_l37449_806f1eeeb8_2, local_t2p_l37450_5ec650e27c_3, local_t2p_l37451_2b63eb1e9b_4, local_t2p_l37452_987833548c_5, local_t2p_l37453_7dbb701879_6, local_t2p_l37454_638693fcd5_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("type")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l37455_19da4cf198_11 = value_11
                _roots.scopes[-1].append(local_t2p_l37455_19da4cf198_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l37455_19da4cf198_11
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_16)
            except (_Return, _Thrown) as _stmt_error:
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
                value_18 = _Cell("config")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l37456_2d196ecb38_20 = _roots.bind(_Cell(value_20))
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l37456_2d196ecb38_20.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_23, value_25)
            except (_Return, _Thrown) as _stmt_error:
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
                value_27 = _Cell("maybeKey")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(True)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l37457_78e9e35e80_29 = _roots.bind(_Cell(value_29))
            except (_Return, _Thrown) as _stmt_error:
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
                value_31 = local_t2p_l37457_78e9e35e80_29.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_34)
            except (_Return, _Thrown) as _stmt_error:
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
                value_36 = _Cell("key")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(True)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                local_t2p_l37458_e8f351a3d5_38 = value_38
                _roots.scopes[-1].append(local_t2p_l37458_e8f351a3d5_38)
            except (_Return, _Thrown) as _stmt_error:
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
                value_40 = local_t2p_l37458_e8f351a3d5_38
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_41, value_43)
            except (_Return, _Thrown) as _stmt_error:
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
                value_45 = _Cell("propName")
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(True)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_45, value_46)
                _stmt_stack[-1].append(value_47)
                local_t2p_l37459_f6a5ed25f5_47 = _roots.bind(_Cell(value_47))
            except (_Return, _Thrown) as _stmt_error:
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
                value_49 = local_t2p_l37459_f6a5ed25f5_47.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_50, value_52)
            except (_Return, _Thrown) as _stmt_error:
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
                value_54 = local_t2p_l37455_19da4cf198_11
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l37452_987833548c_5.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _storage._copy_722c8d56560652(value_56, False)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_55, value_58)
            except (_Return, _Thrown) as _stmt_error:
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
                value_60 = local_t2p_l37456_2d196ecb38_20.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l37453_7dbb701879_6.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _storage._copy_722c8d56560652(value_62, False)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_61, value_64)
            except (_Return, _Thrown) as _stmt_error:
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
                value_66 = local_t2p_l37457_78e9e35e80_29.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l37454_638693fcd5_7.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _storage._copy_722c8d56560652(value_68, False)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_67, value_70)
            except (_Return, _Thrown) as _stmt_error:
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
                value_72 = local_t2p_l37458_e8f351a3d5_38
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_73, value_75)
            except (_Return, _Thrown) as _stmt_error:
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
                        with _roots.heap.scope_context:
                            try:
                                value_77 = 0.0
                                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_77,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_79)
                            value_80 = value_79
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = local_t2p_l37457_78e9e35e80_29.get()
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell("maybeKey")
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_83, value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_81, value_86)
                        value_88 = not (value_87)
                        value_89 = value_88
                        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_89,))
                        _stmt_stack[-1].append(value_90)
                        local_t2p_l37460_97d0b03084_90 = value_90
                        _roots.scopes[-1].append(local_t2p_l37460_97d0b03084_90)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_92 = local_t2p_l37460_97d0b03084_90
                    value_93 = _storage._copy_722c8d56560652(value_92, False)
                    _stmt_stack[-1].append(value_93)
                    value_94 = _Cell(value_93)
                    _stmt_stack[-1].append(value_94)
                    value_95 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_94)
                    if value_95:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_97 = ""
                                    value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_97,))
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = local_t2p_l37457_78e9e35e80_29.get()
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = _Cell("maybeKey")
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_101, value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = _Cell(value_103)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_99, value_104)
                                    _stmt_stack[-1].append(value_105)
                                    local_t2p_l37461_1dadc2c26e_105 = value_105
                                    _roots.scopes[-1].append(local_t2p_l37461_1dadc2c26e_105)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_107 = local_t2p_l37458_e8f351a3d5_38
                                    value_108 = _Cell(value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = local_t2p_l37461_1dadc2c26e_105
                                    value_110 = _storage._copy_722c8d56560652(value_109, False)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = _Cell(value_110)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_108, value_111)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_113 = local_t2p_l37461_1dadc2c26e_105
                                value_114 = _storage._copy_722c8d56560652(value_113, False)
                                _stmt_stack[-1].append(value_114)
                                value_115 = value_114
                            value_116 = _roots.keep(value_115)
                        value_96 = value_116
                    else:
                        value_117 = local_t2p_l37460_97d0b03084_90
                        value_118 = _storage._copy_722c8d56560652(value_117, False)
                        _stmt_stack[-1].append(value_118)
                        value_96 = value_118
                    value_119 = _roots.keep(value_96)
            except (_Return, _Thrown) as _stmt_error:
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
                        with _roots.heap.scope_context:
                            try:
                                value_120 = 0.0
                                value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_120,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_122)
                            value_123 = value_122
                        value_124 = _Cell(value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = local_t2p_l37456_2d196ecb38_20.get()
                        _stmt_stack[-1].append(value_125)
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell("config")
                        _stmt_stack[-1].append(value_127)
                        value_128 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_126, value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = _Cell("key")
                        _stmt_stack[-1].append(value_130)
                        value_131 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_129, value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_124, value_132)
                        value_134 = not (value_133)
                        value_135 = value_134
                        value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_135,))
                        _stmt_stack[-1].append(value_136)
                        local_t2p_l37462_423efd25c8_136 = value_136
                        _roots.scopes[-1].append(local_t2p_l37462_423efd25c8_136)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_138 = local_t2p_l37462_423efd25c8_136
                    value_139 = _storage._copy_722c8d56560652(value_138, False)
                    _stmt_stack[-1].append(value_139)
                    value_140 = _Cell(value_139)
                    _stmt_stack[-1].append(value_140)
                    value_141 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_140)
                    if value_141:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_143 = ""
                                    value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_143,))
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = _Cell(value_144)
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = local_t2p_l37456_2d196ecb38_20.get()
                                    _stmt_stack[-1].append(value_146)
                                    value_147 = _Cell(value_146)
                                    _stmt_stack[-1].append(value_147)
                                    value_148 = _Cell("config")
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_147, value_148)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = _Cell(value_149)
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = _Cell("key")
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_150, value_151)
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = _Cell(value_152)
                                    _stmt_stack[-1].append(value_153)
                                    value_154 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_145, value_153)
                                    _stmt_stack[-1].append(value_154)
                                    local_t2p_l37463_a8815a983d_154 = value_154
                                    _roots.scopes[-1].append(local_t2p_l37463_a8815a983d_154)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_156 = local_t2p_l37458_e8f351a3d5_38
                                    value_157 = _Cell(value_156)
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = local_t2p_l37463_a8815a983d_154
                                    value_159 = _storage._copy_722c8d56560652(value_158, False)
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = _Cell(value_159)
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_157, value_160)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_162 = local_t2p_l37463_a8815a983d_154
                                value_163 = _storage._copy_722c8d56560652(value_162, False)
                                _stmt_stack[-1].append(value_163)
                                value_164 = value_163
                            value_165 = _roots.keep(value_164)
                        value_142 = value_165
                    else:
                        value_166 = local_t2p_l37462_423efd25c8_136
                        value_167 = _storage._copy_722c8d56560652(value_166, False)
                        _stmt_stack[-1].append(value_167)
                        value_142 = value_167
                    value_168 = _roots.keep(value_142)
            except (_Return, _Thrown) as _stmt_error:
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
                value_169 = local_t2p_l37456_2d196ecb38_20.get()
                _stmt_stack[-1].append(value_169)
                value_170 = _Cell(value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = _Cell("config")
                _stmt_stack[-1].append(value_171)
                value_172 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_170, value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = "key"
                value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_174,))
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_173, value_176)
                value_178 = value_177
                value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_178,))
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_180)
                if value_181:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_182 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                            _stmt_stack[-1].append(value_182)
                                            local_t2p_l37464_cbc4f66648_182 = value_182
                                            _roots.scopes[-1].append(local_t2p_l37464_cbc4f66648_182)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_184 = local_t2p_l37464_cbc4f66648_182
                                        value_185 = _storage._copy_722c8d56560652(value_184, False)
                                        _stmt_stack[-1].append(value_185)
                                        value_186 = value_185
                                    local_t2p_l37465_cfa376a313_186 = value_186
                                    _roots.scopes[-1].append(local_t2p_l37465_cfa376a313_186)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_188 = local_t2p_l37457_78e9e35e80_29.get()
                                    _stmt_stack[-1].append(value_188)
                                    value_189 = _Cell(value_188)
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = local_t2p_l37465_cfa376a313_186
                                    value_191 = _storage._copy_722c8d56560652(value_190, False)
                                    _stmt_stack[-1].append(value_191)
                                    value_192 = _Cell(value_191)
                                    _stmt_stack[-1].append(value_192)
                                    value_193 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_189, value_192)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_194 = local_t2p_l37465_cfa376a313_186
                                value_195 = _storage._copy_722c8d56560652(value_194, False)
                                _stmt_stack[-1].append(value_195)
                                value_196 = value_195
                            value_197 = _roots.keep(value_196)
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_198 = local_t2p_l37456_2d196ecb38_20.get()
                                _stmt_stack[-1].append(value_198)
                                value_199 = _Cell(value_198)
                                _stmt_stack[-1].append(value_199)
                                value_200 = _Cell("config")
                                _stmt_stack[-1].append(value_200)
                                value_201 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_199, value_200)
                                _stmt_stack[-1].append(value_201)
                                value_202 = _Cell(value_201)
                                _stmt_stack[-1].append(value_202)
                                value_203 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d(state, value_202)
                                _stmt_stack[-1].append(value_203)
                                local_t2p_l37466_5fecf21286_203 = _roots.bind(_Cell(value_203))
                            except (_Return, _Thrown) as _stmt_error:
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
                                    _stmt_stack.append([])
                                    try:
                                        value_205 = local_t2p_l37466_5fecf21286_203.get()
                                        _stmt_stack[-1].append(value_205)
                                        value_206 = _storage._copy_722c8d56560652(value_205, False)
                                        _stmt_stack[-1].append(value_206)
                                        value_207 = _Cell(value_206)
                                        _stmt_stack[-1].append(value_207)
                                        value_208 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac(state, value_207)
                                        value_209 = value_208
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_209:
                                        break
                                    try:
                                        def value_210():
                                            _stmt_stack.append([])
                                            try:
                                                value_211 = local_t2p_l37459_f6a5ed25f5_47.get()
                                                _stmt_stack[-1].append(value_211)
                                                value_212 = _Cell(value_211)
                                                _stmt_stack[-1].append(value_212)
                                                value_213 = local_t2p_l37466_5fecf21286_203.get()
                                                _stmt_stack[-1].append(value_213)
                                                value_214 = _storage._copy_722c8d56560652(value_213, False)
                                                _stmt_stack[-1].append(value_214)
                                                value_215 = _Cell(value_214)
                                                _stmt_stack[-1].append(value_215)
                                                value_216 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2(state, value_215)
                                                _stmt_stack[-1].append(value_216)
                                                value_217 = _Cell(value_216)
                                                _stmt_stack[-1].append(value_217)
                                                value_218 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_212, value_217)
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                        value_219 = "key"
                                                        value_220 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_219,))
                                                        _stmt_stack[-1].append(value_220)
                                                        value_221 = _Cell(value_220)
                                                        _stmt_stack[-1].append(value_221)
                                                        value_222 = local_t2p_l37459_f6a5ed25f5_47.get()
                                                        _stmt_stack[-1].append(value_222)
                                                        value_223 = _Cell(value_222)
                                                        _stmt_stack[-1].append(value_223)
                                                        value_224 = _Cell("propName")
                                                        _stmt_stack[-1].append(value_224)
                                                        value_225 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_223, value_224)
                                                        _stmt_stack[-1].append(value_225)
                                                        value_226 = _Cell(value_225)
                                                        _stmt_stack[-1].append(value_226)
                                                        value_227 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_221, value_226)
                                                        value_228 = not (value_227)
                                                        value_229 = value_228
                                                        value_230 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_229,))
                                                        _stmt_stack[-1].append(value_230)
                                                        local_t2p_l37467_cce75495c0_230 = value_230
                                                        _roots.scopes[-1].append(local_t2p_l37467_cce75495c0_230)
                                                    value_232 = local_t2p_l37467_cce75495c0_230
                                                    value_233 = _storage._copy_722c8d56560652(value_232, False)
                                                    _stmt_stack[-1].append(value_233)
                                                    value_234 = _Cell(value_233)
                                                    _stmt_stack[-1].append(value_234)
                                                    value_235 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_234)
                                                    if value_235:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_237 = local_t2p_l37457_78e9e35e80_29.get()
                                                                _stmt_stack[-1].append(value_237)
                                                                value_238 = _Cell(value_237)
                                                                _stmt_stack[-1].append(value_238)
                                                                value_239 = _Cell("maybeKey")
                                                                _stmt_stack[-1].append(value_239)
                                                                value_240 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_238, value_239)
                                                                _stmt_stack[-1].append(value_240)
                                                                local_t2p_l37468_3ba49a5c07_240 = value_240
                                                                _roots.scopes[-1].append(local_t2p_l37468_3ba49a5c07_240)
                                                            with _roots.heap.statement_context:
                                                                value_242 = local_t2p_l37459_f6a5ed25f5_47.get()
                                                                _stmt_stack[-1].append(value_242)
                                                                value_243 = _Cell(value_242)
                                                                _stmt_stack[-1].append(value_243)
                                                                value_244 = _Cell("propName")
                                                                _stmt_stack[-1].append(value_244)
                                                                value_245 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_243, value_244)
                                                                _stmt_stack[-1].append(value_245)
                                                                local_t2p_l37469_cc1e707369_245 = value_245
                                                                _roots.scopes[-1].append(local_t2p_l37469_cc1e707369_245)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_247 = local_t2p_l37456_2d196ecb38_20.get()
                                                                    _stmt_stack[-1].append(value_247)
                                                                    value_248 = _Cell(value_247)
                                                                    _stmt_stack[-1].append(value_248)
                                                                    value_249 = _Cell("config")
                                                                    _stmt_stack[-1].append(value_249)
                                                                    value_250 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_248, value_249)
                                                                    _stmt_stack[-1].append(value_250)
                                                                    value_251 = _Cell(value_250)
                                                                    _stmt_stack[-1].append(value_251)
                                                                    value_252 = local_t2p_l37459_f6a5ed25f5_47.get()
                                                                    _stmt_stack[-1].append(value_252)
                                                                    value_253 = _Cell(value_252)
                                                                    _stmt_stack[-1].append(value_253)
                                                                    value_254 = _Cell("propName")
                                                                    _stmt_stack[-1].append(value_254)
                                                                    value_255 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_253, value_254)
                                                                    _stmt_stack[-1].append(value_255)
                                                                    value_256 = _Cell(value_255)
                                                                    _stmt_stack[-1].append(value_256)
                                                                    value_257 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_251, value_256)
                                                                    _stmt_stack[-1].append(value_257)
                                                                    local_t2p_l37470_933d22aabb_257 = value_257
                                                                    _roots.scopes[-1].append(local_t2p_l37470_933d22aabb_257)
                                                                with _roots.heap.statement_context:
                                                                    value_259 = local_t2p_l37468_3ba49a5c07_240
                                                                    value_260 = _storage._copy_722c8d56560652(value_259, False)
                                                                    _stmt_stack[-1].append(value_260)
                                                                    value_261 = _Cell(value_260)
                                                                    _stmt_stack[-1].append(value_261)
                                                                    value_262 = local_t2p_l37469_cc1e707369_245
                                                                    value_263 = _storage._copy_722c8d56560652(value_262, False)
                                                                    _stmt_stack[-1].append(value_263)
                                                                    value_264 = _Cell(value_263)
                                                                    _stmt_stack[-1].append(value_264)
                                                                    value_265 = local_t2p_l37470_933d22aabb_257
                                                                    value_266 = _storage._copy_722c8d56560652(value_265, False)
                                                                    _stmt_stack[-1].append(value_266)
                                                                    value_267 = _Cell(value_266)
                                                                    _stmt_stack[-1].append(value_267)
                                                                    value_268 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_268)
                                                                    value_269 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_261, value_264, value_267, value_268)
                                                                value_270 = local_t2p_l37470_933d22aabb_257
                                                                value_271 = _storage._copy_722c8d56560652(value_270, False)
                                                                _stmt_stack[-1].append(value_271)
                                                                value_272 = value_271
                                                            value_273 = _roots.keep(value_272)
                                                        value_236 = value_273
                                                    else:
                                                        value_274 = local_t2p_l37467_cce75495c0_230
                                                        value_275 = _storage._copy_722c8d56560652(value_274, False)
                                                        _stmt_stack[-1].append(value_275)
                                                        value_236 = value_275
                                                    value_276 = _roots.keep(value_236)
                                        value_210()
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
                else:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_277 = local_t2p_l37456_2d196ecb38_20.get()
                                    _stmt_stack[-1].append(value_277)
                                    value_278 = _Cell(value_277)
                                    _stmt_stack[-1].append(value_278)
                                    value_279 = _Cell("config")
                                    _stmt_stack[-1].append(value_279)
                                    value_280 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_278, value_279)
                                    _stmt_stack[-1].append(value_280)
                                    local_t2p_l37471_bb0b0b0318_280 = value_280
                                    _roots.scopes[-1].append(local_t2p_l37471_bb0b0b0318_280)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_282 = local_t2p_l37457_78e9e35e80_29.get()
                                    _stmt_stack[-1].append(value_282)
                                    value_283 = _Cell(value_282)
                                    _stmt_stack[-1].append(value_283)
                                    value_284 = local_t2p_l37471_bb0b0b0318_280
                                    value_285 = _storage._copy_722c8d56560652(value_284, False)
                                    _stmt_stack[-1].append(value_285)
                                    value_286 = _Cell(value_285)
                                    _stmt_stack[-1].append(value_286)
                                    value_287 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_283, value_286)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_288 = local_t2p_l37471_bb0b0b0318_280
                                value_289 = _storage._copy_722c8d56560652(value_288, False)
                                _stmt_stack[-1].append(value_289)
                                value_290 = value_289
                            value_291 = _roots.keep(value_290)
                    except (_Return, _Thrown) as _stmt_error:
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
                            value_292 = local_t2p_l37457_78e9e35e80_29.get()
                            _stmt_stack[-1].append(value_292)
                            value_293 = _Cell(value_292)
                            _stmt_stack[-1].append(value_293)
                            value_294 = _Cell("maybeKey")
                            _stmt_stack[-1].append(value_294)
                            value_295 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_293, value_294)
                            _stmt_stack[-1].append(value_295)
                            value_296 = _Cell(value_295)
                            _stmt_stack[-1].append(value_296)
                            value_297 = _Cell("ref")
                            _stmt_stack[-1].append(value_297)
                            value_298 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_296, value_297)
                            _stmt_stack[-1].append(value_298)
                            local_t2p_l37472_cb17bd4871_298 = value_298
                            _roots.scopes[-1].append(local_t2p_l37472_cb17bd4871_298)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_300 = local_t2p_l37456_2d196ecb38_20.get()
                            _stmt_stack[-1].append(value_300)
                            value_301 = _Cell(value_300)
                            _stmt_stack[-1].append(value_301)
                            value_302 = local_t2p_l37472_cb17bd4871_298
                            value_303 = _storage._copy_722c8d56560652(value_302, False)
                            _stmt_stack[-1].append(value_303)
                            value_304 = _Cell(value_303)
                            _stmt_stack[-1].append(value_304)
                            value_305 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_301, value_304)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_306 = local_t2p_l37472_cb17bd4871_298
                        value_307 = _storage._copy_722c8d56560652(value_306, False)
                        _stmt_stack[-1].append(value_307)
                        value_308 = value_307
                    value_309 = _roots.keep(value_308)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_310 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        _stmt_stack[-1].append(value_310)
                        local_t2p_l37473_bdc4f1f439_310 = value_310
                        _roots.scopes[-1].append(local_t2p_l37473_bdc4f1f439_310)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_312 = local_t2p_l37473_bdc4f1f439_310
                        value_313 = _storage._copy_722c8d56560652(value_312, False)
                        _stmt_stack[-1].append(value_313)
                        value_314 = _Cell(value_313)
                        _stmt_stack[-1].append(value_314)
                        value_315 = _Cell("$$typeof")
                        _stmt_stack[-1].append(value_315)
                        value_316 = local_t2p_l37447_895f7e43b1_0.get()
                        _stmt_stack[-1].append(value_316)
                        value_317 = _Cell(value_316)
                        _stmt_stack[-1].append(value_317)
                        value_318 = _Cell("REACT_ELEMENT_TYPE")
                        _stmt_stack[-1].append(value_318)
                        value_319 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_317, value_318)
                        _stmt_stack[-1].append(value_319)
                        value_320 = _Cell(value_319)
                        _stmt_stack[-1].append(value_320)
                        value_321 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_314, value_315, value_320)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_322 = local_t2p_l37473_bdc4f1f439_310
                        value_323 = _storage._copy_722c8d56560652(value_322, False)
                        _stmt_stack[-1].append(value_323)
                        value_324 = _Cell(value_323)
                        _stmt_stack[-1].append(value_324)
                        value_325 = _Cell("type")
                        _stmt_stack[-1].append(value_325)
                        value_326 = local_t2p_l37455_19da4cf198_11
                        value_327 = _Cell(value_326)
                        _stmt_stack[-1].append(value_327)
                        value_328 = _Cell("type")
                        _stmt_stack[-1].append(value_328)
                        value_329 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_327, value_328)
                        _stmt_stack[-1].append(value_329)
                        value_330 = _Cell(value_329)
                        _stmt_stack[-1].append(value_330)
                        value_331 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_324, value_325, value_330)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_332 = local_t2p_l37473_bdc4f1f439_310
                        value_333 = _storage._copy_722c8d56560652(value_332, False)
                        _stmt_stack[-1].append(value_333)
                        value_334 = _Cell(value_333)
                        _stmt_stack[-1].append(value_334)
                        value_335 = _Cell("key")
                        _stmt_stack[-1].append(value_335)
                        value_336 = local_t2p_l37458_e8f351a3d5_38
                        value_337 = _Cell(value_336)
                        _stmt_stack[-1].append(value_337)
                        value_338 = _Cell("key")
                        _stmt_stack[-1].append(value_338)
                        value_339 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_337, value_338)
                        _stmt_stack[-1].append(value_339)
                        value_340 = _Cell(value_339)
                        _stmt_stack[-1].append(value_340)
                        value_341 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_334, value_335, value_340)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_342 = local_t2p_l37473_bdc4f1f439_310
                        value_343 = _storage._copy_722c8d56560652(value_342, False)
                        _stmt_stack[-1].append(value_343)
                        value_344 = _Cell(value_343)
                        _stmt_stack[-1].append(value_344)
                        value_345 = _Cell("ref")
                        _stmt_stack[-1].append(value_345)
                        with _roots.heap.scope_context:
                            try:
                                value_346 = 0.0
                                value_347 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_346,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_348 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_348)
                            value_349 = value_348
                        value_350 = _Cell(value_349)
                        _stmt_stack[-1].append(value_350)
                        value_351 = local_t2p_l37456_2d196ecb38_20.get()
                        _stmt_stack[-1].append(value_351)
                        value_352 = _Cell(value_351)
                        _stmt_stack[-1].append(value_352)
                        value_353 = _Cell("config")
                        _stmt_stack[-1].append(value_353)
                        value_354 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_352, value_353)
                        _stmt_stack[-1].append(value_354)
                        value_355 = _Cell(value_354)
                        _stmt_stack[-1].append(value_355)
                        value_356 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_350, value_355)
                        value_357 = not (value_356)
                        value_358 = value_357
                        value_359 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_358,))
                        _stmt_stack[-1].append(value_359)
                        value_360 = _Cell(value_359)
                        _stmt_stack[-1].append(value_360)
                        value_361 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_360)
                        if value_361:
                            value_363 = local_t2p_l37456_2d196ecb38_20.get()
                            _stmt_stack[-1].append(value_363)
                            value_364 = _Cell(value_363)
                            _stmt_stack[-1].append(value_364)
                            value_365 = _Cell("config")
                            _stmt_stack[-1].append(value_365)
                            value_366 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_364, value_365)
                            _stmt_stack[-1].append(value_366)
                            value_362 = value_366
                        else:
                            value_367 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            _stmt_stack[-1].append(value_367)
                            value_362 = value_367
                        value_368 = _Cell(value_362)
                        _stmt_stack[-1].append(value_368)
                        value_369 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_344, value_345, value_368)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_370 = local_t2p_l37473_bdc4f1f439_310
                        value_371 = _storage._copy_722c8d56560652(value_370, False)
                        _stmt_stack[-1].append(value_371)
                        value_372 = _Cell(value_371)
                        _stmt_stack[-1].append(value_372)
                        value_373 = _Cell("props")
                        _stmt_stack[-1].append(value_373)
                        value_374 = local_t2p_l37457_78e9e35e80_29.get()
                        _stmt_stack[-1].append(value_374)
                        value_375 = _Cell(value_374)
                        _stmt_stack[-1].append(value_375)
                        value_376 = _Cell("maybeKey")
                        _stmt_stack[-1].append(value_376)
                        value_377 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_375, value_376)
                        _stmt_stack[-1].append(value_377)
                        value_378 = _Cell(value_377)
                        _stmt_stack[-1].append(value_378)
                        value_379 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_372, value_373, value_378)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_380 = local_t2p_l37473_bdc4f1f439_310
                    value_381 = _storage._copy_722c8d56560652(value_380, False)
                    _stmt_stack[-1].append(value_381)
                    value_382 = value_381
                _roots.operands[0].append(value_382)
                return value_382
            except (_Return, _Thrown) as _stmt_error:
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
                value_383 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_383)
                return value_383
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_40d85676dee7ae0556_c95ed5a68e = False
def fn____npm_cache_packages_40d85676dee7ae0556_c95ed5a68e(state, local_t2p_l37474_c04d30a9c3_0, local_t2p_l37475_40ab169073_1, local_t2p_l37476_7cf402cabc_2, local_t2p_l37477_b66565d71f_3, local_t2p_l37478_13fabd0fbf_4):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_c95ed5a68e"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_c95ed5a68e, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_c95ed5a68e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_c95ed5a68e = True
    with state._heap.frame(state, (local_t2p_l37474_c04d30a9c3_0, local_t2p_l37475_40ab169073_1, local_t2p_l37476_7cf402cabc_2, local_t2p_l37477_b66565d71f_3, local_t2p_l37478_13fabd0fbf_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l37474_c04d30a9c3_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l37478_13fabd0fbf_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l37475_40ab169073_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l37476_7cf402cabc_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l37477_b66565d71f_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l37478_13fabd0fbf_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l37478_13fabd0fbf_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(1.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l37478_13fabd0fbf_4.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(2.0)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = fn____npm_cache_packages_40d85676dee7ae0556_9f3451cb92(state, value_7, value_9, value_12, value_15, value_18, value_23, value_28, value_33)
                _stmt_stack[-1].append(value_34)
                _roots.operands[0].append(value_34)
                return value_34
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_596d7c9f7a = False
def fn____npm_cache_packages_40d85676dee7ae0556_596d7c9f7a(state):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_596d7c9f7a"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_596d7c9f7a, unit_2e30ba55036d
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_596d7c9f7a:
        from pcc_node_runtime.runtime.units.runtime_source.commonjs_843e2d6de5.functions import part_a as unit_2e30ba55036d
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_596d7c9f7a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                def value_1():
                    def invoke(argument0):
                        return fn____npm_cache_packages_40d85676dee7ae0556_97aada9d2c(state, _Cell(argument0))
                    def clone():
                        return value_1()
                    return _Function(fn____npm_cache_packages_40d85676dee7ae0556_97aada9d2c, invoke, clone, state._function_code(fn____npm_cache_packages_40d85676dee7ae0556_97aada9d2c), (state, ))
                value_2 = _roots.keep(value_1())
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return fn____npm_cache_packages_40d85676dee7ae0556_651bdb5148(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(fn____npm_cache_packages_40d85676dee7ae0556_651bdb5148, invoke, clone, state._function_code(fn____npm_cache_packages_40d85676dee7ae0556_651bdb5148), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_2e30ba55036d.fn_t2p_rt_commonjs_ts_jsBundlerCommonJsModu_5a75148c4f(state, value_3, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            except (_Return, _Thrown) as _stmt_error:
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

def fn____npm_cache_packages_40d85676dee7ae0556_6fc3cc0202(state):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_6fc3cc0202"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn____npm_cache_packages_40d85676dee7ae0556_596d7c9f7a(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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
