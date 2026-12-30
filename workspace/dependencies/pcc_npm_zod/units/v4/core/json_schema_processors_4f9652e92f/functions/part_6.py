# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_31b50241dd = False
def fn____npm_cache_packages_e149b34141797f1bdf_31b50241dd(state, local_t2p_l248_babe08786a_0, local_t2p_l249_fdaedc4341_1, local_t2p_l250_56655f14ae_2, local_t2p_l251_ee109d0e5e_3, local_t2p_l252_8ef0626be3_4, local_t2p_l253_976a7ba71d_5, local_t2p_l254_9eb1c5a67d_6, local_t2p_l255_f3b5395029_7):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_31b50241dd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_31b50241dd, unit_0ff292b212bb, unit_1cd8e40752bf, unit_232313f05355, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_8372636341b8, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_31b50241dd:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_5 as unit_8372636341b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_31b50241dd = True
    with state._heap.frame(state, (local_t2p_l248_babe08786a_0, local_t2p_l249_fdaedc4341_1, local_t2p_l250_56655f14ae_2, local_t2p_l251_ee109d0e5e_3, local_t2p_l252_8ef0626be3_4, local_t2p_l253_976a7ba71d_5, local_t2p_l254_9eb1c5a67d_6, local_t2p_l255_f3b5395029_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("unrepresentable")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l256_f6bd75e590_11 = value_11
                _roots.scopes[-1].append(local_t2p_l256_f6bd75e590_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = _Cell("serialized")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l257_5f50f1db47_15 = value_15
                _roots.scopes[-1].append(local_t2p_l257_5f50f1db47_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l256_f6bd75e590_11
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = False
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_19,))
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_18, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l257_5f50f1db47_15
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_25 = _Cell("JSON")
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(True)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_25, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l258_e93f55970c_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l258_e93f55970c_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l258_e93f55970c_27
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = "stringify"
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_30, value_33)
                        _stmt_stack[-1].append(value_34)
                        local_t2p_l259_a965fa378c_34 = value_34
                        _roots.scopes[-1].append(local_t2p_l259_a965fa378c_34)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l258_e93f55970c_27
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l259_a965fa378c_34
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_37, value_39)
                        _stmt_stack[-1].append(value_40)
                        local_t2p_l260_14554628c3_40 = value_40
                        _roots.scopes[-1].append(local_t2p_l260_14554628c3_40)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = local_t2p_l260_14554628c3_40
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = local_t2p_l258_e93f55970c_27
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = local_t2p_l259_a965fa378c_34
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_48 = local_t2p_l251_ee109d0e5e_3.get()
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell("")
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(2.0)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell("(_, val) => {\n        if (typeof val !== \"bigint\")\n            return val;\n        unrepresentable = true;\n        return null;\n    }")
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(False)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(True)
                            _stmt_stack[-1].append(value_54)
                            value_55 = local_t2p_l256_f6bd75e590_11
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            def value_57(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_1ef5fde215(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_58 = capture0.get()
                                    value_59 = _Cell(value_58)
                                    return value_57(value_59)
                                return _Function(unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_1ef5fde215, invoke, clone, state._function_code(unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_1ef5fde215), (state, capture0,))
                            value_60 = _roots.keep(value_57(value_56))
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_50, value_51, value_52, value_53, value_54, value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = _roots.keep(_Vector([value_49, value_63], 2))
                            local_t2p_l261_2cf8e99793_64 = _roots.bind(_Cell(value_64))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_66 = _roots.keep(local_t2p_l261_2cf8e99793_64)
                        value_67 = value_66
                    value_68 = _Cell(value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_43, value_45, value_47, value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = value_69
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_71)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_73 = local_t2p_l256_f6bd75e590_11
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_76)
                value_78 = not (value_77)
                value_79 = value_78
                value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_79,))
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_81)
                if value_82:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_83 = _Cell("JSON")
                                _stmt_stack[-1].append(value_83)
                                value_84 = _Cell(True)
                                _stmt_stack[-1].append(value_84)
                                value_85 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_83, value_84)
                                _stmt_stack[-1].append(value_85)
                                local_t2p_l262_1a84a42345_85 = value_85
                                _roots.scopes[-1].append(local_t2p_l262_1a84a42345_85)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_87 = local_t2p_l262_1a84a42345_85
                                value_88 = _Cell(value_87)
                                _stmt_stack[-1].append(value_88)
                                value_89 = "parse"
                                value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
                                _stmt_stack[-1].append(value_90)
                                value_91 = _Cell(value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_88, value_91)
                                _stmt_stack[-1].append(value_92)
                                local_t2p_l263_8a9df07565_92 = value_92
                                _roots.scopes[-1].append(local_t2p_l263_8a9df07565_92)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_94 = local_t2p_l262_1a84a42345_85
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = local_t2p_l263_8a9df07565_92
                                value_97 = _Cell(value_96)
                                _stmt_stack[-1].append(value_97)
                                value_98 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_95, value_97)
                                _stmt_stack[-1].append(value_98)
                                local_t2p_l264_f5e4a8caf5_98 = value_98
                                _roots.scopes[-1].append(local_t2p_l264_f5e4a8caf5_98)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_100 = local_t2p_l264_f5e4a8caf5_98
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = local_t2p_l262_1a84a42345_85
                            value_103 = _Cell(value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = local_t2p_l263_8a9df07565_92
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_106 = local_t2p_l257_5f50f1db47_15
                                    value_107 = _Cell(value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = _Cell(value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = _roots.keep(_Vector([value_109], 1))
                                    local_t2p_l265_b22032509d_110 = _roots.bind(_Cell(value_110))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_112 = _roots.keep(local_t2p_l265_b22032509d_110)
                                value_113 = value_112
                            value_114 = _Cell(value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_101, value_103, value_105, value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = value_115
                        _roots.operands[0].append(value_116)
                        return value_116
                    except (_Return, _Thrown) as _stmt_error:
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
                value_117 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell("handleUnrepresentable")
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell("handleUnrepresentable")
                _stmt_stack[-1].append(value_120)
                value_121 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_118, value_119, value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                with _roots.heap.scope_context:
                    try:
                        value_125 = local_t2p_l252_8ef0626be3_4.get()
                        value_126 = _Cell(value_125)
                        value_127 = local_t2p_l253_976a7ba71d_5.get()
                        value_128 = _Cell(value_127)
                        value_129 = local_t2p_l254_9eb1c5a67d_6.get()
                        value_130 = _Cell(value_129)
                        value_131 = local_t2p_l255_f3b5395029_7.get()
                        value_132 = _Cell(value_131)
                        value_133 = "BigInt defaults cannot be represented in JSON Schema"
                        value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_133,))
                        value_135 = _Cell(value_134)
                        value_136 = _Vector([value_126, value_128, value_130, value_132, value_135], 5)
                        local_t2p_l266_fee92970db_136 = _roots.bind(_Cell(value_136))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_138 = _roots.keep(local_t2p_l266_fee92970db_136)
                    value_139 = value_138
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell("handleUnrepresentable")
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell(True)
                _stmt_stack[-1].append(value_142)
                value_143 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_122, value_124, value_140, value_141, value_142)
                _stmt_stack[-1].append(value_143)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_144 = state.global____npm_cache_packages_e149b34141797f1bdf_a07d1cc710.get()
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell("UNREPRESENTABLE_DEFAULT")
                _stmt_stack[-1].append(value_146)
                value_147 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_145, value_146)
                _stmt_stack[-1].append(value_147)
                _roots.operands[0].append(value_147)
                return value_147
            except (_Return, _Thrown) as _stmt_error:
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
                value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_148)
                return value_148
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_71c541b098 = False
def fn____npm_cache_packages_e149b34141797f1bdf_71c541b098(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_71c541b098"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_71c541b098, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_71c541b098:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_71c541b098 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_07ab43ecf5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_07ab43ecf5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_07ab43ecf5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_07ab43ecf5, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_07ab43ecf5:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_07ab43ecf5 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dc6620d8a5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_dc6620d8a5(state, local_t2p_l399_3667e9a70a_0, local_t2p_l400_502dc902b0_1, local_t2p_l401_708029a851_2, local_t2p_l402_f15f260e94_3, local_t2p_l403_6b35d8057f_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dc6620d8a5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc6620d8a5, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc6620d8a5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc6620d8a5 = True
    with state._heap.frame(state, (local_t2p_l399_3667e9a70a_0, local_t2p_l400_502dc902b0_1, local_t2p_l401_708029a851_2, local_t2p_l402_f15f260e94_3, local_t2p_l403_6b35d8057f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l402_f15f260e94_3.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("multipleOf")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l404_5f22ac6c13_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l404_5f22ac6c13_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = local_t2p_l404_5f22ac6c13_9
                    value_12 = value_11.tag
                    value_13 = value_12 == 0
                    value_14 = value_13
                    if not value_13:
                        value_15 = local_t2p_l404_5f22ac6c13_9
                        value_16 = value_15.tag
                        value_17 = value_16 == 1
                        value_14 = value_17
                    if value_14:
                        with _roots.heap.scope_context:
                            try:
                                value_19 = local_t2p_l402_f15f260e94_3.get()
                                local_t2p_l405_1e5446f27f_19 = value_19
                                _roots.scopes[-1].append(local_t2p_l405_1e5446f27f_19)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_21 = "multipleOf"
                                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                                local_t2p_l406_d8306e591d_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l406_d8306e591d_22)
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
                                            value_24 = _Vector([], 0)
                                            local_t2p_l407_abe4c55afc_24 = _roots.bind(_Cell(value_24))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_26 = _roots.keep(local_t2p_l407_abe4c55afc_24)
                                        value_27 = value_26
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_28)
                                    _stmt_stack[-1].append(value_29)
                                    local_t2p_l408_0278637f05_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l408_0278637f05_29)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_31 = local_t2p_l405_1e5446f27f_19
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l406_d8306e591d_22
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = local_t2p_l408_0278637f05_29
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(True)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_32, value_34, value_36, value_37)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_39 = local_t2p_l408_0278637f05_29
                                value_40 = value_39
                            value_41 = _roots.keep(value_40)
                        value_18 = value_41
                    else:
                        value_42 = local_t2p_l404_5f22ac6c13_9
                        value_18 = value_42
                    value_43 = _roots.keep(value_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_44 = local_t2p_l402_f15f260e94_3.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell("multipleOf")
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_45, value_46)
                        _stmt_stack[-1].append(value_47)
                        local_t2p_l409_9f61996219_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l409_9f61996219_47)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l409_9f61996219_47
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = "includes"
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_50, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l410_988862de5b_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l410_988862de5b_54)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l409_9f61996219_47
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l410_988862de5b_54
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_57, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l411_d1da75cbbd_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l411_d1da75cbbd_60)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = local_t2p_l411_d1da75cbbd_60
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = local_t2p_l409_9f61996219_47
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l410_988862de5b_54
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    with _roots.heap.scope_context:
                        try:
                            value_68 = local_t2p_l403_6b35d8057f_4.get()
                            value_69 = _Cell(value_68)
                            value_70 = _Vector([value_69], 1)
                            local_t2p_l412_d6f2a82f83_70 = _roots.bind(_Cell(value_70))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_72 = _roots.keep(local_t2p_l412_d6f2a82f83_70)
                        value_73 = value_72
                    value_74 = _Cell(value_73)
                    _stmt_stack[-1].append(value_74)
                    value_75 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_63, value_65, value_67, value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = value_75
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_77)
                value_79 = not (value_78)
                value_80 = value_79
                value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_80,))
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_82)
                if value_83:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_84 = local_t2p_l402_f15f260e94_3.get()
                                _stmt_stack[-1].append(value_84)
                                value_85 = _Cell(value_84)
                                _stmt_stack[-1].append(value_85)
                                value_86 = _Cell("multipleOf")
                                _stmt_stack[-1].append(value_86)
                                value_87 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_85, value_86)
                                _stmt_stack[-1].append(value_87)
                                local_t2p_l413_db0194291d_87 = value_87
                                _roots.scopes[-1].append(local_t2p_l413_db0194291d_87)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_89 = local_t2p_l413_db0194291d_87
                                value_90 = _Cell(value_89)
                                _stmt_stack[-1].append(value_90)
                                value_91 = "push"
                                value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_91,))
                                _stmt_stack[-1].append(value_92)
                                value_93 = _Cell(value_92)
                                _stmt_stack[-1].append(value_93)
                                value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_90, value_93)
                                _stmt_stack[-1].append(value_94)
                                local_t2p_l414_2e85eb511f_94 = value_94
                                _roots.scopes[-1].append(local_t2p_l414_2e85eb511f_94)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_96 = local_t2p_l413_db0194291d_87
                                value_97 = _Cell(value_96)
                                _stmt_stack[-1].append(value_97)
                                value_98 = local_t2p_l414_2e85eb511f_94
                                value_99 = _Cell(value_98)
                                _stmt_stack[-1].append(value_99)
                                value_100 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_97, value_99)
                                _stmt_stack[-1].append(value_100)
                                local_t2p_l415_301f0c8f2d_100 = value_100
                                _roots.scopes[-1].append(local_t2p_l415_301f0c8f2d_100)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_102 = local_t2p_l415_301f0c8f2d_100
                            value_103 = _Cell(value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = local_t2p_l413_db0194291d_87
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = local_t2p_l414_2e85eb511f_94
                            value_107 = _Cell(value_106)
                            _stmt_stack[-1].append(value_107)
                            with _roots.heap.scope_context:
                                try:
                                    value_108 = local_t2p_l403_6b35d8057f_4.get()
                                    value_109 = _Cell(value_108)
                                    value_110 = _Vector([value_109], 1)
                                    local_t2p_l416_80449e707c_110 = _roots.bind(_Cell(value_110))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_112 = _roots.keep(local_t2p_l416_80449e707c_110)
                                value_113 = value_112
                            value_114 = _Cell(value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_103, value_105, value_107, value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = value_115
                    except (_Return, _Thrown) as _stmt_error:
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
                value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_117)
                return value_117
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ee1dd851bb = False
def fn____npm_cache_packages_e149b34141797f1bdf_ee1dd851bb(state, local_t2p_l495_67f356c5ec_0, local_t2p_l496_5b2a6fdfe1_1, local_t2p_l497_ae6655a79d_2, local_t2p_l498_469f77a78e_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ee1dd851bb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ee1dd851bb, unit_b4c1e60142c7, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ee1dd851bb:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_b as unit_b4c1e60142c7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ee1dd851bb = True
    with state._heap.frame(state, (local_t2p_l495_67f356c5ec_0, local_t2p_l496_5b2a6fdfe1_1, local_t2p_l497_ae6655a79d_2, local_t2p_l498_469f77a78e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l498_469f77a78e_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l495_67f356c5ec_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l496_5b2a6fdfe1_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l498_469f77a78e_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l498_469f77a78e_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_80ab921d1e(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_464dedfccb = False
def fn____npm_cache_packages_e149b34141797f1bdf_464dedfccb(state, local_t2p_l562_5ff29ab6b7_0, local_t2p_l563_4270d02cdb_1, local_t2p_l564_efa1141083_2, local_t2p_l565_579a05e406_3, local_t2p_l566_9f1d9cc683_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_464dedfccb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_464dedfccb, unit_0ff292b212bb, unit_232313f05355, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_464dedfccb:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_464dedfccb = True
    with state._heap.frame(state, (local_t2p_l562_5ff29ab6b7_0, local_t2p_l563_4270d02cdb_1, local_t2p_l564_efa1141083_2, local_t2p_l565_579a05e406_3, local_t2p_l566_9f1d9cc683_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_dfcccc5f29.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("addDivisor")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l565_579a05e406_3.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l566_9f1d9cc683_4.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell("value")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_16, value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _roots.keep(_Vector([value_14, value_19], 2))
                        local_t2p_l567_87123bd059_20 = _roots.bind(_Cell(value_20))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l567_87123bd059_20)
                    value_23 = value_22
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("addDivisor")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_10, value_12, value_24, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                _roots.operands[0].append(value_27)
                return value_27
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_65709e03c5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_65709e03c5(state, local_t2p_l568_4d938ee070_0, local_t2p_l569_e4066fede4_1, local_t2p_l570_031a6232cd_2, local_t2p_l571_1d9b267f7c_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_65709e03c5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_65709e03c5, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_65709e03c5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_65709e03c5 = True
    with state._heap.frame(state, (local_t2p_l568_4d938ee070_0, local_t2p_l569_e4066fede4_1, local_t2p_l570_031a6232cd_2, local_t2p_l571_1d9b267f7c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l571_1d9b267f7c_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l568_4d938ee070_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l569_e4066fede4_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l571_1d9b267f7c_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l571_1d9b267f7c_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn____npm_cache_packages_e149b34141797f1bdf_464dedfccb(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c4819114d9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c4819114d9(state, local_t2p_l638_6444e06f1d_0, local_t2p_l639_d53044111a_1, local_t2p_l640_85f8367caa_2, local_t2p_l641_85da2fe7a1_3, local_t2p_l642_998f1173c8_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c4819114d9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4819114d9, unit_232313f05355, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4819114d9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4819114d9 = True
    with state._heap.frame(state, (local_t2p_l638_6444e06f1d_0, local_t2p_l639_d53044111a_1, local_t2p_l640_85f8367caa_2, local_t2p_l641_85da2fe7a1_3, local_t2p_l642_998f1173c8_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_6)
                        local_t2p_l643_9b82357b6d_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l643_9b82357b6d_6)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_8 = local_t2p_l643_9b82357b6d_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_10 = local_t2p_l638_6444e06f1d_0.get()
                                _stmt_stack[-1].append(value_10)
                                value_11 = _Cell(value_10)
                                _stmt_stack[-1].append(value_11)
                                value_12 = _Cell("target")
                                _stmt_stack[-1].append(value_12)
                                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                                _stmt_stack[-1].append(value_13)
                                value_14 = _Cell(value_13)
                                _stmt_stack[-1].append(value_14)
                                value_15 = "draft-07"
                                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                                _stmt_stack[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_14, value_17)
                                value_19 = value_18
                                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_19,))
                                _stmt_stack[-1].append(value_20)
                                local_t2p_l644_1fb6468999_20 = _roots.bind(_Cell(value_20))
                            except (_Return, _Thrown) as _stmt_error:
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
                                        value_22 = True
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_22:
                                        break
                                    try:
                                        def value_23():
                                            with _roots.heap.statement_context:
                                                value_24 = local_t2p_l644_1fb6468999_20.get()
                                                _stmt_stack[-1].append(value_24)
                                                value_25 = _Cell(value_24)
                                                _stmt_stack[-1].append(value_25)
                                                value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_25)
                                                value_27 = not (value_26)
                                                if value_27:
                                                    with _roots.heap.statement_context:
                                                        value_28 = local_t2p_l638_6444e06f1d_0.get()
                                                        _stmt_stack[-1].append(value_28)
                                                        value_29 = _Cell(value_28)
                                                        _stmt_stack[-1].append(value_29)
                                                        value_30 = _Cell("target")
                                                        _stmt_stack[-1].append(value_30)
                                                        value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_29, value_30)
                                                        _stmt_stack[-1].append(value_31)
                                                        value_32 = _Cell(value_31)
                                                        _stmt_stack[-1].append(value_32)
                                                        value_33 = "draft-04"
                                                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                                                        _stmt_stack[-1].append(value_34)
                                                        value_35 = _Cell(value_34)
                                                        _stmt_stack[-1].append(value_35)
                                                        value_36 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_32, value_35)
                                                        value_37 = value_36
                                                        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_37,))
                                                        _stmt_stack[-1].append(value_38)
                                                        local_t2p_l644_1fb6468999_20.value = value_38
                                                else:
                                                    with _roots.heap.statement_context:
                                                        raise _Break()
                                            with _roots.heap.statement_context:
                                                value_39 = local_t2p_l644_1fb6468999_20.get()
                                                _stmt_stack[-1].append(value_39)
                                                value_40 = _Cell(value_39)
                                                _stmt_stack[-1].append(value_40)
                                                value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_40)
                                                value_42 = not (value_41)
                                                if value_42:
                                                    with _roots.heap.statement_context:
                                                        value_43 = local_t2p_l638_6444e06f1d_0.get()
                                                        _stmt_stack[-1].append(value_43)
                                                        value_44 = _Cell(value_43)
                                                        _stmt_stack[-1].append(value_44)
                                                        value_45 = _Cell("target")
                                                        _stmt_stack[-1].append(value_45)
                                                        value_46 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_44, value_45)
                                                        _stmt_stack[-1].append(value_46)
                                                        value_47 = _Cell(value_46)
                                                        _stmt_stack[-1].append(value_47)
                                                        value_48 = "openapi-3.0"
                                                        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
                                                        _stmt_stack[-1].append(value_49)
                                                        value_50 = _Cell(value_49)
                                                        _stmt_stack[-1].append(value_50)
                                                        value_51 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_47, value_50)
                                                        value_52 = value_51
                                                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_52,))
                                                        _stmt_stack[-1].append(value_53)
                                                        local_t2p_l644_1fb6468999_20.value = value_53
                                                else:
                                                    with _roots.heap.statement_context:
                                                        raise _Break()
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
                                        value_23()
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
                            value_54 = local_t2p_l644_1fb6468999_20.get()
                            _stmt_stack[-1].append(value_54)
                            value_55 = value_54
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_56)
                        if value_57:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_59 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_59)
                                    local_t2p_l645_e74e9d1d11_59 = value_59
                                    _roots.scopes[-1].append(local_t2p_l645_e74e9d1d11_59)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_61 = local_t2p_l645_e74e9d1d11_59
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell("type")
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = "string"
                                    value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_62, value_63, value_66)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_68 = local_t2p_l645_e74e9d1d11_59
                                value_69 = value_68
                            value_58 = value_69
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_70 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_70)
                                    local_t2p_l646_9f9576e58c_70 = value_70
                                    _roots.scopes[-1].append(local_t2p_l646_9f9576e58c_70)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_72 = local_t2p_l646_9f9576e58c_70
                                value_73 = value_72
                            value_58 = value_73
                        value_74 = _Cell(value_58)
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_9, value_74)
                    _stmt_stack.append([])
                    try:
                        value_76 = local_t2p_l643_9b82357b6d_6
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell("pattern")
                        _stmt_stack[-1].append(value_78)
                        value_79 = local_t2p_l642_998f1173c8_4.get()
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell("source")
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_80, value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_77, value_78, value_83)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_85 = local_t2p_l643_9b82357b6d_6
                    value_86 = value_85
                _roots.operands[0].append(value_86)
                return value_86
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fa446714de = False
def fn____npm_cache_packages_e149b34141797f1bdf_fa446714de(state, local_t2p_l716_627dc18c6e_0, local_t2p_l717_52e2ccf3b4_1, local_t2p_l718_7619bdef54_2, local_t2p_l719_923b901014_3, local_t2p_l720_5eb1284116_4, local_t2p_l721_7cc20d5e03_5, local_t2p_l722_eadf510c11_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fa446714de"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa446714de, unit_1cd8e40752bf, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_73e301235121, unit_78b5434cbb1f, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f0724bffc3ee, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa446714de:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_7 as unit_78b5434cbb1f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_a as unit_f0724bffc3ee
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa446714de = True
    with state._heap.frame(state, (local_t2p_l716_627dc18c6e_0, local_t2p_l717_52e2ccf3b4_1, local_t2p_l718_7619bdef54_2, local_t2p_l719_923b901014_3, local_t2p_l720_5eb1284116_4, local_t2p_l721_7cc20d5e03_5, local_t2p_l722_eadf510c11_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("json")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l723_b1605f31d7_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("minimum")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l724_f6c3da6884_14 = value_14
                _roots.scopes[-1].append(local_t2p_l724_f6c3da6884_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("maximum")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l725_4c74794d5e_18 = value_18
                _roots.scopes[-1].append(local_t2p_l725_4c74794d5e_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = _Cell("multipleOf")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l726_e7c44aaf9c_22 = value_22
                _roots.scopes[-1].append(local_t2p_l726_e7c44aaf9c_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = _Cell("exclusiveMaximum")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(False)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l727_e2574c6b2b_26 = value_26
                _roots.scopes[-1].append(local_t2p_l727_e2574c6b2b_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = _Cell("exclusiveMinimum")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(False)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l728_caa1846780_30 = value_30
                _roots.scopes[-1].append(local_t2p_l728_caa1846780_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = _Cell("isInt")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(False)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                local_t2p_l729_b24802e782_34 = value_34
                _roots.scopes[-1].append(local_t2p_l729_b24802e782_34)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = _Cell("exMin")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(False)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                local_t2p_l730_a369769739_38 = value_38
                _roots.scopes[-1].append(local_t2p_l730_a369769739_38)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = _Cell("exMax")
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(False)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_40, value_41)
                _stmt_stack[-1].append(value_42)
                local_t2p_l731_e461b371ea_42 = value_42
                _roots.scopes[-1].append(local_t2p_l731_e461b371ea_42)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = _Cell("legacy")
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(False)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_44, value_45)
                _stmt_stack[-1].append(value_46)
                local_t2p_l732_e28acc78b3_46 = value_46
                _roots.scopes[-1].append(local_t2p_l732_e28acc78b3_46)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = local_t2p_l723_b1605f31d7_10.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l721_7cc20d5e03_5.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_49, value_51)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_53 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_json_schema_processors_js:2786")
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell("aggregateChecks")
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(1.0)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell("function aggregateChecks(schema) {\n    const agg = {};\n    const def = schema._zod.def;\n    // a format schema is its own first check, same rule as $ZodType init\n    const list = schema._zod.traits.has(\"$ZodCheck\")\n        ? [schema, ...(def.checks ?? [])]\n        : (def.checks ?? []);\n    for (const ch of list)\n        contributors[ch._zod.def.check]?.(agg, ch._zod.def);\n    // reconcile with the bag so third-party onattach contributions still land; first-party residue is never tighter than the fold, so merging it back is idempotent for one and additive for the other\n    const bag = schema._zod.bag;\n    if (bag.minimum !== undefined)\n        narrowMin(agg, \"minimum\", bag.minimum);\n    if (bag.exclusiveMinimum !== undefined)\n        narrowMin(agg, \"exclusiveMinimum\", bag.exclusiveMinimum);\n    if (bag.maximum !== undefined)\n        narrowMax(agg, \"maximum\", bag.maximum);\n    if (bag.exclusiveMaximum !== undefined)\n        narrowMax(agg, \"exclusiveMaximum\", bag.exclusiveMaximum);\n    if (bag.multipleOf !== undefined)\n        addDivisor(agg, bag.multipleOf);\n    if (bag.format !== undefined) {\n        agg.format ?? (agg.format = bag.format);\n        if (bag.format.includes(\"int\"))\n            agg.isInt = true;\n    }\n    if (bag.mime)\n        intersectMime(agg, bag.mime);\n    for (const pattern of bag.patterns ?? [])\n        addPattern(agg, pattern);\n    return agg;\n}")
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(True)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(True)
                _stmt_stack[-1].append(value_58)
                def value_59():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_59()
                    return _Function(unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40, invoke, clone, state._function_code(unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_31ef8f9a40), (state, ))
                value_60 = _roots.keep(value_59())
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_53, value_54, value_55, value_56, value_57, value_58, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                with _roots.heap.scope_context:
                    try:
                        value_66 = local_t2p_l719_923b901014_3.get()
                        value_67 = _Cell(value_66)
                        value_68 = _Vector([value_67], 1)
                        local_t2p_l733_6213e045f8_68 = _roots.bind(_Cell(value_68))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_70 = _roots.keep(local_t2p_l733_6213e045f8_68)
                    value_71 = value_70
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell("aggregateChecks")
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(True)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_63, value_65, value_72, value_73, value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructurable_396415___b71040f2c2(state, value_76)
                _stmt_stack[-1].append(value_77)
                local_t2p_l734_5594816b35_77 = value_77
                _roots.scopes[-1].append(local_t2p_l734_5594816b35_77)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_79 = local_t2p_l724_f6c3da6884_14
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l734_5594816b35_77
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell("minimum")
                _stmt_stack[-1].append(value_83)
                value_84 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_82, value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_80, value_85)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_87 = local_t2p_l725_4c74794d5e_18
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l734_5594816b35_77
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell("maximum")
                _stmt_stack[-1].append(value_91)
                value_92 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_90, value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_88, value_93)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_95 = local_t2p_l726_e7c44aaf9c_22
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = local_t2p_l734_5594816b35_77
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell("multipleOf")
                _stmt_stack[-1].append(value_99)
                value_100 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_98, value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_96, value_101)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_103 = local_t2p_l727_e2574c6b2b_26
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = local_t2p_l734_5594816b35_77
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell("exclusiveMaximum")
                _stmt_stack[-1].append(value_107)
                value_108 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_106, value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_104, value_109)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_111 = local_t2p_l728_caa1846780_30
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = local_t2p_l734_5594816b35_77
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell("exclusiveMinimum")
                _stmt_stack[-1].append(value_115)
                value_116 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_114, value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_112, value_117)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_119 = local_t2p_l729_b24802e782_34
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = local_t2p_l734_5594816b35_77
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell("isInt")
                _stmt_stack[-1].append(value_123)
                value_124 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_122, value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_120, value_125)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_127 = local_t2p_l723_b1605f31d7_10.get()
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_128)
                        _stmt_stack[-1].append(value_129)
                        local_t2p_l735_f2e3b34d93_129 = value_129
                        _roots.scopes[-1].append(local_t2p_l735_f2e3b34d93_129)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_131 = "type"
                        value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_131,))
                        local_t2p_l736_ceda6febf0_132 = value_132
                        _roots.scopes[-1].append(local_t2p_l736_ceda6febf0_132)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_134 = local_t2p_l729_b24802e782_34
                            value_135 = _Cell(value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_137)
                            if value_138:
                                value_140 = "integer"
                                value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_140,))
                                _stmt_stack[-1].append(value_141)
                                value_139 = value_141
                            else:
                                value_142 = "number"
                                value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_142,))
                                _stmt_stack[-1].append(value_143)
                                value_139 = value_143
                            local_t2p_l737_ae3796d40f_143 = value_139
                            _roots.scopes[-1].append(local_t2p_l737_ae3796d40f_143)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_145 = local_t2p_l735_f2e3b34d93_129
                            value_146 = _Cell(value_145)
                            _stmt_stack[-1].append(value_146)
                            value_147 = local_t2p_l736_ceda6febf0_132
                            value_148 = _Cell(value_147)
                            _stmt_stack[-1].append(value_148)
                            value_149 = local_t2p_l737_ae3796d40f_143
                            value_150 = _Cell(value_149)
                            _stmt_stack[-1].append(value_150)
                            value_151 = _Cell(True)
                            _stmt_stack[-1].append(value_151)
                            value_152 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_146, value_148, value_150, value_151)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_153 = local_t2p_l737_ae3796d40f_143
                        value_154 = value_153
                    value_155 = _roots.keep(value_154)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_156 = local_t2p_l730_a369769739_38
                value_157 = _Cell(value_156)
                _stmt_stack[-1].append(value_157)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_158 = local_t2p_l728_caa1846780_30
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = _Cell(value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_161)
                        value_163 = value_162
                        value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_163,))
                        _stmt_stack[-1].append(value_164)
                        value_165 = _Cell(value_164)
                        _stmt_stack[-1].append(value_165)
                        value_166 = "number"
                        value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_166,))
                        _stmt_stack[-1].append(value_167)
                        value_168 = _Cell(value_167)
                        _stmt_stack[-1].append(value_168)
                        value_169 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_165, value_168)
                        value_170 = value_169
                        value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_170,))
                        _stmt_stack[-1].append(value_171)
                        local_t2p_l738_fd51c84d26_171 = value_171
                        _roots.scopes[-1].append(local_t2p_l738_fd51c84d26_171)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_173 = local_t2p_l738_fd51c84d26_171
                    value_174 = _Cell(value_173)
                    _stmt_stack[-1].append(value_174)
                    value_175 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_174)
                    if value_175:
                        value_177 = local_t2p_l728_caa1846780_30
                        value_178 = _Cell(value_177)
                        _stmt_stack[-1].append(value_178)
                        value_179 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_178)
                        _stmt_stack[-1].append(value_179)
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_181 = local_t2p_l724_f6c3da6884_14
                                value_182 = _Cell(value_181)
                                _stmt_stack[-1].append(value_182)
                                value_183 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_182)
                                _stmt_stack[-1].append(value_183)
                                local_t2p_l739_4aee615c49_183 = value_183
                                _roots.scopes[-1].append(local_t2p_l739_4aee615c49_183)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_185 = local_t2p_l739_4aee615c49_183
                            value_186 = value_185.tag
                            value_187 = value_186 == 0
                            value_188 = value_187
                            if not value_187:
                                value_189 = local_t2p_l739_4aee615c49_183
                                value_190 = value_189.tag
                                value_191 = value_190 == 1
                                value_188 = value_191
                            if value_188:
                                value_193 = _Cell("Number")
                                _stmt_stack[-1].append(value_193)
                                value_194 = _Cell(True)
                                _stmt_stack[-1].append(value_194)
                                value_195 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_193, value_194)
                                _stmt_stack[-1].append(value_195)
                                value_196 = _Cell(value_195)
                                _stmt_stack[-1].append(value_196)
                                value_197 = _Cell("NEGATIVE_INFINITY")
                                _stmt_stack[-1].append(value_197)
                                value_198 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_196, value_197)
                                _stmt_stack[-1].append(value_198)
                                value_192 = value_198
                            else:
                                value_199 = local_t2p_l739_4aee615c49_183
                                value_192 = value_199
                            value_200 = _roots.keep(value_192)
                        value_201 = _Cell(value_200)
                        _stmt_stack[-1].append(value_201)
                        value_202 = _Cell("Ge")
                        _stmt_stack[-1].append(value_202)
                        value_203 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_180, value_201, value_202)
                        value_204 = value_203
                        value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_204,))
                        _stmt_stack[-1].append(value_205)
                        value_176 = value_205
                    else:
                        value_206 = local_t2p_l738_fd51c84d26_171
                        value_176 = value_206
                    value_207 = _roots.keep(value_176)
                value_208 = _Cell(value_207)
                _stmt_stack[-1].append(value_208)
                value_209 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_157, value_208)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_210 = local_t2p_l731_e461b371ea_42
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_212 = local_t2p_l727_e2574c6b2b_26
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_213)
                        _stmt_stack[-1].append(value_214)
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        value_216 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_215)
                        value_217 = value_216
                        value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_217,))
                        _stmt_stack[-1].append(value_218)
                        value_219 = _Cell(value_218)
                        _stmt_stack[-1].append(value_219)
                        value_220 = "number"
                        value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_220,))
                        _stmt_stack[-1].append(value_221)
                        value_222 = _Cell(value_221)
                        _stmt_stack[-1].append(value_222)
                        value_223 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_219, value_222)
                        value_224 = value_223
                        value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_224,))
                        _stmt_stack[-1].append(value_225)
                        local_t2p_l740_230f100a43_225 = value_225
                        _roots.scopes[-1].append(local_t2p_l740_230f100a43_225)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_227 = local_t2p_l740_230f100a43_225
                    value_228 = _Cell(value_227)
                    _stmt_stack[-1].append(value_228)
                    value_229 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_228)
                    if value_229:
                        value_231 = local_t2p_l727_e2574c6b2b_26
                        value_232 = _Cell(value_231)
                        _stmt_stack[-1].append(value_232)
                        value_233 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_232)
                        _stmt_stack[-1].append(value_233)
                        value_234 = _Cell(value_233)
                        _stmt_stack[-1].append(value_234)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_235 = local_t2p_l725_4c74794d5e_18
                                value_236 = _Cell(value_235)
                                _stmt_stack[-1].append(value_236)
                                value_237 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_236)
                                _stmt_stack[-1].append(value_237)
                                local_t2p_l741_e8080ec6eb_237 = value_237
                                _roots.scopes[-1].append(local_t2p_l741_e8080ec6eb_237)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_239 = local_t2p_l741_e8080ec6eb_237
                            value_240 = value_239.tag
                            value_241 = value_240 == 0
                            value_242 = value_241
                            if not value_241:
                                value_243 = local_t2p_l741_e8080ec6eb_237
                                value_244 = value_243.tag
                                value_245 = value_244 == 1
                                value_242 = value_245
                            if value_242:
                                value_247 = _Cell("Number")
                                _stmt_stack[-1].append(value_247)
                                value_248 = _Cell(True)
                                _stmt_stack[-1].append(value_248)
                                value_249 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_247, value_248)
                                _stmt_stack[-1].append(value_249)
                                value_250 = _Cell(value_249)
                                _stmt_stack[-1].append(value_250)
                                value_251 = _Cell("POSITIVE_INFINITY")
                                _stmt_stack[-1].append(value_251)
                                value_252 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_250, value_251)
                                _stmt_stack[-1].append(value_252)
                                value_246 = value_252
                            else:
                                value_253 = local_t2p_l741_e8080ec6eb_237
                                value_246 = value_253
                            value_254 = _roots.keep(value_246)
                        value_255 = _Cell(value_254)
                        _stmt_stack[-1].append(value_255)
                        value_256 = _Cell("Le")
                        _stmt_stack[-1].append(value_256)
                        value_257 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_234, value_255, value_256)
                        value_258 = value_257
                        value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_258,))
                        _stmt_stack[-1].append(value_259)
                        value_230 = value_259
                    else:
                        value_260 = local_t2p_l740_230f100a43_225
                        value_230 = value_260
                    value_261 = _roots.keep(value_230)
                value_262 = _Cell(value_261)
                _stmt_stack[-1].append(value_262)
                value_263 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_211, value_262)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_264 = local_t2p_l732_e28acc78b3_46
                value_265 = _Cell(value_264)
                _stmt_stack[-1].append(value_265)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_266 = local_t2p_l720_5eb1284116_4.get()
                        _stmt_stack[-1].append(value_266)
                        value_267 = _Cell(value_266)
                        _stmt_stack[-1].append(value_267)
                        value_268 = _Cell("target")
                        _stmt_stack[-1].append(value_268)
                        value_269 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_267, value_268)
                        _stmt_stack[-1].append(value_269)
                        value_270 = _Cell(value_269)
                        _stmt_stack[-1].append(value_270)
                        value_271 = "draft-04"
                        value_272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_271,))
                        _stmt_stack[-1].append(value_272)
                        value_273 = _Cell(value_272)
                        _stmt_stack[-1].append(value_273)
                        value_274 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_270, value_273)
                        value_275 = value_274
                        value_276 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_275,))
                        _stmt_stack[-1].append(value_276)
                        local_t2p_l742_10aee942ea_276 = value_276
                        _roots.scopes[-1].append(local_t2p_l742_10aee942ea_276)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_278 = local_t2p_l742_10aee942ea_276
                    value_279 = _Cell(value_278)
                    _stmt_stack[-1].append(value_279)
                    value_280 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_279)
                    if value_280:
                        value_282 = local_t2p_l742_10aee942ea_276
                        value_281 = value_282
                    else:
                        value_283 = local_t2p_l720_5eb1284116_4.get()
                        _stmt_stack[-1].append(value_283)
                        value_284 = _Cell(value_283)
                        _stmt_stack[-1].append(value_284)
                        value_285 = _Cell("target")
                        _stmt_stack[-1].append(value_285)
                        value_286 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_284, value_285)
                        _stmt_stack[-1].append(value_286)
                        value_287 = _Cell(value_286)
                        _stmt_stack[-1].append(value_287)
                        value_288 = "openapi-3.0"
                        value_289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_288,))
                        _stmt_stack[-1].append(value_289)
                        value_290 = _Cell(value_289)
                        _stmt_stack[-1].append(value_290)
                        value_291 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_287, value_290)
                        value_292 = value_291
                        value_293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_292,))
                        _stmt_stack[-1].append(value_293)
                        value_281 = value_293
                    value_294 = _roots.keep(value_281)
                value_295 = _Cell(value_294)
                _stmt_stack[-1].append(value_295)
                value_296 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_265, value_295)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_297 = local_t2p_l730_a369769739_38
                value_298 = _Cell(value_297)
                _stmt_stack[-1].append(value_298)
                value_299 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_298)
                _stmt_stack[-1].append(value_299)
                value_300 = _Cell(value_299)
                _stmt_stack[-1].append(value_300)
                value_301 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_300)
                if value_301:
                    _stmt_stack.append([])
                    try:
                        value_302 = local_t2p_l732_e28acc78b3_46
                        value_303 = _Cell(value_302)
                        _stmt_stack[-1].append(value_303)
                        value_304 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_303)
                        _stmt_stack[-1].append(value_304)
                        value_305 = _Cell(value_304)
                        _stmt_stack[-1].append(value_305)
                        value_306 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_305)
                        if value_306:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_307 = local_t2p_l723_b1605f31d7_10.get()
                                        _stmt_stack[-1].append(value_307)
                                        value_308 = _Cell(value_307)
                                        _stmt_stack[-1].append(value_308)
                                        value_309 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_308)
                                        _stmt_stack[-1].append(value_309)
                                        local_t2p_l743_aba8945b7f_309 = value_309
                                        _roots.scopes[-1].append(local_t2p_l743_aba8945b7f_309)
                                    try:
                                        value_311 = "minimum"
                                        value_312 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_311,))
                                        local_t2p_l744_2ee26dfba0_312 = value_312
                                        _roots.scopes[-1].append(local_t2p_l744_2ee26dfba0_312)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_314 = local_t2p_l728_caa1846780_30
                                            value_315 = _Cell(value_314)
                                            _stmt_stack[-1].append(value_315)
                                            value_316 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_315)
                                            _stmt_stack[-1].append(value_316)
                                            local_t2p_l745_f8b0d923a9_316 = value_316
                                            _roots.scopes[-1].append(local_t2p_l745_f8b0d923a9_316)
                                        with _roots.heap.statement_context:
                                            value_318 = local_t2p_l743_aba8945b7f_309
                                            value_319 = _Cell(value_318)
                                            _stmt_stack[-1].append(value_319)
                                            value_320 = local_t2p_l744_2ee26dfba0_312
                                            value_321 = _Cell(value_320)
                                            _stmt_stack[-1].append(value_321)
                                            value_322 = local_t2p_l745_f8b0d923a9_316
                                            value_323 = _Cell(value_322)
                                            _stmt_stack[-1].append(value_323)
                                            value_324 = _Cell(True)
                                            _stmt_stack[-1].append(value_324)
                                            value_325 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_319, value_321, value_323, value_324)
                                        value_326 = local_t2p_l745_f8b0d923a9_316
                                        value_327 = value_326
                                    value_328 = _roots.keep(value_327)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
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
                                    with _roots.heap.statement_context:
                                        value_329 = local_t2p_l723_b1605f31d7_10.get()
                                        _stmt_stack[-1].append(value_329)
                                        value_330 = _Cell(value_329)
                                        _stmt_stack[-1].append(value_330)
                                        value_331 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_330)
                                        _stmt_stack[-1].append(value_331)
                                        local_t2p_l746_59fb67cb5d_331 = value_331
                                        _roots.scopes[-1].append(local_t2p_l746_59fb67cb5d_331)
                                    try:
                                        value_333 = "exclusiveMinimum"
                                        value_334 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_333,))
                                        local_t2p_l747_6887dac200_334 = value_334
                                        _roots.scopes[-1].append(local_t2p_l747_6887dac200_334)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        try:
                                            value_336 = True
                                            value_337 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_336,))
                                            local_t2p_l748_c69dc87999_337 = value_337
                                            _roots.scopes[-1].append(local_t2p_l748_c69dc87999_337)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_339 = local_t2p_l746_59fb67cb5d_331
                                            value_340 = _Cell(value_339)
                                            _stmt_stack[-1].append(value_340)
                                            value_341 = local_t2p_l747_6887dac200_334
                                            value_342 = _Cell(value_341)
                                            _stmt_stack[-1].append(value_342)
                                            value_343 = local_t2p_l748_c69dc87999_337
                                            value_344 = _Cell(value_343)
                                            _stmt_stack[-1].append(value_344)
                                            value_345 = _Cell(True)
                                            _stmt_stack[-1].append(value_345)
                                            value_346 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_340, value_342, value_344, value_345)
                                        value_347 = local_t2p_l748_c69dc87999_337
                                        value_348 = value_347
                                    value_349 = _roots.keep(value_348)
                            except (_Return, _Thrown) as _stmt_error:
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
                                    with _roots.heap.statement_context:
                                        value_350 = local_t2p_l723_b1605f31d7_10.get()
                                        _stmt_stack[-1].append(value_350)
                                        value_351 = _Cell(value_350)
                                        _stmt_stack[-1].append(value_351)
                                        value_352 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_351)
                                        _stmt_stack[-1].append(value_352)
                                        local_t2p_l749_43b5bcfde9_352 = value_352
                                        _roots.scopes[-1].append(local_t2p_l749_43b5bcfde9_352)
                                    try:
                                        value_354 = "exclusiveMinimum"
                                        value_355 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_354,))
                                        local_t2p_l750_a99328a5cb_355 = value_355
                                        _roots.scopes[-1].append(local_t2p_l750_a99328a5cb_355)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_357 = local_t2p_l728_caa1846780_30
                                            value_358 = _Cell(value_357)
                                            _stmt_stack[-1].append(value_358)
                                            value_359 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_358)
                                            _stmt_stack[-1].append(value_359)
                                            local_t2p_l751_0ff01b33b6_359 = value_359
                                            _roots.scopes[-1].append(local_t2p_l751_0ff01b33b6_359)
                                        with _roots.heap.statement_context:
                                            value_361 = local_t2p_l749_43b5bcfde9_352
                                            value_362 = _Cell(value_361)
                                            _stmt_stack[-1].append(value_362)
                                            value_363 = local_t2p_l750_a99328a5cb_355
                                            value_364 = _Cell(value_363)
                                            _stmt_stack[-1].append(value_364)
                                            value_365 = local_t2p_l751_0ff01b33b6_359
                                            value_366 = _Cell(value_365)
                                            _stmt_stack[-1].append(value_366)
                                            value_367 = _Cell(True)
                                            _stmt_stack[-1].append(value_367)
                                            value_368 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_362, value_364, value_366, value_367)
                                        value_369 = local_t2p_l751_0ff01b33b6_359
                                        value_370 = value_369
                                    value_371 = _roots.keep(value_370)
                            except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        value_372 = local_t2p_l724_f6c3da6884_14
                        value_373 = _Cell(value_372)
                        _stmt_stack[-1].append(value_373)
                        value_374 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_373)
                        _stmt_stack[-1].append(value_374)
                        value_375 = _Cell(value_374)
                        _stmt_stack[-1].append(value_375)
                        value_376 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_375)
                        value_377 = value_376
                        value_378 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_377,))
                        _stmt_stack[-1].append(value_378)
                        value_379 = _Cell(value_378)
                        _stmt_stack[-1].append(value_379)
                        value_380 = "number"
                        value_381 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_380,))
                        _stmt_stack[-1].append(value_381)
                        value_382 = _Cell(value_381)
                        _stmt_stack[-1].append(value_382)
                        value_383 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_379, value_382)
                        value_384 = value_383
                        value_385 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_384,))
                        _stmt_stack[-1].append(value_385)
                        value_386 = _Cell(value_385)
                        _stmt_stack[-1].append(value_386)
                        value_387 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_386)
                        if value_387:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_388 = local_t2p_l723_b1605f31d7_10.get()
                                        _stmt_stack[-1].append(value_388)
                                        value_389 = _Cell(value_388)
                                        _stmt_stack[-1].append(value_389)
                                        value_390 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_389)
                                        _stmt_stack[-1].append(value_390)
                                        local_t2p_l752_f592c34038_390 = value_390
                                        _roots.scopes[-1].append(local_t2p_l752_f592c34038_390)
                                    try:
                                        value_392 = "minimum"
                                        value_393 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_392,))
                                        local_t2p_l753_373fe7cb50_393 = value_393
                                        _roots.scopes[-1].append(local_t2p_l753_373fe7cb50_393)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_395 = local_t2p_l724_f6c3da6884_14
                                            value_396 = _Cell(value_395)
                                            _stmt_stack[-1].append(value_396)
                                            value_397 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_396)
                                            _stmt_stack[-1].append(value_397)
                                            local_t2p_l754_13cbea76dc_397 = value_397
                                            _roots.scopes[-1].append(local_t2p_l754_13cbea76dc_397)
                                        with _roots.heap.statement_context:
                                            value_399 = local_t2p_l752_f592c34038_390
                                            value_400 = _Cell(value_399)
                                            _stmt_stack[-1].append(value_400)
                                            value_401 = local_t2p_l753_373fe7cb50_393
                                            value_402 = _Cell(value_401)
                                            _stmt_stack[-1].append(value_402)
                                            value_403 = local_t2p_l754_13cbea76dc_397
                                            value_404 = _Cell(value_403)
                                            _stmt_stack[-1].append(value_404)
                                            value_405 = _Cell(True)
                                            _stmt_stack[-1].append(value_405)
                                            value_406 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_400, value_402, value_404, value_405)
                                        value_407 = local_t2p_l754_13cbea76dc_397
                                        value_408 = value_407
                                    value_409 = _roots.keep(value_408)
                            except (_Return, _Thrown) as _stmt_error:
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_410 = local_t2p_l731_e461b371ea_42
                value_411 = _Cell(value_410)
                _stmt_stack[-1].append(value_411)
                value_412 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_411)
                _stmt_stack[-1].append(value_412)
                value_413 = _Cell(value_412)
                _stmt_stack[-1].append(value_413)
                value_414 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_413)
                if value_414:
                    _stmt_stack.append([])
                    try:
                        value_415 = local_t2p_l732_e28acc78b3_46
                        value_416 = _Cell(value_415)
                        _stmt_stack[-1].append(value_416)
                        value_417 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_416)
                        _stmt_stack[-1].append(value_417)
                        value_418 = _Cell(value_417)
                        _stmt_stack[-1].append(value_418)
                        value_419 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_418)
                        if value_419:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_420 = local_t2p_l723_b1605f31d7_10.get()
                                        _stmt_stack[-1].append(value_420)
                                        value_421 = _Cell(value_420)
                                        _stmt_stack[-1].append(value_421)
                                        value_422 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_421)
                                        _stmt_stack[-1].append(value_422)
                                        local_t2p_l755_ee96717f92_422 = value_422
                                        _roots.scopes[-1].append(local_t2p_l755_ee96717f92_422)
                                    try:
                                        value_424 = "maximum"
                                        value_425 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_424,))
                                        local_t2p_l756_af3588b420_425 = value_425
                                        _roots.scopes[-1].append(local_t2p_l756_af3588b420_425)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_427 = local_t2p_l727_e2574c6b2b_26
                                            value_428 = _Cell(value_427)
                                            _stmt_stack[-1].append(value_428)
                                            value_429 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_428)
                                            _stmt_stack[-1].append(value_429)
                                            local_t2p_l757_7ae637eae5_429 = value_429
                                            _roots.scopes[-1].append(local_t2p_l757_7ae637eae5_429)
                                        with _roots.heap.statement_context:
                                            value_431 = local_t2p_l755_ee96717f92_422
                                            value_432 = _Cell(value_431)
                                            _stmt_stack[-1].append(value_432)
                                            value_433 = local_t2p_l756_af3588b420_425
                                            value_434 = _Cell(value_433)
                                            _stmt_stack[-1].append(value_434)
                                            value_435 = local_t2p_l757_7ae637eae5_429
                                            value_436 = _Cell(value_435)
                                            _stmt_stack[-1].append(value_436)
                                            value_437 = _Cell(True)
                                            _stmt_stack[-1].append(value_437)
                                            value_438 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_432, value_434, value_436, value_437)
                                        value_439 = local_t2p_l757_7ae637eae5_429
                                        value_440 = value_439
                                    value_441 = _roots.keep(value_440)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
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
                                    with _roots.heap.statement_context:
                                        value_442 = local_t2p_l723_b1605f31d7_10.get()
                                        _stmt_stack[-1].append(value_442)
                                        value_443 = _Cell(value_442)
                                        _stmt_stack[-1].append(value_443)
                                        value_444 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_443)
                                        _stmt_stack[-1].append(value_444)
                                        local_t2p_l758_dbb6fcd482_444 = value_444
                                        _roots.scopes[-1].append(local_t2p_l758_dbb6fcd482_444)
                                    try:
                                        value_446 = "exclusiveMaximum"
                                        value_447 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_446,))
                                        local_t2p_l759_cb36c8a1f3_447 = value_447
                                        _roots.scopes[-1].append(local_t2p_l759_cb36c8a1f3_447)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        try:
                                            value_449 = True
                                            value_450 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_449,))
                                            local_t2p_l760_affd952862_450 = value_450
                                            _roots.scopes[-1].append(local_t2p_l760_affd952862_450)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_452 = local_t2p_l758_dbb6fcd482_444
                                            value_453 = _Cell(value_452)
                                            _stmt_stack[-1].append(value_453)
                                            value_454 = local_t2p_l759_cb36c8a1f3_447
                                            value_455 = _Cell(value_454)
                                            _stmt_stack[-1].append(value_455)
                                            value_456 = local_t2p_l760_affd952862_450
                                            value_457 = _Cell(value_456)
                                            _stmt_stack[-1].append(value_457)
                                            value_458 = _Cell(True)
                                            _stmt_stack[-1].append(value_458)
                                            value_459 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_453, value_455, value_457, value_458)
                                        value_460 = local_t2p_l760_affd952862_450
                                        value_461 = value_460
                                    value_462 = _roots.keep(value_461)
                            except (_Return, _Thrown) as _stmt_error:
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
                                    with _roots.heap.statement_context:
                                        value_463 = local_t2p_l723_b1605f31d7_10.get()
                                        _stmt_stack[-1].append(value_463)
                                        value_464 = _Cell(value_463)
                                        _stmt_stack[-1].append(value_464)
                                        value_465 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_464)
                                        _stmt_stack[-1].append(value_465)
                                        local_t2p_l761_f1fa3d661f_465 = value_465
                                        _roots.scopes[-1].append(local_t2p_l761_f1fa3d661f_465)
                                    try:
                                        value_467 = "exclusiveMaximum"
                                        value_468 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_467,))
                                        local_t2p_l762_958dc011ef_468 = value_468
                                        _roots.scopes[-1].append(local_t2p_l762_958dc011ef_468)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_470 = local_t2p_l727_e2574c6b2b_26
                                            value_471 = _Cell(value_470)
                                            _stmt_stack[-1].append(value_471)
                                            value_472 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_471)
                                            _stmt_stack[-1].append(value_472)
                                            local_t2p_l763_8a8c0ae1d2_472 = value_472
                                            _roots.scopes[-1].append(local_t2p_l763_8a8c0ae1d2_472)
                                        with _roots.heap.statement_context:
                                            value_474 = local_t2p_l761_f1fa3d661f_465
                                            value_475 = _Cell(value_474)
                                            _stmt_stack[-1].append(value_475)
                                            value_476 = local_t2p_l762_958dc011ef_468
                                            value_477 = _Cell(value_476)
                                            _stmt_stack[-1].append(value_477)
                                            value_478 = local_t2p_l763_8a8c0ae1d2_472
                                            value_479 = _Cell(value_478)
                                            _stmt_stack[-1].append(value_479)
                                            value_480 = _Cell(True)
                                            _stmt_stack[-1].append(value_480)
                                            value_481 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_475, value_477, value_479, value_480)
                                        value_482 = local_t2p_l763_8a8c0ae1d2_472
                                        value_483 = value_482
                                    value_484 = _roots.keep(value_483)
                            except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        value_485 = local_t2p_l725_4c74794d5e_18
                        value_486 = _Cell(value_485)
                        _stmt_stack[-1].append(value_486)
                        value_487 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_486)
                        _stmt_stack[-1].append(value_487)
                        value_488 = _Cell(value_487)
                        _stmt_stack[-1].append(value_488)
                        value_489 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_488)
                        value_490 = value_489
                        value_491 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_490,))
                        _stmt_stack[-1].append(value_491)
                        value_492 = _Cell(value_491)
                        _stmt_stack[-1].append(value_492)
                        value_493 = "number"
                        value_494 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_493,))
                        _stmt_stack[-1].append(value_494)
                        value_495 = _Cell(value_494)
                        _stmt_stack[-1].append(value_495)
                        value_496 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_492, value_495)
                        value_497 = value_496
                        value_498 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_497,))
                        _stmt_stack[-1].append(value_498)
                        value_499 = _Cell(value_498)
                        _stmt_stack[-1].append(value_499)
                        value_500 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_499)
                        if value_500:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_501 = local_t2p_l723_b1605f31d7_10.get()
                                        _stmt_stack[-1].append(value_501)
                                        value_502 = _Cell(value_501)
                                        _stmt_stack[-1].append(value_502)
                                        value_503 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_502)
                                        _stmt_stack[-1].append(value_503)
                                        local_t2p_l764_cc48d4c60a_503 = value_503
                                        _roots.scopes[-1].append(local_t2p_l764_cc48d4c60a_503)
                                    try:
                                        value_505 = "maximum"
                                        value_506 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_505,))
                                        local_t2p_l765_375e29e749_506 = value_506
                                        _roots.scopes[-1].append(local_t2p_l765_375e29e749_506)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_508 = local_t2p_l725_4c74794d5e_18
                                            value_509 = _Cell(value_508)
                                            _stmt_stack[-1].append(value_509)
                                            value_510 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_509)
                                            _stmt_stack[-1].append(value_510)
                                            local_t2p_l766_b9767ceb6a_510 = value_510
                                            _roots.scopes[-1].append(local_t2p_l766_b9767ceb6a_510)
                                        with _roots.heap.statement_context:
                                            value_512 = local_t2p_l764_cc48d4c60a_503
                                            value_513 = _Cell(value_512)
                                            _stmt_stack[-1].append(value_513)
                                            value_514 = local_t2p_l765_375e29e749_506
                                            value_515 = _Cell(value_514)
                                            _stmt_stack[-1].append(value_515)
                                            value_516 = local_t2p_l766_b9767ceb6a_510
                                            value_517 = _Cell(value_516)
                                            _stmt_stack[-1].append(value_517)
                                            value_518 = _Cell(True)
                                            _stmt_stack[-1].append(value_518)
                                            value_519 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_513, value_515, value_517, value_518)
                                        value_520 = local_t2p_l766_b9767ceb6a_510
                                        value_521 = value_520
                                    value_522 = _roots.keep(value_521)
                            except (_Return, _Thrown) as _stmt_error:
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
            except (_Return, _Thrown) as _stmt_error:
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
                value_523 = local_t2p_l726_e7c44aaf9c_22
                value_524 = _Cell(value_523)
                _stmt_stack[-1].append(value_524)
                value_525 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_524)
                _stmt_stack[-1].append(value_525)
                value_526 = _Cell(value_525)
                _stmt_stack[-1].append(value_526)
                value_527 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_526)
                if value_527:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_528 = _Cell("divisors")
                            _stmt_stack[-1].append(value_528)
                            value_529 = _Cell(False)
                            _stmt_stack[-1].append(value_529)
                            value_530 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_528, value_529)
                            _stmt_stack[-1].append(value_530)
                            local_t2p_l767_4e0b331f2b_530 = _roots.bind(_Cell(value_530))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_532 = _Cell("first")
                            _stmt_stack[-1].append(value_532)
                            value_533 = _Cell(False)
                            _stmt_stack[-1].append(value_533)
                            value_534 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_532, value_533)
                            _stmt_stack[-1].append(value_534)
                            local_t2p_l768_78a200b398_534 = _roots.bind(_Cell(value_534))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_536 = _Cell("rest")
                            _stmt_stack[-1].append(value_536)
                            value_537 = _Cell(False)
                            _stmt_stack[-1].append(value_537)
                            value_538 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_536, value_537)
                            _stmt_stack[-1].append(value_538)
                            local_t2p_l769_9461ad846f_538 = _roots.bind(_Cell(value_538))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_540 = local_t2p_l767_4e0b331f2b_530.get()
                            _stmt_stack[-1].append(value_540)
                            value_541 = _Cell(value_540)
                            _stmt_stack[-1].append(value_541)
                            value_542 = _Cell("Set")
                            _stmt_stack[-1].append(value_542)
                            value_543 = _Cell(True)
                            _stmt_stack[-1].append(value_543)
                            value_544 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_542, value_543)
                            _stmt_stack[-1].append(value_544)
                            value_545 = _Cell(value_544)
                            _stmt_stack[-1].append(value_545)
                            with _roots.heap.scope_context:
                                try:
                                    value_546 = _Vector([], 0)
                                    local_t2p_l770_844ab64cac_546 = _roots.bind(_Cell(value_546))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_548 = _roots.keep(local_t2p_l770_844ab64cac_546)
                                value_549 = value_548
                            value_550 = _Cell(value_549)
                            _stmt_stack[-1].append(value_550)
                            value_551 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_545, value_550)
                            _stmt_stack[-1].append(value_551)
                            value_552 = _Cell(value_551)
                            _stmt_stack[-1].append(value_552)
                            value_553 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_541, value_552)
                        except (_Return, _Thrown) as _stmt_error:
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
                                    value_554 = local_t2p_l726_e7c44aaf9c_22
                                    value_555 = _Cell(value_554)
                                    _stmt_stack[-1].append(value_555)
                                    value_556 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_555)
                                    _stmt_stack[-1].append(value_556)
                                    value_557 = _Cell(value_556)
                                    _stmt_stack[-1].append(value_557)
                                    value_558 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_557)
                                    _stmt_stack[-1].append(value_558)
                                    local_t2p_l771_ef86241590_558 = _roots.bind(_Cell(value_558))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_560 = local_t2p_l771_ef86241590_558.get()
                                    _stmt_stack[-1].append(value_560)
                                    value_561 = _Cell(value_560)
                                    _stmt_stack[-1].append(value_561)
                                    value_562 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_562)
                                    value_563 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_561, value_562)
                                    local_t2p_l772_01e028b4d2_563 = value_563
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_565 = None
                                    try:
                                        try:
                                            def value_567():
                                                nonlocal local_t2p_l772_01e028b4d2_563
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_568 = local_t2p_l772_01e028b4d2_563
                                                            value_569 = value_568 >= 0.0
                                                            value_570 = value_569
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_570:
                                                            break
                                                        try:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_571 = local_t2p_l771_ef86241590_558.get()
                                                                    _stmt_stack[-1].append(value_571)
                                                                    value_572 = _Cell(value_571)
                                                                    _stmt_stack[-1].append(value_572)
                                                                    value_573 = local_t2p_l772_01e028b4d2_563
                                                                    value_574 = _Cell(value_573)
                                                                    _stmt_stack[-1].append(value_574)
                                                                    value_575 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_572, value_574)
                                                                    _stmt_stack[-1].append(value_575)
                                                                    local_t2p_l773_25a2d54c13_575 = _roots.bind(_Cell(value_575))
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_577 = _Cell("Number")
                                                                                    _stmt_stack[-1].append(value_577)
                                                                                    value_578 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_578)
                                                                                    value_579 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_577, value_578)
                                                                                    _stmt_stack[-1].append(value_579)
                                                                                    local_t2p_l774_f1bfee5ad1_579 = value_579
                                                                                    _roots.scopes[-1].append(local_t2p_l774_f1bfee5ad1_579)
                                                                                with _roots.heap.statement_context:
                                                                                    value_581 = local_t2p_l774_f1bfee5ad1_579
                                                                                    value_582 = _Cell(value_581)
                                                                                    _stmt_stack[-1].append(value_582)
                                                                                    value_583 = "isFinite"
                                                                                    value_584 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_583,))
                                                                                    _stmt_stack[-1].append(value_584)
                                                                                    value_585 = _Cell(value_584)
                                                                                    _stmt_stack[-1].append(value_585)
                                                                                    value_586 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_582, value_585)
                                                                                    _stmt_stack[-1].append(value_586)
                                                                                    local_t2p_l775_706758f197_586 = value_586
                                                                                    _roots.scopes[-1].append(local_t2p_l775_706758f197_586)
                                                                                with _roots.heap.statement_context:
                                                                                    value_588 = local_t2p_l774_f1bfee5ad1_579
                                                                                    value_589 = _Cell(value_588)
                                                                                    _stmt_stack[-1].append(value_589)
                                                                                    value_590 = local_t2p_l775_706758f197_586
                                                                                    value_591 = _Cell(value_590)
                                                                                    _stmt_stack[-1].append(value_591)
                                                                                    value_592 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_589, value_591)
                                                                                    _stmt_stack[-1].append(value_592)
                                                                                    local_t2p_l776_8a3d472d54_592 = value_592
                                                                                    _roots.scopes[-1].append(local_t2p_l776_8a3d472d54_592)
                                                                                value_594 = local_t2p_l776_8a3d472d54_592
                                                                                value_595 = _Cell(value_594)
                                                                                _stmt_stack[-1].append(value_595)
                                                                                value_596 = local_t2p_l774_f1bfee5ad1_579
                                                                                value_597 = _Cell(value_596)
                                                                                _stmt_stack[-1].append(value_597)
                                                                                value_598 = local_t2p_l775_706758f197_586
                                                                                value_599 = _Cell(value_598)
                                                                                _stmt_stack[-1].append(value_599)
                                                                                with _roots.heap.scope_context:
                                                                                    try:
                                                                                        value_600 = local_t2p_l773_25a2d54c13_575.get()
                                                                                        value_601 = _Cell(value_600)
                                                                                        value_602 = _Vector([value_601], 1)
                                                                                        local_t2p_l777_73013fae5a_602 = _roots.bind(_Cell(value_602))
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    value_604 = _roots.keep(local_t2p_l777_73013fae5a_602)
                                                                                    value_605 = value_604
                                                                                value_606 = _Cell(value_605)
                                                                                _stmt_stack[-1].append(value_606)
                                                                                value_607 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_595, value_597, value_599, value_606)
                                                                                _stmt_stack[-1].append(value_607)
                                                                                value_608 = value_607
                                                                            local_t2p_l778_53aa33fb10_608 = value_608
                                                                            _roots.scopes[-1].append(local_t2p_l778_53aa33fb10_608)
                                                                        value_610 = local_t2p_l778_53aa33fb10_608
                                                                        value_611 = _Cell(value_610)
                                                                        _stmt_stack[-1].append(value_611)
                                                                        value_612 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_611)
                                                                        if value_612:
                                                                            value_614 = local_t2p_l773_25a2d54c13_575.get()
                                                                            _stmt_stack[-1].append(value_614)
                                                                            value_615 = _Cell(value_614)
                                                                            _stmt_stack[-1].append(value_615)
                                                                            value_616 = 0.0
                                                                            value_617 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_616,))
                                                                            _stmt_stack[-1].append(value_617)
                                                                            value_618 = _Cell(value_617)
                                                                            _stmt_stack[-1].append(value_618)
                                                                            value_619 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_615, value_618)
                                                                            value_620 = not (value_619)
                                                                            value_621 = value_620
                                                                            value_622 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_621,))
                                                                            _stmt_stack[-1].append(value_622)
                                                                            value_613 = value_622
                                                                        else:
                                                                            value_623 = local_t2p_l778_53aa33fb10_608
                                                                            value_613 = value_623
                                                                        value_624 = _roots.keep(value_613)
                                                                    value_625 = _Cell(value_624)
                                                                    _stmt_stack[-1].append(value_625)
                                                                    value_626 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_625)
                                                                    if value_626:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_627 = local_t2p_l767_4e0b331f2b_530.get()
                                                                                    _stmt_stack[-1].append(value_627)
                                                                                    value_628 = _Cell(value_627)
                                                                                    _stmt_stack[-1].append(value_628)
                                                                                    value_629 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_628)
                                                                                    _stmt_stack[-1].append(value_629)
                                                                                    local_t2p_l779_c8c1da2317_629 = value_629
                                                                                    _roots.scopes[-1].append(local_t2p_l779_c8c1da2317_629)
                                                                                with _roots.heap.statement_context:
                                                                                    value_631 = local_t2p_l779_c8c1da2317_629
                                                                                    value_632 = _Cell(value_631)
                                                                                    _stmt_stack[-1].append(value_632)
                                                                                    value_633 = "add"
                                                                                    value_634 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_633,))
                                                                                    _stmt_stack[-1].append(value_634)
                                                                                    value_635 = _Cell(value_634)
                                                                                    _stmt_stack[-1].append(value_635)
                                                                                    value_636 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_632, value_635)
                                                                                    _stmt_stack[-1].append(value_636)
                                                                                    local_t2p_l780_fbfd6948bc_636 = value_636
                                                                                    _roots.scopes[-1].append(local_t2p_l780_fbfd6948bc_636)
                                                                                with _roots.heap.statement_context:
                                                                                    value_638 = local_t2p_l779_c8c1da2317_629
                                                                                    value_639 = _Cell(value_638)
                                                                                    _stmt_stack[-1].append(value_639)
                                                                                    value_640 = local_t2p_l780_fbfd6948bc_636
                                                                                    value_641 = _Cell(value_640)
                                                                                    _stmt_stack[-1].append(value_641)
                                                                                    value_642 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_639, value_641)
                                                                                    _stmt_stack[-1].append(value_642)
                                                                                    local_t2p_l781_c47e86511d_642 = value_642
                                                                                    _roots.scopes[-1].append(local_t2p_l781_c47e86511d_642)
                                                                                value_644 = local_t2p_l781_c47e86511d_642
                                                                                value_645 = _Cell(value_644)
                                                                                _stmt_stack[-1].append(value_645)
                                                                                value_646 = local_t2p_l779_c8c1da2317_629
                                                                                value_647 = _Cell(value_646)
                                                                                _stmt_stack[-1].append(value_647)
                                                                                value_648 = local_t2p_l780_fbfd6948bc_636
                                                                                value_649 = _Cell(value_648)
                                                                                _stmt_stack[-1].append(value_649)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        def value_650():
                                                                                            nonlocal local_t2p_l772_01e028b4d2_563
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_651 = _Cell("Math")
                                                                                                    _stmt_stack[-1].append(value_651)
                                                                                                    value_652 = _Cell(True)
                                                                                                    _stmt_stack[-1].append(value_652)
                                                                                                    value_653 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_651, value_652)
                                                                                                    _stmt_stack[-1].append(value_653)
                                                                                                    local_t2p_l782_9fb05ece17_653 = value_653
                                                                                                    _roots.scopes[-1].append(local_t2p_l782_9fb05ece17_653)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_655 = local_t2p_l782_9fb05ece17_653
                                                                                                    value_656 = _Cell(value_655)
                                                                                                    _stmt_stack[-1].append(value_656)
                                                                                                    value_657 = "abs"
                                                                                                    value_658 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_657,))
                                                                                                    _stmt_stack[-1].append(value_658)
                                                                                                    value_659 = _Cell(value_658)
                                                                                                    _stmt_stack[-1].append(value_659)
                                                                                                    value_660 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_656, value_659)
                                                                                                    _stmt_stack[-1].append(value_660)
                                                                                                    local_t2p_l783_2669cbf378_660 = value_660
                                                                                                    _roots.scopes[-1].append(local_t2p_l783_2669cbf378_660)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_662 = local_t2p_l782_9fb05ece17_653
                                                                                                    value_663 = _Cell(value_662)
                                                                                                    _stmt_stack[-1].append(value_663)
                                                                                                    value_664 = local_t2p_l783_2669cbf378_660
                                                                                                    value_665 = _Cell(value_664)
                                                                                                    _stmt_stack[-1].append(value_665)
                                                                                                    value_666 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_663, value_665)
                                                                                                    _stmt_stack[-1].append(value_666)
                                                                                                    local_t2p_l784_c1f4f6aa18_666 = value_666
                                                                                                    _roots.scopes[-1].append(local_t2p_l784_c1f4f6aa18_666)
                                                                                                value_668 = local_t2p_l784_c1f4f6aa18_666
                                                                                                value_669 = _Cell(value_668)
                                                                                                _stmt_stack[-1].append(value_669)
                                                                                                value_670 = local_t2p_l782_9fb05ece17_653
                                                                                                value_671 = _Cell(value_670)
                                                                                                _stmt_stack[-1].append(value_671)
                                                                                                value_672 = local_t2p_l783_2669cbf378_660
                                                                                                value_673 = _Cell(value_672)
                                                                                                _stmt_stack[-1].append(value_673)
                                                                                                with _roots.heap.scope_context:
                                                                                                    try:
                                                                                                        value_674 = local_t2p_l773_25a2d54c13_575.get()
                                                                                                        value_675 = _Cell(value_674)
                                                                                                        value_676 = _Vector([value_675], 1)
                                                                                                        local_t2p_l785_e1d90031cb_676 = _roots.bind(_Cell(value_676))
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    value_678 = _roots.keep(local_t2p_l785_e1d90031cb_676)
                                                                                                    value_679 = value_678
                                                                                                value_680 = _Cell(value_679)
                                                                                                _stmt_stack[-1].append(value_680)
                                                                                                value_681 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_669, value_671, value_673, value_680)
                                                                                                _stmt_stack[-1].append(value_681)
                                                                                                value_682 = value_681
                                                                                            return value_682
                                                                                        value_683 = _roots.keep(value_650())
                                                                                        value_684 = _Cell(value_683)
                                                                                        _stmt_stack[-1].append(value_684)
                                                                                        value_685 = _roots.keep(_Vector([value_684], 1))
                                                                                        local_t2p_l786_6ad99cade3_685 = _roots.bind(_Cell(value_685))
                                                                                    value_687 = _roots.keep(local_t2p_l786_6ad99cade3_685)
                                                                                    value_688 = value_687
                                                                                value_689 = _Cell(value_688)
                                                                                _stmt_stack[-1].append(value_689)
                                                                                value_690 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_645, value_647, value_649, value_689)
                                                                                _stmt_stack[-1].append(value_690)
                                                                                value_691 = value_690
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            value_692 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                                                                            _stmt_stack[-1].append(value_692)
                                                                            value_693 = _Cell(value_692)
                                                                            _stmt_stack[-1].append(value_693)
                                                                            value_694 = _Cell("handleUnrepresentable")
                                                                            _stmt_stack[-1].append(value_694)
                                                                            value_695 = _Cell("handleUnrepresentable")
                                                                            _stmt_stack[-1].append(value_695)
                                                                            value_696 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_693, value_694, value_695)
                                                                            _stmt_stack[-1].append(value_696)
                                                                            value_697 = _Cell(value_696)
                                                                            _stmt_stack[-1].append(value_697)
                                                                            value_698 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_698)
                                                                            value_699 = _Cell(value_698)
                                                                            _stmt_stack[-1].append(value_699)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_700 = local_t2p_l719_923b901014_3.get()
                                                                                    _stmt_stack[-1].append(value_700)
                                                                                    value_701 = _Cell(value_700)
                                                                                    _stmt_stack[-1].append(value_701)
                                                                                    value_702 = local_t2p_l720_5eb1284116_4.get()
                                                                                    _stmt_stack[-1].append(value_702)
                                                                                    value_703 = _Cell(value_702)
                                                                                    _stmt_stack[-1].append(value_703)
                                                                                    value_704 = local_t2p_l723_b1605f31d7_10.get()
                                                                                    _stmt_stack[-1].append(value_704)
                                                                                    value_705 = _Cell(value_704)
                                                                                    _stmt_stack[-1].append(value_705)
                                                                                    value_706 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_705)
                                                                                    _stmt_stack[-1].append(value_706)
                                                                                    value_707 = _Cell(value_706)
                                                                                    _stmt_stack[-1].append(value_707)
                                                                                    value_708 = local_t2p_l722_eadf510c11_6.get()
                                                                                    _stmt_stack[-1].append(value_708)
                                                                                    value_709 = _Cell(value_708)
                                                                                    _stmt_stack[-1].append(value_709)
                                                                                    value_710 = "A multipleOf divisor of "
                                                                                    value_711 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_710,))
                                                                                    _stmt_stack[-1].append(value_711)
                                                                                    value_712 = _Cell(value_711)
                                                                                    _stmt_stack[-1].append(value_712)
                                                                                    value_713 = local_t2p_l773_25a2d54c13_575.get()
                                                                                    _stmt_stack[-1].append(value_713)
                                                                                    value_714 = _Cell(value_713)
                                                                                    _stmt_stack[-1].append(value_714)
                                                                                    value_715 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_714)
                                                                                    _stmt_stack[-1].append(value_715)
                                                                                    value_716 = _Cell(value_715)
                                                                                    _stmt_stack[-1].append(value_716)
                                                                                    value_717 = " cannot be represented in JSON Schema"
                                                                                    value_718 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_717,))
                                                                                    _stmt_stack[-1].append(value_718)
                                                                                    value_719 = _Cell(value_718)
                                                                                    _stmt_stack[-1].append(value_719)
                                                                                    value_720 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_716, value_719)
                                                                                    _stmt_stack[-1].append(value_720)
                                                                                    value_721 = _Cell(value_720)
                                                                                    _stmt_stack[-1].append(value_721)
                                                                                    value_722 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_712, value_721)
                                                                                    _stmt_stack[-1].append(value_722)
                                                                                    value_723 = _Cell(value_722)
                                                                                    _stmt_stack[-1].append(value_723)
                                                                                    value_724 = _roots.keep(_Vector([value_701, value_703, value_707, value_709, value_723], 5))
                                                                                    local_t2p_l787_046bc2e8f1_724 = _roots.bind(_Cell(value_724))
                                                                                value_726 = _roots.keep(local_t2p_l787_046bc2e8f1_724)
                                                                                value_727 = value_726
                                                                            value_728 = _Cell(value_727)
                                                                            _stmt_stack[-1].append(value_728)
                                                                            value_729 = _Cell("handleUnrepresentable")
                                                                            _stmt_stack[-1].append(value_729)
                                                                            value_730 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_730)
                                                                            value_731 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_697, value_699, value_728, value_729, value_730)
                                                                            _stmt_stack[-1].append(value_731)
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_732 = local_t2p_l771_ef86241590_558.get()
                                                                _stmt_stack[-1].append(value_732)
                                                                value_733 = _Cell(value_732)
                                                                _stmt_stack[-1].append(value_733)
                                                                value_734 = local_t2p_l772_01e028b4d2_563
                                                                value_735 = value_734 + 1.0
                                                                value_736 = _Cell(value_735)
                                                                _stmt_stack[-1].append(value_736)
                                                                value_737 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_733, value_736)
                                                                local_t2p_l772_01e028b4d2_563 = value_737
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_567()
                                        except _Thrown as value_566:
                                            if value_566.type_key == "_exception_e18b50ad06c684":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l788_cc7389185a_737 = _roots.bind(_Cell(value_566.value))
                                                    with _roots.heap.statement_context:
                                                        value_739 = None
                                                        try:
                                                            try:
                                                                def value_741():
                                                                    nonlocal local_t2p_l772_01e028b4d2_563
                                                                    with _roots.heap.statement_context:
                                                                        value_742 = local_t2p_l771_ef86241590_558.get()
                                                                        _stmt_stack[-1].append(value_742)
                                                                        value_743 = _Cell(value_742)
                                                                        _stmt_stack[-1].append(value_743)
                                                                        value_744 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_743)
                                                                value_741()
                                                            except _Thrown as value_740:
                                                                if value_740.type_key == "_exception_e18b50ad06c684":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l789_b9b5eeef75_744 = _roots.bind(_Cell(value_740.value))
                                                                else:
                                                                    raise
                                                        except BaseException as value_740:
                                                            value_739 = value_740
                                                        if not isinstance(value_739, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_739):
                                                                    pass
                                                            except BaseException as value_740:
                                                                value_739 = value_740
                                                        if value_739 is not None:
                                                            raise value_739
                                                    with _roots.heap.statement_context:
                                                        value_746 = local_t2p_l788_cc7389185a_737.get()
                                                        _stmt_stack[-1].append(value_746)
                                                        raise _Thrown("_exception_e18b50ad06c684", value_746, True)
                                            else:
                                                raise
                                    except BaseException as value_566:
                                        value_565 = value_566
                                    if not isinstance(value_565, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_565):
                                                def value_747():
                                                    nonlocal local_t2p_l772_01e028b4d2_563
                                                    with _roots.heap.statement_context:
                                                        value_748 = local_t2p_l771_ef86241590_558.get()
                                                        _stmt_stack[-1].append(value_748)
                                                        value_749 = _Cell(value_748)
                                                        _stmt_stack[-1].append(value_749)
                                                        value_750 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_749)
                                                value_747()
                                        except BaseException as value_566:
                                            value_565 = value_566
                                    if value_565 is not None:
                                        raise value_565
                        _stmt_stack.append([])
                        try:
                            value_751 = local_t2p_l767_4e0b331f2b_530.get()
                            _stmt_stack[-1].append(value_751)
                            value_752 = _Cell(value_751)
                            _stmt_stack[-1].append(value_752)
                            value_753 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_752)
                            _stmt_stack[-1].append(value_753)
                            value_754 = _Cell(value_753)
                            _stmt_stack[-1].append(value_754)
                            value_755 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, value_754)
                            _stmt_stack[-1].append(value_755)
                            local_t2p_l790_c854a6275b_755 = _roots.bind(_Cell(value_755))
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_757 = local_t2p_l768_78a200b398_534.get()
                            _stmt_stack[-1].append(value_757)
                            value_758 = _Cell(value_757)
                            _stmt_stack[-1].append(value_758)
                            with _roots.heap.scope_context:
                                try:
                                    local_t2p_l791_77a3dcc44d_758 = _roots.bind(_Cell(None, False))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_760 = None
                                    try:
                                        try:
                                            def value_762():
                                                _stmt_stack.append([])
                                                try:
                                                    value_763 = local_t2p_l790_c854a6275b_755.get()
                                                    _stmt_stack[-1].append(value_763)
                                                    value_764 = _Cell(value_763)
                                                    _stmt_stack[-1].append(value_764)
                                                    value_765 = _Cell(0.0)
                                                    _stmt_stack[-1].append(value_765)
                                                    value_766 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_764, value_765)
                                                    _stmt_stack[-1].append(value_766)
                                                    local_t2p_l791_77a3dcc44d_758.value = value_766
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_762()
                                        except _Thrown as value_761:
                                            if value_761.type_key == "_exception_e18b50ad06c684":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l792_e80decd9ae_766 = _roots.bind(_Cell(value_761.value))
                                                    with _roots.heap.statement_context:
                                                        value_768 = None
                                                        try:
                                                            try:
                                                                def value_770():
                                                                    with _roots.heap.statement_context:
                                                                        value_771 = None
                                                                        try:
                                                                            try:
                                                                                with _roots.heap.statement_context:
                                                                                    value_773 = local_t2p_l790_c854a6275b_755.get()
                                                                                    _stmt_stack[-1].append(value_773)
                                                                                    value_774 = _Cell(value_773)
                                                                                    _stmt_stack[-1].append(value_774)
                                                                                    value_775 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_774)
                                                                            except _Thrown as value_772:
                                                                                if value_772.type_key == "_exception_e18b50ad06c684":
                                                                                    with _roots.heap.scope_context:
                                                                                        local_t2p_l793_344a959441_775 = _roots.bind(_Cell(value_772.value))
                                                                                else:
                                                                                    raise
                                                                        except BaseException as value_772:
                                                                            value_771 = value_772
                                                                        if not isinstance(value_771, (_Exit, _Abort)):
                                                                            try:
                                                                                with _Unwinding(state, value_771):
                                                                                    pass
                                                                            except BaseException as value_772:
                                                                                value_771 = value_772
                                                                        if value_771 is not None:
                                                                            raise value_771
                                                                value_770()
                                                            except _Thrown as value_769:
                                                                if value_769.type_key == "_exception_e18b50ad06c684":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l794_27b0d47a26_776 = _roots.bind(_Cell(value_769.value))
                                                                else:
                                                                    raise
                                                        except BaseException as value_769:
                                                            value_768 = value_769
                                                        if not isinstance(value_768, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_768):
                                                                    pass
                                                            except BaseException as value_769:
                                                                value_768 = value_769
                                                        if value_768 is not None:
                                                            raise value_768
                                                    with _roots.heap.statement_context:
                                                        value_778 = local_t2p_l792_e80decd9ae_766.get()
                                                        _stmt_stack[-1].append(value_778)
                                                        raise _Thrown("_exception_e18b50ad06c684", value_778, True)
                                            else:
                                                raise
                                    except BaseException as value_761:
                                        value_760 = value_761
                                    if not isinstance(value_760, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_760):
                                                pass
                                        except BaseException as value_761:
                                            value_760 = value_761
                                    if value_760 is not None:
                                        raise value_760
                                value_779 = local_t2p_l791_77a3dcc44d_758.get()
                                _stmt_stack[-1].append(value_779)
                                value_780 = value_779
                            value_781 = _Cell(value_780)
                            _stmt_stack[-1].append(value_781)
                            value_782 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_758, value_781)
                        with _roots.heap.statement_context:
                            value_783 = local_t2p_l769_9461ad846f_538.get()
                            _stmt_stack[-1].append(value_783)
                            value_784 = _Cell(value_783)
                            _stmt_stack[-1].append(value_784)
                            with _roots.heap.scope_context:
                                try:
                                    local_t2p_l795_04ea3e215e_784 = _roots.bind(_Cell(None, False))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_786 = None
                                    try:
                                        try:
                                            def value_788():
                                                _stmt_stack.append([])
                                                try:
                                                    value_789 = local_t2p_l790_c854a6275b_755.get()
                                                    _stmt_stack[-1].append(value_789)
                                                    value_790 = _Cell(value_789)
                                                    _stmt_stack[-1].append(value_790)
                                                    value_791 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_791)
                                                    value_792 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDestructureRest_398758__01a26f86ec(state, value_790, value_791)
                                                    _stmt_stack[-1].append(value_792)
                                                    local_t2p_l795_04ea3e215e_784.value = value_792
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_788()
                                        except _Thrown as value_787:
                                            if value_787.type_key == "_exception_e18b50ad06c684":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l796_5bc983b448_792 = _roots.bind(_Cell(value_787.value))
                                                    with _roots.heap.statement_context:
                                                        value_794 = None
                                                        try:
                                                            try:
                                                                def value_796():
                                                                    with _roots.heap.statement_context:
                                                                        value_797 = None
                                                                        try:
                                                                            try:
                                                                                with _roots.heap.statement_context:
                                                                                    value_799 = local_t2p_l790_c854a6275b_755.get()
                                                                                    _stmt_stack[-1].append(value_799)
                                                                                    value_800 = _Cell(value_799)
                                                                                    _stmt_stack[-1].append(value_800)
                                                                                    value_801 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_800)
                                                                            except _Thrown as value_798:
                                                                                if value_798.type_key == "_exception_e18b50ad06c684":
                                                                                    with _roots.heap.scope_context:
                                                                                        local_t2p_l797_4bfa0013d6_801 = _roots.bind(_Cell(value_798.value))
                                                                                else:
                                                                                    raise
                                                                        except BaseException as value_798:
                                                                            value_797 = value_798
                                                                        if not isinstance(value_797, (_Exit, _Abort)):
                                                                            try:
                                                                                with _Unwinding(state, value_797):
                                                                                    pass
                                                                            except BaseException as value_798:
                                                                                value_797 = value_798
                                                                        if value_797 is not None:
                                                                            raise value_797
                                                                value_796()
                                                            except _Thrown as value_795:
                                                                if value_795.type_key == "_exception_e18b50ad06c684":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l798_4cfe301086_802 = _roots.bind(_Cell(value_795.value))
                                                                else:
                                                                    raise
                                                        except BaseException as value_795:
                                                            value_794 = value_795
                                                        if not isinstance(value_794, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_794):
                                                                    pass
                                                            except BaseException as value_795:
                                                                value_794 = value_795
                                                        if value_794 is not None:
                                                            raise value_794
                                                    with _roots.heap.statement_context:
                                                        value_804 = local_t2p_l796_5bc983b448_792.get()
                                                        _stmt_stack[-1].append(value_804)
                                                        raise _Thrown("_exception_e18b50ad06c684", value_804, True)
                                            else:
                                                raise
                                    except BaseException as value_787:
                                        value_786 = value_787
                                    if not isinstance(value_786, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_786):
                                                pass
                                        except BaseException as value_787:
                                            value_786 = value_787
                                    if value_786 is not None:
                                        raise value_786
                                value_805 = local_t2p_l795_04ea3e215e_784.get()
                                _stmt_stack[-1].append(value_805)
                                value_806 = value_805
                            value_807 = _Cell(value_806)
                            _stmt_stack[-1].append(value_807)
                            value_808 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_784, value_807)
                        _stmt_stack.append([])
                        try:
                            value_809 = local_t2p_l790_c854a6275b_755.get()
                            _stmt_stack[-1].append(value_809)
                            value_810 = _Cell(value_809)
                            _stmt_stack[-1].append(value_810)
                            value_811 = _Cell(2.0)
                            _stmt_stack[-1].append(value_811)
                            value_812 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d(state, value_810, value_811)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_813 = local_t2p_l768_78a200b398_534.get()
                            _stmt_stack[-1].append(value_813)
                            value_814 = _Cell(value_813)
                            _stmt_stack[-1].append(value_814)
                            value_815 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_814)
                            _stmt_stack[-1].append(value_815)
                            value_816 = _Cell(value_815)
                            _stmt_stack[-1].append(value_816)
                            value_817 = _Cell("undefined")
                            _stmt_stack[-1].append(value_817)
                            value_818 = _Cell(True)
                            _stmt_stack[-1].append(value_818)
                            value_819 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_817, value_818)
                            _stmt_stack[-1].append(value_819)
                            value_820 = _Cell(value_819)
                            _stmt_stack[-1].append(value_820)
                            value_821 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_816, value_820)
                            value_822 = not (value_821)
                            value_823 = value_822
                            value_824 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_823,))
                            _stmt_stack[-1].append(value_824)
                            value_825 = _Cell(value_824)
                            _stmt_stack[-1].append(value_825)
                            value_826 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_825)
                            if value_826:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_827 = local_t2p_l723_b1605f31d7_10.get()
                                            _stmt_stack[-1].append(value_827)
                                            value_828 = _Cell(value_827)
                                            _stmt_stack[-1].append(value_828)
                                            value_829 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_828)
                                            _stmt_stack[-1].append(value_829)
                                            local_t2p_l799_63244c57b8_829 = _roots.bind(_Cell(value_829))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_831 = "multipleOf"
                                            value_832 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_831,))
                                            local_t2p_l800_01416cdfca_832 = _roots.bind(_Cell(value_832))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_834():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_835 = local_t2p_l768_78a200b398_534.get()
                                                    _stmt_stack[-1].append(value_835)
                                                    value_836 = _Cell(value_835)
                                                    _stmt_stack[-1].append(value_836)
                                                    value_837 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_836)
                                                    _stmt_stack[-1].append(value_837)
                                                    local_t2p_l801_04995216b3_837 = value_837
                                                    _roots.scopes[-1].append(local_t2p_l801_04995216b3_837)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_839 = local_t2p_l799_63244c57b8_829.get()
                                                    _stmt_stack[-1].append(value_839)
                                                    value_840 = _Cell(value_839)
                                                    _stmt_stack[-1].append(value_840)
                                                    value_841 = local_t2p_l800_01416cdfca_832.get()
                                                    _stmt_stack[-1].append(value_841)
                                                    value_842 = _Cell(value_841)
                                                    _stmt_stack[-1].append(value_842)
                                                    value_843 = local_t2p_l801_04995216b3_837
                                                    value_844 = _Cell(value_843)
                                                    _stmt_stack[-1].append(value_844)
                                                    value_845 = _Cell(True)
                                                    _stmt_stack[-1].append(value_845)
                                                    value_846 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_840, value_842, value_844, value_845)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_847 = local_t2p_l801_04995216b3_837
                                                value_848 = value_847
                                            return value_848
                                        value_849 = _roots.keep(value_834())
                                        value_850 = value_849
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_851 = local_t2p_l769_9461ad846f_538.get()
                            _stmt_stack[-1].append(value_851)
                            value_852 = _Cell(value_851)
                            _stmt_stack[-1].append(value_852)
                            value_853 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_852)
                            _stmt_stack[-1].append(value_853)
                            value_854 = _Cell(value_853)
                            _stmt_stack[-1].append(value_854)
                            value_855 = _Cell("length")
                            _stmt_stack[-1].append(value_855)
                            value_856 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_854, value_855)
                            _stmt_stack[-1].append(value_856)
                            value_857 = _Cell(value_856)
                            _stmt_stack[-1].append(value_857)
                            value_858 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_857)
                            if value_858:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_859 = local_t2p_l723_b1605f31d7_10.get()
                                            _stmt_stack[-1].append(value_859)
                                            value_860 = _Cell(value_859)
                                            _stmt_stack[-1].append(value_860)
                                            value_861 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_860)
                                            _stmt_stack[-1].append(value_861)
                                            local_t2p_l802_ff0ab0d4d6_861 = _roots.bind(_Cell(value_861))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_863 = "allOf"
                                            value_864 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_863,))
                                            local_t2p_l803_d977491218_864 = _roots.bind(_Cell(value_864))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_866():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_867 = _Vector([], 0)
                                                            local_t2p_l804_35ac0914a3_867 = _roots.bind(_Cell(value_867))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_869 = _roots.keep(local_t2p_l804_35ac0914a3_867)
                                                            value_870 = _Cell(value_869)
                                                            _stmt_stack[-1].append(value_870)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_871 = local_t2p_l723_b1605f31d7_10.get()
                                                                    _stmt_stack[-1].append(value_871)
                                                                    value_872 = _Cell(value_871)
                                                                    _stmt_stack[-1].append(value_872)
                                                                    value_873 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_872)
                                                                    _stmt_stack[-1].append(value_873)
                                                                    value_874 = _Cell(value_873)
                                                                    _stmt_stack[-1].append(value_874)
                                                                    value_875 = _Cell("allOf")
                                                                    _stmt_stack[-1].append(value_875)
                                                                    value_876 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_874, value_875)
                                                                    _stmt_stack[-1].append(value_876)
                                                                    local_t2p_l805_7b21692dbc_876 = value_876
                                                                    _roots.scopes[-1].append(local_t2p_l805_7b21692dbc_876)
                                                                value_878 = local_t2p_l805_7b21692dbc_876
                                                                value_879 = value_878.tag
                                                                value_880 = value_879 == 0
                                                                value_881 = value_880
                                                                if not value_880:
                                                                    value_882 = local_t2p_l805_7b21692dbc_876
                                                                    value_883 = value_882.tag
                                                                    value_884 = value_883 == 1
                                                                    value_881 = value_884
                                                                if value_881:
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_886 = _Vector([], 0)
                                                                            local_t2p_l806_16615175a1_886 = _roots.bind(_Cell(value_886))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_888 = _roots.keep(local_t2p_l806_16615175a1_886)
                                                                        value_889 = value_888
                                                                    value_890 = _Cell(value_889)
                                                                    _stmt_stack[-1].append(value_890)
                                                                    value_891 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_890)
                                                                    _stmt_stack[-1].append(value_891)
                                                                    value_885 = value_891
                                                                else:
                                                                    value_892 = local_t2p_l805_7b21692dbc_876
                                                                    value_885 = value_892
                                                                value_893 = _roots.keep(value_885)
                                                            value_894 = _Cell(value_893)
                                                            _stmt_stack[-1].append(value_894)
                                                            value_895 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_870, value_894)
                                                        with _roots.heap.statement_context:
                                                            value_896 = _roots.keep(local_t2p_l804_35ac0914a3_867)
                                                            value_897 = _Cell(value_896)
                                                            _stmt_stack[-1].append(value_897)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_898 = local_t2p_l769_9461ad846f_538.get()
                                                                    _stmt_stack[-1].append(value_898)
                                                                    value_899 = _Cell(value_898)
                                                                    _stmt_stack[-1].append(value_899)
                                                                    value_900 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_899)
                                                                    _stmt_stack[-1].append(value_900)
                                                                    local_t2p_l807_11a7516021_900 = value_900
                                                                    _roots.scopes[-1].append(local_t2p_l807_11a7516021_900)
                                                                with _roots.heap.statement_context:
                                                                    value_902 = local_t2p_l807_11a7516021_900
                                                                    value_903 = _Cell(value_902)
                                                                    _stmt_stack[-1].append(value_903)
                                                                    value_904 = "map"
                                                                    value_905 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_904,))
                                                                    _stmt_stack[-1].append(value_905)
                                                                    value_906 = _Cell(value_905)
                                                                    _stmt_stack[-1].append(value_906)
                                                                    value_907 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_903, value_906)
                                                                    _stmt_stack[-1].append(value_907)
                                                                    local_t2p_l808_fcfd6368a8_907 = value_907
                                                                    _roots.scopes[-1].append(local_t2p_l808_fcfd6368a8_907)
                                                                with _roots.heap.statement_context:
                                                                    value_909 = local_t2p_l807_11a7516021_900
                                                                    value_910 = _Cell(value_909)
                                                                    _stmt_stack[-1].append(value_910)
                                                                    value_911 = local_t2p_l808_fcfd6368a8_907
                                                                    value_912 = _Cell(value_911)
                                                                    _stmt_stack[-1].append(value_912)
                                                                    value_913 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_910, value_912)
                                                                    _stmt_stack[-1].append(value_913)
                                                                    local_t2p_l809_89e6ac0d34_913 = value_913
                                                                    _roots.scopes[-1].append(local_t2p_l809_89e6ac0d34_913)
                                                                value_915 = local_t2p_l809_89e6ac0d34_913
                                                                value_916 = _Cell(value_915)
                                                                _stmt_stack[-1].append(value_916)
                                                                value_917 = local_t2p_l807_11a7516021_900
                                                                value_918 = _Cell(value_917)
                                                                _stmt_stack[-1].append(value_918)
                                                                value_919 = local_t2p_l808_fcfd6368a8_907
                                                                value_920 = _Cell(value_919)
                                                                _stmt_stack[-1].append(value_920)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_921 = _Cell("")
                                                                        _stmt_stack[-1].append(value_921)
                                                                        value_922 = _Cell(1.0)
                                                                        _stmt_stack[-1].append(value_922)
                                                                        value_923 = _Cell("(m) => ({ multipleOf: m })")
                                                                        _stmt_stack[-1].append(value_923)
                                                                        value_924 = _Cell(False)
                                                                        _stmt_stack[-1].append(value_924)
                                                                        value_925 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_925)
                                                                        def value_926():
                                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                                return unit_f0724bffc3ee.fn____npm_cache_packages_e149b34141797f1bdf_b83686e0bd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                            def clone():
                                                                                return value_926()
                                                                            return _Function(unit_f0724bffc3ee.fn____npm_cache_packages_e149b34141797f1bdf_b83686e0bd, invoke, clone, state._function_code(unit_f0724bffc3ee.fn____npm_cache_packages_e149b34141797f1bdf_b83686e0bd), (state, ))
                                                                        value_927 = _roots.keep(value_926())
                                                                        value_928 = _Cell(value_927)
                                                                        _stmt_stack[-1].append(value_928)
                                                                        value_929 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_921, value_922, value_923, value_924, value_925, value_928)
                                                                        _stmt_stack[-1].append(value_929)
                                                                        value_930 = _Cell(value_929)
                                                                        _stmt_stack[-1].append(value_930)
                                                                        value_931 = _roots.keep(_Vector([value_930], 1))
                                                                        local_t2p_l810_81e3dd0f30_931 = _roots.bind(_Cell(value_931))
                                                                    value_933 = _roots.keep(local_t2p_l810_81e3dd0f30_931)
                                                                    value_934 = value_933
                                                                value_935 = _Cell(value_934)
                                                                _stmt_stack[-1].append(value_935)
                                                                value_936 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_916, value_918, value_920, value_935)
                                                                _stmt_stack[-1].append(value_936)
                                                                value_937 = value_936
                                                            value_938 = _Cell(value_937)
                                                            _stmt_stack[-1].append(value_938)
                                                            value_939 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_897, value_938)
                                                        value_940 = _roots.keep(local_t2p_l804_35ac0914a3_867)
                                                        value_941 = value_940
                                                    value_942 = _Cell(value_941)
                                                    _stmt_stack[-1].append(value_942)
                                                    value_943 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_942)
                                                    _stmt_stack[-1].append(value_943)
                                                    local_t2p_l811_dbc73851c1_943 = value_943
                                                    _roots.scopes[-1].append(local_t2p_l811_dbc73851c1_943)
                                                _stmt_stack.append([])
                                                try:
                                                    value_945 = local_t2p_l802_ff0ab0d4d6_861.get()
                                                    _stmt_stack[-1].append(value_945)
                                                    value_946 = _Cell(value_945)
                                                    _stmt_stack[-1].append(value_946)
                                                    value_947 = local_t2p_l803_d977491218_864.get()
                                                    _stmt_stack[-1].append(value_947)
                                                    value_948 = _Cell(value_947)
                                                    _stmt_stack[-1].append(value_948)
                                                    value_949 = local_t2p_l811_dbc73851c1_943
                                                    value_950 = _Cell(value_949)
                                                    _stmt_stack[-1].append(value_950)
                                                    value_951 = _Cell(True)
                                                    _stmt_stack[-1].append(value_951)
                                                    value_952 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_946, value_948, value_950, value_951)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_953 = local_t2p_l811_dbc73851c1_943
                                                value_954 = value_953
                                            return value_954
                                        value_955 = _roots.keep(value_866())
                                        value_956 = value_955
                            else:
                                pass
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_957 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_957)
                raise _Return(value_957)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_66253d3c9a = False
