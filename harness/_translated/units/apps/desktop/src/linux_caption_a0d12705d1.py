# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_preload_apps_desktop_src_linux_capti_66b5828dbd = False
def fn_t2p_preload_apps_desktop_src_linux_capti_66b5828dbd(state, local_t2p_l35872_df24b079a9_0, local_t2p_l35873_08b599a691_1, local_t2p_l35874_2085a58640_2, local_t2p_l35875_72e7016ab9_3):
    "Generated function: fn_t2p_preload_apps_desktop_src_linux_capti_66b5828dbd"
    global _linked_fn_t2p_preload_apps_desktop_src_linux_capti_66b5828dbd, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_t2p_preload_apps_desktop_src_linux_capti_66b5828dbd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_preload_apps_desktop_src_linux_capti_66b5828dbd = True
    with state._heap.frame(state, (local_t2p_l35872_df24b079a9_0, local_t2p_l35873_08b599a691_1, local_t2p_l35874_2085a58640_2, local_t2p_l35875_72e7016ab9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("workspace")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l35876_1bea6e6943_7 = value_7
                _roots.scopes[-1].append(local_t2p_l35876_1bea6e6943_7)
            except (_Return, _Thrown) as _stmt_error:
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
                value_9 = _Cell("mount")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l35877_3ce3371bf0_11 = value_11
                _roots.scopes[-1].append(local_t2p_l35877_3ce3371bf0_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l35876_1bea6e6943_7
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l35875_72e7016ab9_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("undefined")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsElectronNodeGlobalRe_5031b4339a(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_17, value_21)
                value_23 = value_22
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_25)
            except (_Return, _Thrown) as _stmt_error:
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
                value_27 = local_t2p_l35877_3ce3371bf0_11
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("mount")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(0.0)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("")
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(False)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l35875_72e7016ab9_3.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _storage._copy_722c8d56560652(value_34, False)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l35876_1bea6e6943_7
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                def value_39(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn_t2p_preload_apps_desktop_src_linux_capti_67a6ba8b4f(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_40 = capture0.get()
                        value_41 = _storage._copy_722c8d56560652(value_40, True)
                        value_42 = _Cell(value_41)
                        value_43 = capture1.get()
                        value_44 = _Cell(value_43)
                        return value_39(value_42, value_44)
                    return _Function(fn_t2p_preload_apps_desktop_src_linux_capti_67a6ba8b4f, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_linux_capti_67a6ba8b4f), (state, capture0, capture1,))
                value_45 = _roots.keep(value_39(value_36, value_38))
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_29, value_30, value_31, value_32, value_33, value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_28, value_48)
            except (_Return, _Thrown) as _stmt_error:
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
                value_50 = _Cell("document")
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(True)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsElectronNodeGlobalRe_5031b4339a(state, value_50, value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell("readyState")
                _stmt_stack[-1].append(value_54)
                value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_53, value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = "loading"
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_56, value_59)
                value_61 = value_60
                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_61,))
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_63)
                if value_64:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_65 = _Cell("window")
                                _stmt_stack[-1].append(value_65)
                                value_66 = _Cell(True)
                                _stmt_stack[-1].append(value_66)
                                value_67 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsElectronNodeGlobalRe_5031b4339a(state, value_65, value_66)
                                _stmt_stack[-1].append(value_67)
                                local_t2p_l35878_5511beefc2_67 = value_67
                                _roots.scopes[-1].append(local_t2p_l35878_5511beefc2_67)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_69 = local_t2p_l35878_5511beefc2_67
                                value_70 = _storage._copy_722c8d56560652(value_69, False)
                                _stmt_stack[-1].append(value_70)
                                value_71 = _Cell(value_70)
                                _stmt_stack[-1].append(value_71)
                                value_72 = "addEventListener"
                                value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
                                _stmt_stack[-1].append(value_73)
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_71, value_74)
                                _stmt_stack[-1].append(value_75)
                                local_t2p_l35879_ebb48d5e7b_75 = value_75
                                _roots.scopes[-1].append(local_t2p_l35879_ebb48d5e7b_75)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_77 = local_t2p_l35878_5511beefc2_67
                                value_78 = _storage._copy_722c8d56560652(value_77, False)
                                _stmt_stack[-1].append(value_78)
                                value_79 = _Cell(value_78)
                                _stmt_stack[-1].append(value_79)
                                value_80 = local_t2p_l35879_ebb48d5e7b_75
                                value_81 = _storage._copy_722c8d56560652(value_80, False)
                                _stmt_stack[-1].append(value_81)
                                value_82 = _Cell(value_81)
                                _stmt_stack[-1].append(value_82)
                                value_83 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_79, value_82)
                                _stmt_stack[-1].append(value_83)
                                local_t2p_l35880_1f20f3c375_83 = value_83
                                _roots.scopes[-1].append(local_t2p_l35880_1f20f3c375_83)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_85 = local_t2p_l35880_1f20f3c375_83
                            value_86 = _storage._copy_722c8d56560652(value_85, False)
                            _stmt_stack[-1].append(value_86)
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = local_t2p_l35878_5511beefc2_67
                            value_89 = _storage._copy_722c8d56560652(value_88, False)
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = local_t2p_l35879_ebb48d5e7b_75
                            value_92 = _storage._copy_722c8d56560652(value_91, False)
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_94 = "DOMContentLoaded"
                                    value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = local_t2p_l35877_3ce3371bf0_11
                                    value_98 = _Cell(value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = _Cell(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_101 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                            _stmt_stack[-1].append(value_101)
                                            local_t2p_l35881_d2ea2ead04_101 = value_101
                                            _roots.scopes[-1].append(local_t2p_l35881_d2ea2ead04_101)
                                        with _roots.heap.statement_context:
                                            value_103 = local_t2p_l35881_d2ea2ead04_101
                                            value_104 = _storage._copy_722c8d56560652(value_103, False)
                                            _stmt_stack[-1].append(value_104)
                                            value_105 = _Cell(value_104)
                                            _stmt_stack[-1].append(value_105)
                                            value_106 = _Cell("once")
                                            _stmt_stack[-1].append(value_106)
                                            value_107 = True
                                            value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_107,))
                                            _stmt_stack[-1].append(value_108)
                                            value_109 = _Cell(value_108)
                                            _stmt_stack[-1].append(value_109)
                                            value_110 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_105, value_106, value_109)
                                        value_111 = local_t2p_l35881_d2ea2ead04_101
                                        value_112 = _storage._copy_722c8d56560652(value_111, False)
                                        _stmt_stack[-1].append(value_112)
                                        value_113 = value_112
                                    value_114 = _Cell(value_113)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _roots.keep(_Vector([value_96, value_100, value_114], 3))
                                    local_t2p_l35882_1e88c90211_115 = _roots.bind(_Cell(value_115))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_117 = _roots.keep(local_t2p_l35882_1e88c90211_115)
                                value_118 = value_117
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_87, value_90, value_93, value_119)
                            _stmt_stack[-1].append(value_120)
                            value_121 = value_120
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_122 = local_t2p_l35877_3ce3371bf0_11
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        with _roots.heap.scope_context:
                            try:
                                value_128 = _Vector([], 0)
                                local_t2p_l35883_e6fa94b901_128 = _roots.bind(_Cell(value_128))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_130 = _roots.keep(local_t2p_l35883_e6fa94b901_128)
                            value_131 = value_130
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell("mount")
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(True)
                        _stmt_stack[-1].append(value_134)
                        value_135 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_125, value_127, value_132, value_133, value_134)
                        _stmt_stack[-1].append(value_135)
                    except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_136)
                return value_136
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_preload_apps_desktop_src_linux_capti_5cd014caff(state) -> None:
    "Generated function: fn_t2p_preload_apps_desktop_src_linux_capti_5cd014caff"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_linux_capti_2bf7f13b7e = False
def fn_t2p_preload_apps_desktop_src_linux_capti_2bf7f13b7e(state):
    "Generated function: fn_t2p_preload_apps_desktop_src_linux_capti_2bf7f13b7e"
    global _linked_fn_t2p_preload_apps_desktop_src_linux_capti_2bf7f13b7e, unit_17fdcceac925, unit_b2f1f57ec04d
    if not _linked_fn_t2p_preload_apps_desktop_src_linux_capti_2bf7f13b7e:
        from harness._translated.units.apps.desktop.src import locale_5a72da9f25 as unit_17fdcceac925
        from harness._translated.units.apps.desktop.src import ipc_2e321a78e9 as unit_b2f1f57ec04d
        _linked_fn_t2p_preload_apps_desktop_src_linux_capti_2bf7f13b7e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global_t2p_preload_apps_desktop_src_ipc_ts_t2p__91217b59de.get()
                value_2 = _Cell(value_1)
                value_3 = state.global_t2p_preload_apps_desktop_src_locale_ts_t_35955e93d9.get()
                value_4 = _Cell(value_3)
                value_5 = _Vector([value_2, value_4], 2)
                local_t2p_l35884_1c38a8f255_5 = _roots.bind(_Cell(value_5))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = local_t2p_l35884_1c38a8f255_5
                _roots.operands[0].append(value_7)
                return value_7
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_linux_capti_20bfc119de = False
def fn_t2p_preload_apps_desktop_src_linux_capti_20bfc119de(state) -> None:
    "Generated function: fn_t2p_preload_apps_desktop_src_linux_capti_20bfc119de"
    global _linked_fn_t2p_preload_apps_desktop_src_linux_capti_20bfc119de, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_t2p_preload_apps_desktop_src_linux_capti_20bfc119de:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_preload_apps_desktop_src_linux_capti_20bfc119de = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_preload_apps_desktop_src_linux_capti_67aa0de582.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_2)
            except (_Return, _Thrown) as _stmt_error:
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
                value_4 = state.global_t2p_preload_apps_desktop_src_linux_capti_67aa0de582.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_5)
            except (_Return, _Thrown) as _stmt_error:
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
                value_7 = state.global_t2p_preload_apps_desktop_src_linux_capti_67aa0de582.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_8)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_preload_apps_desktop_src_linux_capti_064d00c9dd = False
def fn_t2p_preload_apps_desktop_src_linux_capti_064d00c9dd(state):
    "Generated function: fn_t2p_preload_apps_desktop_src_linux_capti_064d00c9dd"
    global _linked_fn_t2p_preload_apps_desktop_src_linux_capti_064d00c9dd, unit_5f1acd6a945c
    if not _linked_fn_t2p_preload_apps_desktop_src_linux_capti_064d00c9dd:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_t2p_preload_apps_desktop_src_linux_capti_064d00c9dd = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("installLinuxCaption")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global_t2p_preload_apps_desktop_src_linux_capti_67aa0de582.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("installLinuxCaption_373")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn_t2p_preload_apps_desktop_src_linux_capti_0c4e50d79c(state)
                    def clone():
                        return value_5()
                    return _Function(fn_t2p_preload_apps_desktop_src_linux_capti_0c4e50d79c, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_linux_capti_0c4e50d79c), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _roots.keep(_Vector([value_9], 1))
                local_t2p_l35885_8bb77d4b2b_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l35885_8bb77d4b2b_10
                _roots.operands[0].append(value_12)
                return value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_linux_capti_861e5cc5be = False
def fn_t2p_preload_apps_desktop_src_linux_capti_861e5cc5be(state):
    "Generated function: fn_t2p_preload_apps_desktop_src_linux_capti_861e5cc5be"
    global _linked_fn_t2p_preload_apps_desktop_src_linux_capti_861e5cc5be, unit_5f1acd6a945c
    if not _linked_fn_t2p_preload_apps_desktop_src_linux_capti_861e5cc5be:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_t2p_preload_apps_desktop_src_linux_capti_861e5cc5be = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("DESKTOP_IPC")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("./ipc.ts")
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_t2p_preload_apps_desktop_src_linux_capti_7046e7423f(state)
                    def clone():
                        return value_3()
                    return _Function(fn_t2p_preload_apps_desktop_src_linux_capti_7046e7423f, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_linux_capti_7046e7423f), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_1, value_2, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("resolveDesktopLocale")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("./locale.ts")
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke():
                        return fn_t2p_preload_apps_desktop_src_linux_capti_d3eabc8168(state)
                    def clone():
                        return value_10()
                    return _Function(fn_t2p_preload_apps_desktop_src_linux_capti_d3eabc8168, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_linux_capti_d3eabc8168), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_8, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _roots.keep(_Vector([value_7, value_14], 2))
                local_t2p_l35886_603fa61d62_15 = _roots.bind(_Cell(value_15))
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l35886_603fa61d62_15
                _roots.operands[0].append(value_17)
                return value_17
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_linux_capti_7046e7423f = False
def fn_t2p_preload_apps_desktop_src_linux_capti_7046e7423f(state):
    "Generated function: fn_t2p_preload_apps_desktop_src_linux_capti_7046e7423f"
    global _linked_fn_t2p_preload_apps_desktop_src_linux_capti_7046e7423f, unit_b2f1f57ec04d
    if not _linked_fn_t2p_preload_apps_desktop_src_linux_capti_7046e7423f:
        from harness._translated.units.apps.desktop.src import ipc_2e321a78e9 as unit_b2f1f57ec04d
        _linked_fn_t2p_preload_apps_desktop_src_linux_capti_7046e7423f = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_preload_apps_desktop_src_ipc_ts_t2p__91217b59de.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_preload_apps_desktop_src_linux_capti_d3eabc8168 = False
def fn_t2p_preload_apps_desktop_src_linux_capti_d3eabc8168(state):
    "Generated function: fn_t2p_preload_apps_desktop_src_linux_capti_d3eabc8168"
    global _linked_fn_t2p_preload_apps_desktop_src_linux_capti_d3eabc8168, unit_17fdcceac925
    if not _linked_fn_t2p_preload_apps_desktop_src_linux_capti_d3eabc8168:
        from harness._translated.units.apps.desktop.src import locale_5a72da9f25 as unit_17fdcceac925
        _linked_fn_t2p_preload_apps_desktop_src_linux_capti_d3eabc8168 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_preload_apps_desktop_src_locale_ts_t_35955e93d9.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_preload_apps_desktop_src_linux_capti_79c4fd6d84 = False
def fn_t2p_preload_apps_desktop_src_linux_capti_79c4fd6d84(state, local_t2p_l35887_699097c8c8_0, local_t2p_l35888_8a9d43026a_1, local_t2p_l35889_12de5f51f6_2, local_t2p_l35890_079a4cf00d_3):
    "Generated function: fn_t2p_preload_apps_desktop_src_linux_capti_79c4fd6d84"
    global _linked_fn_t2p_preload_apps_desktop_src_linux_capti_79c4fd6d84, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_preload_apps_desktop_src_linux_capti_79c4fd6d84:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_preload_apps_desktop_src_linux_capti_79c4fd6d84 = True
    with state._heap.frame(state, (local_t2p_l35887_699097c8c8_0, local_t2p_l35888_8a9d43026a_1, local_t2p_l35889_12de5f51f6_2, local_t2p_l35890_079a4cf00d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l35890_079a4cf00d_3.get()
                        value_6 = _storage._copy_722c8d56560652(value_5, False)
                        local_t2p_l35891_f213ca0044_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l35891_f213ca0044_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l35891_f213ca0044_6
                        value_9 = _storage._copy_722c8d56560652(value_8, False)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "preventDefault"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l35892_b1bdbb5b4e_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l35892_b1bdbb5b4e_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_16 = local_t2p_l35891_f213ca0044_6
                        value_17 = _storage._copy_722c8d56560652(value_16, False)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l35892_b1bdbb5b4e_14
                        value_20 = _storage._copy_722c8d56560652(value_19, False)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_18, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l35893_08716df018_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l35893_08716df018_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l35893_08716df018_22
                    value_25 = _storage._copy_722c8d56560652(value_24, False)
                    _stmt_stack[-1].append(value_25)
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l35891_f213ca0044_6
                    value_28 = _storage._copy_722c8d56560652(value_27, False)
                    _stmt_stack[-1].append(value_28)
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l35892_b1bdbb5b4e_14
                    value_31 = _storage._copy_722c8d56560652(value_30, False)
                    _stmt_stack[-1].append(value_31)
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    with _roots.heap.scope_context:
                        try:
                            value_33 = _Vector([], 0)
                            local_t2p_l35894_2fb0bfe68e_33 = _roots.bind(_Cell(value_33))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l35894_2fb0bfe68e_33)
                        value_36 = value_35
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_26, value_29, value_32, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = value_38
            except (_Return, _Thrown) as _stmt_error:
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
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_40)
                return value_40
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_linux_capti_7e86dc092d = False
def fn_t2p_preload_apps_desktop_src_linux_capti_7e86dc092d(state, local_t2p_l35895_f74593bdbd_0, local_t2p_l35896_31f3be6791_1, local_t2p_l35897_a5721e234f_2, local_t2p_l35898_6fe725ac2b_3):
    "Generated function: fn_t2p_preload_apps_desktop_src_linux_capti_7e86dc092d"
    global _linked_fn_t2p_preload_apps_desktop_src_linux_capti_7e86dc092d, unit_51fda80c043a
    if not _linked_fn_t2p_preload_apps_desktop_src_linux_capti_7e86dc092d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_preload_apps_desktop_src_linux_capti_7e86dc092d = True
    with state._heap.frame(state, (local_t2p_l35895_f74593bdbd_0, local_t2p_l35896_31f3be6791_1, local_t2p_l35897_a5721e234f_2, local_t2p_l35898_6fe725ac2b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l35898_6fe725ac2b_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l35895_f74593bdbd_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l35896_31f3be6791_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l35898_6fe725ac2b_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_t2p_preload_apps_desktop_src_linux_capti_79c4fd6d84(state, value_6, value_9, value_12, value_17)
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

_linked_fn_t2p_preload_apps_desktop_src_linux_capti_e1776a9eb6 = False
def fn_t2p_preload_apps_desktop_src_linux_capti_e1776a9eb6(state, local_t2p_l35899_c51568e760_0, local_t2p_l35900_7db3f46e71_1, local_t2p_l35901_9823c3f260_2, local_t2p_l35902_78519929f3_3, local_t2p_l35903_cb5f9f9956_4, local_t2p_l35904_fc3fe25ce8_5):
    "Generated function: fn_t2p_preload_apps_desktop_src_linux_capti_e1776a9eb6"
    global _linked_fn_t2p_preload_apps_desktop_src_linux_capti_e1776a9eb6, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_t2p_preload_apps_desktop_src_linux_capti_e1776a9eb6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_preload_apps_desktop_src_linux_capti_e1776a9eb6 = True
    with state._heap.frame(state, (local_t2p_l35899_c51568e760_0, local_t2p_l35900_7db3f46e71_1, local_t2p_l35901_9823c3f260_2, local_t2p_l35902_78519929f3_3, local_t2p_l35903_cb5f9f9956_4, local_t2p_l35904_fc3fe25ce8_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("control")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l35905_4a608dfdf5_9 = value_9
                _roots.scopes[-1].append(local_t2p_l35905_4a608dfdf5_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l35905_4a608dfdf5_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("document")
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(True)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsElectronNodeGlobalRe_5031b4339a(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l35906_0a3c564ec1_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l35906_0a3c564ec1_15)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_17 = local_t2p_l35906_0a3c564ec1_15
                        value_18 = _storage._copy_722c8d56560652(value_17, False)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = "createElement"
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_19, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l35907_cf15575096_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l35907_cf15575096_23)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_25 = local_t2p_l35906_0a3c564ec1_15
                        value_26 = _storage._copy_722c8d56560652(value_25, False)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l35907_cf15575096_23
                        value_29 = _storage._copy_722c8d56560652(value_28, False)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_27, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l35908_5cbbc5d1c3_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l35908_5cbbc5d1c3_31)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = local_t2p_l35908_5cbbc5d1c3_31
                    value_34 = _storage._copy_722c8d56560652(value_33, False)
                    _stmt_stack[-1].append(value_34)
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = local_t2p_l35906_0a3c564ec1_15
                    value_37 = _storage._copy_722c8d56560652(value_36, False)
                    _stmt_stack[-1].append(value_37)
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = local_t2p_l35907_cf15575096_23
                    value_40 = _storage._copy_722c8d56560652(value_39, False)
                    _stmt_stack[-1].append(value_40)
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    with _roots.heap.scope_context:
                        try:
                            value_42 = "button"
                            value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
                            value_44 = _Cell(value_43)
                            value_45 = _Vector([value_44], 1)
                            local_t2p_l35909_abc0fb068f_45 = _roots.bind(_Cell(value_45))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_47 = _roots.keep(local_t2p_l35909_abc0fb068f_45)
                        value_48 = value_47
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_35, value_38, value_41, value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = value_50
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_52)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_54 = local_t2p_l35905_4a608dfdf5_9
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55)
                        _stmt_stack[-1].append(value_56)
                        local_t2p_l35910_cd571c87cd_56 = value_56
                        _roots.scopes[-1].append(local_t2p_l35910_cd571c87cd_56)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_58 = "type"
                        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
                        local_t2p_l35911_0da4b09d0f_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l35911_0da4b09d0f_59)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_61 = "button"
                            value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
                            local_t2p_l35912_93cb94ff5f_62 = value_62
                            _roots.scopes[-1].append(local_t2p_l35912_93cb94ff5f_62)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_64 = local_t2p_l35910_cd571c87cd_56
                            value_65 = _storage._copy_722c8d56560652(value_64, False)
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = local_t2p_l35911_0da4b09d0f_59
                            value_68 = _storage._copy_722c8d56560652(value_67, False)
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = local_t2p_l35912_93cb94ff5f_62
                            value_71 = _storage._copy_722c8d56560652(value_70, False)
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell(True)
                            _stmt_stack[-1].append(value_73)
                            value_74 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_66, value_69, value_72, value_73)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_75 = local_t2p_l35912_93cb94ff5f_62
                        value_76 = _storage._copy_722c8d56560652(value_75, False)
                        _stmt_stack[-1].append(value_76)
                        value_77 = value_76
                    value_78 = _roots.keep(value_77)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_79 = local_t2p_l35905_4a608dfdf5_9
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_80)
                        _stmt_stack[-1].append(value_81)
                        local_t2p_l35913_35ff7452e1_81 = value_81
                        _roots.scopes[-1].append(local_t2p_l35913_35ff7452e1_81)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_83 = "textContent"
                        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
                        local_t2p_l35914_ed878b1e69_84 = value_84
                        _roots.scopes[-1].append(local_t2p_l35914_ed878b1e69_84)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_86 = local_t2p_l35903_cb5f9f9956_4.get()
                            value_87 = _storage._copy_722c8d56560652(value_86, False)
                            local_t2p_l35915_91185ee335_87 = value_87
                            _roots.scopes[-1].append(local_t2p_l35915_91185ee335_87)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_89 = local_t2p_l35913_35ff7452e1_81
                            value_90 = _storage._copy_722c8d56560652(value_89, False)
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = local_t2p_l35914_ed878b1e69_84
                            value_93 = _storage._copy_722c8d56560652(value_92, False)
                            _stmt_stack[-1].append(value_93)
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = local_t2p_l35915_91185ee335_87
                            value_96 = _storage._copy_722c8d56560652(value_95, False)
                            _stmt_stack[-1].append(value_96)
                            value_97 = _Cell(value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = _Cell(True)
                            _stmt_stack[-1].append(value_98)
                            value_99 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_91, value_94, value_97, value_98)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_100 = local_t2p_l35915_91185ee335_87
                        value_101 = _storage._copy_722c8d56560652(value_100, False)
                        _stmt_stack[-1].append(value_101)
                        value_102 = value_101
                    value_103 = _roots.keep(value_102)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_104 = local_t2p_l35905_4a608dfdf5_9
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_105)
                        _stmt_stack[-1].append(value_106)
                        local_t2p_l35916_5b8b77234a_106 = value_106
                        _roots.scopes[-1].append(local_t2p_l35916_5b8b77234a_106)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_108 = "onmousedown"
                        value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_108,))
                        local_t2p_l35917_1fffff2714_109 = value_109
                        _roots.scopes[-1].append(local_t2p_l35917_1fffff2714_109)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_111 = _Cell("")
                            _stmt_stack[-1].append(value_111)
                            value_112 = _Cell(1.0)
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell("")
                            _stmt_stack[-1].append(value_113)
                            value_114 = _Cell(False)
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell(True)
                            _stmt_stack[-1].append(value_115)
                            def value_116():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return fn_t2p_preload_apps_desktop_src_linux_capti_7e86dc092d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_116()
                                return _Function(fn_t2p_preload_apps_desktop_src_linux_capti_7e86dc092d, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_linux_capti_7e86dc092d), (state, ))
                            value_117 = _roots.keep(value_116())
                            value_118 = _Cell(value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_111, value_112, value_113, value_114, value_115, value_118)
                            _stmt_stack[-1].append(value_119)
                            local_t2p_l35918_1258042ec7_119 = value_119
                            _roots.scopes[-1].append(local_t2p_l35918_1258042ec7_119)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_121 = local_t2p_l35916_5b8b77234a_106
                            value_122 = _storage._copy_722c8d56560652(value_121, False)
                            _stmt_stack[-1].append(value_122)
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = local_t2p_l35917_1fffff2714_109
                            value_125 = _storage._copy_722c8d56560652(value_124, False)
                            _stmt_stack[-1].append(value_125)
                            value_126 = _Cell(value_125)
                            _stmt_stack[-1].append(value_126)
                            value_127 = local_t2p_l35918_1258042ec7_119
                            value_128 = _storage._copy_722c8d56560652(value_127, False)
                            _stmt_stack[-1].append(value_128)
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = _Cell(True)
                            _stmt_stack[-1].append(value_130)
                            value_131 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_123, value_126, value_129, value_130)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_132 = local_t2p_l35918_1258042ec7_119
                        value_133 = _storage._copy_722c8d56560652(value_132, False)
                        _stmt_stack[-1].append(value_133)
                        value_134 = value_133
                    value_135 = _roots.keep(value_134)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_136 = local_t2p_l35905_4a608dfdf5_9
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_137)
                        _stmt_stack[-1].append(value_138)
                        local_t2p_l35919_5a32dbf020_138 = value_138
                        _roots.scopes[-1].append(local_t2p_l35919_5a32dbf020_138)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_140 = "onclick"
                        value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_140,))
                        local_t2p_l35920_b6760541d7_141 = value_141
                        _roots.scopes[-1].append(local_t2p_l35920_b6760541d7_141)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_143 = local_t2p_l35904_fc3fe25ce8_5.get()
                            value_144 = _storage._copy_722c8d56560652(value_143, False)
                            local_t2p_l35921_cfac7fd050_144 = value_144
                            _roots.scopes[-1].append(local_t2p_l35921_cfac7fd050_144)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_146 = local_t2p_l35919_5a32dbf020_138
                            value_147 = _storage._copy_722c8d56560652(value_146, False)
                            _stmt_stack[-1].append(value_147)
                            value_148 = _Cell(value_147)
                            _stmt_stack[-1].append(value_148)
                            value_149 = local_t2p_l35920_b6760541d7_141
                            value_150 = _storage._copy_722c8d56560652(value_149, False)
                            _stmt_stack[-1].append(value_150)
                            value_151 = _Cell(value_150)
                            _stmt_stack[-1].append(value_151)
                            value_152 = local_t2p_l35921_cfac7fd050_144
                            value_153 = _storage._copy_722c8d56560652(value_152, False)
                            _stmt_stack[-1].append(value_153)
                            value_154 = _Cell(value_153)
                            _stmt_stack[-1].append(value_154)
                            value_155 = _Cell(True)
                            _stmt_stack[-1].append(value_155)
                            value_156 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_148, value_151, value_154, value_155)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_157 = local_t2p_l35921_cfac7fd050_144
                        value_158 = _storage._copy_722c8d56560652(value_157, False)
                        _stmt_stack[-1].append(value_158)
                        value_159 = value_158
                    value_160 = _roots.keep(value_159)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_161 = local_t2p_l35899_c51568e760_0.get()
                        _stmt_stack[-1].append(value_161)
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_162)
                        _stmt_stack[-1].append(value_163)
                        local_t2p_l35922_ff512aebee_163 = value_163
                        _roots.scopes[-1].append(local_t2p_l35922_ff512aebee_163)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_165 = local_t2p_l35922_ff512aebee_163
                        value_166 = _storage._copy_722c8d56560652(value_165, False)
                        _stmt_stack[-1].append(value_166)
                        value_167 = _Cell(value_166)
                        _stmt_stack[-1].append(value_167)
                        value_168 = "append"
                        value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_168,))
                        _stmt_stack[-1].append(value_169)
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_167, value_170)
                        _stmt_stack[-1].append(value_171)
                        local_t2p_l35923_15d6943160_171 = value_171
                        _roots.scopes[-1].append(local_t2p_l35923_15d6943160_171)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_173 = local_t2p_l35922_ff512aebee_163
                        value_174 = _storage._copy_722c8d56560652(value_173, False)
                        _stmt_stack[-1].append(value_174)
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        value_176 = local_t2p_l35923_15d6943160_171
                        value_177 = _storage._copy_722c8d56560652(value_176, False)
                        _stmt_stack[-1].append(value_177)
                        value_178 = _Cell(value_177)
                        _stmt_stack[-1].append(value_178)
                        value_179 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_175, value_178)
                        _stmt_stack[-1].append(value_179)
                        local_t2p_l35924_e53fb052d4_179 = value_179
                        _roots.scopes[-1].append(local_t2p_l35924_e53fb052d4_179)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_181 = local_t2p_l35924_e53fb052d4_179
                    value_182 = _storage._copy_722c8d56560652(value_181, False)
                    _stmt_stack[-1].append(value_182)
                    value_183 = _Cell(value_182)
                    _stmt_stack[-1].append(value_183)
                    value_184 = local_t2p_l35922_ff512aebee_163
                    value_185 = _storage._copy_722c8d56560652(value_184, False)
                    _stmt_stack[-1].append(value_185)
                    value_186 = _Cell(value_185)
                    _stmt_stack[-1].append(value_186)
                    value_187 = local_t2p_l35923_15d6943160_171
                    value_188 = _storage._copy_722c8d56560652(value_187, False)
                    _stmt_stack[-1].append(value_188)
                    value_189 = _Cell(value_188)
                    _stmt_stack[-1].append(value_189)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_190 = local_t2p_l35905_4a608dfdf5_9
                            value_191 = _Cell(value_190)
                            _stmt_stack[-1].append(value_191)
                            value_192 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_191)
                            _stmt_stack[-1].append(value_192)
                            value_193 = _Cell(value_192)
                            _stmt_stack[-1].append(value_193)
                            value_194 = _roots.keep(_Vector([value_193], 1))
                            local_t2p_l35925_408877dea8_194 = _roots.bind(_Cell(value_194))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_196 = _roots.keep(local_t2p_l35925_408877dea8_194)
                        value_197 = value_196
                    value_198 = _Cell(value_197)
                    _stmt_stack[-1].append(value_198)
                    value_199 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_183, value_186, value_189, value_198)
                    _stmt_stack[-1].append(value_199)
                    value_200 = value_199
            except (_Return, _Thrown) as _stmt_error:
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
                value_201 = local_t2p_l35905_4a608dfdf5_9
                value_202 = _Cell(value_201)
                _stmt_stack[-1].append(value_202)
                value_203 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_202)
                _stmt_stack[-1].append(value_203)
                _roots.operands[0].append(value_203)
                return value_203
            except (_Return, _Thrown) as _stmt_error:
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
                value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_204)
                return value_204
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_linux_capti_dd4063a8fa = False
def fn_t2p_preload_apps_desktop_src_linux_capti_dd4063a8fa(state, local_t2p_l35926_c56d3c6905_0, local_t2p_l35927_d7d6595fe3_1, local_t2p_l35928_25cad86a7a_2, local_t2p_l35929_52ae85170f_3, local_t2p_l35930_24fb470c50_4):
    "Generated function: fn_t2p_preload_apps_desktop_src_linux_capti_dd4063a8fa"
    global _linked_fn_t2p_preload_apps_desktop_src_linux_capti_dd4063a8fa, unit_51fda80c043a
    if not _linked_fn_t2p_preload_apps_desktop_src_linux_capti_dd4063a8fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_preload_apps_desktop_src_linux_capti_dd4063a8fa = True
    with state._heap.frame(state, (local_t2p_l35926_c56d3c6905_0, local_t2p_l35927_d7d6595fe3_1, local_t2p_l35928_25cad86a7a_2, local_t2p_l35929_52ae85170f_3, local_t2p_l35930_24fb470c50_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l35926_c56d3c6905_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l35930_24fb470c50_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l35927_d7d6595fe3_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l35928_25cad86a7a_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l35930_24fb470c50_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l35930_24fb470c50_4.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(1.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = fn_t2p_preload_apps_desktop_src_linux_capti_e1776a9eb6(state, value_7, value_9, value_12, value_15, value_20, value_25)
                _stmt_stack[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_preload_apps_desktop_src_linux_capti_8883560692 = False
def fn_t2p_preload_apps_desktop_src_linux_capti_8883560692(state, local_t2p_l35931_77799c626e_0, local_t2p_l35932_a531cceea5_1, local_t2p_l35933_ddad4df6be_2):
    "Generated function: fn_t2p_preload_apps_desktop_src_linux_capti_8883560692"
    global _linked_fn_t2p_preload_apps_desktop_src_linux_capti_8883560692, unit_41a0f735a912, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b2f1f57ec04d, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_preload_apps_desktop_src_linux_capti_8883560692:
        from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.desktop.src import ipc_2e321a78e9 as unit_b2f1f57ec04d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_preload_apps_desktop_src_linux_capti_8883560692 = True
    with state._heap.frame(state, (local_t2p_l35931_77799c626e_0, local_t2p_l35932_a531cceea5_1, local_t2p_l35933_ddad4df6be_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = _Cell("ipcRenderer")
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadBind_c0675cf8a3(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l35934_67f2492b6e_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l35934_67f2492b6e_5)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_7 = local_t2p_l35934_67f2492b6e_5
                        value_8 = _storage._copy_722c8d56560652(value_7, False)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "send"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l35935_93fde86385_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l35935_93fde86385_13)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_15 = local_t2p_l35934_67f2492b6e_5
                        value_16 = _storage._copy_722c8d56560652(value_15, False)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l35935_93fde86385_13
                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l35936_aa30e6428d_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l35936_aa30e6428d_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l35936_aa30e6428d_21
                    value_24 = _storage._copy_722c8d56560652(value_23, False)
                    _stmt_stack[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l35934_67f2492b6e_5
                    value_27 = _storage._copy_722c8d56560652(value_26, False)
                    _stmt_stack[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l35935_93fde86385_13
                    value_30 = _storage._copy_722c8d56560652(value_29, False)
                    _stmt_stack[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_32 = state.global_t2p_preload_apps_desktop_src_ipc_ts_t2p__91217b59de.get()
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell("DESKTOP_IPC")
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell("DESKTOP_IPC")
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_33, value_34, value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell("linuxCaption")
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = "minimize"
                            value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _roots.keep(_Vector([value_40, value_43], 2))
                            local_t2p_l35937_78b10e8549_44 = _roots.bind(_Cell(value_44))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_46 = _roots.keep(local_t2p_l35937_78b10e8549_44)
                        value_47 = value_46
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_25, value_28, value_31, value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = value_49
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_preload_apps_desktop_src_linux_capti_ae25c634db(state, local_t2p_l35938_9bdaecd9c9_0, local_t2p_l35939_9c21d80f48_1, local_t2p_l35940_cad440e2ab_2, local_t2p_l35941_b7395b3eef_3):
    "Generated function: fn_t2p_preload_apps_desktop_src_linux_capti_ae25c634db"
    with state._heap.frame(state, (local_t2p_l35938_9bdaecd9c9_0, local_t2p_l35939_9c21d80f48_1, local_t2p_l35940_cad440e2ab_2, local_t2p_l35941_b7395b3eef_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l35941_b7395b3eef_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l35938_9bdaecd9c9_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l35939_9c21d80f48_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_preload_apps_desktop_src_linux_capti_8883560692(state, value_6, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_preload_apps_desktop_src_linux_capti_16e18da135 = False
def fn_t2p_preload_apps_desktop_src_linux_capti_16e18da135(state, local_t2p_l35942_54afcec1ac_0, local_t2p_l35943_86a05a7b70_1, local_t2p_l35944_f08fe05c0d_2):
    "Generated function: fn_t2p_preload_apps_desktop_src_linux_capti_16e18da135"
    global _linked_fn_t2p_preload_apps_desktop_src_linux_capti_16e18da135, unit_41a0f735a912, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b2f1f57ec04d, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_preload_apps_desktop_src_linux_capti_16e18da135:
        from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.desktop.src import ipc_2e321a78e9 as unit_b2f1f57ec04d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_preload_apps_desktop_src_linux_capti_16e18da135 = True
    with state._heap.frame(state, (local_t2p_l35942_54afcec1ac_0, local_t2p_l35943_86a05a7b70_1, local_t2p_l35944_f08fe05c0d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = _Cell("ipcRenderer")
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadBind_c0675cf8a3(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l35945_0e2e5d8240_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l35945_0e2e5d8240_5)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_7 = local_t2p_l35945_0e2e5d8240_5
                        value_8 = _storage._copy_722c8d56560652(value_7, False)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "send"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l35946_219a0a49fa_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l35946_219a0a49fa_13)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_15 = local_t2p_l35945_0e2e5d8240_5
                        value_16 = _storage._copy_722c8d56560652(value_15, False)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l35946_219a0a49fa_13
                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l35947_4b2fa0cc97_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l35947_4b2fa0cc97_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l35947_4b2fa0cc97_21
                    value_24 = _storage._copy_722c8d56560652(value_23, False)
                    _stmt_stack[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l35945_0e2e5d8240_5
                    value_27 = _storage._copy_722c8d56560652(value_26, False)
                    _stmt_stack[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l35946_219a0a49fa_13
                    value_30 = _storage._copy_722c8d56560652(value_29, False)
                    _stmt_stack[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_32 = state.global_t2p_preload_apps_desktop_src_ipc_ts_t2p__91217b59de.get()
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell("DESKTOP_IPC")
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell("DESKTOP_IPC")
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_33, value_34, value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell("linuxCaption")
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = "maximize"
                            value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _roots.keep(_Vector([value_40, value_43], 2))
                            local_t2p_l35948_9e38607083_44 = _roots.bind(_Cell(value_44))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_46 = _roots.keep(local_t2p_l35948_9e38607083_44)
                        value_47 = value_46
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_25, value_28, value_31, value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = value_49
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_preload_apps_desktop_src_linux_capti_b11cbf6992(state, local_t2p_l35949_67436c9e95_0, local_t2p_l35950_3e2aca3c10_1, local_t2p_l35951_2c7d51b21a_2, local_t2p_l35952_cb2c8d0ded_3):
    "Generated function: fn_t2p_preload_apps_desktop_src_linux_capti_b11cbf6992"
    with state._heap.frame(state, (local_t2p_l35949_67436c9e95_0, local_t2p_l35950_3e2aca3c10_1, local_t2p_l35951_2c7d51b21a_2, local_t2p_l35952_cb2c8d0ded_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l35952_cb2c8d0ded_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l35949_67436c9e95_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l35950_3e2aca3c10_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_preload_apps_desktop_src_linux_capti_16e18da135(state, value_6, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_preload_apps_desktop_src_linux_capti_8d31ffa0cb = False
def fn_t2p_preload_apps_desktop_src_linux_capti_8d31ffa0cb(state, local_t2p_l35953_631bab39ea_0, local_t2p_l35954_ce266e2d25_1, local_t2p_l35955_525b0eb892_2):
    "Generated function: fn_t2p_preload_apps_desktop_src_linux_capti_8d31ffa0cb"
    global _linked_fn_t2p_preload_apps_desktop_src_linux_capti_8d31ffa0cb, unit_41a0f735a912, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b2f1f57ec04d, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_preload_apps_desktop_src_linux_capti_8d31ffa0cb:
        from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.desktop.src import ipc_2e321a78e9 as unit_b2f1f57ec04d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_preload_apps_desktop_src_linux_capti_8d31ffa0cb = True
    with state._heap.frame(state, (local_t2p_l35953_631bab39ea_0, local_t2p_l35954_ce266e2d25_1, local_t2p_l35955_525b0eb892_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = _Cell("ipcRenderer")
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadBind_c0675cf8a3(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l35956_78a3b8fd25_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l35956_78a3b8fd25_5)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_7 = local_t2p_l35956_78a3b8fd25_5
                        value_8 = _storage._copy_722c8d56560652(value_7, False)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "send"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l35957_45e93e491d_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l35957_45e93e491d_13)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_15 = local_t2p_l35956_78a3b8fd25_5
                        value_16 = _storage._copy_722c8d56560652(value_15, False)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l35957_45e93e491d_13
                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l35958_86376f63f3_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l35958_86376f63f3_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l35958_86376f63f3_21
                    value_24 = _storage._copy_722c8d56560652(value_23, False)
                    _stmt_stack[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l35956_78a3b8fd25_5
                    value_27 = _storage._copy_722c8d56560652(value_26, False)
                    _stmt_stack[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l35957_45e93e491d_13
                    value_30 = _storage._copy_722c8d56560652(value_29, False)
                    _stmt_stack[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_32 = state.global_t2p_preload_apps_desktop_src_ipc_ts_t2p__91217b59de.get()
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell("DESKTOP_IPC")
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell("DESKTOP_IPC")
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_33, value_34, value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell("linuxCaption")
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = "dismiss"
                            value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _roots.keep(_Vector([value_40, value_43], 2))
                            local_t2p_l35959_37f451fb53_44 = _roots.bind(_Cell(value_44))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_46 = _roots.keep(local_t2p_l35959_37f451fb53_44)
                        value_47 = value_46
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_25, value_28, value_31, value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = value_49
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_preload_apps_desktop_src_linux_capti_43cc9bb111(state, local_t2p_l35960_5acf0b352b_0, local_t2p_l35961_c150f574f1_1, local_t2p_l35962_42e3ad9caa_2, local_t2p_l35963_fd946e5217_3):
    "Generated function: fn_t2p_preload_apps_desktop_src_linux_capti_43cc9bb111"
    with state._heap.frame(state, (local_t2p_l35960_5acf0b352b_0, local_t2p_l35961_c150f574f1_1, local_t2p_l35962_42e3ad9caa_2, local_t2p_l35963_fd946e5217_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l35963_fd946e5217_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l35960_5acf0b352b_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l35961_c150f574f1_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn_t2p_preload_apps_desktop_src_linux_capti_8d31ffa0cb(state, value_6, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_preload_apps_desktop_src_linux_capti_4def448cff = False
def fn_t2p_preload_apps_desktop_src_linux_capti_4def448cff(state, local_t2p_l35964_4b96e1a6ed_0, local_t2p_l35965_49246a99d4_1, local_t2p_l35966_798957e919_2, local_t2p_l35967_c084ed4785_3, local_t2p_l35968_e150796d1a_4, local_t2p_l35969_957ab4ae79_5, local_t2p_l35970_dcc64c7c9b_6, local_t2p_l35971_ef012fa556_7, local_t2p_l35972_289855d336_8):
    "Generated function: fn_t2p_preload_apps_desktop_src_linux_capti_4def448cff"
    global _linked_fn_t2p_preload_apps_desktop_src_linux_capti_4def448cff, unit_17fdcceac925, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_t2p_preload_apps_desktop_src_linux_capti_4def448cff:
        from harness._translated.units.apps.desktop.src import locale_5a72da9f25 as unit_17fdcceac925
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_preload_apps_desktop_src_linux_capti_4def448cff = True
    with state._heap.frame(state, (local_t2p_l35964_4b96e1a6ed_0, local_t2p_l35965_49246a99d4_1, local_t2p_l35966_798957e919_2, local_t2p_l35967_c084ed4785_3, local_t2p_l35968_e150796d1a_4, local_t2p_l35969_957ab4ae79_5, local_t2p_l35970_dcc64c7c9b_6, local_t2p_l35971_ef012fa556_7, local_t2p_l35972_289855d336_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = _Cell("messages")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l35973_d2ac0aadb6_12 = value_12
                _roots.scopes[-1].append(local_t2p_l35973_d2ac0aadb6_12)
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = state.global_t2p_preload_apps_desktop_src_locale_ts_t_35955e93d9.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("resolveDesktopLocale")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("resolveDesktopLocale")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_15, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_22 = local_t2p_l35964_4b96e1a6ed_0.get()
                                value_23 = _storage._copy_722c8d56560652(value_22, False)
                                local_t2p_l35974_3ad8cf9bf7_23 = value_23
                                _roots.scopes[-1].append(local_t2p_l35974_3ad8cf9bf7_23)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_25 = local_t2p_l35974_3ad8cf9bf7_23
                            value_26 = _storage._read_tag_722c8d56560652(value_25, _roots.operands[-1])
                            value_27 = value_26 == 0
                            value_28 = value_27
                            if not value_27:
                                value_29 = local_t2p_l35974_3ad8cf9bf7_23
                                value_30 = _storage._read_tag_722c8d56560652(value_29, _roots.operands[-1])
                                value_31 = value_30 == 1
                                value_28 = value_31
                            if value_28:
                                value_33 = local_t2p_l35965_49246a99d4_1.get()
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell("lang")
                                _stmt_stack[-1].append(value_37)
                                value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, value_37)
                                _stmt_stack[-1].append(value_38)
                                value_32 = value_38
                            else:
                                value_39 = local_t2p_l35974_3ad8cf9bf7_23
                                value_40 = _storage._copy_722c8d56560652(value_39, False)
                                _stmt_stack[-1].append(value_40)
                                value_32 = value_40
                            value_41 = _roots.keep(value_32)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _roots.keep(_Vector([value_42], 1))
                        local_t2p_l35975_8120356061_43 = _roots.bind(_Cell(value_43))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_45 = _roots.keep(local_t2p_l35975_8120356061_43)
                    value_46 = value_45
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("resolveDesktopLocale")
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(True)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_19, value_21, value_47, value_48, value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_51)
                _stmt_stack[-1].append(value_52)
                local_t2p_l35976_b6b18922ce_52 = value_52
                _roots.scopes[-1].append(local_t2p_l35976_b6b18922ce_52)
            except (_Return, _Thrown) as _stmt_error:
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
                value_54 = local_t2p_l35973_d2ac0aadb6_12
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l35976_b6b18922ce_52
                value_57 = _storage._copy_722c8d56560652(value_56, False)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell("messages")
                _stmt_stack[-1].append(value_59)
                value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_58, value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_55, value_61)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_63 = local_t2p_l35967_c084ed4785_3.get()
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_64)
                        _stmt_stack[-1].append(value_65)
                        local_t2p_l35977_a32b5f2d5a_65 = value_65
                        _roots.scopes[-1].append(local_t2p_l35977_a32b5f2d5a_65)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_67 = "title"
                        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
                        local_t2p_l35978_1ecb07b945_68 = value_68
                        _roots.scopes[-1].append(local_t2p_l35978_1ecb07b945_68)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_70 = local_t2p_l35973_d2ac0aadb6_12
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell("minimizeWindow")
                            _stmt_stack[-1].append(value_74)
                            value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_73, value_74)
                            _stmt_stack[-1].append(value_75)
                            local_t2p_l35979_a37e5e5deb_75 = value_75
                            _roots.scopes[-1].append(local_t2p_l35979_a37e5e5deb_75)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_77 = local_t2p_l35977_a32b5f2d5a_65
                            value_78 = _storage._copy_722c8d56560652(value_77, False)
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = local_t2p_l35978_1ecb07b945_68
                            value_81 = _storage._copy_722c8d56560652(value_80, False)
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = local_t2p_l35979_a37e5e5deb_75
                            value_84 = _storage._copy_722c8d56560652(value_83, False)
                            _stmt_stack[-1].append(value_84)
                            value_85 = _Cell(value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = _Cell(True)
                            _stmt_stack[-1].append(value_86)
                            value_87 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_79, value_82, value_85, value_86)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_88 = local_t2p_l35979_a37e5e5deb_75
                        value_89 = _storage._copy_722c8d56560652(value_88, False)
                        _stmt_stack[-1].append(value_89)
                        value_90 = value_89
                    value_91 = _roots.keep(value_90)
            except (_Return, _Thrown) as _stmt_error:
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
                value_92 = local_t2p_l35968_e150796d1a_4.get()
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_95)
                if value_96:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_97 = local_t2p_l35968_e150796d1a_4.get()
                                _stmt_stack[-1].append(value_97)
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_98)
                                _stmt_stack[-1].append(value_99)
                                local_t2p_l35980_1360972939_99 = value_99
                                _roots.scopes[-1].append(local_t2p_l35980_1360972939_99)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_101 = "title"
                                value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_101,))
                                local_t2p_l35981_edc58403f3_102 = value_102
                                _roots.scopes[-1].append(local_t2p_l35981_edc58403f3_102)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_104 = local_t2p_l35973_d2ac0aadb6_12
                                    value_105 = _Cell(value_104)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = _Cell(value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell("toggleMaximize")
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_107, value_108)
                                    _stmt_stack[-1].append(value_109)
                                    local_t2p_l35982_73abff4854_109 = value_109
                                    _roots.scopes[-1].append(local_t2p_l35982_73abff4854_109)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_111 = local_t2p_l35980_1360972939_99
                                    value_112 = _storage._copy_722c8d56560652(value_111, False)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = _Cell(value_112)
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = local_t2p_l35981_edc58403f3_102
                                    value_115 = _storage._copy_722c8d56560652(value_114, False)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = _Cell(value_115)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = local_t2p_l35982_73abff4854_109
                                    value_118 = _storage._copy_722c8d56560652(value_117, False)
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = _Cell(value_118)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(True)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_113, value_116, value_119, value_120)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_122 = local_t2p_l35982_73abff4854_109
                                value_123 = _storage._copy_722c8d56560652(value_122, False)
                                _stmt_stack[-1].append(value_123)
                                value_124 = value_123
                            value_125 = _roots.keep(value_124)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_126 = local_t2p_l35969_957ab4ae79_5.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_127)
                        _stmt_stack[-1].append(value_128)
                        local_t2p_l35983_163b1abce5_128 = value_128
                        _roots.scopes[-1].append(local_t2p_l35983_163b1abce5_128)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_130 = "title"
                        value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_130,))
                        local_t2p_l35984_641eb78f10_131 = value_131
                        _roots.scopes[-1].append(local_t2p_l35984_641eb78f10_131)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_133 = local_t2p_l35973_d2ac0aadb6_12
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = _Cell(value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = _Cell("closeWindow")
                            _stmt_stack[-1].append(value_137)
                            value_138 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_136, value_137)
                            _stmt_stack[-1].append(value_138)
                            local_t2p_l35985_db6924dca0_138 = value_138
                            _roots.scopes[-1].append(local_t2p_l35985_db6924dca0_138)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_140 = local_t2p_l35983_163b1abce5_128
                            value_141 = _storage._copy_722c8d56560652(value_140, False)
                            _stmt_stack[-1].append(value_141)
                            value_142 = _Cell(value_141)
                            _stmt_stack[-1].append(value_142)
                            value_143 = local_t2p_l35984_641eb78f10_131
                            value_144 = _storage._copy_722c8d56560652(value_143, False)
                            _stmt_stack[-1].append(value_144)
                            value_145 = _Cell(value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = local_t2p_l35985_db6924dca0_138
                            value_147 = _storage._copy_722c8d56560652(value_146, False)
                            _stmt_stack[-1].append(value_147)
                            value_148 = _Cell(value_147)
                            _stmt_stack[-1].append(value_148)
                            value_149 = _Cell(True)
                            _stmt_stack[-1].append(value_149)
                            value_150 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_142, value_145, value_148, value_149)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_151 = local_t2p_l35985_db6924dca0_138
                        value_152 = _storage._copy_722c8d56560652(value_151, False)
                        _stmt_stack[-1].append(value_152)
                        value_153 = value_152
                    value_154 = _roots.keep(value_153)
            except (_Return, _Thrown) as _stmt_error:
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
                                value_155 = local_t2p_l35966_798957e919_2.get()
                                _stmt_stack[-1].append(value_155)
                                value_156 = _Cell(value_155)
                                _stmt_stack[-1].append(value_156)
                                value_157 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_156)
                                _stmt_stack[-1].append(value_157)
                                local_t2p_l35986_05aad28cba_157 = value_157
                                _roots.scopes[-1].append(local_t2p_l35986_05aad28cba_157)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_159 = local_t2p_l35986_05aad28cba_157
                                value_160 = _storage._copy_722c8d56560652(value_159, False)
                                _stmt_stack[-1].append(value_160)
                                value_161 = _Cell(value_160)
                                _stmt_stack[-1].append(value_161)
                                value_162 = "querySelectorAll"
                                value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_162,))
                                _stmt_stack[-1].append(value_163)
                                value_164 = _Cell(value_163)
                                _stmt_stack[-1].append(value_164)
                                value_165 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_161, value_164)
                                _stmt_stack[-1].append(value_165)
                                local_t2p_l35987_92c2cf1e2f_165 = value_165
                                _roots.scopes[-1].append(local_t2p_l35987_92c2cf1e2f_165)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_167 = local_t2p_l35986_05aad28cba_157
                                value_168 = _storage._copy_722c8d56560652(value_167, False)
                                _stmt_stack[-1].append(value_168)
                                value_169 = _Cell(value_168)
                                _stmt_stack[-1].append(value_169)
                                value_170 = local_t2p_l35987_92c2cf1e2f_165
                                value_171 = _storage._copy_722c8d56560652(value_170, False)
                                _stmt_stack[-1].append(value_171)
                                value_172 = _Cell(value_171)
                                _stmt_stack[-1].append(value_172)
                                value_173 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_169, value_172)
                                _stmt_stack[-1].append(value_173)
                                local_t2p_l35988_984c63f700_173 = value_173
                                _roots.scopes[-1].append(local_t2p_l35988_984c63f700_173)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_175 = local_t2p_l35988_984c63f700_173
                            value_176 = _storage._copy_722c8d56560652(value_175, False)
                            _stmt_stack[-1].append(value_176)
                            value_177 = _Cell(value_176)
                            _stmt_stack[-1].append(value_177)
                            value_178 = local_t2p_l35986_05aad28cba_157
                            value_179 = _storage._copy_722c8d56560652(value_178, False)
                            _stmt_stack[-1].append(value_179)
                            value_180 = _Cell(value_179)
                            _stmt_stack[-1].append(value_180)
                            value_181 = local_t2p_l35987_92c2cf1e2f_165
                            value_182 = _storage._copy_722c8d56560652(value_181, False)
                            _stmt_stack[-1].append(value_182)
                            value_183 = _Cell(value_182)
                            _stmt_stack[-1].append(value_183)
                            with _roots.heap.scope_context:
                                try:
                                    value_184 = "button"
                                    value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_184,))
                                    value_186 = _Cell(value_185)
                                    value_187 = _Vector([value_186], 1)
                                    local_t2p_l35989_7c2418c902_187 = _roots.bind(_Cell(value_187))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_189 = _roots.keep(local_t2p_l35989_7c2418c902_187)
                                value_190 = value_189
                            value_191 = _Cell(value_190)
                            _stmt_stack[-1].append(value_191)
                            value_192 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_177, value_180, value_183, value_191)
                            _stmt_stack[-1].append(value_192)
                            value_193 = value_192
                        value_194 = _Cell(value_193)
                        _stmt_stack[-1].append(value_194)
                        value_195 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_194)
                        _stmt_stack[-1].append(value_195)
                        local_t2p_l35990_e8eff9e81f_195 = _roots.bind(_Cell(value_195))
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_197 = local_t2p_l35990_e8eff9e81f_195.get()
                        _stmt_stack[-1].append(value_197)
                        value_198 = _storage._copy_722c8d56560652(value_197, False)
                        _stmt_stack[-1].append(value_198)
                        value_199 = _Cell(value_198)
                        _stmt_stack[-1].append(value_199)
                        value_200 = _Cell(0.0)
                        _stmt_stack[-1].append(value_200)
                        value_201 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_199, value_200)
                        local_t2p_l35991_720916108f_201 = value_201
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_203 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_205 = local_t2p_l35991_720916108f_201
                                            value_206 = value_205 >= 0.0
                                            value_207 = value_206
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_207:
                                            break
                                        try:
                                            def value_208():
                                                nonlocal local_t2p_l35991_720916108f_201
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_209 = local_t2p_l35990_e8eff9e81f_195.get()
                                                        _stmt_stack[-1].append(value_209)
                                                        value_210 = _storage._copy_722c8d56560652(value_209, False)
                                                        _stmt_stack[-1].append(value_210)
                                                        value_211 = _Cell(value_210)
                                                        _stmt_stack[-1].append(value_211)
                                                        value_212 = local_t2p_l35991_720916108f_201
                                                        value_213 = _Cell(value_212)
                                                        _stmt_stack[-1].append(value_213)
                                                        value_214 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_211, value_213)
                                                        _stmt_stack[-1].append(value_214)
                                                        local_t2p_l35992_eab40f3803_214 = value_214
                                                        _roots.scopes[-1].append(local_t2p_l35992_eab40f3803_214)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_216 = local_t2p_l35992_eab40f3803_214
                                                                value_217 = _storage._copy_722c8d56560652(value_216, False)
                                                                local_t2p_l35993_eb7af0f8f8_217 = value_217
                                                                _roots.scopes[-1].append(local_t2p_l35993_eb7af0f8f8_217)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_219 = local_t2p_l35993_eb7af0f8f8_217
                                                                value_220 = _storage._copy_722c8d56560652(value_219, False)
                                                                _stmt_stack[-1].append(value_220)
                                                                value_221 = _Cell(value_220)
                                                                _stmt_stack[-1].append(value_221)
                                                                value_222 = "setAttribute"
                                                                value_223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_222,))
                                                                _stmt_stack[-1].append(value_223)
                                                                value_224 = _Cell(value_223)
                                                                _stmt_stack[-1].append(value_224)
                                                                value_225 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_221, value_224)
                                                                _stmt_stack[-1].append(value_225)
                                                                local_t2p_l35994_7ab555b374_225 = value_225
                                                                _roots.scopes[-1].append(local_t2p_l35994_7ab555b374_225)
                                                            with _roots.heap.statement_context:
                                                                value_227 = local_t2p_l35993_eb7af0f8f8_217
                                                                value_228 = _storage._copy_722c8d56560652(value_227, False)
                                                                _stmt_stack[-1].append(value_228)
                                                                value_229 = _Cell(value_228)
                                                                _stmt_stack[-1].append(value_229)
                                                                value_230 = local_t2p_l35994_7ab555b374_225
                                                                value_231 = _storage._copy_722c8d56560652(value_230, False)
                                                                _stmt_stack[-1].append(value_231)
                                                                value_232 = _Cell(value_231)
                                                                _stmt_stack[-1].append(value_232)
                                                                value_233 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_229, value_232)
                                                                _stmt_stack[-1].append(value_233)
                                                                local_t2p_l35995_a6d3946c74_233 = value_233
                                                                _roots.scopes[-1].append(local_t2p_l35995_a6d3946c74_233)
                                                            value_235 = local_t2p_l35995_a6d3946c74_233
                                                            value_236 = _storage._copy_722c8d56560652(value_235, False)
                                                            _stmt_stack[-1].append(value_236)
                                                            value_237 = _Cell(value_236)
                                                            _stmt_stack[-1].append(value_237)
                                                            value_238 = local_t2p_l35993_eb7af0f8f8_217
                                                            value_239 = _storage._copy_722c8d56560652(value_238, False)
                                                            _stmt_stack[-1].append(value_239)
                                                            value_240 = _Cell(value_239)
                                                            _stmt_stack[-1].append(value_240)
                                                            value_241 = local_t2p_l35994_7ab555b374_225
                                                            value_242 = _storage._copy_722c8d56560652(value_241, False)
                                                            _stmt_stack[-1].append(value_242)
                                                            value_243 = _Cell(value_242)
                                                            _stmt_stack[-1].append(value_243)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_244 = "aria-label"
                                                                    value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_244,))
                                                                    _stmt_stack[-1].append(value_245)
                                                                    value_246 = _Cell(value_245)
                                                                    _stmt_stack[-1].append(value_246)
                                                                    value_247 = local_t2p_l35992_eab40f3803_214
                                                                    value_248 = _storage._copy_722c8d56560652(value_247, False)
                                                                    _stmt_stack[-1].append(value_248)
                                                                    value_249 = _Cell(value_248)
                                                                    _stmt_stack[-1].append(value_249)
                                                                    value_250 = _Cell("title")
                                                                    _stmt_stack[-1].append(value_250)
                                                                    value_251 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_249, value_250)
                                                                    _stmt_stack[-1].append(value_251)
                                                                    value_252 = _Cell(value_251)
                                                                    _stmt_stack[-1].append(value_252)
                                                                    value_253 = _roots.keep(_Vector([value_246, value_252], 2))
                                                                    local_t2p_l35996_61f9a5a4fe_253 = _roots.bind(_Cell(value_253))
                                                                value_255 = _roots.keep(local_t2p_l35996_61f9a5a4fe_253)
                                                                value_256 = value_255
                                                            value_257 = _Cell(value_256)
                                                            _stmt_stack[-1].append(value_257)
                                                            value_258 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_237, value_240, value_243, value_257)
                                                            _stmt_stack[-1].append(value_258)
                                                            value_259 = value_258
                                            value_208()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_260():
                                                nonlocal local_t2p_l35991_720916108f_201
                                                _stmt_stack.append([])
                                                try:
                                                    value_261 = local_t2p_l35990_e8eff9e81f_195.get()
                                                    _stmt_stack[-1].append(value_261)
                                                    value_262 = _storage._copy_722c8d56560652(value_261, False)
                                                    _stmt_stack[-1].append(value_262)
                                                    value_263 = _Cell(value_262)
                                                    _stmt_stack[-1].append(value_263)
                                                    value_264 = local_t2p_l35991_720916108f_201
                                                    value_265 = value_264 + 1.0
                                                    value_266 = _Cell(value_265)
                                                    _stmt_stack[-1].append(value_266)
                                                    value_267 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_263, value_266)
                                                    local_t2p_l35991_720916108f_201 = value_267
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_260()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_204:
                                if value_204.type_key == "_exception_722c8d56560652":
                                    with _roots.heap.scope_context:
                                        local_t2p_l35997_0df9de13a9_267 = _roots.bind(_Cell(value_204.value))
                                        with _roots.heap.statement_context:
                                            value_269 = None
                                            try:
                                                try:
                                                    def value_271():
                                                        nonlocal local_t2p_l35991_720916108f_201
                                                        with _roots.heap.statement_context:
                                                            value_272 = local_t2p_l35990_e8eff9e81f_195.get()
                                                            _stmt_stack[-1].append(value_272)
                                                            value_273 = _storage._copy_722c8d56560652(value_272, False)
                                                            _stmt_stack[-1].append(value_273)
                                                            value_274 = _Cell(value_273)
                                                            _stmt_stack[-1].append(value_274)
                                                            value_275 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_274)
                                                    value_271()
                                                except _Thrown as value_270:
                                                    if value_270.type_key == "_exception_722c8d56560652":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l35998_355317b03c_275 = _roots.bind(_Cell(value_270.value))
                                                    else:
                                                        raise
                                            except BaseException as value_270:
                                                value_269 = value_270
                                            if not isinstance(value_269, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_269):
                                                        pass
                                                except BaseException as value_270:
                                                    value_269 = value_270
                                            if value_269 is not None:
                                                raise value_269
                                        _stmt_stack.append([])
                                        try:
                                            value_277 = local_t2p_l35997_0df9de13a9_267.get()
                                            _stmt_stack[-1].append(value_277)
                                            value_278 = _storage._copy_722c8d56560652(value_277, False)
                                            _stmt_stack[-1].append(value_278)
                                            raise _Thrown("_exception_722c8d56560652", value_278, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_204:
                            value_203 = value_204
                        if not isinstance(value_203, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_203):
                                    _stmt_stack.append([])
                                    try:
                                        value_279 = local_t2p_l35990_e8eff9e81f_195.get()
                                        _stmt_stack[-1].append(value_279)
                                        value_280 = _storage._copy_722c8d56560652(value_279, False)
                                        _stmt_stack[-1].append(value_280)
                                        value_281 = _Cell(value_280)
                                        _stmt_stack[-1].append(value_281)
                                        value_282 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_281)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_204:
                                value_203 = value_204
                        if value_203 is not None:
                            raise value_203
            _stmt_stack.append([])
            try:
                value_283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_283)
                raise _Return(value_283)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_t2p_preload_apps_desktop_src_linux_capti_ef1ed71758(state, local_t2p_l35999_72669ef400_0, local_t2p_l36000_25f1488ea3_1, local_t2p_l36001_6082a4ebb8_2, local_t2p_l36002_1f2647cc1f_3, local_t2p_l36003_405bdb0617_4, local_t2p_l36004_e064234f37_5, local_t2p_l36005_0f5fc3bf73_6, local_t2p_l36006_f9267c5ecf_7, local_t2p_l36007_c9ef6222fe_8, local_t2p_l36008_babf36d044_9):
    "Generated function: fn_t2p_preload_apps_desktop_src_linux_capti_ef1ed71758"
    with state._heap.frame(state, (local_t2p_l35999_72669ef400_0, local_t2p_l36000_25f1488ea3_1, local_t2p_l36001_6082a4ebb8_2, local_t2p_l36002_1f2647cc1f_3, local_t2p_l36003_405bdb0617_4, local_t2p_l36004_e064234f37_5, local_t2p_l36005_0f5fc3bf73_6, local_t2p_l36006_f9267c5ecf_7, local_t2p_l36007_c9ef6222fe_8, local_t2p_l36008_babf36d044_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l35999_72669ef400_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l36000_25f1488ea3_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l36001_6082a4ebb8_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l36002_1f2647cc1f_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l36003_405bdb0617_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l36004_e064234f37_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l36008_babf36d044_9.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l36005_0f5fc3bf73_6.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _storage._copy_722c8d56560652(value_26, False)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l36006_f9267c5ecf_7.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _storage._copy_722c8d56560652(value_29, False)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = fn_t2p_preload_apps_desktop_src_linux_capti_4def448cff(state, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_28, value_31)
                _stmt_stack[-1].append(value_32)
                _roots.operands[0].append(value_32)
                return value_32
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_preload_apps_desktop_src_linux_capti_a0e10260f9 = False
def fn_t2p_preload_apps_desktop_src_linux_capti_a0e10260f9(state, local_t2p_l36009_03e7ac5df4_0, local_t2p_l36010_9d9e1435cd_1, local_t2p_l36011_1a0e4c1b0e_2, local_t2p_l36012_274373d24d_3, local_t2p_l36013_de42747d96_4, local_t2p_l36014_820b54521e_5):
    "Generated function: fn_t2p_preload_apps_desktop_src_linux_capti_a0e10260f9"
    global _linked_fn_t2p_preload_apps_desktop_src_linux_capti_a0e10260f9, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_preload_apps_desktop_src_linux_capti_a0e10260f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_preload_apps_desktop_src_linux_capti_a0e10260f9 = True
    with state._heap.frame(state, (local_t2p_l36009_03e7ac5df4_0, local_t2p_l36010_9d9e1435cd_1, local_t2p_l36011_1a0e4c1b0e_2, local_t2p_l36012_274373d24d_3, local_t2p_l36013_de42747d96_4, local_t2p_l36014_820b54521e_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l36009_03e7ac5df4_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l36015_8270f692ed_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l36015_8270f692ed_9)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_11 = local_t2p_l36015_8270f692ed_9
                        value_12 = _storage._copy_722c8d56560652(value_11, False)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "toggleAttribute"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l36016_19a2fe42e5_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l36016_19a2fe42e5_17)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_19 = local_t2p_l36015_8270f692ed_9
                        value_20 = _storage._copy_722c8d56560652(value_19, False)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l36016_19a2fe42e5_17
                        value_23 = _storage._copy_722c8d56560652(value_22, False)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_21, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l36017_1ff61f56c8_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l36017_1ff61f56c8_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = local_t2p_l36017_1ff61f56c8_25
                    value_28 = _storage._copy_722c8d56560652(value_27, False)
                    _stmt_stack[-1].append(value_28)
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l36015_8270f692ed_9
                    value_31 = _storage._copy_722c8d56560652(value_30, False)
                    _stmt_stack[-1].append(value_31)
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l36016_19a2fe42e5_17
                    value_34 = _storage._copy_722c8d56560652(value_33, False)
                    _stmt_stack[-1].append(value_34)
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    with _roots.heap.scope_context:
                        try:
                            value_36 = "data-maximized"
                            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                            value_38 = _Cell(value_37)
                            value_39 = local_t2p_l36014_820b54521e_5.get()
                            value_40 = _storage._copy_722c8d56560652(value_39, False)
                            value_41 = _Cell(value_40)
                            value_42 = _Vector([value_38, value_41], 2)
                            local_t2p_l36018_446f10913e_42 = _roots.bind(_Cell(value_42))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_44 = _roots.keep(local_t2p_l36018_446f10913e_42)
                        value_45 = value_44
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_29, value_32, value_35, value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = value_47
            except (_Return, _Thrown) as _stmt_error:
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
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_49)
                return value_49
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_linux_capti_5cc5c4bfdd = False
def fn_t2p_preload_apps_desktop_src_linux_capti_5cc5c4bfdd(state, local_t2p_l36019_659ac3feb9_0, local_t2p_l36020_2c6bc01c88_1, local_t2p_l36021_d79142cd9b_2, local_t2p_l36022_694935c0b6_3, local_t2p_l36023_454d21d0c0_4):
    "Generated function: fn_t2p_preload_apps_desktop_src_linux_capti_5cc5c4bfdd"
    global _linked_fn_t2p_preload_apps_desktop_src_linux_capti_5cc5c4bfdd, unit_51fda80c043a
    if not _linked_fn_t2p_preload_apps_desktop_src_linux_capti_5cc5c4bfdd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_preload_apps_desktop_src_linux_capti_5cc5c4bfdd = True
    with state._heap.frame(state, (local_t2p_l36019_659ac3feb9_0, local_t2p_l36020_2c6bc01c88_1, local_t2p_l36021_d79142cd9b_2, local_t2p_l36022_694935c0b6_3, local_t2p_l36023_454d21d0c0_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l36019_659ac3feb9_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l36023_454d21d0c0_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l36020_2c6bc01c88_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l36021_d79142cd9b_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l36023_454d21d0c0_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l36023_454d21d0c0_4.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(1.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = fn_t2p_preload_apps_desktop_src_linux_capti_a0e10260f9(state, value_7, value_9, value_12, value_15, value_20, value_25)
                _stmt_stack[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_preload_apps_desktop_src_linux_capti_9a59386ac5 = False
def fn_t2p_preload_apps_desktop_src_linux_capti_9a59386ac5(state, local_t2p_l36024_915fc6680b_0, local_t2p_l36025_45c0d2b983_1, local_t2p_l36026_97424aad1c_2, local_t2p_l36027_38b45e50d5_3, local_t2p_l36028_f601236309_4, local_t2p_l36029_180b9dd599_5, local_t2p_l36030_692a414327_6):
    "Generated function: fn_t2p_preload_apps_desktop_src_linux_capti_9a59386ac5"
    global _linked_fn_t2p_preload_apps_desktop_src_linux_capti_9a59386ac5, unit_41a0f735a912, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b2f1f57ec04d, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_preload_apps_desktop_src_linux_capti_9a59386ac5:
        from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.desktop.src import ipc_2e321a78e9 as unit_b2f1f57ec04d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_preload_apps_desktop_src_linux_capti_9a59386ac5 = True
    with state._heap.frame(state, (local_t2p_l36024_915fc6680b_0, local_t2p_l36025_45c0d2b983_1, local_t2p_l36026_97424aad1c_2, local_t2p_l36027_38b45e50d5_3, local_t2p_l36028_f601236309_4, local_t2p_l36029_180b9dd599_5, local_t2p_l36030_692a414327_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l36024_915fc6680b_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_11)
                if value_12:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_13 = _Cell("ipcRenderer")
                                _stmt_stack[-1].append(value_13)
                                value_14 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadBind_c0675cf8a3(state, value_13)
                                _stmt_stack[-1].append(value_14)
                                local_t2p_l36031_f985aa7e05_14 = value_14
                                _roots.scopes[-1].append(local_t2p_l36031_f985aa7e05_14)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_16 = local_t2p_l36031_f985aa7e05_14
                                value_17 = _storage._copy_722c8d56560652(value_16, False)
                                _stmt_stack[-1].append(value_17)
                                value_18 = _Cell(value_17)
                                _stmt_stack[-1].append(value_18)
                                value_19 = "off"
                                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_18, value_21)
                                _stmt_stack[-1].append(value_22)
                                local_t2p_l36032_78aacc5bf2_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l36032_78aacc5bf2_22)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_24 = local_t2p_l36031_f985aa7e05_14
                                value_25 = _storage._copy_722c8d56560652(value_24, False)
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l36032_78aacc5bf2_22
                                value_28 = _storage._copy_722c8d56560652(value_27, False)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_26, value_29)
                                _stmt_stack[-1].append(value_30)
                                local_t2p_l36033_81f429e4bb_30 = value_30
                                _roots.scopes[-1].append(local_t2p_l36033_81f429e4bb_30)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_32 = local_t2p_l36033_81f429e4bb_30
                            value_33 = _storage._copy_722c8d56560652(value_32, False)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l36031_f985aa7e05_14
                            value_36 = _storage._copy_722c8d56560652(value_35, False)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = local_t2p_l36032_78aacc5bf2_22
                            value_39 = _storage._copy_722c8d56560652(value_38, False)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_41 = state.global_t2p_preload_apps_desktop_src_ipc_ts_t2p__91217b59de.get()
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell("DESKTOP_IPC")
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell("DESKTOP_IPC")
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_42, value_43, value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell("linuxMaximized")
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = local_t2p_l36027_38b45e50d5_3.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _roots.keep(_Vector([value_49, value_53], 2))
                                    local_t2p_l36034_ac68cd39a1_54 = _roots.bind(_Cell(value_54))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_56 = _roots.keep(local_t2p_l36034_ac68cd39a1_54)
                                value_57 = value_56
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_34, value_37, value_40, value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = value_59
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_61 = local_t2p_l36026_97424aad1c_2.get()
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_62)
                        _stmt_stack[-1].append(value_63)
                        local_t2p_l36035_3b4f387cdd_63 = value_63
                        _roots.scopes[-1].append(local_t2p_l36035_3b4f387cdd_63)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_65 = local_t2p_l36035_3b4f387cdd_63
                        value_66 = _storage._copy_722c8d56560652(value_65, False)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = "disconnect"
                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_67, value_70)
                        _stmt_stack[-1].append(value_71)
                        local_t2p_l36036_0bf58202f9_71 = value_71
                        _roots.scopes[-1].append(local_t2p_l36036_0bf58202f9_71)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_73 = local_t2p_l36035_3b4f387cdd_63
                        value_74 = _storage._copy_722c8d56560652(value_73, False)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = local_t2p_l36036_0bf58202f9_71
                        value_77 = _storage._copy_722c8d56560652(value_76, False)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_75, value_78)
                        _stmt_stack[-1].append(value_79)
                        local_t2p_l36037_891dc67df1_79 = value_79
                        _roots.scopes[-1].append(local_t2p_l36037_891dc67df1_79)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_81 = local_t2p_l36037_891dc67df1_79
                    value_82 = _storage._copy_722c8d56560652(value_81, False)
                    _stmt_stack[-1].append(value_82)
                    value_83 = _Cell(value_82)
                    _stmt_stack[-1].append(value_83)
                    value_84 = local_t2p_l36035_3b4f387cdd_63
                    value_85 = _storage._copy_722c8d56560652(value_84, False)
                    _stmt_stack[-1].append(value_85)
                    value_86 = _Cell(value_85)
                    _stmt_stack[-1].append(value_86)
                    value_87 = local_t2p_l36036_0bf58202f9_71
                    value_88 = _storage._copy_722c8d56560652(value_87, False)
                    _stmt_stack[-1].append(value_88)
                    value_89 = _Cell(value_88)
                    _stmt_stack[-1].append(value_89)
                    with _roots.heap.scope_context:
                        try:
                            value_90 = _Vector([], 0)
                            local_t2p_l36038_8fb9cf36f6_90 = _roots.bind(_Cell(value_90))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_92 = _roots.keep(local_t2p_l36038_8fb9cf36f6_90)
                        value_93 = value_92
                    value_94 = _Cell(value_93)
                    _stmt_stack[-1].append(value_94)
                    value_95 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_83, value_86, value_89, value_94)
                    _stmt_stack[-1].append(value_95)
                    value_96 = value_95
            except (_Return, _Thrown) as _stmt_error:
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
                        value_97 = local_t2p_l36025_45c0d2b983_1.get()
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_98)
                        _stmt_stack[-1].append(value_99)
                        local_t2p_l36039_06ace7cb8b_99 = value_99
                        _roots.scopes[-1].append(local_t2p_l36039_06ace7cb8b_99)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_101 = local_t2p_l36039_06ace7cb8b_99
                        value_102 = _storage._copy_722c8d56560652(value_101, False)
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = "remove"
                        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_103, value_106)
                        _stmt_stack[-1].append(value_107)
                        local_t2p_l36040_11ca53237c_107 = value_107
                        _roots.scopes[-1].append(local_t2p_l36040_11ca53237c_107)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_109 = local_t2p_l36039_06ace7cb8b_99
                        value_110 = _storage._copy_722c8d56560652(value_109, False)
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l36040_11ca53237c_107
                        value_113 = _storage._copy_722c8d56560652(value_112, False)
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_111, value_114)
                        _stmt_stack[-1].append(value_115)
                        local_t2p_l36041_22e1e7355a_115 = value_115
                        _roots.scopes[-1].append(local_t2p_l36041_22e1e7355a_115)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_117 = local_t2p_l36041_22e1e7355a_115
                    value_118 = _storage._copy_722c8d56560652(value_117, False)
                    _stmt_stack[-1].append(value_118)
                    value_119 = _Cell(value_118)
                    _stmt_stack[-1].append(value_119)
                    value_120 = local_t2p_l36039_06ace7cb8b_99
                    value_121 = _storage._copy_722c8d56560652(value_120, False)
                    _stmt_stack[-1].append(value_121)
                    value_122 = _Cell(value_121)
                    _stmt_stack[-1].append(value_122)
                    value_123 = local_t2p_l36040_11ca53237c_107
                    value_124 = _storage._copy_722c8d56560652(value_123, False)
                    _stmt_stack[-1].append(value_124)
                    value_125 = _Cell(value_124)
                    _stmt_stack[-1].append(value_125)
                    with _roots.heap.scope_context:
                        try:
                            value_126 = _Vector([], 0)
                            local_t2p_l36042_5400f51aad_126 = _roots.bind(_Cell(value_126))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_128 = _roots.keep(local_t2p_l36042_5400f51aad_126)
                        value_129 = value_128
                    value_130 = _Cell(value_129)
                    _stmt_stack[-1].append(value_130)
                    value_131 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_119, value_122, value_125, value_130)
                    _stmt_stack[-1].append(value_131)
                    value_132 = value_131
            except (_Return, _Thrown) as _stmt_error:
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
                value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_133)
                return value_133
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_preload_apps_desktop_src_linux_capti_9b56f524c9(state, local_t2p_l36043_5d3b8e92f6_0, local_t2p_l36044_e20763cdc1_1, local_t2p_l36045_5c353ebdb7_2, local_t2p_l36046_a317ddba76_3, local_t2p_l36047_3027d9faf3_4, local_t2p_l36048_a46c430c30_5, local_t2p_l36049_e5fe67f7ed_6, local_t2p_l36050_4e9cb1dd95_7):
    "Generated function: fn_t2p_preload_apps_desktop_src_linux_capti_9b56f524c9"
    with state._heap.frame(state, (local_t2p_l36043_5d3b8e92f6_0, local_t2p_l36044_e20763cdc1_1, local_t2p_l36045_5c353ebdb7_2, local_t2p_l36046_a317ddba76_3, local_t2p_l36047_3027d9faf3_4, local_t2p_l36048_a46c430c30_5, local_t2p_l36049_e5fe67f7ed_6, local_t2p_l36050_4e9cb1dd95_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l36043_5d3b8e92f6_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l36044_e20763cdc1_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l36045_5c353ebdb7_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l36046_a317ddba76_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l36050_4e9cb1dd95_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l36047_3027d9faf3_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l36048_a46c430c30_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._copy_722c8d56560652(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = fn_t2p_preload_apps_desktop_src_linux_capti_9a59386ac5(state, value_10, value_12, value_14, value_16, value_18, value_21, value_24)
                _stmt_stack[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_preload_apps_desktop_src_linux_capti_4dd89beea7 = False
def fn_t2p_preload_apps_desktop_src_linux_capti_4dd89beea7(state, local_t2p_l36051_4b9155ba59_0, local_t2p_l36052_c4997738a8_1, local_t2p_l36053_3624d61577_2, local_t2p_l36054_66b06ef284_3, local_t2p_l36055_4f8d8e9da4_4):
    "Generated function: fn_t2p_preload_apps_desktop_src_linux_capti_4dd89beea7"
    global _linked_fn_t2p_preload_apps_desktop_src_linux_capti_4dd89beea7, unit_232313f05355, unit_41a0f735a912, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b2f1f57ec04d, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_t2p_preload_apps_desktop_src_linux_capti_4dd89beea7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.desktop.src import ipc_2e321a78e9 as unit_b2f1f57ec04d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_preload_apps_desktop_src_linux_capti_4dd89beea7 = True
    with state._heap.frame(state, (local_t2p_l36051_4b9155ba59_0, local_t2p_l36052_c4997738a8_1, local_t2p_l36053_3624d61577_2, local_t2p_l36054_66b06ef284_3, local_t2p_l36055_4f8d8e9da4_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("root")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l36056_fb61d0a869_8 = value_8
                _roots.scopes[-1].append(local_t2p_l36056_fb61d0a869_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = _Cell("host")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l36057_36e8584db8_12 = value_12
                _roots.scopes[-1].append(local_t2p_l36057_36e8584db8_12)
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = _Cell("shadow")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l36058_5cf6598ec2_16 = value_16
                _roots.scopes[-1].append(local_t2p_l36058_5cf6598ec2_16)
            except (_Return, _Thrown) as _stmt_error:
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
                value_18 = _Cell("sheet")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(False)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l36059_5f5753323a_20 = value_20
                _roots.scopes[-1].append(local_t2p_l36059_5f5753323a_20)
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = _Cell("button")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l36060_8a5c809f7b_24 = value_24
                _roots.scopes[-1].append(local_t2p_l36060_8a5c809f7b_24)
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = _Cell("minimize")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(False)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                local_t2p_l36061_c1c74df2bb_28 = value_28
                _roots.scopes[-1].append(local_t2p_l36061_c1c74df2bb_28)
            except (_Return, _Thrown) as _stmt_error:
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
                value_30 = _Cell("maximize")
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(False)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                local_t2p_l36062_4c0189ef72_32 = value_32
                _roots.scopes[-1].append(local_t2p_l36062_4c0189ef72_32)
            except (_Return, _Thrown) as _stmt_error:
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
                value_34 = _Cell("close")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(False)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                local_t2p_l36063_0bff8a2fba_36 = value_36
                _roots.scopes[-1].append(local_t2p_l36063_0bff8a2fba_36)
            except (_Return, _Thrown) as _stmt_error:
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
                value_38 = _Cell("label")
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(False)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                local_t2p_l36064_afb3498501_40 = value_40
                _roots.scopes[-1].append(local_t2p_l36064_afb3498501_40)
            except (_Return, _Thrown) as _stmt_error:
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
                value_42 = _Cell("observer")
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(False)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_42, value_43)
                _stmt_stack[-1].append(value_44)
                local_t2p_l36065_73df6812cc_44 = value_44
                _roots.scopes[-1].append(local_t2p_l36065_73df6812cc_44)
            except (_Return, _Thrown) as _stmt_error:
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
                value_46 = _Cell("onMaximized")
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(False)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_46, value_47)
                _stmt_stack[-1].append(value_48)
                local_t2p_l36066_a247dfd344_48 = value_48
                _roots.scopes[-1].append(local_t2p_l36066_a247dfd344_48)
            except (_Return, _Thrown) as _stmt_error:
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
                value_50 = local_t2p_l36056_fb61d0a869_8
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell("document")
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(True)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsElectronNodeGlobalRe_5031b4339a(state, value_52, value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell("documentElement")
                _stmt_stack[-1].append(value_56)
                value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_55, value_56)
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
                value_60 = local_t2p_l36057_36e8584db8_12
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_62 = _Cell("document")
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(True)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsElectronNodeGlobalRe_5031b4339a(state, value_62, value_63)
                        _stmt_stack[-1].append(value_64)
                        local_t2p_l36067_8b3bc9019f_64 = value_64
                        _roots.scopes[-1].append(local_t2p_l36067_8b3bc9019f_64)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_66 = local_t2p_l36067_8b3bc9019f_64
                        value_67 = _storage._copy_722c8d56560652(value_66, False)
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = "createElement"
                        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_68, value_71)
                        _stmt_stack[-1].append(value_72)
                        local_t2p_l36068_28747dae0b_72 = value_72
                        _roots.scopes[-1].append(local_t2p_l36068_28747dae0b_72)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_74 = local_t2p_l36067_8b3bc9019f_64
                        value_75 = _storage._copy_722c8d56560652(value_74, False)
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = local_t2p_l36068_28747dae0b_72
                        value_78 = _storage._copy_722c8d56560652(value_77, False)
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_76, value_79)
                        _stmt_stack[-1].append(value_80)
                        local_t2p_l36069_301aa9c13b_80 = value_80
                        _roots.scopes[-1].append(local_t2p_l36069_301aa9c13b_80)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_82 = local_t2p_l36069_301aa9c13b_80
                    value_83 = _storage._copy_722c8d56560652(value_82, False)
                    _stmt_stack[-1].append(value_83)
                    value_84 = _Cell(value_83)
                    _stmt_stack[-1].append(value_84)
                    value_85 = local_t2p_l36067_8b3bc9019f_64
                    value_86 = _storage._copy_722c8d56560652(value_85, False)
                    _stmt_stack[-1].append(value_86)
                    value_87 = _Cell(value_86)
                    _stmt_stack[-1].append(value_87)
                    value_88 = local_t2p_l36068_28747dae0b_72
                    value_89 = _storage._copy_722c8d56560652(value_88, False)
                    _stmt_stack[-1].append(value_89)
                    value_90 = _Cell(value_89)
                    _stmt_stack[-1].append(value_90)
                    with _roots.heap.scope_context:
                        try:
                            value_91 = "div"
                            value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_91,))
                            value_93 = _Cell(value_92)
                            value_94 = _Vector([value_93], 1)
                            local_t2p_l36070_2450fa51a4_94 = _roots.bind(_Cell(value_94))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_96 = _roots.keep(local_t2p_l36070_2450fa51a4_94)
                        value_97 = value_96
                    value_98 = _Cell(value_97)
                    _stmt_stack[-1].append(value_98)
                    value_99 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_84, value_87, value_90, value_98)
                    _stmt_stack[-1].append(value_99)
                    value_100 = value_99
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_61, value_101)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_103 = local_t2p_l36057_36e8584db8_12
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell("dataset")
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_106, value_107)
                        _stmt_stack[-1].append(value_108)
                        local_t2p_l36071_b52ee06a9c_108 = value_108
                        _roots.scopes[-1].append(local_t2p_l36071_b52ee06a9c_108)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_110 = "windowControls"
                        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_110,))
                        local_t2p_l36072_3ec2472840_111 = value_111
                        _roots.scopes[-1].append(local_t2p_l36072_3ec2472840_111)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_113 = ""
                            value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_113,))
                            local_t2p_l36073_eda63726ac_114 = value_114
                            _roots.scopes[-1].append(local_t2p_l36073_eda63726ac_114)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_116 = local_t2p_l36071_b52ee06a9c_108
                            value_117 = _storage._copy_722c8d56560652(value_116, False)
                            _stmt_stack[-1].append(value_117)
                            value_118 = _Cell(value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = local_t2p_l36072_3ec2472840_111
                            value_120 = _storage._copy_722c8d56560652(value_119, False)
                            _stmt_stack[-1].append(value_120)
                            value_121 = _Cell(value_120)
                            _stmt_stack[-1].append(value_121)
                            value_122 = local_t2p_l36073_eda63726ac_114
                            value_123 = _storage._copy_722c8d56560652(value_122, False)
                            _stmt_stack[-1].append(value_123)
                            value_124 = _Cell(value_123)
                            _stmt_stack[-1].append(value_124)
                            value_125 = _Cell(True)
                            _stmt_stack[-1].append(value_125)
                            value_126 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_118, value_121, value_124, value_125)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_127 = local_t2p_l36073_eda63726ac_114
                        value_128 = _storage._copy_722c8d56560652(value_127, False)
                        _stmt_stack[-1].append(value_128)
                        value_129 = value_128
                    value_130 = _roots.keep(value_129)
            except (_Return, _Thrown) as _stmt_error:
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
                value_131 = local_t2p_l36058_5cf6598ec2_16
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_133 = local_t2p_l36057_36e8584db8_12
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_134)
                        _stmt_stack[-1].append(value_135)
                        local_t2p_l36074_e29cb3378c_135 = value_135
                        _roots.scopes[-1].append(local_t2p_l36074_e29cb3378c_135)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_137 = local_t2p_l36074_e29cb3378c_135
                        value_138 = _storage._copy_722c8d56560652(value_137, False)
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = "attachShadow"
                        value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_140,))
                        _stmt_stack[-1].append(value_141)
                        value_142 = _Cell(value_141)
                        _stmt_stack[-1].append(value_142)
                        value_143 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_139, value_142)
                        _stmt_stack[-1].append(value_143)
                        local_t2p_l36075_07eb40af28_143 = value_143
                        _roots.scopes[-1].append(local_t2p_l36075_07eb40af28_143)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_145 = local_t2p_l36074_e29cb3378c_135
                        value_146 = _storage._copy_722c8d56560652(value_145, False)
                        _stmt_stack[-1].append(value_146)
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = local_t2p_l36075_07eb40af28_143
                        value_149 = _storage._copy_722c8d56560652(value_148, False)
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_147, value_150)
                        _stmt_stack[-1].append(value_151)
                        local_t2p_l36076_0d4ebd495b_151 = value_151
                        _roots.scopes[-1].append(local_t2p_l36076_0d4ebd495b_151)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_153 = local_t2p_l36076_0d4ebd495b_151
                    value_154 = _storage._copy_722c8d56560652(value_153, False)
                    _stmt_stack[-1].append(value_154)
                    value_155 = _Cell(value_154)
                    _stmt_stack[-1].append(value_155)
                    value_156 = local_t2p_l36074_e29cb3378c_135
                    value_157 = _storage._copy_722c8d56560652(value_156, False)
                    _stmt_stack[-1].append(value_157)
                    value_158 = _Cell(value_157)
                    _stmt_stack[-1].append(value_158)
                    value_159 = local_t2p_l36075_07eb40af28_143
                    value_160 = _storage._copy_722c8d56560652(value_159, False)
                    _stmt_stack[-1].append(value_160)
                    value_161 = _Cell(value_160)
                    _stmt_stack[-1].append(value_161)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_162 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                    _stmt_stack[-1].append(value_162)
                                    local_t2p_l36077_b76a4d2654_162 = value_162
                                    _roots.scopes[-1].append(local_t2p_l36077_b76a4d2654_162)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_164 = local_t2p_l36077_b76a4d2654_162
                                    value_165 = _storage._copy_722c8d56560652(value_164, False)
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = _Cell(value_165)
                                    _stmt_stack[-1].append(value_166)
                                    value_167 = _Cell("mode")
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = "open"
                                    value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_168,))
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = _Cell(value_169)
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_166, value_167, value_170)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_172 = local_t2p_l36077_b76a4d2654_162
                                value_173 = _storage._copy_722c8d56560652(value_172, False)
                                _stmt_stack[-1].append(value_173)
                                value_174 = value_173
                            value_175 = _Cell(value_174)
                            _stmt_stack[-1].append(value_175)
                            value_176 = _roots.keep(_Vector([value_175], 1))
                            local_t2p_l36078_7945d54355_176 = _roots.bind(_Cell(value_176))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_178 = _roots.keep(local_t2p_l36078_7945d54355_176)
                        value_179 = value_178
                    value_180 = _Cell(value_179)
                    _stmt_stack[-1].append(value_180)
                    value_181 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_155, value_158, value_161, value_180)
                    _stmt_stack[-1].append(value_181)
                    value_182 = value_181
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_132, value_183)
            except (_Return, _Thrown) as _stmt_error:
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
                value_185 = local_t2p_l36059_5f5753323a_20
                value_186 = _Cell(value_185)
                _stmt_stack[-1].append(value_186)
                value_187 = _Cell("CSSStyleSheet")
                _stmt_stack[-1].append(value_187)
                value_188 = _Cell(True)
                _stmt_stack[-1].append(value_188)
                value_189 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsElectronNodeGlobalRe_5031b4339a(state, value_187, value_188)
                _stmt_stack[-1].append(value_189)
                value_190 = _Cell(value_189)
                _stmt_stack[-1].append(value_190)
                with _roots.heap.scope_context:
                    try:
                        value_191 = _Vector([], 0)
                        local_t2p_l36079_370067d2b4_191 = _roots.bind(_Cell(value_191))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_193 = _roots.keep(local_t2p_l36079_370067d2b4_191)
                    value_194 = value_193
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_190, value_195)
                _stmt_stack[-1].append(value_196)
                value_197 = _Cell(value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_186, value_197)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_199 = local_t2p_l36059_5f5753323a_20
                        value_200 = _Cell(value_199)
                        _stmt_stack[-1].append(value_200)
                        value_201 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_200)
                        _stmt_stack[-1].append(value_201)
                        local_t2p_l36080_993b575558_201 = value_201
                        _roots.scopes[-1].append(local_t2p_l36080_993b575558_201)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_203 = local_t2p_l36080_993b575558_201
                        value_204 = _storage._copy_722c8d56560652(value_203, False)
                        _stmt_stack[-1].append(value_204)
                        value_205 = _Cell(value_204)
                        _stmt_stack[-1].append(value_205)
                        value_206 = "replaceSync"
                        value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_206,))
                        _stmt_stack[-1].append(value_207)
                        value_208 = _Cell(value_207)
                        _stmt_stack[-1].append(value_208)
                        value_209 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_205, value_208)
                        _stmt_stack[-1].append(value_209)
                        local_t2p_l36081_9627edbd8f_209 = value_209
                        _roots.scopes[-1].append(local_t2p_l36081_9627edbd8f_209)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_211 = local_t2p_l36080_993b575558_201
                        value_212 = _storage._copy_722c8d56560652(value_211, False)
                        _stmt_stack[-1].append(value_212)
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = local_t2p_l36081_9627edbd8f_209
                        value_215 = _storage._copy_722c8d56560652(value_214, False)
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell(value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_213, value_216)
                        _stmt_stack[-1].append(value_217)
                        local_t2p_l36082_d82cc7c673_217 = value_217
                        _roots.scopes[-1].append(local_t2p_l36082_d82cc7c673_217)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_219 = local_t2p_l36082_d82cc7c673_217
                    value_220 = _storage._copy_722c8d56560652(value_219, False)
                    _stmt_stack[-1].append(value_220)
                    value_221 = _Cell(value_220)
                    _stmt_stack[-1].append(value_221)
                    value_222 = local_t2p_l36080_993b575558_201
                    value_223 = _storage._copy_722c8d56560652(value_222, False)
                    _stmt_stack[-1].append(value_223)
                    value_224 = _Cell(value_223)
                    _stmt_stack[-1].append(value_224)
                    value_225 = local_t2p_l36081_9627edbd8f_209
                    value_226 = _storage._copy_722c8d56560652(value_225, False)
                    _stmt_stack[-1].append(value_226)
                    value_227 = _Cell(value_226)
                    _stmt_stack[-1].append(value_227)
                    with _roots.heap.scope_context:
                        try:
                            value_228 = "\n      :host { position: fixed; top: 0; right: 0; z-index: 1100; display: flex;\n        height: var(--dsh-windows-titlebar-height, 40px); }\n      :host-context(html[data-fullscreen]) { display: none; }\n      :host-context(body[data-ds-dark-theme])::after {\n        content: ''; position: fixed; inset: 0; pointer-events: none;\n        border-radius: 8px;\n        box-shadow: inset 0 0 0 1px rgb(255 255 255 / 7%);\n      }\n      :host([data-maximized])::after { display: none; }\n      button { -webkit-app-region: no-drag; border: 0; background: transparent; color: var(--dsw-alias-label-primary);\n        font: 16px system-ui; width: 44px; padding: 0; }\n      button:hover { background: var(--dsw-alias-interactive-bg-hover, var(--dsw-alias-border-l2)); }\n      button:last-child:hover { color: white; background: #c42b1c; }\n    "
                            value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_228,))
                            value_230 = _Cell(value_229)
                            value_231 = _Vector([value_230], 1)
                            local_t2p_l36083_b1e5bc428e_231 = _roots.bind(_Cell(value_231))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_233 = _roots.keep(local_t2p_l36083_b1e5bc428e_231)
                        value_234 = value_233
                    value_235 = _Cell(value_234)
                    _stmt_stack[-1].append(value_235)
                    value_236 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_221, value_224, value_227, value_235)
                    _stmt_stack[-1].append(value_236)
                    value_237 = value_236
            except (_Return, _Thrown) as _stmt_error:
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
                        value_238 = local_t2p_l36058_5cf6598ec2_16
                        value_239 = _Cell(value_238)
                        _stmt_stack[-1].append(value_239)
                        value_240 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_239)
                        _stmt_stack[-1].append(value_240)
                        local_t2p_l36084_5bb488ec5a_240 = value_240
                        _roots.scopes[-1].append(local_t2p_l36084_5bb488ec5a_240)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_242 = "adoptedStyleSheets"
                        value_243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_242,))
                        local_t2p_l36085_371709fe43_243 = value_243
                        _roots.scopes[-1].append(local_t2p_l36085_371709fe43_243)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_245 = local_t2p_l36059_5f5753323a_20
                                    value_246 = _Cell(value_245)
                                    _stmt_stack[-1].append(value_246)
                                    value_247 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_246)
                                    _stmt_stack[-1].append(value_247)
                                    value_248 = _Cell(value_247)
                                    _stmt_stack[-1].append(value_248)
                                    value_249 = _roots.keep(_Vector([value_248], 1))
                                    local_t2p_l36086_687b06bc69_249 = _roots.bind(_Cell(value_249))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_251 = _roots.keep(local_t2p_l36086_687b06bc69_249)
                                value_252 = value_251
                            value_253 = _Cell(value_252)
                            _stmt_stack[-1].append(value_253)
                            value_254 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_253)
                            _stmt_stack[-1].append(value_254)
                            local_t2p_l36087_6d542f53a5_254 = value_254
                            _roots.scopes[-1].append(local_t2p_l36087_6d542f53a5_254)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_256 = local_t2p_l36084_5bb488ec5a_240
                            value_257 = _storage._copy_722c8d56560652(value_256, False)
                            _stmt_stack[-1].append(value_257)
                            value_258 = _Cell(value_257)
                            _stmt_stack[-1].append(value_258)
                            value_259 = local_t2p_l36085_371709fe43_243
                            value_260 = _storage._copy_722c8d56560652(value_259, False)
                            _stmt_stack[-1].append(value_260)
                            value_261 = _Cell(value_260)
                            _stmt_stack[-1].append(value_261)
                            value_262 = local_t2p_l36087_6d542f53a5_254
                            value_263 = _storage._copy_722c8d56560652(value_262, False)
                            _stmt_stack[-1].append(value_263)
                            value_264 = _Cell(value_263)
                            _stmt_stack[-1].append(value_264)
                            value_265 = _Cell(True)
                            _stmt_stack[-1].append(value_265)
                            value_266 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_258, value_261, value_264, value_265)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_267 = local_t2p_l36087_6d542f53a5_254
                        value_268 = _storage._copy_722c8d56560652(value_267, False)
                        _stmt_stack[-1].append(value_268)
                        value_269 = value_268
                    value_270 = _roots.keep(value_269)
            except (_Return, _Thrown) as _stmt_error:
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
                value_271 = local_t2p_l36060_8a5c809f7b_24
                value_272 = _Cell(value_271)
                _stmt_stack[-1].append(value_272)
                value_273 = _Cell("button")
                _stmt_stack[-1].append(value_273)
                value_274 = _Cell(2.0)
                _stmt_stack[-1].append(value_274)
                value_275 = _Cell("")
                _stmt_stack[-1].append(value_275)
                value_276 = _Cell(False)
                _stmt_stack[-1].append(value_276)
                value_277 = _Cell(True)
                _stmt_stack[-1].append(value_277)
                value_278 = local_t2p_l36058_5cf6598ec2_16
                value_279 = _Cell(value_278)
                _stmt_stack[-1].append(value_279)
                def value_280(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_t2p_preload_apps_desktop_src_linux_capti_dd4063a8fa(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_281 = capture0.get()
                        value_282 = _Cell(value_281)
                        return value_280(value_282)
                    return _Function(fn_t2p_preload_apps_desktop_src_linux_capti_dd4063a8fa, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_linux_capti_dd4063a8fa), (state, capture0,))
                value_283 = _roots.keep(value_280(value_279))
                value_284 = _Cell(value_283)
                _stmt_stack[-1].append(value_284)
                value_285 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_273, value_274, value_275, value_276, value_277, value_284)
                _stmt_stack[-1].append(value_285)
                value_286 = _Cell(value_285)
                _stmt_stack[-1].append(value_286)
                value_287 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_272, value_286)
            except (_Return, _Thrown) as _stmt_error:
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
                value_288 = local_t2p_l36061_c1c74df2bb_28
                value_289 = _Cell(value_288)
                _stmt_stack[-1].append(value_289)
                value_290 = local_t2p_l36060_8a5c809f7b_24
                value_291 = _Cell(value_290)
                _stmt_stack[-1].append(value_291)
                value_292 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_291)
                _stmt_stack[-1].append(value_292)
                value_293 = _Cell(value_292)
                _stmt_stack[-1].append(value_293)
                value_294 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_294)
                value_295 = _Cell(value_294)
                _stmt_stack[-1].append(value_295)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_296 = "−"
                        value_297 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_296,))
                        _stmt_stack[-1].append(value_297)
                        value_298 = _Cell(value_297)
                        _stmt_stack[-1].append(value_298)
                        value_299 = _Cell("")
                        _stmt_stack[-1].append(value_299)
                        value_300 = _Cell(0.0)
                        _stmt_stack[-1].append(value_300)
                        value_301 = _Cell("")
                        _stmt_stack[-1].append(value_301)
                        value_302 = _Cell(False)
                        _stmt_stack[-1].append(value_302)
                        value_303 = _Cell(True)
                        _stmt_stack[-1].append(value_303)
                        def value_304():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_t2p_preload_apps_desktop_src_linux_capti_ae25c634db(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_304()
                            return _Function(fn_t2p_preload_apps_desktop_src_linux_capti_ae25c634db, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_linux_capti_ae25c634db), (state, ))
                        value_305 = _roots.keep(value_304())
                        value_306 = _Cell(value_305)
                        _stmt_stack[-1].append(value_306)
                        value_307 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_299, value_300, value_301, value_302, value_303, value_306)
                        _stmt_stack[-1].append(value_307)
                        value_308 = _Cell(value_307)
                        _stmt_stack[-1].append(value_308)
                        value_309 = _roots.keep(_Vector([value_298, value_308], 2))
                        local_t2p_l36088_4c71854028_309 = _roots.bind(_Cell(value_309))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_311 = _roots.keep(local_t2p_l36088_4c71854028_309)
                    value_312 = value_311
                value_313 = _Cell(value_312)
                _stmt_stack[-1].append(value_313)
                value_314 = _Cell("button")
                _stmt_stack[-1].append(value_314)
                value_315 = _Cell(True)
                _stmt_stack[-1].append(value_315)
                value_316 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_293, value_295, value_313, value_314, value_315)
                _stmt_stack[-1].append(value_316)
                value_317 = _Cell(value_316)
                _stmt_stack[-1].append(value_317)
                value_318 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_289, value_317)
            except (_Return, _Thrown) as _stmt_error:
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
                value_319 = local_t2p_l36062_4c0189ef72_32
                value_320 = _Cell(value_319)
                _stmt_stack[-1].append(value_320)
                value_321 = local_t2p_l36052_c4997738a8_1.get()
                _stmt_stack[-1].append(value_321)
                value_322 = _Cell(value_321)
                _stmt_stack[-1].append(value_322)
                value_323 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_322)
                _stmt_stack[-1].append(value_323)
                value_324 = _Cell(value_323)
                _stmt_stack[-1].append(value_324)
                value_325 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_324)
                if value_325:
                    value_327 = local_t2p_l36060_8a5c809f7b_24
                    value_328 = _Cell(value_327)
                    _stmt_stack[-1].append(value_328)
                    value_329 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_328)
                    _stmt_stack[-1].append(value_329)
                    value_330 = _Cell(value_329)
                    _stmt_stack[-1].append(value_330)
                    value_331 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_331)
                    value_332 = _Cell(value_331)
                    _stmt_stack[-1].append(value_332)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_333 = "□"
                            value_334 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_333,))
                            _stmt_stack[-1].append(value_334)
                            value_335 = _Cell(value_334)
                            _stmt_stack[-1].append(value_335)
                            value_336 = _Cell("")
                            _stmt_stack[-1].append(value_336)
                            value_337 = _Cell(0.0)
                            _stmt_stack[-1].append(value_337)
                            value_338 = _Cell("")
                            _stmt_stack[-1].append(value_338)
                            value_339 = _Cell(False)
                            _stmt_stack[-1].append(value_339)
                            value_340 = _Cell(True)
                            _stmt_stack[-1].append(value_340)
                            def value_341():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return fn_t2p_preload_apps_desktop_src_linux_capti_b11cbf6992(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_341()
                                return _Function(fn_t2p_preload_apps_desktop_src_linux_capti_b11cbf6992, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_linux_capti_b11cbf6992), (state, ))
                            value_342 = _roots.keep(value_341())
                            value_343 = _Cell(value_342)
                            _stmt_stack[-1].append(value_343)
                            value_344 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_336, value_337, value_338, value_339, value_340, value_343)
                            _stmt_stack[-1].append(value_344)
                            value_345 = _Cell(value_344)
                            _stmt_stack[-1].append(value_345)
                            value_346 = _roots.keep(_Vector([value_335, value_345], 2))
                            local_t2p_l36089_d5012243ee_346 = _roots.bind(_Cell(value_346))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_348 = _roots.keep(local_t2p_l36089_d5012243ee_346)
                        value_349 = value_348
                    value_350 = _Cell(value_349)
                    _stmt_stack[-1].append(value_350)
                    value_351 = _Cell("button")
                    _stmt_stack[-1].append(value_351)
                    value_352 = _Cell(True)
                    _stmt_stack[-1].append(value_352)
                    value_353 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_330, value_332, value_350, value_351, value_352)
                    _stmt_stack[-1].append(value_353)
                    value_326 = value_353
                else:
                    value_354 = _Cell("undefined")
                    _stmt_stack[-1].append(value_354)
                    value_355 = _Cell(True)
                    _stmt_stack[-1].append(value_355)
                    value_356 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsElectronNodeGlobalRe_5031b4339a(state, value_354, value_355)
                    _stmt_stack[-1].append(value_356)
                    value_326 = value_356
                value_357 = _Cell(value_326)
                _stmt_stack[-1].append(value_357)
                value_358 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_320, value_357)
            except (_Return, _Thrown) as _stmt_error:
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
                value_359 = local_t2p_l36063_0bff8a2fba_36
                value_360 = _Cell(value_359)
                _stmt_stack[-1].append(value_360)
                value_361 = local_t2p_l36060_8a5c809f7b_24
                value_362 = _Cell(value_361)
                _stmt_stack[-1].append(value_362)
                value_363 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_362)
                _stmt_stack[-1].append(value_363)
                value_364 = _Cell(value_363)
                _stmt_stack[-1].append(value_364)
                value_365 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_365)
                value_366 = _Cell(value_365)
                _stmt_stack[-1].append(value_366)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_367 = "×"
                        value_368 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_367,))
                        _stmt_stack[-1].append(value_368)
                        value_369 = _Cell(value_368)
                        _stmt_stack[-1].append(value_369)
                        value_370 = _Cell("")
                        _stmt_stack[-1].append(value_370)
                        value_371 = _Cell(0.0)
                        _stmt_stack[-1].append(value_371)
                        value_372 = _Cell("")
                        _stmt_stack[-1].append(value_372)
                        value_373 = _Cell(False)
                        _stmt_stack[-1].append(value_373)
                        value_374 = _Cell(True)
                        _stmt_stack[-1].append(value_374)
                        def value_375():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_t2p_preload_apps_desktop_src_linux_capti_43cc9bb111(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_375()
                            return _Function(fn_t2p_preload_apps_desktop_src_linux_capti_43cc9bb111, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_linux_capti_43cc9bb111), (state, ))
                        value_376 = _roots.keep(value_375())
                        value_377 = _Cell(value_376)
                        _stmt_stack[-1].append(value_377)
                        value_378 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_370, value_371, value_372, value_373, value_374, value_377)
                        _stmt_stack[-1].append(value_378)
                        value_379 = _Cell(value_378)
                        _stmt_stack[-1].append(value_379)
                        value_380 = _roots.keep(_Vector([value_369, value_379], 2))
                        local_t2p_l36090_d2913095aa_380 = _roots.bind(_Cell(value_380))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_382 = _roots.keep(local_t2p_l36090_d2913095aa_380)
                    value_383 = value_382
                value_384 = _Cell(value_383)
                _stmt_stack[-1].append(value_384)
                value_385 = _Cell("button")
                _stmt_stack[-1].append(value_385)
                value_386 = _Cell(True)
                _stmt_stack[-1].append(value_386)
                value_387 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_364, value_366, value_384, value_385, value_386)
                _stmt_stack[-1].append(value_387)
                value_388 = _Cell(value_387)
                _stmt_stack[-1].append(value_388)
                value_389 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_360, value_388)
            except (_Return, _Thrown) as _stmt_error:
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
                value_390 = local_t2p_l36064_afb3498501_40
                value_391 = _Cell(value_390)
                _stmt_stack[-1].append(value_391)
                value_392 = _Cell("label")
                _stmt_stack[-1].append(value_392)
                value_393 = _Cell(0.0)
                _stmt_stack[-1].append(value_393)
                value_394 = _Cell("")
                _stmt_stack[-1].append(value_394)
                value_395 = _Cell(False)
                _stmt_stack[-1].append(value_395)
                value_396 = _Cell(True)
                _stmt_stack[-1].append(value_396)
                value_397 = local_t2p_l36051_4b9155ba59_0.get()
                _stmt_stack[-1].append(value_397)
                value_398 = _storage._copy_722c8d56560652(value_397, False)
                _stmt_stack[-1].append(value_398)
                value_399 = _Cell(value_398)
                _stmt_stack[-1].append(value_399)
                value_400 = local_t2p_l36056_fb61d0a869_8
                value_401 = _Cell(value_400)
                _stmt_stack[-1].append(value_401)
                value_402 = local_t2p_l36058_5cf6598ec2_16
                value_403 = _Cell(value_402)
                _stmt_stack[-1].append(value_403)
                value_404 = local_t2p_l36061_c1c74df2bb_28
                value_405 = _Cell(value_404)
                _stmt_stack[-1].append(value_405)
                value_406 = local_t2p_l36062_4c0189ef72_32
                value_407 = _Cell(value_406)
                _stmt_stack[-1].append(value_407)
                value_408 = local_t2p_l36063_0bff8a2fba_36
                value_409 = _Cell(value_408)
                _stmt_stack[-1].append(value_409)
                def value_410(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6, argument7, argument8, argument9):
                        return fn_t2p_preload_apps_desktop_src_linux_capti_ef1ed71758(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7), _Cell(argument8), _Cell(argument9))
                    def clone():
                        value_411 = capture0.get()
                        value_412 = _storage._copy_722c8d56560652(value_411, True)
                        value_413 = _Cell(value_412)
                        value_414 = capture1.get()
                        value_415 = _Cell(value_414)
                        value_416 = capture2.get()
                        value_417 = _Cell(value_416)
                        value_418 = capture3.get()
                        value_419 = _Cell(value_418)
                        value_420 = capture4.get()
                        value_421 = _Cell(value_420)
                        value_422 = capture5.get()
                        value_423 = _Cell(value_422)
                        return value_410(value_413, value_415, value_417, value_419, value_421, value_423)
                    return _Function(fn_t2p_preload_apps_desktop_src_linux_capti_ef1ed71758, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_linux_capti_ef1ed71758), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_424 = _roots.keep(value_410(value_399, value_401, value_403, value_405, value_407, value_409))
                value_425 = _Cell(value_424)
                _stmt_stack[-1].append(value_425)
                value_426 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_392, value_393, value_394, value_395, value_396, value_425)
                _stmt_stack[-1].append(value_426)
                value_427 = _Cell(value_426)
                _stmt_stack[-1].append(value_427)
                value_428 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_391, value_427)
            except (_Return, _Thrown) as _stmt_error:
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
                value_429 = local_t2p_l36064_afb3498501_40
                value_430 = _Cell(value_429)
                _stmt_stack[-1].append(value_430)
                value_431 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_430)
                _stmt_stack[-1].append(value_431)
                value_432 = _Cell(value_431)
                _stmt_stack[-1].append(value_432)
                value_433 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_433)
                value_434 = _Cell(value_433)
                _stmt_stack[-1].append(value_434)
                with _roots.heap.scope_context:
                    try:
                        value_435 = _Vector([], 0)
                        local_t2p_l36091_ca6e583191_435 = _roots.bind(_Cell(value_435))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_437 = _roots.keep(local_t2p_l36091_ca6e583191_435)
                    value_438 = value_437
                value_439 = _Cell(value_438)
                _stmt_stack[-1].append(value_439)
                value_440 = _Cell("label")
                _stmt_stack[-1].append(value_440)
                value_441 = _Cell(True)
                _stmt_stack[-1].append(value_441)
                value_442 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_432, value_434, value_439, value_440, value_441)
                _stmt_stack[-1].append(value_442)
            except (_Return, _Thrown) as _stmt_error:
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
                value_443 = local_t2p_l36065_73df6812cc_44
                value_444 = _Cell(value_443)
                _stmt_stack[-1].append(value_444)
                value_445 = _Cell("MutationObserver")
                _stmt_stack[-1].append(value_445)
                value_446 = _Cell(True)
                _stmt_stack[-1].append(value_446)
                value_447 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsElectronNodeGlobalRe_5031b4339a(state, value_445, value_446)
                _stmt_stack[-1].append(value_447)
                value_448 = _Cell(value_447)
                _stmt_stack[-1].append(value_448)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_449 = local_t2p_l36064_afb3498501_40
                        value_450 = _Cell(value_449)
                        _stmt_stack[-1].append(value_450)
                        value_451 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_450)
                        _stmt_stack[-1].append(value_451)
                        value_452 = _Cell(value_451)
                        _stmt_stack[-1].append(value_452)
                        value_453 = _roots.keep(_Vector([value_452], 1))
                        local_t2p_l36092_cbe2649a5e_453 = _roots.bind(_Cell(value_453))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_455 = _roots.keep(local_t2p_l36092_cbe2649a5e_453)
                    value_456 = value_455
                value_457 = _Cell(value_456)
                _stmt_stack[-1].append(value_457)
                value_458 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_448, value_457)
                _stmt_stack[-1].append(value_458)
                value_459 = _Cell(value_458)
                _stmt_stack[-1].append(value_459)
                value_460 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_444, value_459)
            except (_Return, _Thrown) as _stmt_error:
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
                value_461 = local_t2p_l36066_a247dfd344_48
                value_462 = _Cell(value_461)
                _stmt_stack[-1].append(value_462)
                value_463 = _Cell("onMaximized")
                _stmt_stack[-1].append(value_463)
                value_464 = _Cell(2.0)
                _stmt_stack[-1].append(value_464)
                value_465 = _Cell("")
                _stmt_stack[-1].append(value_465)
                value_466 = _Cell(False)
                _stmt_stack[-1].append(value_466)
                value_467 = _Cell(True)
                _stmt_stack[-1].append(value_467)
                value_468 = local_t2p_l36057_36e8584db8_12
                value_469 = _Cell(value_468)
                _stmt_stack[-1].append(value_469)
                def value_470(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_t2p_preload_apps_desktop_src_linux_capti_5cc5c4bfdd(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_471 = capture0.get()
                        value_472 = _Cell(value_471)
                        return value_470(value_472)
                    return _Function(fn_t2p_preload_apps_desktop_src_linux_capti_5cc5c4bfdd, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_linux_capti_5cc5c4bfdd), (state, capture0,))
                value_473 = _roots.keep(value_470(value_469))
                value_474 = _Cell(value_473)
                _stmt_stack[-1].append(value_474)
                value_475 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_463, value_464, value_465, value_466, value_467, value_474)
                _stmt_stack[-1].append(value_475)
                value_476 = _Cell(value_475)
                _stmt_stack[-1].append(value_476)
                value_477 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_462, value_476)
            except (_Return, _Thrown) as _stmt_error:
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
                value_478 = local_t2p_l36052_c4997738a8_1.get()
                _stmt_stack[-1].append(value_478)
                value_479 = _Cell(value_478)
                _stmt_stack[-1].append(value_479)
                value_480 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_479)
                _stmt_stack[-1].append(value_480)
                value_481 = _Cell(value_480)
                _stmt_stack[-1].append(value_481)
                value_482 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_481)
                if value_482:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_483 = local_t2p_l36065_73df6812cc_44
                                value_484 = _Cell(value_483)
                                _stmt_stack[-1].append(value_484)
                                value_485 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_484)
                                _stmt_stack[-1].append(value_485)
                                local_t2p_l36093_d5f8b0d310_485 = value_485
                                _roots.scopes[-1].append(local_t2p_l36093_d5f8b0d310_485)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_487 = local_t2p_l36093_d5f8b0d310_485
                                value_488 = _storage._copy_722c8d56560652(value_487, False)
                                _stmt_stack[-1].append(value_488)
                                value_489 = _Cell(value_488)
                                _stmt_stack[-1].append(value_489)
                                value_490 = "observe"
                                value_491 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_490,))
                                _stmt_stack[-1].append(value_491)
                                value_492 = _Cell(value_491)
                                _stmt_stack[-1].append(value_492)
                                value_493 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_489, value_492)
                                _stmt_stack[-1].append(value_493)
                                local_t2p_l36094_f8a46f3d24_493 = value_493
                                _roots.scopes[-1].append(local_t2p_l36094_f8a46f3d24_493)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_495 = local_t2p_l36093_d5f8b0d310_485
                                value_496 = _storage._copy_722c8d56560652(value_495, False)
                                _stmt_stack[-1].append(value_496)
                                value_497 = _Cell(value_496)
                                _stmt_stack[-1].append(value_497)
                                value_498 = local_t2p_l36094_f8a46f3d24_493
                                value_499 = _storage._copy_722c8d56560652(value_498, False)
                                _stmt_stack[-1].append(value_499)
                                value_500 = _Cell(value_499)
                                _stmt_stack[-1].append(value_500)
                                value_501 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_497, value_500)
                                _stmt_stack[-1].append(value_501)
                                local_t2p_l36095_6dedff22cc_501 = value_501
                                _roots.scopes[-1].append(local_t2p_l36095_6dedff22cc_501)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_503 = local_t2p_l36095_6dedff22cc_501
                            value_504 = _storage._copy_722c8d56560652(value_503, False)
                            _stmt_stack[-1].append(value_504)
                            value_505 = _Cell(value_504)
                            _stmt_stack[-1].append(value_505)
                            value_506 = local_t2p_l36093_d5f8b0d310_485
                            value_507 = _storage._copy_722c8d56560652(value_506, False)
                            _stmt_stack[-1].append(value_507)
                            value_508 = _Cell(value_507)
                            _stmt_stack[-1].append(value_508)
                            value_509 = local_t2p_l36094_f8a46f3d24_493
                            value_510 = _storage._copy_722c8d56560652(value_509, False)
                            _stmt_stack[-1].append(value_510)
                            value_511 = _Cell(value_510)
                            _stmt_stack[-1].append(value_511)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_512 = local_t2p_l36056_fb61d0a869_8
                                    value_513 = _Cell(value_512)
                                    _stmt_stack[-1].append(value_513)
                                    value_514 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_513)
                                    _stmt_stack[-1].append(value_514)
                                    value_515 = _Cell(value_514)
                                    _stmt_stack[-1].append(value_515)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_516 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                            _stmt_stack[-1].append(value_516)
                                            local_t2p_l36096_5fd2fea978_516 = value_516
                                            _roots.scopes[-1].append(local_t2p_l36096_5fd2fea978_516)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_518 = local_t2p_l36096_5fd2fea978_516
                                            value_519 = _storage._copy_722c8d56560652(value_518, False)
                                            _stmt_stack[-1].append(value_519)
                                            value_520 = _Cell(value_519)
                                            _stmt_stack[-1].append(value_520)
                                            value_521 = _Cell("attributes")
                                            _stmt_stack[-1].append(value_521)
                                            value_522 = True
                                            value_523 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_522,))
                                            _stmt_stack[-1].append(value_523)
                                            value_524 = _Cell(value_523)
                                            _stmt_stack[-1].append(value_524)
                                            value_525 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_520, value_521, value_524)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_526 = local_t2p_l36096_5fd2fea978_516
                                            value_527 = _storage._copy_722c8d56560652(value_526, False)
                                            _stmt_stack[-1].append(value_527)
                                            value_528 = _Cell(value_527)
                                            _stmt_stack[-1].append(value_528)
                                            value_529 = _Cell("attributeFilter")
                                            _stmt_stack[-1].append(value_529)
                                            def value_530():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_531 = "lang"
                                                        value_532 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_531,))
                                                        value_533 = _Cell(value_532)
                                                        value_534 = _Vector([value_533], 1)
                                                        local_t2p_l36097_ac9d321929_534 = _roots.bind(_Cell(value_534))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_536 = _roots.keep(local_t2p_l36097_ac9d321929_534)
                                                    value_537 = value_536
                                                return value_537
                                            value_538 = _roots.keep(value_530())
                                            value_539 = _Cell(value_538)
                                            _stmt_stack[-1].append(value_539)
                                            value_540 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_539)
                                            _stmt_stack[-1].append(value_540)
                                            value_541 = _Cell(value_540)
                                            _stmt_stack[-1].append(value_541)
                                            value_542 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_528, value_529, value_541)
                                        value_543 = local_t2p_l36096_5fd2fea978_516
                                        value_544 = _storage._copy_722c8d56560652(value_543, False)
                                        _stmt_stack[-1].append(value_544)
                                        value_545 = value_544
                                    value_546 = _Cell(value_545)
                                    _stmt_stack[-1].append(value_546)
                                    value_547 = _roots.keep(_Vector([value_515, value_546], 2))
                                    local_t2p_l36098_78ba88961c_547 = _roots.bind(_Cell(value_547))
                                value_549 = _roots.keep(local_t2p_l36098_78ba88961c_547)
                                value_550 = value_549
                            value_551 = _Cell(value_550)
                            _stmt_stack[-1].append(value_551)
                            value_552 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_505, value_508, value_511, value_551)
                            _stmt_stack[-1].append(value_552)
                            value_553 = value_552
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_554 = _Cell("ipcRenderer")
                                _stmt_stack[-1].append(value_554)
                                value_555 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadBind_c0675cf8a3(state, value_554)
                                _stmt_stack[-1].append(value_555)
                                local_t2p_l36099_dc9b6b1c37_555 = value_555
                                _roots.scopes[-1].append(local_t2p_l36099_dc9b6b1c37_555)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_557 = local_t2p_l36099_dc9b6b1c37_555
                                value_558 = _storage._copy_722c8d56560652(value_557, False)
                                _stmt_stack[-1].append(value_558)
                                value_559 = _Cell(value_558)
                                _stmt_stack[-1].append(value_559)
                                value_560 = "on"
                                value_561 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_560,))
                                _stmt_stack[-1].append(value_561)
                                value_562 = _Cell(value_561)
                                _stmt_stack[-1].append(value_562)
                                value_563 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_559, value_562)
                                _stmt_stack[-1].append(value_563)
                                local_t2p_l36100_db01bb6761_563 = value_563
                                _roots.scopes[-1].append(local_t2p_l36100_db01bb6761_563)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_565 = local_t2p_l36099_dc9b6b1c37_555
                                value_566 = _storage._copy_722c8d56560652(value_565, False)
                                _stmt_stack[-1].append(value_566)
                                value_567 = _Cell(value_566)
                                _stmt_stack[-1].append(value_567)
                                value_568 = local_t2p_l36100_db01bb6761_563
                                value_569 = _storage._copy_722c8d56560652(value_568, False)
                                _stmt_stack[-1].append(value_569)
                                value_570 = _Cell(value_569)
                                _stmt_stack[-1].append(value_570)
                                value_571 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_567, value_570)
                                _stmt_stack[-1].append(value_571)
                                local_t2p_l36101_90b1c00d4a_571 = value_571
                                _roots.scopes[-1].append(local_t2p_l36101_90b1c00d4a_571)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_573 = local_t2p_l36101_90b1c00d4a_571
                            value_574 = _storage._copy_722c8d56560652(value_573, False)
                            _stmt_stack[-1].append(value_574)
                            value_575 = _Cell(value_574)
                            _stmt_stack[-1].append(value_575)
                            value_576 = local_t2p_l36099_dc9b6b1c37_555
                            value_577 = _storage._copy_722c8d56560652(value_576, False)
                            _stmt_stack[-1].append(value_577)
                            value_578 = _Cell(value_577)
                            _stmt_stack[-1].append(value_578)
                            value_579 = local_t2p_l36100_db01bb6761_563
                            value_580 = _storage._copy_722c8d56560652(value_579, False)
                            _stmt_stack[-1].append(value_580)
                            value_581 = _Cell(value_580)
                            _stmt_stack[-1].append(value_581)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_582 = state.global_t2p_preload_apps_desktop_src_ipc_ts_t2p__91217b59de.get()
                                    _stmt_stack[-1].append(value_582)
                                    value_583 = _Cell(value_582)
                                    _stmt_stack[-1].append(value_583)
                                    value_584 = _Cell("DESKTOP_IPC")
                                    _stmt_stack[-1].append(value_584)
                                    value_585 = _Cell("DESKTOP_IPC")
                                    _stmt_stack[-1].append(value_585)
                                    value_586 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_583, value_584, value_585)
                                    _stmt_stack[-1].append(value_586)
                                    value_587 = _Cell(value_586)
                                    _stmt_stack[-1].append(value_587)
                                    value_588 = _Cell("linuxMaximized")
                                    _stmt_stack[-1].append(value_588)
                                    value_589 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_587, value_588)
                                    _stmt_stack[-1].append(value_589)
                                    value_590 = _Cell(value_589)
                                    _stmt_stack[-1].append(value_590)
                                    value_591 = local_t2p_l36066_a247dfd344_48
                                    value_592 = _Cell(value_591)
                                    _stmt_stack[-1].append(value_592)
                                    value_593 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_592)
                                    _stmt_stack[-1].append(value_593)
                                    value_594 = _Cell(value_593)
                                    _stmt_stack[-1].append(value_594)
                                    value_595 = _roots.keep(_Vector([value_590, value_594], 2))
                                    local_t2p_l36102_febcee825a_595 = _roots.bind(_Cell(value_595))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_597 = _roots.keep(local_t2p_l36102_febcee825a_595)
                                value_598 = value_597
                            value_599 = _Cell(value_598)
                            _stmt_stack[-1].append(value_599)
                            value_600 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_575, value_578, value_581, value_599)
                            _stmt_stack[-1].append(value_600)
                            value_601 = value_600
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_602 = _Cell("document")
                        _stmt_stack[-1].append(value_602)
                        value_603 = _Cell(True)
                        _stmt_stack[-1].append(value_603)
                        value_604 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsElectronNodeGlobalRe_5031b4339a(state, value_602, value_603)
                        _stmt_stack[-1].append(value_604)
                        value_605 = _Cell(value_604)
                        _stmt_stack[-1].append(value_605)
                        value_606 = _Cell("body")
                        _stmt_stack[-1].append(value_606)
                        value_607 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_605, value_606)
                        _stmt_stack[-1].append(value_607)
                        local_t2p_l36103_d0dbf9ec65_607 = value_607
                        _roots.scopes[-1].append(local_t2p_l36103_d0dbf9ec65_607)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_609 = local_t2p_l36103_d0dbf9ec65_607
                        value_610 = _storage._copy_722c8d56560652(value_609, False)
                        _stmt_stack[-1].append(value_610)
                        value_611 = _Cell(value_610)
                        _stmt_stack[-1].append(value_611)
                        value_612 = "append"
                        value_613 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_612,))
                        _stmt_stack[-1].append(value_613)
                        value_614 = _Cell(value_613)
                        _stmt_stack[-1].append(value_614)
                        value_615 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_611, value_614)
                        _stmt_stack[-1].append(value_615)
                        local_t2p_l36104_11f7860bdc_615 = value_615
                        _roots.scopes[-1].append(local_t2p_l36104_11f7860bdc_615)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_617 = local_t2p_l36103_d0dbf9ec65_607
                        value_618 = _storage._copy_722c8d56560652(value_617, False)
                        _stmt_stack[-1].append(value_618)
                        value_619 = _Cell(value_618)
                        _stmt_stack[-1].append(value_619)
                        value_620 = local_t2p_l36104_11f7860bdc_615
                        value_621 = _storage._copy_722c8d56560652(value_620, False)
                        _stmt_stack[-1].append(value_621)
                        value_622 = _Cell(value_621)
                        _stmt_stack[-1].append(value_622)
                        value_623 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_619, value_622)
                        _stmt_stack[-1].append(value_623)
                        local_t2p_l36105_43812f10d0_623 = value_623
                        _roots.scopes[-1].append(local_t2p_l36105_43812f10d0_623)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_625 = local_t2p_l36105_43812f10d0_623
                    value_626 = _storage._copy_722c8d56560652(value_625, False)
                    _stmt_stack[-1].append(value_626)
                    value_627 = _Cell(value_626)
                    _stmt_stack[-1].append(value_627)
                    value_628 = local_t2p_l36103_d0dbf9ec65_607
                    value_629 = _storage._copy_722c8d56560652(value_628, False)
                    _stmt_stack[-1].append(value_629)
                    value_630 = _Cell(value_629)
                    _stmt_stack[-1].append(value_630)
                    value_631 = local_t2p_l36104_11f7860bdc_615
                    value_632 = _storage._copy_722c8d56560652(value_631, False)
                    _stmt_stack[-1].append(value_632)
                    value_633 = _Cell(value_632)
                    _stmt_stack[-1].append(value_633)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_634 = local_t2p_l36057_36e8584db8_12
                            value_635 = _Cell(value_634)
                            _stmt_stack[-1].append(value_635)
                            value_636 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_635)
                            _stmt_stack[-1].append(value_636)
                            value_637 = _Cell(value_636)
                            _stmt_stack[-1].append(value_637)
                            value_638 = _roots.keep(_Vector([value_637], 1))
                            local_t2p_l36106_f38d4f2d9c_638 = _roots.bind(_Cell(value_638))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_640 = _roots.keep(local_t2p_l36106_f38d4f2d9c_638)
                        value_641 = value_640
                    value_642 = _Cell(value_641)
                    _stmt_stack[-1].append(value_642)
                    value_643 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_627, value_630, value_633, value_642)
                    _stmt_stack[-1].append(value_643)
                    value_644 = value_643
            except (_Return, _Thrown) as _stmt_error:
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
                        value_645 = _Cell("window")
                        _stmt_stack[-1].append(value_645)
                        value_646 = _Cell(True)
                        _stmt_stack[-1].append(value_646)
                        value_647 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsElectronNodeGlobalRe_5031b4339a(state, value_645, value_646)
                        _stmt_stack[-1].append(value_647)
                        local_t2p_l36107_02de0bbede_647 = value_647
                        _roots.scopes[-1].append(local_t2p_l36107_02de0bbede_647)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_649 = local_t2p_l36107_02de0bbede_647
                        value_650 = _storage._copy_722c8d56560652(value_649, False)
                        _stmt_stack[-1].append(value_650)
                        value_651 = _Cell(value_650)
                        _stmt_stack[-1].append(value_651)
                        value_652 = "addEventListener"
                        value_653 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_652,))
                        _stmt_stack[-1].append(value_653)
                        value_654 = _Cell(value_653)
                        _stmt_stack[-1].append(value_654)
                        value_655 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_651, value_654)
                        _stmt_stack[-1].append(value_655)
                        local_t2p_l36108_a8ac5d09b4_655 = value_655
                        _roots.scopes[-1].append(local_t2p_l36108_a8ac5d09b4_655)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_657 = local_t2p_l36107_02de0bbede_647
                        value_658 = _storage._copy_722c8d56560652(value_657, False)
                        _stmt_stack[-1].append(value_658)
                        value_659 = _Cell(value_658)
                        _stmt_stack[-1].append(value_659)
                        value_660 = local_t2p_l36108_a8ac5d09b4_655
                        value_661 = _storage._copy_722c8d56560652(value_660, False)
                        _stmt_stack[-1].append(value_661)
                        value_662 = _Cell(value_661)
                        _stmt_stack[-1].append(value_662)
                        value_663 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_659, value_662)
                        _stmt_stack[-1].append(value_663)
                        local_t2p_l36109_202629b725_663 = value_663
                        _roots.scopes[-1].append(local_t2p_l36109_202629b725_663)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_665 = local_t2p_l36109_202629b725_663
                    value_666 = _storage._copy_722c8d56560652(value_665, False)
                    _stmt_stack[-1].append(value_666)
                    value_667 = _Cell(value_666)
                    _stmt_stack[-1].append(value_667)
                    value_668 = local_t2p_l36107_02de0bbede_647
                    value_669 = _storage._copy_722c8d56560652(value_668, False)
                    _stmt_stack[-1].append(value_669)
                    value_670 = _Cell(value_669)
                    _stmt_stack[-1].append(value_670)
                    value_671 = local_t2p_l36108_a8ac5d09b4_655
                    value_672 = _storage._copy_722c8d56560652(value_671, False)
                    _stmt_stack[-1].append(value_672)
                    value_673 = _Cell(value_672)
                    _stmt_stack[-1].append(value_673)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_674 = "pagehide"
                            value_675 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_674,))
                            _stmt_stack[-1].append(value_675)
                            value_676 = _Cell(value_675)
                            _stmt_stack[-1].append(value_676)
                            value_677 = _Cell("")
                            _stmt_stack[-1].append(value_677)
                            value_678 = _Cell(0.0)
                            _stmt_stack[-1].append(value_678)
                            value_679 = _Cell("")
                            _stmt_stack[-1].append(value_679)
                            value_680 = _Cell(False)
                            _stmt_stack[-1].append(value_680)
                            value_681 = _Cell(True)
                            _stmt_stack[-1].append(value_681)
                            value_682 = local_t2p_l36052_c4997738a8_1.get()
                            _stmt_stack[-1].append(value_682)
                            value_683 = _Cell(value_682)
                            _stmt_stack[-1].append(value_683)
                            value_684 = local_t2p_l36057_36e8584db8_12
                            value_685 = _Cell(value_684)
                            _stmt_stack[-1].append(value_685)
                            value_686 = local_t2p_l36065_73df6812cc_44
                            value_687 = _Cell(value_686)
                            _stmt_stack[-1].append(value_687)
                            value_688 = local_t2p_l36066_a247dfd344_48
                            value_689 = _Cell(value_688)
                            _stmt_stack[-1].append(value_689)
                            def value_690(capture0, capture1, capture2, capture3):
                                def invoke(argument4, argument5, argument6, argument7):
                                    return fn_t2p_preload_apps_desktop_src_linux_capti_9b56f524c9(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                def clone():
                                    value_691 = capture0.get()
                                    value_692 = _Cell(value_691)
                                    value_693 = capture1.get()
                                    value_694 = _Cell(value_693)
                                    value_695 = capture2.get()
                                    value_696 = _Cell(value_695)
                                    value_697 = capture3.get()
                                    value_698 = _Cell(value_697)
                                    return value_690(value_692, value_694, value_696, value_698)
                                return _Function(fn_t2p_preload_apps_desktop_src_linux_capti_9b56f524c9, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_linux_capti_9b56f524c9), (state, capture0, capture1, capture2, capture3,))
                            value_699 = _roots.keep(value_690(value_683, value_685, value_687, value_689))
                            value_700 = _Cell(value_699)
                            _stmt_stack[-1].append(value_700)
                            value_701 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_677, value_678, value_679, value_680, value_681, value_700)
                            _stmt_stack[-1].append(value_701)
                            value_702 = _Cell(value_701)
                            _stmt_stack[-1].append(value_702)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_703 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                    _stmt_stack[-1].append(value_703)
                                    local_t2p_l36110_7297b6537e_703 = value_703
                                    _roots.scopes[-1].append(local_t2p_l36110_7297b6537e_703)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_705 = local_t2p_l36110_7297b6537e_703
                                    value_706 = _storage._copy_722c8d56560652(value_705, False)
                                    _stmt_stack[-1].append(value_706)
                                    value_707 = _Cell(value_706)
                                    _stmt_stack[-1].append(value_707)
                                    value_708 = _Cell("once")
                                    _stmt_stack[-1].append(value_708)
                                    value_709 = True
                                    value_710 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_709,))
                                    _stmt_stack[-1].append(value_710)
                                    value_711 = _Cell(value_710)
                                    _stmt_stack[-1].append(value_711)
                                    value_712 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_707, value_708, value_711)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_713 = local_t2p_l36110_7297b6537e_703
                                value_714 = _storage._copy_722c8d56560652(value_713, False)
                                _stmt_stack[-1].append(value_714)
                                value_715 = value_714
                            value_716 = _Cell(value_715)
                            _stmt_stack[-1].append(value_716)
                            value_717 = _roots.keep(_Vector([value_676, value_702, value_716], 3))
                            local_t2p_l36111_39c4f306a7_717 = _roots.bind(_Cell(value_717))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_719 = _roots.keep(local_t2p_l36111_39c4f306a7_717)
                        value_720 = value_719
                    value_721 = _Cell(value_720)
                    _stmt_stack[-1].append(value_721)
                    value_722 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_667, value_670, value_673, value_721)
                    _stmt_stack[-1].append(value_722)
                    value_723 = value_722
            except (_Return, _Thrown) as _stmt_error:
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
                value_724 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_724)
                return value_724
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_preload_apps_desktop_src_linux_capti_67a6ba8b4f(state, local_t2p_l36112_1840f8fc52_0, local_t2p_l36113_3e2164ab13_1, local_t2p_l36114_a4276b8842_2, local_t2p_l36115_8e209a6f86_3, local_t2p_l36116_c82f1dea30_4, local_t2p_l36117_fe48fe9100_5):
    "Generated function: fn_t2p_preload_apps_desktop_src_linux_capti_67a6ba8b4f"
    with state._heap.frame(state, (local_t2p_l36112_1840f8fc52_0, local_t2p_l36113_3e2164ab13_1, local_t2p_l36114_a4276b8842_2, local_t2p_l36115_8e209a6f86_3, local_t2p_l36116_c82f1dea30_4, local_t2p_l36117_fe48fe9100_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l36112_1840f8fc52_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l36113_3e2164ab13_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l36117_fe48fe9100_5.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l36114_a4276b8842_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l36115_8e209a6f86_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = fn_t2p_preload_apps_desktop_src_linux_capti_4dd89beea7(state, value_9, value_11, value_13, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_preload_apps_desktop_src_linux_capti_2676612a39 = False
def fn_t2p_preload_apps_desktop_src_linux_capti_2676612a39(state, local_t2p_l36118_adfbaed5ca_0, local_t2p_l36119_5a03579b06_1, local_t2p_l36120_a84449512a_2, local_t2p_l36121_1563837291_3):
    "Generated function: fn_t2p_preload_apps_desktop_src_linux_capti_2676612a39"
    global _linked_fn_t2p_preload_apps_desktop_src_linux_capti_2676612a39, unit_51fda80c043a
    if not _linked_fn_t2p_preload_apps_desktop_src_linux_capti_2676612a39:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_t2p_preload_apps_desktop_src_linux_capti_2676612a39 = True
    with state._heap.frame(state, (local_t2p_l36118_adfbaed5ca_0, local_t2p_l36119_5a03579b06_1, local_t2p_l36120_a84449512a_2, local_t2p_l36121_1563837291_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l36119_5a03579b06_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l36121_1563837291_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l36118_adfbaed5ca_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l36121_1563837291_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_t2p_preload_apps_desktop_src_linux_capti_66b5828dbd(state, value_7, value_9, value_12, value_17)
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

def fn_t2p_preload_apps_desktop_src_linux_capti_f06d06c777(state):
    "Generated function: fn_t2p_preload_apps_desktop_src_linux_capti_f06d06c777"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_preload_apps_desktop_src_linux_capti_67aa0de582.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_preload_apps_desktop_src_linux_capti_0c4e50d79c = False
def fn_t2p_preload_apps_desktop_src_linux_capti_0c4e50d79c(state):
    "Generated function: fn_t2p_preload_apps_desktop_src_linux_capti_0c4e50d79c"
    global _linked_fn_t2p_preload_apps_desktop_src_linux_capti_0c4e50d79c, unit_73e301235121
    if not _linked_fn_t2p_preload_apps_desktop_src_linux_capti_0c4e50d79c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_t2p_preload_apps_desktop_src_linux_capti_0c4e50d79c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("t2p_preload_apps_desktop_src_linux_caption_ts:373")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("installLinuxCaption")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_t2p_preload_apps_desktop_src_linux_capti_2676612a39(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_t2p_preload_apps_desktop_src_linux_capti_2676612a39, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_linux_capti_2676612a39), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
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

_linked_fn_t2p_preload_apps_desktop_src_linux_capti_69cc475cee = False
def fn_t2p_preload_apps_desktop_src_linux_capti_69cc475cee(state) -> None:
    "Generated function: fn_t2p_preload_apps_desktop_src_linux_capti_69cc475cee"
    global _linked_fn_t2p_preload_apps_desktop_src_linux_capti_69cc475cee, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_t2p_preload_apps_desktop_src_linux_capti_69cc475cee:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_preload_apps_desktop_src_linux_capti_69cc475cee = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_preload_apps_desktop_src_linux_capti_67aa0de582.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_t2p_preload_apps_desktop_src_linux_capti_2bf7f13b7e(state)
                    def clone():
                        return value_3()
                    return _Function(fn_t2p_preload_apps_desktop_src_linux_capti_2bf7f13b7e, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_linux_capti_2bf7f13b7e), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_t2p_preload_apps_desktop_src_linux_capti_5cd014caff(state)
                    def clone():
                        return value_6()
                    return _Function(fn_t2p_preload_apps_desktop_src_linux_capti_5cd014caff, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_linux_capti_5cd014caff), (state, ))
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
                value_10 = state.global_t2p_preload_apps_desktop_src_linux_capti_67aa0de582.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_t2p_preload_apps_desktop_src_linux_capti_064d00c9dd(state)
                    def clone():
                        return value_12()
                    return _Function(fn_t2p_preload_apps_desktop_src_linux_capti_064d00c9dd, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_linux_capti_064d00c9dd), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_t2p_preload_apps_desktop_src_linux_capti_861e5cc5be(state)
                    def clone():
                        return value_15()
                    return _Function(fn_t2p_preload_apps_desktop_src_linux_capti_861e5cc5be, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_linux_capti_861e5cc5be), (state, ))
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

_linked_fn_t2p_preload_apps_desktop_src_linux_capti_5e9f5735cf = False
def fn_t2p_preload_apps_desktop_src_linux_capti_5e9f5735cf(state):
    "Generated function: fn_t2p_preload_apps_desktop_src_linux_capti_5e9f5735cf"
    global _linked_fn_t2p_preload_apps_desktop_src_linux_capti_5e9f5735cf, unit_fa6768f26563
    if not _linked_fn_t2p_preload_apps_desktop_src_linux_capti_5e9f5735cf:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_preload_apps_desktop_src_linux_capti_5e9f5735cf = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l72913_ee27555af3_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l72913_ee27555af3_1)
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

def fn_t2p_preload_apps_desktop_src_linux_capti_3f14e4fb5a(state) -> None:
    "Generated function: fn_t2p_preload_apps_desktop_src_linux_capti_3f14e4fb5a"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_preload_apps_desktop_src_linux_capti_69cc475cee(state)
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

def fn_t2p_preload_apps_desktop_src_linux_capti_640c618f92(state):
    "Generated function: fn_t2p_preload_apps_desktop_src_linux_capti_640c618f92"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_preload_apps_desktop_src_linux_capti_5e9f5735cf(state)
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

def fn_t2p_preload_apps_desktop_src_linux_capti_4d1e3e7a25(state) -> None:
    "Generated function: fn_t2p_preload_apps_desktop_src_linux_capti_4d1e3e7a25"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn_t2p_preload_apps_desktop_src_linux_capti_3f14e4fb5a(state)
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