def fn____npm_cache_packages_e149b34141797f1bdf_66253d3c9a(state, local_t2p_l842_6642327029_0, local_t2p_l843_fa5e63dcb0_1, local_t2p_l844_629c53ca5e_2, local_t2p_l845_203952d32f_3, local_t2p_l846_4f06959680_4, local_t2p_l847_6e7a22aa7c_5, local_t2p_l848_a567c30fd7_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_66253d3c9a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_66253d3c9a, unit_1cd8e40752bf, unit_232313f05355, unit_5f1acd6a945c, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_66253d3c9a:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_66253d3c9a = True
    with state._heap.frame(state, (local_t2p_l842_6642327029_0, local_t2p_l843_fa5e63dcb0_1, local_t2p_l844_629c53ca5e_2, local_t2p_l845_203952d32f_3, local_t2p_l846_4f06959680_4, local_t2p_l847_6e7a22aa7c_5, local_t2p_l848_a567c30fd7_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("handleUnrepresentable")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("handleUnrepresentable")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_9, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                with _roots.heap.scope_context:
                    try:
                        value_16 = local_t2p_l845_203952d32f_3.get()
                        value_17 = _Cell(value_16)
                        value_18 = local_t2p_l846_4f06959680_4.get()
                        value_19 = _Cell(value_18)
                        value_20 = local_t2p_l847_6e7a22aa7c_5.get()
                        value_21 = _Cell(value_20)
                        value_22 = local_t2p_l848_a567c30fd7_6.get()
                        value_23 = _Cell(value_22)
                        value_24 = "Symbols cannot be represented in JSON Schema"
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                        value_26 = _Cell(value_25)
                        value_27 = _Vector([value_17, value_19, value_21, value_23, value_26], 5)
                        local_t2p_l849_f06c4e3c00_27 = _roots.bind(_Cell(value_27))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l849_f06c4e3c00_27)
                    value_30 = value_29
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("handleUnrepresentable")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_13, value_15, value_31, value_32, value_33)
                _stmt_stack[-1].append(value_34)
            except (_Return, _Thrown) as _stmt_error:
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
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_35)
                return value_35
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_033dc44d00 = False
def fn____npm_cache_packages_e149b34141797f1bdf_033dc44d00(state, local_t2p_l1111_d7942d751b_0, local_t2p_l1112_37cf3d75dc_1, local_t2p_l1113_b2a2107126_2, local_t2p_l1114_b0fac9944d_3, local_t2p_l1115_dbd1b89ee8_4, local_t2p_l1116_2736728410_5, local_t2p_l1117_af23be2dfd_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_033dc44d00"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_033dc44d00, unit_1cd8e40752bf, unit_232313f05355, unit_5f1acd6a945c, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_033dc44d00:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_033dc44d00 = True
    with state._heap.frame(state, (local_t2p_l1111_d7942d751b_0, local_t2p_l1112_37cf3d75dc_1, local_t2p_l1113_b2a2107126_2, local_t2p_l1114_b0fac9944d_3, local_t2p_l1115_dbd1b89ee8_4, local_t2p_l1116_2736728410_5, local_t2p_l1117_af23be2dfd_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("handleUnrepresentable")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("handleUnrepresentable")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_9, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                with _roots.heap.scope_context:
                    try:
                        value_16 = local_t2p_l1114_b0fac9944d_3.get()
                        value_17 = _Cell(value_16)
                        value_18 = local_t2p_l1115_dbd1b89ee8_4.get()
                        value_19 = _Cell(value_18)
                        value_20 = local_t2p_l1116_2736728410_5.get()
                        value_21 = _Cell(value_20)
                        value_22 = local_t2p_l1117_af23be2dfd_6.get()
                        value_23 = _Cell(value_22)
                        value_24 = "NaN cannot be represented in JSON Schema"
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                        value_26 = _Cell(value_25)
                        value_27 = _Vector([value_17, value_19, value_21, value_23, value_26], 5)
                        local_t2p_l1118_aebb9bd0d5_27 = _roots.bind(_Cell(value_27))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l1118_aebb9bd0d5_27)
                    value_30 = value_29
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("handleUnrepresentable")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_13, value_15, value_31, value_32, value_33)
                _stmt_stack[-1].append(value_34)
            except (_Return, _Thrown) as _stmt_error:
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
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_35)
                return value_35
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_220da8d990 = False
def fn____npm_cache_packages_e149b34141797f1bdf_220da8d990(state, local_t2p_l1198_5d4ea10ee2_0, local_t2p_l1199_490996e109_1, local_t2p_l1200_450631a926_2, local_t2p_l1201_bfcf2f5176_3, local_t2p_l1202_1dbed34ea7_4, local_t2p_l1203_39f90e2dc3_5, local_t2p_l1204_5d71d4aaad_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_220da8d990"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_220da8d990, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_220da8d990:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_220da8d990 = True
    with state._heap.frame(state, (local_t2p_l1198_5d4ea10ee2_0, local_t2p_l1199_490996e109_1, local_t2p_l1200_450631a926_2, local_t2p_l1201_bfcf2f5176_3, local_t2p_l1202_1dbed34ea7_4, local_t2p_l1203_39f90e2dc3_5, local_t2p_l1204_5d71d4aaad_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_8 = local_t2p_l1203_39f90e2dc3_5.get()
                        local_t2p_l1205_51ff5ca962_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l1205_51ff5ca962_8)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_10 = "type"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        local_t2p_l1206_497353d60a_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l1206_497353d60a_11)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_13 = "boolean"
                            value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                            local_t2p_l1207_58134b0d4f_14 = value_14
                            _roots.scopes[-1].append(local_t2p_l1207_58134b0d4f_14)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_16 = local_t2p_l1205_51ff5ca962_8
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = local_t2p_l1206_497353d60a_11
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = local_t2p_l1207_58134b0d4f_14
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(True)
                            _stmt_stack[-1].append(value_22)
                            value_23 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_17, value_19, value_21, value_22)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_24 = local_t2p_l1207_58134b0d4f_14
                        value_25 = value_24
                    value_26 = _roots.keep(value_25)
            except (_Return, _Thrown) as _stmt_error:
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
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_27)
                return value_27
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_818892bf4c = False
def fn____npm_cache_packages_e149b34141797f1bdf_818892bf4c(state, local_t2p_l1477_e6f7eae089_0, local_t2p_l1478_9de4f182bf_1, local_t2p_l1479_a540d97b25_2, local_t2p_l1480_981f205935_3, local_t2p_l1481_4fb054f1df_4, local_t2p_l1482_aa6db7a8dd_5, local_t2p_l1483_6c868bb847_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_818892bf4c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_818892bf4c, unit_c5fed1039dd5, unit_e3a01217c215
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_818892bf4c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_f as unit_e3a01217c215
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_818892bf4c = True
    with state._heap.frame(state, (local_t2p_l1477_e6f7eae089_0, local_t2p_l1478_9de4f182bf_1, local_t2p_l1479_a540d97b25_2, local_t2p_l1480_981f205935_3, local_t2p_l1481_4fb054f1df_4, local_t2p_l1482_aa6db7a8dd_5, local_t2p_l1483_6c868bb847_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1477_e6f7eae089_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1478_9de4f182bf_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1479_a540d97b25_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1483_6c868bb847_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1480_981f205935_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1481_4fb054f1df_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l1483_6c868bb847_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l1483_6c868bb847_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(1.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_e3a01217c215.fn____npm_cache_packages_e149b34141797f1bdf_5b6dbb01c6(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24, value_29)
                _stmt_stack[-1].append(value_30)
                _roots.operands[0].append(value_30)
                return value_30
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b5e01d76f2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b5e01d76f2(state, local_t2p_l1592_e56ce52d78_0, local_t2p_l1593_28a1848bf9_1, local_t2p_l1594_3dcc330c67_2, local_t2p_l1595_1da9b876fe_3, local_t2p_l1596_c4e2ed7e59_4, local_t2p_l1597_81ec187a82_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b5e01d76f2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b5e01d76f2, unit_232313f05355, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b5e01d76f2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b5e01d76f2 = True
    with state._heap.frame(state, (local_t2p_l1592_e56ce52d78_0, local_t2p_l1593_28a1848bf9_1, local_t2p_l1594_3dcc330c67_2, local_t2p_l1595_1da9b876fe_3, local_t2p_l1596_c4e2ed7e59_4, local_t2p_l1597_81ec187a82_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1596_c4e2ed7e59_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1592_e56ce52d78_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1597_81ec187a82_5.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_12, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_8, value_16)
                value_18 = not (value_17)
                value_19 = value_18
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_19,))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_72a78d629e = False
def fn____npm_cache_packages_e149b34141797f1bdf_72a78d629e(state, local_t2p_l1763_196a0fa073_0, local_t2p_l1764_761977bbe0_1, local_t2p_l1765_66a86edfd2_2, local_t2p_l1766_b803a03842_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_72a78d629e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_72a78d629e, unit_c5fed1039dd5, unit_f0724bffc3ee
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_72a78d629e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_a as unit_f0724bffc3ee
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_72a78d629e = True
    with state._heap.frame(state, (local_t2p_l1763_196a0fa073_0, local_t2p_l1764_761977bbe0_1, local_t2p_l1765_66a86edfd2_2, local_t2p_l1766_b803a03842_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1766_b803a03842_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1763_196a0fa073_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1764_761977bbe0_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1766_b803a03842_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1766_b803a03842_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1766_b803a03842_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l1766_b803a03842_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_f0724bffc3ee.fn____npm_cache_packages_e149b34141797f1bdf_8351613e9a(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
                _stmt_stack[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0c62b2b580 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0c62b2b580(state, local_t2p_l1767_da81caf929_0, local_t2p_l1768_42c9df9c34_1, local_t2p_l1769_49d1eccc2f_2, local_t2p_l1770_1bbe12fe52_3, local_t2p_l1771_dbf24c329b_4, local_t2p_l1772_72bdba7adb_5, local_t2p_l1773_d2f56b3abe_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0c62b2b580"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c62b2b580, unit_1cd8e40752bf, unit_232313f05355, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c62b2b580:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c62b2b580 = True
    with state._heap.frame(state, (local_t2p_l1767_da81caf929_0, local_t2p_l1768_42c9df9c34_1, local_t2p_l1769_49d1eccc2f_2, local_t2p_l1770_1bbe12fe52_3, local_t2p_l1771_dbf24c329b_4, local_t2p_l1772_72bdba7adb_5, local_t2p_l1773_d2f56b3abe_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("def")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1774_3bfeff7585_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1774_3bfeff7585_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("seen")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1775_97ccce7152_14 = value_14
                _roots.scopes[-1].append(local_t2p_l1775_97ccce7152_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l1774_3bfeff7585_10
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1770_1bbe12fe52_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("_zod")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("def")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_17, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("processSchema")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("processSchema")
                _stmt_stack[-1].append(value_30)
                value_31 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_28, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l1774_3bfeff7585_10
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell("innerType")
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_38, value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l1771_dbf24c329b_4.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l1773_d2f56b3abe_6.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _roots.keep(_Vector([value_41, value_43, value_45], 3))
                        local_t2p_l1776_f2ca7f733e_46 = _roots.bind(_Cell(value_46))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_48 = _roots.keep(local_t2p_l1776_f2ca7f733e_46)
                    value_49 = value_48
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("processSchema")
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(True)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_32, value_34, value_50, value_51, value_52)
                _stmt_stack[-1].append(value_53)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l1775_97ccce7152_14
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l1771_dbf24c329b_4.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell("seen")
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_57, value_58)
                        _stmt_stack[-1].append(value_59)
                        local_t2p_l1777_47f7a2cd25_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l1777_47f7a2cd25_59)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_61 = local_t2p_l1777_47f7a2cd25_59
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = "get"
                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_62, value_65)
                        _stmt_stack[-1].append(value_66)
                        local_t2p_l1778_85a84d4ab1_66 = value_66
                        _roots.scopes[-1].append(local_t2p_l1778_85a84d4ab1_66)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_68 = local_t2p_l1777_47f7a2cd25_59
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = local_t2p_l1778_85a84d4ab1_66
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_69, value_71)
                        _stmt_stack[-1].append(value_72)
                        local_t2p_l1779_f7c40e9cf6_72 = value_72
                        _roots.scopes[-1].append(local_t2p_l1779_f7c40e9cf6_72)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_74 = local_t2p_l1779_f7c40e9cf6_72
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = local_t2p_l1777_47f7a2cd25_59
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = local_t2p_l1778_85a84d4ab1_66
                    value_79 = _Cell(value_78)
                    _stmt_stack[-1].append(value_79)
                    with _roots.heap.scope_context:
                        try:
                            value_80 = local_t2p_l1770_1bbe12fe52_3.get()
                            value_81 = _Cell(value_80)
                            value_82 = _Vector([value_81], 1)
                            local_t2p_l1780_ea4bdc3f08_82 = _roots.bind(_Cell(value_82))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_84 = _roots.keep(local_t2p_l1780_ea4bdc3f08_82)
                        value_85 = value_84
                    value_86 = _Cell(value_85)
                    _stmt_stack[-1].append(value_86)
                    value_87 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_75, value_77, value_79, value_86)
                    _stmt_stack[-1].append(value_87)
                    value_88 = value_87
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_55, value_89)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_91 = local_t2p_l1775_97ccce7152_14
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_92)
                        _stmt_stack[-1].append(value_93)
                        local_t2p_l1781_1b4cc8ff69_93 = value_93
                        _roots.scopes[-1].append(local_t2p_l1781_1b4cc8ff69_93)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_95 = "ref"
                        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
                        local_t2p_l1782_c3dc9bbc4e_96 = value_96
                        _roots.scopes[-1].append(local_t2p_l1782_c3dc9bbc4e_96)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_98 = local_t2p_l1774_3bfeff7585_10
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = _Cell("innerType")
                            _stmt_stack[-1].append(value_102)
                            value_103 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_101, value_102)
                            _stmt_stack[-1].append(value_103)
                            local_t2p_l1783_c846255eaf_103 = value_103
                            _roots.scopes[-1].append(local_t2p_l1783_c846255eaf_103)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_105 = local_t2p_l1781_1b4cc8ff69_93
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = local_t2p_l1782_c3dc9bbc4e_96
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = local_t2p_l1783_c846255eaf_103
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(True)
                            _stmt_stack[-1].append(value_111)
                            value_112 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_106, value_108, value_110, value_111)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_113 = local_t2p_l1783_c846255eaf_103
                        value_114 = value_113
                    value_115 = _roots.keep(value_114)
            except (_Return, _Thrown) as _stmt_error:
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
                value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_116)
                return value_116
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6be031898a = False
def fn____npm_cache_packages_e149b34141797f1bdf_6be031898a(state, local_t2p_l1884_e2935acd67_0, local_t2p_l1885_76ecdb8310_1, local_t2p_l1886_7ac3c057ab_2, local_t2p_l1887_e8d24eeff2_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6be031898a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6be031898a, unit_c5fed1039dd5, unit_e3a01217c215
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6be031898a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_f as unit_e3a01217c215
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6be031898a = True
    with state._heap.frame(state, (local_t2p_l1884_e2935acd67_0, local_t2p_l1885_76ecdb8310_1, local_t2p_l1886_7ac3c057ab_2, local_t2p_l1887_e8d24eeff2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1887_e8d24eeff2_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1884_e2935acd67_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1885_76ecdb8310_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1887_e8d24eeff2_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1887_e8d24eeff2_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1887_e8d24eeff2_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l1887_e8d24eeff2_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_e3a01217c215.fn____npm_cache_packages_e149b34141797f1bdf_bc6321466a(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
                _stmt_stack[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c0bd7257da = False
def fn____npm_cache_packages_e149b34141797f1bdf_c0bd7257da(state, local_t2p_l1915_3f4f0d543f_0, local_t2p_l1916_6e9684e532_1, local_t2p_l1917_77e9bf6a1a_2, local_t2p_l1918_cd59199580_3, local_t2p_l1919_245eb2d1b6_4, local_t2p_l1920_54b69cf605_5, local_t2p_l1921_250bb7ad7b_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c0bd7257da"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c0bd7257da, unit_1cd8e40752bf, unit_232313f05355, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c0bd7257da:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c0bd7257da = True
    with state._heap.frame(state, (local_t2p_l1915_3f4f0d543f_0, local_t2p_l1916_6e9684e532_1, local_t2p_l1917_77e9bf6a1a_2, local_t2p_l1918_cd59199580_3, local_t2p_l1919_245eb2d1b6_4, local_t2p_l1920_54b69cf605_5, local_t2p_l1921_250bb7ad7b_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("def")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1922_623a4edd21_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1922_623a4edd21_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("seen")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1923_213ce400fc_14 = value_14
                _roots.scopes[-1].append(local_t2p_l1923_213ce400fc_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l1922_623a4edd21_10
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1918_cd59199580_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("_zod")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("def")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_17, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("processSchema")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("processSchema")
                _stmt_stack[-1].append(value_30)
                value_31 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_28, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l1922_623a4edd21_10
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell("innerType")
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_38, value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l1919_245eb2d1b6_4.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l1921_250bb7ad7b_6.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _roots.keep(_Vector([value_41, value_43, value_45], 3))
                        local_t2p_l1924_9bae484bcf_46 = _roots.bind(_Cell(value_46))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_48 = _roots.keep(local_t2p_l1924_9bae484bcf_46)
                    value_49 = value_48
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("processSchema")
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(True)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_32, value_34, value_50, value_51, value_52)
                _stmt_stack[-1].append(value_53)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l1923_213ce400fc_14
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l1919_245eb2d1b6_4.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell("seen")
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_57, value_58)
                        _stmt_stack[-1].append(value_59)
                        local_t2p_l1925_6dd74d721f_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l1925_6dd74d721f_59)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_61 = local_t2p_l1925_6dd74d721f_59
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = "get"
                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_62, value_65)
                        _stmt_stack[-1].append(value_66)
                        local_t2p_l1926_14e96e0839_66 = value_66
                        _roots.scopes[-1].append(local_t2p_l1926_14e96e0839_66)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_68 = local_t2p_l1925_6dd74d721f_59
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = local_t2p_l1926_14e96e0839_66
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_69, value_71)
                        _stmt_stack[-1].append(value_72)
                        local_t2p_l1927_99582d3672_72 = value_72
                        _roots.scopes[-1].append(local_t2p_l1927_99582d3672_72)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_74 = local_t2p_l1927_99582d3672_72
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = local_t2p_l1925_6dd74d721f_59
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = local_t2p_l1926_14e96e0839_66
                    value_79 = _Cell(value_78)
                    _stmt_stack[-1].append(value_79)
                    with _roots.heap.scope_context:
                        try:
                            value_80 = local_t2p_l1918_cd59199580_3.get()
                            value_81 = _Cell(value_80)
                            value_82 = _Vector([value_81], 1)
                            local_t2p_l1928_f233828936_82 = _roots.bind(_Cell(value_82))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_84 = _roots.keep(local_t2p_l1928_f233828936_82)
                        value_85 = value_84
                    value_86 = _Cell(value_85)
                    _stmt_stack[-1].append(value_86)
                    value_87 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_75, value_77, value_79, value_86)
                    _stmt_stack[-1].append(value_87)
                    value_88 = value_87
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_55, value_89)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_91 = local_t2p_l1923_213ce400fc_14
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_92)
                        _stmt_stack[-1].append(value_93)
                        local_t2p_l1929_4085aa7148_93 = value_93
                        _roots.scopes[-1].append(local_t2p_l1929_4085aa7148_93)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_95 = "ref"
                        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
                        local_t2p_l1930_d101fcf8e2_96 = value_96
                        _roots.scopes[-1].append(local_t2p_l1930_d101fcf8e2_96)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_98 = local_t2p_l1922_623a4edd21_10
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = _Cell("innerType")
                            _stmt_stack[-1].append(value_102)
                            value_103 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_101, value_102)
                            _stmt_stack[-1].append(value_103)
                            local_t2p_l1931_a8be34675c_103 = value_103
                            _roots.scopes[-1].append(local_t2p_l1931_a8be34675c_103)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_105 = local_t2p_l1929_4085aa7148_93
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = local_t2p_l1930_d101fcf8e2_96
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = local_t2p_l1931_a8be34675c_103
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(True)
                            _stmt_stack[-1].append(value_111)
                            value_112 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_106, value_108, value_110, value_111)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_113 = local_t2p_l1931_a8be34675c_103
                        value_114 = value_113
                    value_115 = _roots.keep(value_114)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_116 = local_t2p_l1920_54b69cf605_5.get()
                        local_t2p_l1932_807f741944_116 = value_116
                        _roots.scopes[-1].append(local_t2p_l1932_807f741944_116)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_118 = "readOnly"
                        value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_118,))
                        local_t2p_l1933_0e7d03d5a6_119 = value_119
                        _roots.scopes[-1].append(local_t2p_l1933_0e7d03d5a6_119)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_121 = True
                            value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_121,))
                            local_t2p_l1934_a5aa7af499_122 = value_122
                            _roots.scopes[-1].append(local_t2p_l1934_a5aa7af499_122)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_124 = local_t2p_l1932_807f741944_116
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = local_t2p_l1933_0e7d03d5a6_119
                            value_127 = _Cell(value_126)
                            _stmt_stack[-1].append(value_127)
                            value_128 = local_t2p_l1934_a5aa7af499_122
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = _Cell(True)
                            _stmt_stack[-1].append(value_130)
                            value_131 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_125, value_127, value_129, value_130)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_132 = local_t2p_l1934_a5aa7af499_122
                        value_133 = value_132
                    value_134 = _roots.keep(value_133)
            except (_Return, _Thrown) as _stmt_error:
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
                value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_135)
                return value_135
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_04e477fdab = False
def fn____npm_cache_packages_e149b34141797f1bdf_04e477fdab(state, local_t2p_l1935_873eb7d470_0, local_t2p_l1936_768769824c_1, local_t2p_l1937_6f7a999de9_2, local_t2p_l1938_52ba017917_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_04e477fdab"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_04e477fdab, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_04e477fdab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_04e477fdab = True
    with state._heap.frame(state, (local_t2p_l1935_873eb7d470_0, local_t2p_l1936_768769824c_1, local_t2p_l1937_6f7a999de9_2, local_t2p_l1938_52ba017917_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1938_52ba017917_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1935_873eb7d470_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1936_768769824c_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1938_52ba017917_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1938_52ba017917_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1938_52ba017917_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l1938_52ba017917_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = fn____npm_cache_packages_e149b34141797f1bdf_c0bd7257da(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
                _stmt_stack[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_31e37e2ff8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_31e37e2ff8(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_31e37e2ff8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_31e37e2ff8, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_31e37e2ff8:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_31e37e2ff8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("narrowBoth")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a72dbee8dd = False
def fn____npm_cache_packages_e149b34141797f1bdf_a72dbee8dd(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a72dbee8dd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a72dbee8dd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a72dbee8dd:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a72dbee8dd = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("bigintProcessor")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bcfdf96b6e = False
def fn____npm_cache_packages_e149b34141797f1bdf_bcfdf96b6e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bcfdf96b6e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bcfdf96b6e, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bcfdf96b6e:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bcfdf96b6e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("symbolProcessor")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7dcf4cf4ce = False
def fn____npm_cache_packages_e149b34141797f1bdf_7dcf4cf4ce(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7dcf4cf4ce"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7dcf4cf4ce, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7dcf4cf4ce:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7dcf4cf4ce = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("literalProcessor")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_83d49dd6bf = False
def fn____npm_cache_packages_e149b34141797f1bdf_83d49dd6bf(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_83d49dd6bf"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_83d49dd6bf, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_83d49dd6bf:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_83d49dd6bf = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("functionProcessor")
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
