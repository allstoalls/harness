# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_5f51a75998 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5f51a75998(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5f51a75998"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f51a75998, unit_001fbc40a058, unit_05c5b9600a1d, unit_19a025ef17d0, unit_1ecf3afdf6fe, unit_24be71d3a32a, unit_3b63b15b2615, unit_3d0c4d3b503e, unit_44e509802e36, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_782ed6e3d340, unit_98aa1c93a33f, unit_a3ec58c45c64, unit_a3f5c78ce292, unit_ac97b36f10d7, unit_c145ccf070f2, unit_cf0af30de88f, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563, unit_fe3700ffc78b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f51a75998:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_1 as unit_001fbc40a058
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_d as unit_19a025ef17d0
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_0 as unit_1ecf3afdf6fe
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_c as unit_24be71d3a32a
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_2 as unit_3b63b15b2615
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_3 as unit_44e509802e36
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_5 as unit_782ed6e3d340
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_6 as unit_98aa1c93a33f
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_7 as unit_a3ec58c45c64
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_4 as unit_ac97b36f10d7
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_b as unit_c145ccf070f2
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_9 as unit_fe3700ffc78b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f51a75998 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_60155db9a6.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l15_c11a0aeb31_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l15_c11a0aeb31_5)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l15_c11a0aeb31_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = "$constructor"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_8, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l16_0ee134e0ea_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l16_0ee134e0ea_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l15_c11a0aeb31_5
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l16_0ee134e0ea_12
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_15, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l17_abcbcd630c_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l17_abcbcd630c_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = local_t2p_l17_abcbcd630c_18
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = local_t2p_l15_c11a0aeb31_5
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l16_0ee134e0ea_12
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_26 = "$ZodCheck"
                            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell("")
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(2.0)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell("(inst, def) => {\n    var _a;\n    inst._zod ?? (inst._zod = {});\n    inst._zod.def = def;\n    (_a = inst._zod).onattach ?? (_a.onattach = []);\n}")
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(False)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(True)
                            _stmt_stack[-1].append(value_33)
                            def value_34():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return fn____npm_cache_packages_e149b34141797f1bdf_9e6fd711d6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_34()
                                return _Function(fn____npm_cache_packages_e149b34141797f1bdf_9e6fd711d6, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_9e6fd711d6), (state, ))
                            value_35 = _roots.keep(value_34())
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_29, value_30, value_31, value_32, value_33, value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _roots.keep(_Vector([value_28, value_38], 2))
                            local_t2p_l18_8601e4b9fd_39 = _roots.bind(_Cell(value_39))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_41 = _roots.keep(local_t2p_l18_8601e4b9fd_39)
                        value_42 = value_41
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_21, value_23, value_25, value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = value_44
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_46)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = state.global____npm_cache_packages_e149b34141797f1bdf_9cfa64eddc.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("_whenHasSize")
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(1.0)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell("(payload) => {\n    const val = payload.value;\n    return !util.nullish(val) && val.size !== undefined;\n}")
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(False)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(True)
                _stmt_stack[-1].append(value_54)
                def value_55():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_24be71d3a32a.fn____npm_cache_packages_e149b34141797f1bdf_c5965e54f9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_55()
                    return _Function(unit_24be71d3a32a.fn____npm_cache_packages_e149b34141797f1bdf_c5965e54f9, invoke, clone, state._function_code(unit_24be71d3a32a.fn____npm_cache_packages_e149b34141797f1bdf_c5965e54f9), (state, ))
                value_56 = _roots.keep(value_55())
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_50, value_51, value_52, value_53, value_54, value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_49, value_59)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_61 = state.global____npm_cache_packages_e149b34141797f1bdf_96892c0266.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell("_whenHasLength")
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(1.0)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell("(payload) => {\n    const val = payload.value;\n    return !util.nullish(val) && val.length !== undefined;\n}")
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(False)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(True)
                _stmt_stack[-1].append(value_67)
                def value_68():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_782ed6e3d340.fn____npm_cache_packages_e149b34141797f1bdf_628aaa8901(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_68()
                    return _Function(unit_782ed6e3d340.fn____npm_cache_packages_e149b34141797f1bdf_628aaa8901, invoke, clone, state._function_code(unit_782ed6e3d340.fn____npm_cache_packages_e149b34141797f1bdf_628aaa8901), (state, ))
                value_69 = _roots.keep(value_68())
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_63, value_64, value_65, value_66, value_67, value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_62, value_72)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_74 = state.global____npm_cache_packages_e149b34141797f1bdf_bef6bccabc.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_76 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_76)
                        local_t2p_l19_4c1a73dcb3_76 = value_76
                        _roots.scopes[-1].append(local_t2p_l19_4c1a73dcb3_76)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_78 = local_t2p_l19_4c1a73dcb3_76
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell("number")
                        _stmt_stack[-1].append(value_80)
                        value_81 = "number"
                        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_79, value_80, value_83)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_85 = local_t2p_l19_4c1a73dcb3_76
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell("bigint")
                        _stmt_stack[-1].append(value_87)
                        value_88 = "bigint"
                        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_88,))
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_86, value_87, value_90)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_92 = local_t2p_l19_4c1a73dcb3_76
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell("object")
                        _stmt_stack[-1].append(value_94)
                        value_95 = "date"
                        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_93, value_94, value_97)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_99 = local_t2p_l19_4c1a73dcb3_76
                    value_100 = value_99
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_75, value_101)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_103 = state.global____npm_cache_packages_e149b34141797f1bdf_161d37c9f5.get()
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_105 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_106)
                        _stmt_stack[-1].append(value_107)
                        local_t2p_l20_414de710bd_107 = value_107
                        _roots.scopes[-1].append(local_t2p_l20_414de710bd_107)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_109 = local_t2p_l20_414de710bd_107
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = "$constructor"
                        value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_110, value_113)
                        _stmt_stack[-1].append(value_114)
                        local_t2p_l21_5df930dc86_114 = value_114
                        _roots.scopes[-1].append(local_t2p_l21_5df930dc86_114)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_116 = local_t2p_l20_414de710bd_107
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = local_t2p_l21_5df930dc86_114
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_117, value_119)
                        _stmt_stack[-1].append(value_120)
                        local_t2p_l22_ac72df1520_120 = value_120
                        _roots.scopes[-1].append(local_t2p_l22_ac72df1520_120)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_122 = local_t2p_l22_ac72df1520_120
                    value_123 = _Cell(value_122)
                    _stmt_stack[-1].append(value_123)
                    value_124 = local_t2p_l20_414de710bd_107
                    value_125 = _Cell(value_124)
                    _stmt_stack[-1].append(value_125)
                    value_126 = local_t2p_l21_5df930dc86_114
                    value_127 = _Cell(value_126)
                    _stmt_stack[-1].append(value_127)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_128 = "$ZodCheckLessThan"
                            value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_128,))
                            _stmt_stack[-1].append(value_129)
                            value_130 = _Cell(value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = _Cell("")
                            _stmt_stack[-1].append(value_131)
                            value_132 = _Cell(2.0)
                            _stmt_stack[-1].append(value_132)
                            value_133 = _Cell("(inst, def) => {\n    $ZodCheck.init(inst, def);\n    const origin = numericOriginMap[typeof def.value];\n    inst._zod.check = (payload) => {\n        if (def.inclusive ? payload.value <= def.value : payload.value < def.value) {\n            return;\n        }\n        payload.issues.push({\n            origin: numericOriginMap[typeof payload.value] ?? origin,\n            code: \"too_big\",\n            maximum: typeof def.value === \"object\" ? def.value.getTime() : def.value,\n            input: payload.value,\n            inclusive: def.inclusive,\n            inst,\n            continue: !def.abort,\n        });\n    };\n}")
                            _stmt_stack[-1].append(value_133)
                            value_134 = _Cell(False)
                            _stmt_stack[-1].append(value_134)
                            value_135 = _Cell(True)
                            _stmt_stack[-1].append(value_135)
                            def value_136():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_001fbc40a058.fn____npm_cache_packages_e149b34141797f1bdf_e2ea08b54b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_136()
                                return _Function(unit_001fbc40a058.fn____npm_cache_packages_e149b34141797f1bdf_e2ea08b54b, invoke, clone, state._function_code(unit_001fbc40a058.fn____npm_cache_packages_e149b34141797f1bdf_e2ea08b54b), (state, ))
                            value_137 = _roots.keep(value_136())
                            value_138 = _Cell(value_137)
                            _stmt_stack[-1].append(value_138)
                            value_139 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_131, value_132, value_133, value_134, value_135, value_138)
                            _stmt_stack[-1].append(value_139)
                            value_140 = _Cell(value_139)
                            _stmt_stack[-1].append(value_140)
                            value_141 = _roots.keep(_Vector([value_130, value_140], 2))
                            local_t2p_l23_70c7383ef8_141 = _roots.bind(_Cell(value_141))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_143 = _roots.keep(local_t2p_l23_70c7383ef8_141)
                        value_144 = value_143
                    value_145 = _Cell(value_144)
                    _stmt_stack[-1].append(value_145)
                    value_146 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_123, value_125, value_127, value_145)
                    _stmt_stack[-1].append(value_146)
                    value_147 = value_146
                value_148 = _Cell(value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_104, value_148)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_150 = state.global____npm_cache_packages_e149b34141797f1bdf_92cc225bb4.get()
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_152 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell(value_152)
                        _stmt_stack[-1].append(value_153)
                        value_154 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_153)
                        _stmt_stack[-1].append(value_154)
                        local_t2p_l24_80c640f929_154 = value_154
                        _roots.scopes[-1].append(local_t2p_l24_80c640f929_154)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_156 = local_t2p_l24_80c640f929_154
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = "$constructor"
                        value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_158,))
                        _stmt_stack[-1].append(value_159)
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_157, value_160)
                        _stmt_stack[-1].append(value_161)
                        local_t2p_l25_e68f9c066f_161 = value_161
                        _roots.scopes[-1].append(local_t2p_l25_e68f9c066f_161)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_163 = local_t2p_l24_80c640f929_154
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = local_t2p_l25_e68f9c066f_161
                        value_166 = _Cell(value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_164, value_166)
                        _stmt_stack[-1].append(value_167)
                        local_t2p_l26_3953cfda15_167 = value_167
                        _roots.scopes[-1].append(local_t2p_l26_3953cfda15_167)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_169 = local_t2p_l26_3953cfda15_167
                    value_170 = _Cell(value_169)
                    _stmt_stack[-1].append(value_170)
                    value_171 = local_t2p_l24_80c640f929_154
                    value_172 = _Cell(value_171)
                    _stmt_stack[-1].append(value_172)
                    value_173 = local_t2p_l25_e68f9c066f_161
                    value_174 = _Cell(value_173)
                    _stmt_stack[-1].append(value_174)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_175 = "$ZodCheckGreaterThan"
                            value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_175,))
                            _stmt_stack[-1].append(value_176)
                            value_177 = _Cell(value_176)
                            _stmt_stack[-1].append(value_177)
                            value_178 = _Cell("")
                            _stmt_stack[-1].append(value_178)
                            value_179 = _Cell(2.0)
                            _stmt_stack[-1].append(value_179)
                            value_180 = _Cell("(inst, def) => {\n    $ZodCheck.init(inst, def);\n    const origin = numericOriginMap[typeof def.value];\n    inst._zod.check = (payload) => {\n        if (def.inclusive ? payload.value >= def.value : payload.value > def.value) {\n            return;\n        }\n        payload.issues.push({\n            origin: numericOriginMap[typeof payload.value] ?? origin,\n            code: \"too_small\",\n            minimum: typeof def.value === \"object\" ? def.value.getTime() : def.value,\n            input: payload.value,\n            inclusive: def.inclusive,\n            inst,\n            continue: !def.abort,\n        });\n    };\n}")
                            _stmt_stack[-1].append(value_180)
                            value_181 = _Cell(False)
                            _stmt_stack[-1].append(value_181)
                            value_182 = _Cell(True)
                            _stmt_stack[-1].append(value_182)
                            def value_183():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_98aa1c93a33f.fn____npm_cache_packages_e149b34141797f1bdf_7463801738(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_183()
                                return _Function(unit_98aa1c93a33f.fn____npm_cache_packages_e149b34141797f1bdf_7463801738, invoke, clone, state._function_code(unit_98aa1c93a33f.fn____npm_cache_packages_e149b34141797f1bdf_7463801738), (state, ))
                            value_184 = _roots.keep(value_183())
                            value_185 = _Cell(value_184)
                            _stmt_stack[-1].append(value_185)
                            value_186 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_178, value_179, value_180, value_181, value_182, value_185)
                            _stmt_stack[-1].append(value_186)
                            value_187 = _Cell(value_186)
                            _stmt_stack[-1].append(value_187)
                            value_188 = _roots.keep(_Vector([value_177, value_187], 2))
                            local_t2p_l27_bbe1d21ecf_188 = _roots.bind(_Cell(value_188))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_190 = _roots.keep(local_t2p_l27_bbe1d21ecf_188)
                        value_191 = value_190
                    value_192 = _Cell(value_191)
                    _stmt_stack[-1].append(value_192)
                    value_193 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_170, value_172, value_174, value_192)
                    _stmt_stack[-1].append(value_193)
                    value_194 = value_193
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_151, value_195)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_197 = state.global____npm_cache_packages_e149b34141797f1bdf_2b50fbc14c.get()
                _stmt_stack[-1].append(value_197)
                value_198 = _Cell(value_197)
                _stmt_stack[-1].append(value_198)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_199 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                        _stmt_stack[-1].append(value_199)
                        value_200 = _Cell(value_199)
                        _stmt_stack[-1].append(value_200)
                        value_201 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_200)
                        _stmt_stack[-1].append(value_201)
                        local_t2p_l28_fa5f01525c_201 = value_201
                        _roots.scopes[-1].append(local_t2p_l28_fa5f01525c_201)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_203 = local_t2p_l28_fa5f01525c_201
                        value_204 = _Cell(value_203)
                        _stmt_stack[-1].append(value_204)
                        value_205 = "$constructor"
                        value_206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_205,))
                        _stmt_stack[-1].append(value_206)
                        value_207 = _Cell(value_206)
                        _stmt_stack[-1].append(value_207)
                        value_208 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_204, value_207)
                        _stmt_stack[-1].append(value_208)
                        local_t2p_l29_4c5d1997b2_208 = value_208
                        _roots.scopes[-1].append(local_t2p_l29_4c5d1997b2_208)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_210 = local_t2p_l28_fa5f01525c_201
                        value_211 = _Cell(value_210)
                        _stmt_stack[-1].append(value_211)
                        value_212 = local_t2p_l29_4c5d1997b2_208
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_211, value_213)
                        _stmt_stack[-1].append(value_214)
                        local_t2p_l30_f4b3324412_214 = value_214
                        _roots.scopes[-1].append(local_t2p_l30_f4b3324412_214)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_216 = local_t2p_l30_f4b3324412_214
                    value_217 = _Cell(value_216)
                    _stmt_stack[-1].append(value_217)
                    value_218 = local_t2p_l28_fa5f01525c_201
                    value_219 = _Cell(value_218)
                    _stmt_stack[-1].append(value_219)
                    value_220 = local_t2p_l29_4c5d1997b2_208
                    value_221 = _Cell(value_220)
                    _stmt_stack[-1].append(value_221)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_222 = "$ZodCheckMultipleOf"
                            value_223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_222,))
                            _stmt_stack[-1].append(value_223)
                            value_224 = _Cell(value_223)
                            _stmt_stack[-1].append(value_224)
                            value_225 = _Cell("")
                            _stmt_stack[-1].append(value_225)
                            value_226 = _Cell(2.0)
                            _stmt_stack[-1].append(value_226)
                            value_227 = _Cell("(inst, def) => {\n    $ZodCheck.init(inst, def);\n    inst._zod.check = (payload) => {\n        if (typeof payload.value !== typeof def.value)\n            throw new Error(\"Cannot mix number and bigint in multiple_of check.\");\n        const isMultiple = typeof payload.value === \"bigint\"\n            ? // `value % 0n` throws, and nothing is a multiple of zero — the number branch already fails this way via NaN\n                def.value !== BigInt(0) && payload.value % def.value === BigInt(0)\n            : util.floatSafeRemainder(payload.value, def.value) === 0;\n        if (isMultiple)\n            return;\n        payload.issues.push({\n            origin: typeof payload.value,\n            code: \"not_multiple_of\",\n            divisor: def.value,\n            input: payload.value,\n            inst,\n            continue: !def.abort,\n        });\n    };\n}")
                            _stmt_stack[-1].append(value_227)
                            value_228 = _Cell(False)
                            _stmt_stack[-1].append(value_228)
                            value_229 = _Cell(True)
                            _stmt_stack[-1].append(value_229)
                            def value_230():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_3b63b15b2615.fn____npm_cache_packages_e149b34141797f1bdf_8d6ba78673(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_230()
                                return _Function(unit_3b63b15b2615.fn____npm_cache_packages_e149b34141797f1bdf_8d6ba78673, invoke, clone, state._function_code(unit_3b63b15b2615.fn____npm_cache_packages_e149b34141797f1bdf_8d6ba78673), (state, ))
                            value_231 = _roots.keep(value_230())
                            value_232 = _Cell(value_231)
                            _stmt_stack[-1].append(value_232)
                            value_233 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_225, value_226, value_227, value_228, value_229, value_232)
                            _stmt_stack[-1].append(value_233)
                            value_234 = _Cell(value_233)
                            _stmt_stack[-1].append(value_234)
                            value_235 = _roots.keep(_Vector([value_224, value_234], 2))
                            local_t2p_l31_c45a39a612_235 = _roots.bind(_Cell(value_235))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_237 = _roots.keep(local_t2p_l31_c45a39a612_235)
                        value_238 = value_237
                    value_239 = _Cell(value_238)
                    _stmt_stack[-1].append(value_239)
                    value_240 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_217, value_219, value_221, value_239)
                    _stmt_stack[-1].append(value_240)
                    value_241 = value_240
                value_242 = _Cell(value_241)
                _stmt_stack[-1].append(value_242)
                value_243 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_198, value_242)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_244 = state.global____npm_cache_packages_e149b34141797f1bdf_c025ea91e1.get()
                _stmt_stack[-1].append(value_244)
                value_245 = _Cell(value_244)
                _stmt_stack[-1].append(value_245)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_246 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                        _stmt_stack[-1].append(value_246)
                        value_247 = _Cell(value_246)
                        _stmt_stack[-1].append(value_247)
                        value_248 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_247)
                        _stmt_stack[-1].append(value_248)
                        local_t2p_l32_adacdc6612_248 = value_248
                        _roots.scopes[-1].append(local_t2p_l32_adacdc6612_248)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_250 = local_t2p_l32_adacdc6612_248
                        value_251 = _Cell(value_250)
                        _stmt_stack[-1].append(value_251)
                        value_252 = "$constructor"
                        value_253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_252,))
                        _stmt_stack[-1].append(value_253)
                        value_254 = _Cell(value_253)
                        _stmt_stack[-1].append(value_254)
                        value_255 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_251, value_254)
                        _stmt_stack[-1].append(value_255)
                        local_t2p_l33_2273933e52_255 = value_255
                        _roots.scopes[-1].append(local_t2p_l33_2273933e52_255)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_257 = local_t2p_l32_adacdc6612_248
                        value_258 = _Cell(value_257)
                        _stmt_stack[-1].append(value_258)
                        value_259 = local_t2p_l33_2273933e52_255
                        value_260 = _Cell(value_259)
                        _stmt_stack[-1].append(value_260)
                        value_261 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_258, value_260)
                        _stmt_stack[-1].append(value_261)
                        local_t2p_l34_ff37ecc8ca_261 = value_261
                        _roots.scopes[-1].append(local_t2p_l34_ff37ecc8ca_261)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_263 = local_t2p_l34_ff37ecc8ca_261
                    value_264 = _Cell(value_263)
                    _stmt_stack[-1].append(value_264)
                    value_265 = local_t2p_l32_adacdc6612_248
                    value_266 = _Cell(value_265)
                    _stmt_stack[-1].append(value_266)
                    value_267 = local_t2p_l33_2273933e52_255
                    value_268 = _Cell(value_267)
                    _stmt_stack[-1].append(value_268)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_269 = "$ZodCheckNumberFormat"
                            value_270 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_269,))
                            _stmt_stack[-1].append(value_270)
                            value_271 = _Cell(value_270)
                            _stmt_stack[-1].append(value_271)
                            value_272 = _Cell("")
                            _stmt_stack[-1].append(value_272)
                            value_273 = _Cell(2.0)
                            _stmt_stack[-1].append(value_273)
                            value_274 = _Cell("(inst, def) => {\n    $ZodCheck.init(inst, def); // no format checks\n    def.format = def.format || \"float64\";\n    const isInt = def.format?.includes(\"int\");\n    const origin = isInt ? \"int\" : \"number\";\n    const [minimum, maximum] = util.NUMBER_FORMAT_RANGES[def.format];\n    inst._zod.check = (payload) => {\n        const input = payload.value;\n        if (isInt) {\n            if (!Number.isInteger(input)) {\n                // invalid_format issue\n                // payload.issues.push({\n                //   expected: def.format,\n                //   format: def.format,\n                //   code: \"invalid_format\",\n                //   input,\n                //   inst,\n                // });\n                // invalid_type issue\n                payload.issues.push({\n                    expected: origin,\n                    format: def.format,\n                    code: \"invalid_type\",\n                    continue: false,\n                    input,\n                    inst,\n                });\n                return;\n                // not_multiple_of issue\n                // payload.issues.push({\n                //   code: \"not_multiple_of\",\n                //   origin: \"number\",\n                //   input,\n                //   inst,\n                //   divisor: 1,\n                // });\n            }\n            if (!Number.isSafeInteger(input)) {\n                if (input > 0) {\n                    // too_big\n                    payload.issues.push({\n                        input,\n                        code: \"too_big\",\n                        maximum: Number.MAX_SAFE_INTEGER,\n                        note: \"Integers must be within the safe integer range.\",\n                        inst,\n                        origin,\n                        inclusive: true,\n                        continue: !def.abort,\n                    });\n                }\n                else {\n                    // too_small\n                    payload.issues.push({\n                        input,\n                        code: \"too_small\",\n                        minimum: Number.MIN_SAFE_INTEGER,\n                        note: \"Integers must be within the safe integer range.\",\n                        inst,\n                        origin,\n                        inclusive: true,\n                        continue: !def.abort,\n                    });\n                }\n                return;\n            }\n        }\n        if (input < minimum) {\n            payload.issues.push({\n                origin: \"number\",\n                input,\n                code: \"too_small\",\n                minimum,\n                inclusive: true,\n                inst,\n                continue: !def.abort,\n            });\n        }\n        if (input > maximum) {\n            payload.issues.push({\n                origin: \"number\",\n                input,\n                code: \"too_big\",\n                maximum,\n                inclusive: true,\n                inst,\n                continue: !def.abort,\n            });\n        }\n    };\n}")
                            _stmt_stack[-1].append(value_274)
                            value_275 = _Cell(False)
                            _stmt_stack[-1].append(value_275)
                            value_276 = _Cell(True)
                            _stmt_stack[-1].append(value_276)
                            def value_277():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_24be71d3a32a.fn____npm_cache_packages_e149b34141797f1bdf_6c5736477f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_277()
                                return _Function(unit_24be71d3a32a.fn____npm_cache_packages_e149b34141797f1bdf_6c5736477f, invoke, clone, state._function_code(unit_24be71d3a32a.fn____npm_cache_packages_e149b34141797f1bdf_6c5736477f), (state, ))
                            value_278 = _roots.keep(value_277())
                            value_279 = _Cell(value_278)
                            _stmt_stack[-1].append(value_279)
                            value_280 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_272, value_273, value_274, value_275, value_276, value_279)
                            _stmt_stack[-1].append(value_280)
                            value_281 = _Cell(value_280)
                            _stmt_stack[-1].append(value_281)
                            value_282 = _roots.keep(_Vector([value_271, value_281], 2))
                            local_t2p_l35_b2aa569bbd_282 = _roots.bind(_Cell(value_282))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_284 = _roots.keep(local_t2p_l35_b2aa569bbd_282)
                        value_285 = value_284
                    value_286 = _Cell(value_285)
                    _stmt_stack[-1].append(value_286)
                    value_287 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_264, value_266, value_268, value_286)
                    _stmt_stack[-1].append(value_287)
                    value_288 = value_287
                value_289 = _Cell(value_288)
                _stmt_stack[-1].append(value_289)
                value_290 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_245, value_289)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_291 = state.global____npm_cache_packages_e149b34141797f1bdf_99231a9a88.get()
                _stmt_stack[-1].append(value_291)
                value_292 = _Cell(value_291)
                _stmt_stack[-1].append(value_292)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_293 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                        _stmt_stack[-1].append(value_293)
                        value_294 = _Cell(value_293)
                        _stmt_stack[-1].append(value_294)
                        value_295 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_294)
                        _stmt_stack[-1].append(value_295)
                        local_t2p_l36_817f2a98e4_295 = value_295
                        _roots.scopes[-1].append(local_t2p_l36_817f2a98e4_295)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_297 = local_t2p_l36_817f2a98e4_295
                        value_298 = _Cell(value_297)
                        _stmt_stack[-1].append(value_298)
                        value_299 = "$constructor"
                        value_300 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_299,))
                        _stmt_stack[-1].append(value_300)
                        value_301 = _Cell(value_300)
                        _stmt_stack[-1].append(value_301)
                        value_302 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_298, value_301)
                        _stmt_stack[-1].append(value_302)
                        local_t2p_l37_91a9f6584d_302 = value_302
                        _roots.scopes[-1].append(local_t2p_l37_91a9f6584d_302)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_304 = local_t2p_l36_817f2a98e4_295
                        value_305 = _Cell(value_304)
                        _stmt_stack[-1].append(value_305)
                        value_306 = local_t2p_l37_91a9f6584d_302
                        value_307 = _Cell(value_306)
                        _stmt_stack[-1].append(value_307)
                        value_308 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_305, value_307)
                        _stmt_stack[-1].append(value_308)
                        local_t2p_l38_1ba6fabe56_308 = value_308
                        _roots.scopes[-1].append(local_t2p_l38_1ba6fabe56_308)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_310 = local_t2p_l38_1ba6fabe56_308
                    value_311 = _Cell(value_310)
                    _stmt_stack[-1].append(value_311)
                    value_312 = local_t2p_l36_817f2a98e4_295
                    value_313 = _Cell(value_312)
                    _stmt_stack[-1].append(value_313)
                    value_314 = local_t2p_l37_91a9f6584d_302
                    value_315 = _Cell(value_314)
                    _stmt_stack[-1].append(value_315)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_316 = "$ZodCheckBigIntFormat"
                            value_317 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_316,))
                            _stmt_stack[-1].append(value_317)
                            value_318 = _Cell(value_317)
                            _stmt_stack[-1].append(value_318)
                            value_319 = _Cell("")
                            _stmt_stack[-1].append(value_319)
                            value_320 = _Cell(2.0)
                            _stmt_stack[-1].append(value_320)
                            value_321 = _Cell("(inst, def) => {\n    $ZodCheck.init(inst, def); // no format checks\n    const [minimum, maximum] = util.BIGINT_FORMAT_RANGES[def.format];\n    inst._zod.check = (payload) => {\n        const input = payload.value;\n        if (input < minimum) {\n            payload.issues.push({\n                origin: \"bigint\",\n                input,\n                code: \"too_small\",\n                minimum: minimum,\n                inclusive: true,\n                inst,\n                continue: !def.abort,\n            });\n        }\n        if (input > maximum) {\n            payload.issues.push({\n                origin: \"bigint\",\n                input,\n                code: \"too_big\",\n                maximum,\n                inclusive: true,\n                inst,\n                continue: !def.abort,\n            });\n        }\n    };\n}")
                            _stmt_stack[-1].append(value_321)
                            value_322 = _Cell(False)
                            _stmt_stack[-1].append(value_322)
                            value_323 = _Cell(True)
                            _stmt_stack[-1].append(value_323)
                            def value_324():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_782ed6e3d340.fn____npm_cache_packages_e149b34141797f1bdf_0a36619b8c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_324()
                                return _Function(unit_782ed6e3d340.fn____npm_cache_packages_e149b34141797f1bdf_0a36619b8c, invoke, clone, state._function_code(unit_782ed6e3d340.fn____npm_cache_packages_e149b34141797f1bdf_0a36619b8c), (state, ))
                            value_325 = _roots.keep(value_324())
                            value_326 = _Cell(value_325)
                            _stmt_stack[-1].append(value_326)
                            value_327 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_319, value_320, value_321, value_322, value_323, value_326)
                            _stmt_stack[-1].append(value_327)
                            value_328 = _Cell(value_327)
                            _stmt_stack[-1].append(value_328)
                            value_329 = _roots.keep(_Vector([value_318, value_328], 2))
                            local_t2p_l39_f5e4bdac94_329 = _roots.bind(_Cell(value_329))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_331 = _roots.keep(local_t2p_l39_f5e4bdac94_329)
                        value_332 = value_331
                    value_333 = _Cell(value_332)
                    _stmt_stack[-1].append(value_333)
                    value_334 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_311, value_313, value_315, value_333)
                    _stmt_stack[-1].append(value_334)
                    value_335 = value_334
                value_336 = _Cell(value_335)
                _stmt_stack[-1].append(value_336)
                value_337 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_292, value_336)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_338 = state.global____npm_cache_packages_e149b34141797f1bdf_266bb858a8.get()
                _stmt_stack[-1].append(value_338)
                value_339 = _Cell(value_338)
                _stmt_stack[-1].append(value_339)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_340 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                        _stmt_stack[-1].append(value_340)
                        value_341 = _Cell(value_340)
                        _stmt_stack[-1].append(value_341)
                        value_342 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_341)
                        _stmt_stack[-1].append(value_342)
                        local_t2p_l40_8779ef86a9_342 = value_342
                        _roots.scopes[-1].append(local_t2p_l40_8779ef86a9_342)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_344 = local_t2p_l40_8779ef86a9_342
                        value_345 = _Cell(value_344)
                        _stmt_stack[-1].append(value_345)
                        value_346 = "$constructor"
                        value_347 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_346,))
                        _stmt_stack[-1].append(value_347)
                        value_348 = _Cell(value_347)
                        _stmt_stack[-1].append(value_348)
                        value_349 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_345, value_348)
                        _stmt_stack[-1].append(value_349)
                        local_t2p_l41_2e65edf862_349 = value_349
                        _roots.scopes[-1].append(local_t2p_l41_2e65edf862_349)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_351 = local_t2p_l40_8779ef86a9_342
                        value_352 = _Cell(value_351)
                        _stmt_stack[-1].append(value_352)
                        value_353 = local_t2p_l41_2e65edf862_349
                        value_354 = _Cell(value_353)
                        _stmt_stack[-1].append(value_354)
                        value_355 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_352, value_354)
                        _stmt_stack[-1].append(value_355)
                        local_t2p_l42_cf6373f4d7_355 = value_355
                        _roots.scopes[-1].append(local_t2p_l42_cf6373f4d7_355)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_357 = local_t2p_l42_cf6373f4d7_355
                    value_358 = _Cell(value_357)
                    _stmt_stack[-1].append(value_358)
                    value_359 = local_t2p_l40_8779ef86a9_342
                    value_360 = _Cell(value_359)
                    _stmt_stack[-1].append(value_360)
                    value_361 = local_t2p_l41_2e65edf862_349
                    value_362 = _Cell(value_361)
                    _stmt_stack[-1].append(value_362)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_363 = "$ZodCheckMaxSize"
                            value_364 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_363,))
                            _stmt_stack[-1].append(value_364)
                            value_365 = _Cell(value_364)
                            _stmt_stack[-1].append(value_365)
                            value_366 = _Cell("")
                            _stmt_stack[-1].append(value_366)
                            value_367 = _Cell(2.0)
                            _stmt_stack[-1].append(value_367)
                            value_368 = _Cell("(inst, def) => {\n    var _a;\n    $ZodCheck.init(inst, def);\n    (_a = inst._zod.def).when ?? (_a.when = _whenHasSize);\n    inst._zod.check = (payload) => {\n        const input = payload.value;\n        const size = input.size;\n        if (size <= def.maximum)\n            return;\n        payload.issues.push({\n            origin: util.getSizableOrigin(input),\n            code: \"too_big\",\n            maximum: def.maximum,\n            inclusive: true,\n            input,\n            inst,\n            continue: !def.abort,\n        });\n    };\n}")
                            _stmt_stack[-1].append(value_368)
                            value_369 = _Cell(False)
                            _stmt_stack[-1].append(value_369)
                            value_370 = _Cell(True)
                            _stmt_stack[-1].append(value_370)
                            def value_371():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return fn____npm_cache_packages_e149b34141797f1bdf_f1a1bb40ba(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_371()
                                return _Function(fn____npm_cache_packages_e149b34141797f1bdf_f1a1bb40ba, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_f1a1bb40ba), (state, ))
                            value_372 = _roots.keep(value_371())
                            value_373 = _Cell(value_372)
                            _stmt_stack[-1].append(value_373)
                            value_374 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_366, value_367, value_368, value_369, value_370, value_373)
                            _stmt_stack[-1].append(value_374)
                            value_375 = _Cell(value_374)
                            _stmt_stack[-1].append(value_375)
                            value_376 = _roots.keep(_Vector([value_365, value_375], 2))
                            local_t2p_l43_afdf41e8b9_376 = _roots.bind(_Cell(value_376))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_378 = _roots.keep(local_t2p_l43_afdf41e8b9_376)
                        value_379 = value_378
                    value_380 = _Cell(value_379)
                    _stmt_stack[-1].append(value_380)
                    value_381 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_358, value_360, value_362, value_380)
                    _stmt_stack[-1].append(value_381)
                    value_382 = value_381
                value_383 = _Cell(value_382)
                _stmt_stack[-1].append(value_383)
                value_384 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_339, value_383)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_385 = state.global____npm_cache_packages_e149b34141797f1bdf_d07f18a2d0.get()
                _stmt_stack[-1].append(value_385)
                value_386 = _Cell(value_385)
                _stmt_stack[-1].append(value_386)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_387 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                        _stmt_stack[-1].append(value_387)
                        value_388 = _Cell(value_387)
                        _stmt_stack[-1].append(value_388)
                        value_389 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_388)
                        _stmt_stack[-1].append(value_389)
                        local_t2p_l44_98e87f3811_389 = value_389
                        _roots.scopes[-1].append(local_t2p_l44_98e87f3811_389)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_391 = local_t2p_l44_98e87f3811_389
                        value_392 = _Cell(value_391)
                        _stmt_stack[-1].append(value_392)
                        value_393 = "$constructor"
                        value_394 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_393,))
                        _stmt_stack[-1].append(value_394)
                        value_395 = _Cell(value_394)
                        _stmt_stack[-1].append(value_395)
                        value_396 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_392, value_395)
                        _stmt_stack[-1].append(value_396)
                        local_t2p_l45_43479e4ff3_396 = value_396
                        _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_396)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_398 = local_t2p_l44_98e87f3811_389
                        value_399 = _Cell(value_398)
                        _stmt_stack[-1].append(value_399)
                        value_400 = local_t2p_l45_43479e4ff3_396
                        value_401 = _Cell(value_400)
                        _stmt_stack[-1].append(value_401)
                        value_402 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_399, value_401)
                        _stmt_stack[-1].append(value_402)
                        local_t2p_l46_1d7e83e9bb_402 = value_402
                        _roots.scopes[-1].append(local_t2p_l46_1d7e83e9bb_402)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_404 = local_t2p_l46_1d7e83e9bb_402
                    value_405 = _Cell(value_404)
                    _stmt_stack[-1].append(value_405)
                    value_406 = local_t2p_l44_98e87f3811_389
                    value_407 = _Cell(value_406)
                    _stmt_stack[-1].append(value_407)
                    value_408 = local_t2p_l45_43479e4ff3_396
                    value_409 = _Cell(value_408)
                    _stmt_stack[-1].append(value_409)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_410 = "$ZodCheckMinSize"
                            value_411 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_410,))
                            _stmt_stack[-1].append(value_411)
                            value_412 = _Cell(value_411)
                            _stmt_stack[-1].append(value_412)
                            value_413 = _Cell("")
                            _stmt_stack[-1].append(value_413)
                            value_414 = _Cell(2.0)
                            _stmt_stack[-1].append(value_414)
                            value_415 = _Cell("(inst, def) => {\n    var _a;\n    $ZodCheck.init(inst, def);\n    (_a = inst._zod.def).when ?? (_a.when = _whenHasSize);\n    inst._zod.check = (payload) => {\n        const input = payload.value;\n        const size = input.size;\n        if (size >= def.minimum)\n            return;\n        payload.issues.push({\n            origin: util.getSizableOrigin(input),\n            code: \"too_small\",\n            minimum: def.minimum,\n            inclusive: true,\n            input,\n            inst,\n            continue: !def.abort,\n        });\n    };\n}")
                            _stmt_stack[-1].append(value_415)
                            value_416 = _Cell(False)
                            _stmt_stack[-1].append(value_416)
                            value_417 = _Cell(True)
                            _stmt_stack[-1].append(value_417)
                            def value_418():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_fe3700ffc78b.fn____npm_cache_packages_e149b34141797f1bdf_3d3a7f6d2d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_418()
                                return _Function(unit_fe3700ffc78b.fn____npm_cache_packages_e149b34141797f1bdf_3d3a7f6d2d, invoke, clone, state._function_code(unit_fe3700ffc78b.fn____npm_cache_packages_e149b34141797f1bdf_3d3a7f6d2d), (state, ))
                            value_419 = _roots.keep(value_418())
                            value_420 = _Cell(value_419)
                            _stmt_stack[-1].append(value_420)
                            value_421 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_413, value_414, value_415, value_416, value_417, value_420)
                            _stmt_stack[-1].append(value_421)
                            value_422 = _Cell(value_421)
                            _stmt_stack[-1].append(value_422)
                            value_423 = _roots.keep(_Vector([value_412, value_422], 2))
                            local_t2p_l47_e24738c294_423 = _roots.bind(_Cell(value_423))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_425 = _roots.keep(local_t2p_l47_e24738c294_423)
                        value_426 = value_425
                    value_427 = _Cell(value_426)
                    _stmt_stack[-1].append(value_427)
                    value_428 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_405, value_407, value_409, value_427)
                    _stmt_stack[-1].append(value_428)
                    value_429 = value_428
                value_430 = _Cell(value_429)
                _stmt_stack[-1].append(value_430)
                value_431 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_386, value_430)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_432 = state.global____npm_cache_packages_e149b34141797f1bdf_ddd22a67ca.get()
                _stmt_stack[-1].append(value_432)
                value_433 = _Cell(value_432)
                _stmt_stack[-1].append(value_433)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_434 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                        _stmt_stack[-1].append(value_434)
                        value_435 = _Cell(value_434)
                        _stmt_stack[-1].append(value_435)
                        value_436 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_435)
                        _stmt_stack[-1].append(value_436)
                        local_t2p_l48_6e13c3f6c3_436 = value_436
                        _roots.scopes[-1].append(local_t2p_l48_6e13c3f6c3_436)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_438 = local_t2p_l48_6e13c3f6c3_436
                        value_439 = _Cell(value_438)
                        _stmt_stack[-1].append(value_439)
                        value_440 = "$constructor"
                        value_441 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_440,))
                        _stmt_stack[-1].append(value_441)
                        value_442 = _Cell(value_441)
                        _stmt_stack[-1].append(value_442)
                        value_443 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_439, value_442)
                        _stmt_stack[-1].append(value_443)
                        local_t2p_l49_dfa465f779_443 = value_443
                        _roots.scopes[-1].append(local_t2p_l49_dfa465f779_443)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_445 = local_t2p_l48_6e13c3f6c3_436
                        value_446 = _Cell(value_445)
                        _stmt_stack[-1].append(value_446)
                        value_447 = local_t2p_l49_dfa465f779_443
                        value_448 = _Cell(value_447)
                        _stmt_stack[-1].append(value_448)
                        value_449 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_446, value_448)
                        _stmt_stack[-1].append(value_449)
                        local_t2p_l50_a93244f920_449 = value_449
                        _roots.scopes[-1].append(local_t2p_l50_a93244f920_449)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_451 = local_t2p_l50_a93244f920_449
                    value_452 = _Cell(value_451)
                    _stmt_stack[-1].append(value_452)
                    value_453 = local_t2p_l48_6e13c3f6c3_436
                    value_454 = _Cell(value_453)
                    _stmt_stack[-1].append(value_454)
                    value_455 = local_t2p_l49_dfa465f779_443
                    value_456 = _Cell(value_455)
                    _stmt_stack[-1].append(value_456)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_457 = "$ZodCheckSizeEquals"
                            value_458 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_457,))
                            _stmt_stack[-1].append(value_458)
                            value_459 = _Cell(value_458)
                            _stmt_stack[-1].append(value_459)
                            value_460 = _Cell("")
                            _stmt_stack[-1].append(value_460)
                            value_461 = _Cell(2.0)
                            _stmt_stack[-1].append(value_461)
                            value_462 = _Cell("(inst, def) => {\n    var _a;\n    $ZodCheck.init(inst, def);\n    (_a = inst._zod.def).when ?? (_a.when = _whenHasSize);\n    inst._zod.check = (payload) => {\n        const input = payload.value;\n        const size = input.size;\n        if (size === def.size)\n            return;\n        const tooBig = size > def.size;\n        payload.issues.push({\n            origin: util.getSizableOrigin(input),\n            ...(tooBig ? { code: \"too_big\", maximum: def.size } : { code: \"too_small\", minimum: def.size }),\n            inclusive: true,\n            exact: true,\n            input: payload.value,\n            inst,\n            continue: !def.abort,\n        });\n    };\n}")
                            _stmt_stack[-1].append(value_462)
                            value_463 = _Cell(False)
                            _stmt_stack[-1].append(value_463)
                            value_464 = _Cell(True)
                            _stmt_stack[-1].append(value_464)
                            def value_465():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_0e5f560a56(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_465()
                                return _Function(unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_0e5f560a56, invoke, clone, state._function_code(unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_0e5f560a56), (state, ))
                            value_466 = _roots.keep(value_465())
                            value_467 = _Cell(value_466)
                            _stmt_stack[-1].append(value_467)
                            value_468 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_460, value_461, value_462, value_463, value_464, value_467)
                            _stmt_stack[-1].append(value_468)
                            value_469 = _Cell(value_468)
                            _stmt_stack[-1].append(value_469)
                            value_470 = _roots.keep(_Vector([value_459, value_469], 2))
                            local_t2p_l51_495981ac44_470 = _roots.bind(_Cell(value_470))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_472 = _roots.keep(local_t2p_l51_495981ac44_470)
                        value_473 = value_472
                    value_474 = _Cell(value_473)
                    _stmt_stack[-1].append(value_474)
                    value_475 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_452, value_454, value_456, value_474)
                    _stmt_stack[-1].append(value_475)
                    value_476 = value_475
                value_477 = _Cell(value_476)
                _stmt_stack[-1].append(value_477)
                value_478 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_433, value_477)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_479 = state.global____npm_cache_packages_e149b34141797f1bdf_10e5903ed0.get()
                _stmt_stack[-1].append(value_479)
                value_480 = _Cell(value_479)
                _stmt_stack[-1].append(value_480)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_481 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                        _stmt_stack[-1].append(value_481)
                        value_482 = _Cell(value_481)
                        _stmt_stack[-1].append(value_482)
                        value_483 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_482)
                        _stmt_stack[-1].append(value_483)
                        local_t2p_l52_4223434bf1_483 = value_483
                        _roots.scopes[-1].append(local_t2p_l52_4223434bf1_483)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_485 = local_t2p_l52_4223434bf1_483
                        value_486 = _Cell(value_485)
                        _stmt_stack[-1].append(value_486)
                        value_487 = "$constructor"
                        value_488 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_487,))
                        _stmt_stack[-1].append(value_488)
                        value_489 = _Cell(value_488)
                        _stmt_stack[-1].append(value_489)
                        value_490 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_486, value_489)
                        _stmt_stack[-1].append(value_490)
                        local_t2p_l53_5fc9cb59f5_490 = value_490
                        _roots.scopes[-1].append(local_t2p_l53_5fc9cb59f5_490)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_492 = local_t2p_l52_4223434bf1_483
                        value_493 = _Cell(value_492)
                        _stmt_stack[-1].append(value_493)
                        value_494 = local_t2p_l53_5fc9cb59f5_490
                        value_495 = _Cell(value_494)
                        _stmt_stack[-1].append(value_495)
                        value_496 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_493, value_495)
                        _stmt_stack[-1].append(value_496)
                        local_t2p_l54_0591951947_496 = value_496
                        _roots.scopes[-1].append(local_t2p_l54_0591951947_496)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_498 = local_t2p_l54_0591951947_496
                    value_499 = _Cell(value_498)
                    _stmt_stack[-1].append(value_499)
                    value_500 = local_t2p_l52_4223434bf1_483
                    value_501 = _Cell(value_500)
                    _stmt_stack[-1].append(value_501)
                    value_502 = local_t2p_l53_5fc9cb59f5_490
                    value_503 = _Cell(value_502)
                    _stmt_stack[-1].append(value_503)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_504 = "$ZodCheckMaxLength"
                            value_505 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_504,))
                            _stmt_stack[-1].append(value_505)
                            value_506 = _Cell(value_505)
                            _stmt_stack[-1].append(value_506)
                            value_507 = _Cell("")
                            _stmt_stack[-1].append(value_507)
                            value_508 = _Cell(2.0)
                            _stmt_stack[-1].append(value_508)
                            value_509 = _Cell("(inst, def) => {\n    var _a;\n    $ZodCheck.init(inst, def);\n    (_a = inst._zod.def).when ?? (_a.when = _whenHasLength);\n    inst._zod.check = (payload) => {\n        const input = payload.value;\n        const units = input.length;\n        // Strings are measured in Unicode code points, not UTF-16 units. A code point is at most two units, so a string that already fits in units fits in code points; only an overflow has to be counted.\n        const length = typeof input === \"string\" && units > def.maximum ? util.codePointLength(input) : units;\n        if (length <= def.maximum)\n            return;\n        const origin = util.getLengthableOrigin(input);\n        payload.issues.push({\n            origin,\n            code: \"too_big\",\n            maximum: def.maximum,\n            inclusive: true,\n            input,\n            inst,\n            continue: !def.abort,\n        });\n    };\n}")
                            _stmt_stack[-1].append(value_509)
                            value_510 = _Cell(False)
                            _stmt_stack[-1].append(value_510)
                            value_511 = _Cell(True)
                            _stmt_stack[-1].append(value_511)
                            def value_512():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_782ed6e3d340.fn____npm_cache_packages_e149b34141797f1bdf_97497db677(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_512()
                                return _Function(unit_782ed6e3d340.fn____npm_cache_packages_e149b34141797f1bdf_97497db677, invoke, clone, state._function_code(unit_782ed6e3d340.fn____npm_cache_packages_e149b34141797f1bdf_97497db677), (state, ))
                            value_513 = _roots.keep(value_512())
                            value_514 = _Cell(value_513)
                            _stmt_stack[-1].append(value_514)
                            value_515 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_507, value_508, value_509, value_510, value_511, value_514)
                            _stmt_stack[-1].append(value_515)
                            value_516 = _Cell(value_515)
                            _stmt_stack[-1].append(value_516)
                            value_517 = _roots.keep(_Vector([value_506, value_516], 2))
                            local_t2p_l55_88de113ff7_517 = _roots.bind(_Cell(value_517))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_519 = _roots.keep(local_t2p_l55_88de113ff7_517)
                        value_520 = value_519
                    value_521 = _Cell(value_520)
                    _stmt_stack[-1].append(value_521)
                    value_522 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_499, value_501, value_503, value_521)
                    _stmt_stack[-1].append(value_522)
                    value_523 = value_522
                value_524 = _Cell(value_523)
                _stmt_stack[-1].append(value_524)
                value_525 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_480, value_524)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_526 = state.global____npm_cache_packages_e149b34141797f1bdf_7762d41aaa.get()
                _stmt_stack[-1].append(value_526)
                value_527 = _Cell(value_526)
                _stmt_stack[-1].append(value_527)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_528 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                        _stmt_stack[-1].append(value_528)
                        value_529 = _Cell(value_528)
                        _stmt_stack[-1].append(value_529)
                        value_530 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_529)
                        _stmt_stack[-1].append(value_530)
                        local_t2p_l56_3eec12e389_530 = value_530
                        _roots.scopes[-1].append(local_t2p_l56_3eec12e389_530)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_532 = local_t2p_l56_3eec12e389_530
                        value_533 = _Cell(value_532)
                        _stmt_stack[-1].append(value_533)
                        value_534 = "$constructor"
                        value_535 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_534,))
                        _stmt_stack[-1].append(value_535)
                        value_536 = _Cell(value_535)
                        _stmt_stack[-1].append(value_536)
                        value_537 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_533, value_536)
                        _stmt_stack[-1].append(value_537)
                        local_t2p_l57_b6d032597d_537 = value_537
                        _roots.scopes[-1].append(local_t2p_l57_b6d032597d_537)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_539 = local_t2p_l56_3eec12e389_530
                        value_540 = _Cell(value_539)
                        _stmt_stack[-1].append(value_540)
                        value_541 = local_t2p_l57_b6d032597d_537
                        value_542 = _Cell(value_541)
                        _stmt_stack[-1].append(value_542)
                        value_543 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_540, value_542)
                        _stmt_stack[-1].append(value_543)
                        local_t2p_l58_6c79e4146d_543 = value_543
                        _roots.scopes[-1].append(local_t2p_l58_6c79e4146d_543)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_545 = local_t2p_l58_6c79e4146d_543
                    value_546 = _Cell(value_545)
                    _stmt_stack[-1].append(value_546)
                    value_547 = local_t2p_l56_3eec12e389_530
                    value_548 = _Cell(value_547)
                    _stmt_stack[-1].append(value_548)
                    value_549 = local_t2p_l57_b6d032597d_537
                    value_550 = _Cell(value_549)
                    _stmt_stack[-1].append(value_550)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_551 = "$ZodCheckMinLength"
                            value_552 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_551,))
                            _stmt_stack[-1].append(value_552)
                            value_553 = _Cell(value_552)
                            _stmt_stack[-1].append(value_553)
                            value_554 = _Cell("")
                            _stmt_stack[-1].append(value_554)
                            value_555 = _Cell(2.0)
                            _stmt_stack[-1].append(value_555)
                            value_556 = _Cell("(inst, def) => {\n    var _a;\n    $ZodCheck.init(inst, def);\n    (_a = inst._zod.def).when ?? (_a.when = _whenHasLength);\n    inst._zod.check = (payload) => {\n        const input = payload.value;\n        const units = input.length;\n        // A code point is one or two UTF-16 units, so fewer units than the floor can never reach it and twice the floor always clears it. Only in between is the exact count in doubt.\n        const length = typeof input === \"string\" && units >= def.minimum && units < def.minimum * 2\n            ? util.codePointLength(input)\n            : units;\n        if (length >= def.minimum)\n            return;\n        const origin = util.getLengthableOrigin(input);\n        payload.issues.push({\n            origin,\n            code: \"too_small\",\n            minimum: def.minimum,\n            inclusive: true,\n            input,\n            inst,\n            continue: !def.abort,\n        });\n    };\n}")
                            _stmt_stack[-1].append(value_556)
                            value_557 = _Cell(False)
                            _stmt_stack[-1].append(value_557)
                            value_558 = _Cell(True)
                            _stmt_stack[-1].append(value_558)
                            def value_559():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_c145ccf070f2.fn____npm_cache_packages_e149b34141797f1bdf_5bb29d2273(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_559()
                                return _Function(unit_c145ccf070f2.fn____npm_cache_packages_e149b34141797f1bdf_5bb29d2273, invoke, clone, state._function_code(unit_c145ccf070f2.fn____npm_cache_packages_e149b34141797f1bdf_5bb29d2273), (state, ))
                            value_560 = _roots.keep(value_559())
                            value_561 = _Cell(value_560)
                            _stmt_stack[-1].append(value_561)
                            value_562 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_554, value_555, value_556, value_557, value_558, value_561)
                            _stmt_stack[-1].append(value_562)
                            value_563 = _Cell(value_562)
                            _stmt_stack[-1].append(value_563)
                            value_564 = _roots.keep(_Vector([value_553, value_563], 2))
                            local_t2p_l59_1390630493_564 = _roots.bind(_Cell(value_564))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_566 = _roots.keep(local_t2p_l59_1390630493_564)
                        value_567 = value_566
                    value_568 = _Cell(value_567)
                    _stmt_stack[-1].append(value_568)
                    value_569 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_546, value_548, value_550, value_568)
                    _stmt_stack[-1].append(value_569)
                    value_570 = value_569
                value_571 = _Cell(value_570)
                _stmt_stack[-1].append(value_571)
                value_572 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_527, value_571)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_573 = state.global____npm_cache_packages_e149b34141797f1bdf_5c1dae0cd5.get()
                _stmt_stack[-1].append(value_573)
                value_574 = _Cell(value_573)
                _stmt_stack[-1].append(value_574)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_575 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                        _stmt_stack[-1].append(value_575)
                        value_576 = _Cell(value_575)
                        _stmt_stack[-1].append(value_576)
                        value_577 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_576)
                        _stmt_stack[-1].append(value_577)
                        local_t2p_l60_9f8a8b22eb_577 = value_577
                        _roots.scopes[-1].append(local_t2p_l60_9f8a8b22eb_577)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_579 = local_t2p_l60_9f8a8b22eb_577
                        value_580 = _Cell(value_579)
                        _stmt_stack[-1].append(value_580)
                        value_581 = "$constructor"
                        value_582 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_581,))
                        _stmt_stack[-1].append(value_582)
                        value_583 = _Cell(value_582)
                        _stmt_stack[-1].append(value_583)
                        value_584 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_580, value_583)
                        _stmt_stack[-1].append(value_584)
                        local_t2p_l61_2f58a2b6a6_584 = value_584
                        _roots.scopes[-1].append(local_t2p_l61_2f58a2b6a6_584)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_586 = local_t2p_l60_9f8a8b22eb_577
                        value_587 = _Cell(value_586)
                        _stmt_stack[-1].append(value_587)
                        value_588 = local_t2p_l61_2f58a2b6a6_584
                        value_589 = _Cell(value_588)
                        _stmt_stack[-1].append(value_589)
                        value_590 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_587, value_589)
                        _stmt_stack[-1].append(value_590)
                        local_t2p_l62_b3013a9588_590 = value_590
                        _roots.scopes[-1].append(local_t2p_l62_b3013a9588_590)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_592 = local_t2p_l62_b3013a9588_590
                    value_593 = _Cell(value_592)
                    _stmt_stack[-1].append(value_593)
                    value_594 = local_t2p_l60_9f8a8b22eb_577
                    value_595 = _Cell(value_594)
                    _stmt_stack[-1].append(value_595)
                    value_596 = local_t2p_l61_2f58a2b6a6_584
                    value_597 = _Cell(value_596)
                    _stmt_stack[-1].append(value_597)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_598 = "$ZodCheckLengthEquals"
                            value_599 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_598,))
                            _stmt_stack[-1].append(value_599)
                            value_600 = _Cell(value_599)
                            _stmt_stack[-1].append(value_600)
                            value_601 = _Cell("")
                            _stmt_stack[-1].append(value_601)
                            value_602 = _Cell(2.0)
                            _stmt_stack[-1].append(value_602)
                            value_603 = _Cell("(inst, def) => {\n    var _a;\n    $ZodCheck.init(inst, def);\n    (_a = inst._zod.def).when ?? (_a.when = _whenHasLength);\n    inst._zod.check = (payload) => {\n        const input = payload.value;\n        const units = input.length;\n        // A code point is one or two UTF-16 units, so outside `[length, length * 2]` units the target is missed either way — and missed in the same direction in both measures.\n        const length = typeof input === \"string\" && units >= def.length && units <= def.length * 2\n            ? util.codePointLength(input)\n            : units;\n        if (length === def.length)\n            return;\n        const origin = util.getLengthableOrigin(input);\n        const tooBig = length > def.length;\n        payload.issues.push({\n            origin,\n            ...(tooBig ? { code: \"too_big\", maximum: def.length } : { code: \"too_small\", minimum: def.length }),\n            inclusive: true,\n            exact: true,\n            input: payload.value,\n            inst,\n            continue: !def.abort,\n        });\n    };\n}")
                            _stmt_stack[-1].append(value_603)
                            value_604 = _Cell(False)
                            _stmt_stack[-1].append(value_604)
                            value_605 = _Cell(True)
                            _stmt_stack[-1].append(value_605)
                            def value_606():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_888442d2e5(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_606()
                                return _Function(unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_888442d2e5, invoke, clone, state._function_code(unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_888442d2e5), (state, ))
                            value_607 = _roots.keep(value_606())
                            value_608 = _Cell(value_607)
                            _stmt_stack[-1].append(value_608)
                            value_609 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_601, value_602, value_603, value_604, value_605, value_608)
                            _stmt_stack[-1].append(value_609)
                            value_610 = _Cell(value_609)
                            _stmt_stack[-1].append(value_610)
                            value_611 = _roots.keep(_Vector([value_600, value_610], 2))
                            local_t2p_l63_db453540ac_611 = _roots.bind(_Cell(value_611))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_613 = _roots.keep(local_t2p_l63_db453540ac_611)
                        value_614 = value_613
                    value_615 = _Cell(value_614)
                    _stmt_stack[-1].append(value_615)
                    value_616 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_593, value_595, value_597, value_615)
                    _stmt_stack[-1].append(value_616)
                    value_617 = value_616
                value_618 = _Cell(value_617)
                _stmt_stack[-1].append(value_618)
                value_619 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_574, value_618)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_620 = state.global____npm_cache_packages_e149b34141797f1bdf_e24e17c973.get()
                _stmt_stack[-1].append(value_620)
                value_621 = _Cell(value_620)
                _stmt_stack[-1].append(value_621)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_622 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                        _stmt_stack[-1].append(value_622)
                        value_623 = _Cell(value_622)
                        _stmt_stack[-1].append(value_623)
                        value_624 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_623)
                        _stmt_stack[-1].append(value_624)
                        local_t2p_l64_adcd6ff785_624 = value_624
                        _roots.scopes[-1].append(local_t2p_l64_adcd6ff785_624)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_626 = local_t2p_l64_adcd6ff785_624
                        value_627 = _Cell(value_626)
                        _stmt_stack[-1].append(value_627)
                        value_628 = "$constructor"
                        value_629 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_628,))
                        _stmt_stack[-1].append(value_629)
                        value_630 = _Cell(value_629)
                        _stmt_stack[-1].append(value_630)
                        value_631 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_627, value_630)
                        _stmt_stack[-1].append(value_631)
                        local_t2p_l65_f9c133897b_631 = value_631
                        _roots.scopes[-1].append(local_t2p_l65_f9c133897b_631)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_633 = local_t2p_l64_adcd6ff785_624
                        value_634 = _Cell(value_633)
                        _stmt_stack[-1].append(value_634)
                        value_635 = local_t2p_l65_f9c133897b_631
                        value_636 = _Cell(value_635)
                        _stmt_stack[-1].append(value_636)
                        value_637 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_634, value_636)
                        _stmt_stack[-1].append(value_637)
                        local_t2p_l66_5e235f308e_637 = value_637
                        _roots.scopes[-1].append(local_t2p_l66_5e235f308e_637)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_639 = local_t2p_l66_5e235f308e_637
                    value_640 = _Cell(value_639)
                    _stmt_stack[-1].append(value_640)
                    value_641 = local_t2p_l64_adcd6ff785_624
                    value_642 = _Cell(value_641)
                    _stmt_stack[-1].append(value_642)
                    value_643 = local_t2p_l65_f9c133897b_631
                    value_644 = _Cell(value_643)
                    _stmt_stack[-1].append(value_644)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_645 = "$ZodCheckStringFormat"
                            value_646 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_645,))
                            _stmt_stack[-1].append(value_646)
                            value_647 = _Cell(value_646)
                            _stmt_stack[-1].append(value_647)
                            value_648 = _Cell("")
                            _stmt_stack[-1].append(value_648)
                            value_649 = _Cell(2.0)
                            _stmt_stack[-1].append(value_649)
                            value_650 = _Cell("(inst, def) => {\n    var _a, _b;\n    $ZodCheck.init(inst, def);\n    if (def.pattern)\n        (_a = inst._zod).check ?? (_a.check = (payload) => {\n            def.pattern.lastIndex = 0;\n            if (def.pattern.test(payload.value))\n                return;\n            payload.issues.push({\n                origin: \"string\",\n                code: \"invalid_format\",\n                format: def.format,\n                input: payload.value,\n                ...(def.pattern ? { pattern: def.pattern.toString() } : {}),\n                inst,\n                continue: !def.abort,\n            });\n        });\n    else\n        (_b = inst._zod).check ?? (_b.check = () => { });\n}")
                            _stmt_stack[-1].append(value_650)
                            value_651 = _Cell(False)
                            _stmt_stack[-1].append(value_651)
                            value_652 = _Cell(True)
                            _stmt_stack[-1].append(value_652)
                            def value_653():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_19a025ef17d0.fn____npm_cache_packages_e149b34141797f1bdf_9638cb5b53(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_653()
                                return _Function(unit_19a025ef17d0.fn____npm_cache_packages_e149b34141797f1bdf_9638cb5b53, invoke, clone, state._function_code(unit_19a025ef17d0.fn____npm_cache_packages_e149b34141797f1bdf_9638cb5b53), (state, ))
                            value_654 = _roots.keep(value_653())
                            value_655 = _Cell(value_654)
                            _stmt_stack[-1].append(value_655)
                            value_656 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_648, value_649, value_650, value_651, value_652, value_655)
                            _stmt_stack[-1].append(value_656)
                            value_657 = _Cell(value_656)
                            _stmt_stack[-1].append(value_657)
                            value_658 = _roots.keep(_Vector([value_647, value_657], 2))
                            local_t2p_l67_c324e1f797_658 = _roots.bind(_Cell(value_658))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_660 = _roots.keep(local_t2p_l67_c324e1f797_658)
                        value_661 = value_660
                    value_662 = _Cell(value_661)
                    _stmt_stack[-1].append(value_662)
                    value_663 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_640, value_642, value_644, value_662)
                    _stmt_stack[-1].append(value_663)
                    value_664 = value_663
                value_665 = _Cell(value_664)
                _stmt_stack[-1].append(value_665)
                value_666 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_621, value_665)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_667 = state.global____npm_cache_packages_e149b34141797f1bdf_30d38e177b.get()
                _stmt_stack[-1].append(value_667)
                value_668 = _Cell(value_667)
                _stmt_stack[-1].append(value_668)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_669 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                        _stmt_stack[-1].append(value_669)
                        value_670 = _Cell(value_669)
                        _stmt_stack[-1].append(value_670)
                        value_671 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_670)
                        _stmt_stack[-1].append(value_671)
                        local_t2p_l68_7c1e8a52bd_671 = value_671
                        _roots.scopes[-1].append(local_t2p_l68_7c1e8a52bd_671)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_673 = local_t2p_l68_7c1e8a52bd_671
                        value_674 = _Cell(value_673)
                        _stmt_stack[-1].append(value_674)
                        value_675 = "$constructor"
                        value_676 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_675,))
                        _stmt_stack[-1].append(value_676)
                        value_677 = _Cell(value_676)
                        _stmt_stack[-1].append(value_677)
                        value_678 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_674, value_677)
                        _stmt_stack[-1].append(value_678)
                        local_t2p_l69_b7c6e616fa_678 = value_678
                        _roots.scopes[-1].append(local_t2p_l69_b7c6e616fa_678)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_680 = local_t2p_l68_7c1e8a52bd_671
                        value_681 = _Cell(value_680)
                        _stmt_stack[-1].append(value_681)
                        value_682 = local_t2p_l69_b7c6e616fa_678
                        value_683 = _Cell(value_682)
                        _stmt_stack[-1].append(value_683)
                        value_684 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_681, value_683)
                        _stmt_stack[-1].append(value_684)
                        local_t2p_l70_df915044d4_684 = value_684
                        _roots.scopes[-1].append(local_t2p_l70_df915044d4_684)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_686 = local_t2p_l70_df915044d4_684
                    value_687 = _Cell(value_686)
                    _stmt_stack[-1].append(value_687)
                    value_688 = local_t2p_l68_7c1e8a52bd_671
                    value_689 = _Cell(value_688)
                    _stmt_stack[-1].append(value_689)
                    value_690 = local_t2p_l69_b7c6e616fa_678
                    value_691 = _Cell(value_690)
                    _stmt_stack[-1].append(value_691)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_692 = "$ZodCheckRegex"
                            value_693 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_692,))
                            _stmt_stack[-1].append(value_693)
                            value_694 = _Cell(value_693)
                            _stmt_stack[-1].append(value_694)
                            value_695 = _Cell("")
                            _stmt_stack[-1].append(value_695)
                            value_696 = _Cell(2.0)
                            _stmt_stack[-1].append(value_696)
                            value_697 = _Cell("(inst, def) => {\n    $ZodCheckStringFormat.init(inst, def);\n    inst._zod.check = (payload) => {\n        def.pattern.lastIndex = 0;\n        if (def.pattern.test(payload.value))\n            return;\n        payload.issues.push({\n            origin: \"string\",\n            code: \"invalid_format\",\n            format: \"regex\",\n            input: payload.value,\n            pattern: def.pattern.toString(),\n            inst,\n            continue: !def.abort,\n        });\n    };\n}")
                            _stmt_stack[-1].append(value_697)
                            value_698 = _Cell(False)
                            _stmt_stack[-1].append(value_698)
                            value_699 = _Cell(True)
                            _stmt_stack[-1].append(value_699)
                            def value_700():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_c145ccf070f2.fn____npm_cache_packages_e149b34141797f1bdf_4e60fadfc4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_700()
                                return _Function(unit_c145ccf070f2.fn____npm_cache_packages_e149b34141797f1bdf_4e60fadfc4, invoke, clone, state._function_code(unit_c145ccf070f2.fn____npm_cache_packages_e149b34141797f1bdf_4e60fadfc4), (state, ))
                            value_701 = _roots.keep(value_700())
                            value_702 = _Cell(value_701)
                            _stmt_stack[-1].append(value_702)
                            value_703 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_695, value_696, value_697, value_698, value_699, value_702)
                            _stmt_stack[-1].append(value_703)
                            value_704 = _Cell(value_703)
                            _stmt_stack[-1].append(value_704)
                            value_705 = _roots.keep(_Vector([value_694, value_704], 2))
                            local_t2p_l71_410ee583b3_705 = _roots.bind(_Cell(value_705))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_707 = _roots.keep(local_t2p_l71_410ee583b3_705)
                        value_708 = value_707
                    value_709 = _Cell(value_708)
                    _stmt_stack[-1].append(value_709)
                    value_710 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_687, value_689, value_691, value_709)
                    _stmt_stack[-1].append(value_710)
                    value_711 = value_710
                value_712 = _Cell(value_711)
                _stmt_stack[-1].append(value_712)
                value_713 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_668, value_712)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_714 = state.global____npm_cache_packages_e149b34141797f1bdf_cfa366087c.get()
                _stmt_stack[-1].append(value_714)
                value_715 = _Cell(value_714)
                _stmt_stack[-1].append(value_715)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_716 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                        _stmt_stack[-1].append(value_716)
                        value_717 = _Cell(value_716)
                        _stmt_stack[-1].append(value_717)
                        value_718 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_717)
                        _stmt_stack[-1].append(value_718)
                        local_t2p_l72_8a8b358134_718 = value_718
                        _roots.scopes[-1].append(local_t2p_l72_8a8b358134_718)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_720 = local_t2p_l72_8a8b358134_718
                        value_721 = _Cell(value_720)
                        _stmt_stack[-1].append(value_721)
                        value_722 = "$constructor"
                        value_723 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_722,))
                        _stmt_stack[-1].append(value_723)
                        value_724 = _Cell(value_723)
                        _stmt_stack[-1].append(value_724)
                        value_725 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_721, value_724)
                        _stmt_stack[-1].append(value_725)
                        local_t2p_l73_0c46b7f83c_725 = value_725
                        _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_725)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_727 = local_t2p_l72_8a8b358134_718
                        value_728 = _Cell(value_727)
                        _stmt_stack[-1].append(value_728)
                        value_729 = local_t2p_l73_0c46b7f83c_725
                        value_730 = _Cell(value_729)
                        _stmt_stack[-1].append(value_730)
                        value_731 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_728, value_730)
                        _stmt_stack[-1].append(value_731)
                        local_t2p_l74_dfd2936577_731 = value_731
                        _roots.scopes[-1].append(local_t2p_l74_dfd2936577_731)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_733 = local_t2p_l74_dfd2936577_731
                    value_734 = _Cell(value_733)
                    _stmt_stack[-1].append(value_734)
                    value_735 = local_t2p_l72_8a8b358134_718
                    value_736 = _Cell(value_735)
                    _stmt_stack[-1].append(value_736)
                    value_737 = local_t2p_l73_0c46b7f83c_725
                    value_738 = _Cell(value_737)
                    _stmt_stack[-1].append(value_738)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_739 = "$ZodCheckLowerCase"
                            value_740 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_739,))
                            _stmt_stack[-1].append(value_740)
                            value_741 = _Cell(value_740)
                            _stmt_stack[-1].append(value_741)
                            value_742 = _Cell("")
                            _stmt_stack[-1].append(value_742)
                            value_743 = _Cell(2.0)
                            _stmt_stack[-1].append(value_743)
                            value_744 = _Cell("(inst, def) => {\n    def.pattern ?? (def.pattern = regexes.lowercase);\n    $ZodCheckStringFormat.init(inst, def);\n}")
                            _stmt_stack[-1].append(value_744)
                            value_745 = _Cell(False)
                            _stmt_stack[-1].append(value_745)
                            value_746 = _Cell(True)
                            _stmt_stack[-1].append(value_746)
                            def value_747():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_98aa1c93a33f.fn____npm_cache_packages_e149b34141797f1bdf_0a172f1b10(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_747()
                                return _Function(unit_98aa1c93a33f.fn____npm_cache_packages_e149b34141797f1bdf_0a172f1b10, invoke, clone, state._function_code(unit_98aa1c93a33f.fn____npm_cache_packages_e149b34141797f1bdf_0a172f1b10), (state, ))
                            value_748 = _roots.keep(value_747())
                            value_749 = _Cell(value_748)
                            _stmt_stack[-1].append(value_749)
                            value_750 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_742, value_743, value_744, value_745, value_746, value_749)
                            _stmt_stack[-1].append(value_750)
                            value_751 = _Cell(value_750)
                            _stmt_stack[-1].append(value_751)
                            value_752 = _roots.keep(_Vector([value_741, value_751], 2))
                            local_t2p_l75_8904cfc5f1_752 = _roots.bind(_Cell(value_752))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_754 = _roots.keep(local_t2p_l75_8904cfc5f1_752)
                        value_755 = value_754
                    value_756 = _Cell(value_755)
                    _stmt_stack[-1].append(value_756)
                    value_757 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_734, value_736, value_738, value_756)
                    _stmt_stack[-1].append(value_757)
                    value_758 = value_757
                value_759 = _Cell(value_758)
                _stmt_stack[-1].append(value_759)
                value_760 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_715, value_759)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_761 = state.global____npm_cache_packages_e149b34141797f1bdf_4f643ced57.get()
                _stmt_stack[-1].append(value_761)
                value_762 = _Cell(value_761)
                _stmt_stack[-1].append(value_762)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_763 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                        _stmt_stack[-1].append(value_763)
                        value_764 = _Cell(value_763)
                        _stmt_stack[-1].append(value_764)
                        value_765 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_764)
                        _stmt_stack[-1].append(value_765)
                        local_t2p_l76_7abea40ec6_765 = value_765
                        _roots.scopes[-1].append(local_t2p_l76_7abea40ec6_765)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_767 = local_t2p_l76_7abea40ec6_765
                        value_768 = _Cell(value_767)
                        _stmt_stack[-1].append(value_768)
                        value_769 = "$constructor"
                        value_770 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_769,))
                        _stmt_stack[-1].append(value_770)
                        value_771 = _Cell(value_770)
                        _stmt_stack[-1].append(value_771)
                        value_772 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_768, value_771)
                        _stmt_stack[-1].append(value_772)
                        local_t2p_l77_93acd82ba8_772 = value_772
                        _roots.scopes[-1].append(local_t2p_l77_93acd82ba8_772)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_774 = local_t2p_l76_7abea40ec6_765
                        value_775 = _Cell(value_774)
                        _stmt_stack[-1].append(value_775)
                        value_776 = local_t2p_l77_93acd82ba8_772
                        value_777 = _Cell(value_776)
                        _stmt_stack[-1].append(value_777)
                        value_778 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_775, value_777)
                        _stmt_stack[-1].append(value_778)
                        local_t2p_l78_74f2c69a00_778 = value_778
                        _roots.scopes[-1].append(local_t2p_l78_74f2c69a00_778)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_780 = local_t2p_l78_74f2c69a00_778
                    value_781 = _Cell(value_780)
                    _stmt_stack[-1].append(value_781)
                    value_782 = local_t2p_l76_7abea40ec6_765
                    value_783 = _Cell(value_782)
                    _stmt_stack[-1].append(value_783)
                    value_784 = local_t2p_l77_93acd82ba8_772
                    value_785 = _Cell(value_784)
                    _stmt_stack[-1].append(value_785)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_786 = "$ZodCheckUpperCase"
                            value_787 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_786,))
                            _stmt_stack[-1].append(value_787)
                            value_788 = _Cell(value_787)
                            _stmt_stack[-1].append(value_788)
                            value_789 = _Cell("")
                            _stmt_stack[-1].append(value_789)
                            value_790 = _Cell(2.0)
                            _stmt_stack[-1].append(value_790)
                            value_791 = _Cell("(inst, def) => {\n    def.pattern ?? (def.pattern = regexes.uppercase);\n    $ZodCheckStringFormat.init(inst, def);\n}")
                            _stmt_stack[-1].append(value_791)
                            value_792 = _Cell(False)
                            _stmt_stack[-1].append(value_792)
                            value_793 = _Cell(True)
                            _stmt_stack[-1].append(value_793)
                            def value_794():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_19a025ef17d0.fn____npm_cache_packages_e149b34141797f1bdf_0b66799513(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_794()
                                return _Function(unit_19a025ef17d0.fn____npm_cache_packages_e149b34141797f1bdf_0b66799513, invoke, clone, state._function_code(unit_19a025ef17d0.fn____npm_cache_packages_e149b34141797f1bdf_0b66799513), (state, ))
                            value_795 = _roots.keep(value_794())
                            value_796 = _Cell(value_795)
                            _stmt_stack[-1].append(value_796)
                            value_797 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_789, value_790, value_791, value_792, value_793, value_796)
                            _stmt_stack[-1].append(value_797)
                            value_798 = _Cell(value_797)
                            _stmt_stack[-1].append(value_798)
                            value_799 = _roots.keep(_Vector([value_788, value_798], 2))
                            local_t2p_l79_e582939d8a_799 = _roots.bind(_Cell(value_799))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_801 = _roots.keep(local_t2p_l79_e582939d8a_799)
                        value_802 = value_801
                    value_803 = _Cell(value_802)
                    _stmt_stack[-1].append(value_803)
                    value_804 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_781, value_783, value_785, value_803)
                    _stmt_stack[-1].append(value_804)
                    value_805 = value_804
                value_806 = _Cell(value_805)
                _stmt_stack[-1].append(value_806)
                value_807 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_762, value_806)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_808 = state.global____npm_cache_packages_e149b34141797f1bdf_2632da7b75.get()
                _stmt_stack[-1].append(value_808)
                value_809 = _Cell(value_808)
                _stmt_stack[-1].append(value_809)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_810 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                        _stmt_stack[-1].append(value_810)
                        value_811 = _Cell(value_810)
                        _stmt_stack[-1].append(value_811)
                        value_812 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_811)
                        _stmt_stack[-1].append(value_812)
                        local_t2p_l80_57d75c6e32_812 = value_812
                        _roots.scopes[-1].append(local_t2p_l80_57d75c6e32_812)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_814 = local_t2p_l80_57d75c6e32_812
                        value_815 = _Cell(value_814)
                        _stmt_stack[-1].append(value_815)
                        value_816 = "$constructor"
                        value_817 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_816,))
                        _stmt_stack[-1].append(value_817)
                        value_818 = _Cell(value_817)
                        _stmt_stack[-1].append(value_818)
                        value_819 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_815, value_818)
                        _stmt_stack[-1].append(value_819)
                        local_t2p_l81_ac80d6242e_819 = value_819
                        _roots.scopes[-1].append(local_t2p_l81_ac80d6242e_819)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_821 = local_t2p_l80_57d75c6e32_812
                        value_822 = _Cell(value_821)
                        _stmt_stack[-1].append(value_822)
                        value_823 = local_t2p_l81_ac80d6242e_819
                        value_824 = _Cell(value_823)
                        _stmt_stack[-1].append(value_824)
                        value_825 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_822, value_824)
                        _stmt_stack[-1].append(value_825)
                        local_t2p_l82_620cd159b2_825 = value_825
                        _roots.scopes[-1].append(local_t2p_l82_620cd159b2_825)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_827 = local_t2p_l82_620cd159b2_825
                    value_828 = _Cell(value_827)
                    _stmt_stack[-1].append(value_828)
                    value_829 = local_t2p_l80_57d75c6e32_812
                    value_830 = _Cell(value_829)
                    _stmt_stack[-1].append(value_830)
                    value_831 = local_t2p_l81_ac80d6242e_819
                    value_832 = _Cell(value_831)
                    _stmt_stack[-1].append(value_832)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_833 = "$ZodCheckIncludes"
                            value_834 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_833,))
                            _stmt_stack[-1].append(value_834)
                            value_835 = _Cell(value_834)
                            _stmt_stack[-1].append(value_835)
                            value_836 = _Cell("")
                            _stmt_stack[-1].append(value_836)
                            value_837 = _Cell(2.0)
                            _stmt_stack[-1].append(value_837)
                            value_838 = _Cell("(inst, def) => {\n    $ZodCheck.init(inst, def);\n    const escapedRegex = util.escapeRegex(def.includes);\n    // `String.prototype.includes(sub, position)` matches `sub` at `position`\n    // OR LATER, so the pattern must allow at least `position` leading chars\n    // (`{N,}`), not exactly `position` chars (`{N}`).\n    const pattern = new RegExp(typeof def.position === \"number\" ? `^.{${def.position},}${escapedRegex}` : escapedRegex);\n    def.pattern = pattern;\n    inst._zod.check = (payload) => {\n        if (payload.value.includes(def.includes, def.position))\n            return;\n        payload.issues.push({\n            origin: \"string\",\n            code: \"invalid_format\",\n            format: \"includes\",\n            includes: def.includes,\n            input: payload.value,\n            inst,\n            continue: !def.abort,\n        });\n    };\n}")
                            _stmt_stack[-1].append(value_838)
                            value_839 = _Cell(False)
                            _stmt_stack[-1].append(value_839)
                            value_840 = _Cell(True)
                            _stmt_stack[-1].append(value_840)
                            def value_841():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_c145ccf070f2.fn____npm_cache_packages_e149b34141797f1bdf_6c9a1b401a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_841()
                                return _Function(unit_c145ccf070f2.fn____npm_cache_packages_e149b34141797f1bdf_6c9a1b401a, invoke, clone, state._function_code(unit_c145ccf070f2.fn____npm_cache_packages_e149b34141797f1bdf_6c9a1b401a), (state, ))
                            value_842 = _roots.keep(value_841())
                            value_843 = _Cell(value_842)
                            _stmt_stack[-1].append(value_843)
                            value_844 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_836, value_837, value_838, value_839, value_840, value_843)
                            _stmt_stack[-1].append(value_844)
                            value_845 = _Cell(value_844)
                            _stmt_stack[-1].append(value_845)
                            value_846 = _roots.keep(_Vector([value_835, value_845], 2))
                            local_t2p_l83_8862fa430a_846 = _roots.bind(_Cell(value_846))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_848 = _roots.keep(local_t2p_l83_8862fa430a_846)
                        value_849 = value_848
                    value_850 = _Cell(value_849)
                    _stmt_stack[-1].append(value_850)
                    value_851 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_828, value_830, value_832, value_850)
                    _stmt_stack[-1].append(value_851)
                    value_852 = value_851
                value_853 = _Cell(value_852)
                _stmt_stack[-1].append(value_853)
                value_854 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_809, value_853)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_855 = state.global____npm_cache_packages_e149b34141797f1bdf_7ff25f9d19.get()
                _stmt_stack[-1].append(value_855)
                value_856 = _Cell(value_855)
                _stmt_stack[-1].append(value_856)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_857 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                        _stmt_stack[-1].append(value_857)
                        value_858 = _Cell(value_857)
                        _stmt_stack[-1].append(value_858)
                        value_859 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_858)
                        _stmt_stack[-1].append(value_859)
                        local_t2p_l84_b80febd6a6_859 = value_859
                        _roots.scopes[-1].append(local_t2p_l84_b80febd6a6_859)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_861 = local_t2p_l84_b80febd6a6_859
                        value_862 = _Cell(value_861)
                        _stmt_stack[-1].append(value_862)
                        value_863 = "$constructor"
                        value_864 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_863,))
                        _stmt_stack[-1].append(value_864)
                        value_865 = _Cell(value_864)
                        _stmt_stack[-1].append(value_865)
                        value_866 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_862, value_865)
                        _stmt_stack[-1].append(value_866)
                        local_t2p_l85_d19e62c43f_866 = value_866
                        _roots.scopes[-1].append(local_t2p_l85_d19e62c43f_866)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_868 = local_t2p_l84_b80febd6a6_859
                        value_869 = _Cell(value_868)
                        _stmt_stack[-1].append(value_869)
                        value_870 = local_t2p_l85_d19e62c43f_866
                        value_871 = _Cell(value_870)
                        _stmt_stack[-1].append(value_871)
                        value_872 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_869, value_871)
                        _stmt_stack[-1].append(value_872)
                        local_t2p_l86_e42fdd540d_872 = value_872
                        _roots.scopes[-1].append(local_t2p_l86_e42fdd540d_872)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_874 = local_t2p_l86_e42fdd540d_872
                    value_875 = _Cell(value_874)
                    _stmt_stack[-1].append(value_875)
                    value_876 = local_t2p_l84_b80febd6a6_859
                    value_877 = _Cell(value_876)
                    _stmt_stack[-1].append(value_877)
                    value_878 = local_t2p_l85_d19e62c43f_866
                    value_879 = _Cell(value_878)
                    _stmt_stack[-1].append(value_879)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_880 = "$ZodCheckStartsWith"
                            value_881 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_880,))
                            _stmt_stack[-1].append(value_881)
                            value_882 = _Cell(value_881)
                            _stmt_stack[-1].append(value_882)
                            value_883 = _Cell("")
                            _stmt_stack[-1].append(value_883)
                            value_884 = _Cell(2.0)
                            _stmt_stack[-1].append(value_884)
                            value_885 = _Cell("(inst, def) => {\n    $ZodCheck.init(inst, def);\n    const pattern = new RegExp(`^${util.escapeRegex(def.prefix)}.*`);\n    def.pattern ?? (def.pattern = pattern);\n    inst._zod.check = (payload) => {\n        if (payload.value.startsWith(def.prefix))\n            return;\n        payload.issues.push({\n            origin: \"string\",\n            code: \"invalid_format\",\n            format: \"starts_with\",\n            prefix: def.prefix,\n            input: payload.value,\n            inst,\n            continue: !def.abort,\n        });\n    };\n}")
                            _stmt_stack[-1].append(value_885)
                            value_886 = _Cell(False)
                            _stmt_stack[-1].append(value_886)
                            value_887 = _Cell(True)
                            _stmt_stack[-1].append(value_887)
                            def value_888():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_001fbc40a058.fn____npm_cache_packages_e149b34141797f1bdf_1ff667282f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_888()
                                return _Function(unit_001fbc40a058.fn____npm_cache_packages_e149b34141797f1bdf_1ff667282f, invoke, clone, state._function_code(unit_001fbc40a058.fn____npm_cache_packages_e149b34141797f1bdf_1ff667282f), (state, ))
                            value_889 = _roots.keep(value_888())
                            value_890 = _Cell(value_889)
                            _stmt_stack[-1].append(value_890)
                            value_891 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_883, value_884, value_885, value_886, value_887, value_890)
                            _stmt_stack[-1].append(value_891)
                            value_892 = _Cell(value_891)
                            _stmt_stack[-1].append(value_892)
                            value_893 = _roots.keep(_Vector([value_882, value_892], 2))
                            local_t2p_l87_b8501ed3b0_893 = _roots.bind(_Cell(value_893))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_895 = _roots.keep(local_t2p_l87_b8501ed3b0_893)
                        value_896 = value_895
                    value_897 = _Cell(value_896)
                    _stmt_stack[-1].append(value_897)
                    value_898 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_875, value_877, value_879, value_897)
                    _stmt_stack[-1].append(value_898)
                    value_899 = value_898
                value_900 = _Cell(value_899)
                _stmt_stack[-1].append(value_900)
                value_901 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_856, value_900)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_902 = state.global____npm_cache_packages_e149b34141797f1bdf_1c72db3c2f.get()
                _stmt_stack[-1].append(value_902)
                value_903 = _Cell(value_902)
                _stmt_stack[-1].append(value_903)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_904 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                        _stmt_stack[-1].append(value_904)
                        value_905 = _Cell(value_904)
                        _stmt_stack[-1].append(value_905)
                        value_906 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_905)
                        _stmt_stack[-1].append(value_906)
                        local_t2p_l88_53a4f681e3_906 = value_906
                        _roots.scopes[-1].append(local_t2p_l88_53a4f681e3_906)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_908 = local_t2p_l88_53a4f681e3_906
                        value_909 = _Cell(value_908)
                        _stmt_stack[-1].append(value_909)
                        value_910 = "$constructor"
                        value_911 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_910,))
                        _stmt_stack[-1].append(value_911)
                        value_912 = _Cell(value_911)
                        _stmt_stack[-1].append(value_912)
                        value_913 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_909, value_912)
                        _stmt_stack[-1].append(value_913)
                        local_t2p_l89_8ab40717a2_913 = value_913
                        _roots.scopes[-1].append(local_t2p_l89_8ab40717a2_913)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_915 = local_t2p_l88_53a4f681e3_906
                        value_916 = _Cell(value_915)
                        _stmt_stack[-1].append(value_916)
                        value_917 = local_t2p_l89_8ab40717a2_913
                        value_918 = _Cell(value_917)
                        _stmt_stack[-1].append(value_918)
                        value_919 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_916, value_918)
                        _stmt_stack[-1].append(value_919)
                        local_t2p_l90_7eadb0def4_919 = value_919
                        _roots.scopes[-1].append(local_t2p_l90_7eadb0def4_919)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_921 = local_t2p_l90_7eadb0def4_919
                    value_922 = _Cell(value_921)
                    _stmt_stack[-1].append(value_922)
                    value_923 = local_t2p_l88_53a4f681e3_906
                    value_924 = _Cell(value_923)
                    _stmt_stack[-1].append(value_924)
                    value_925 = local_t2p_l89_8ab40717a2_913
                    value_926 = _Cell(value_925)
                    _stmt_stack[-1].append(value_926)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_927 = "$ZodCheckEndsWith"
                            value_928 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_927,))
                            _stmt_stack[-1].append(value_928)
                            value_929 = _Cell(value_928)
                            _stmt_stack[-1].append(value_929)
                            value_930 = _Cell("")
                            _stmt_stack[-1].append(value_930)
                            value_931 = _Cell(2.0)
                            _stmt_stack[-1].append(value_931)
                            value_932 = _Cell("(inst, def) => {\n    $ZodCheck.init(inst, def);\n    const pattern = new RegExp(`.*${util.escapeRegex(def.suffix)}$`);\n    def.pattern ?? (def.pattern = pattern);\n    inst._zod.check = (payload) => {\n        if (payload.value.endsWith(def.suffix))\n            return;\n        payload.issues.push({\n            origin: \"string\",\n            code: \"invalid_format\",\n            format: \"ends_with\",\n            suffix: def.suffix,\n            input: payload.value,\n            inst,\n            continue: !def.abort,\n        });\n    };\n}")
                            _stmt_stack[-1].append(value_932)
                            value_933 = _Cell(False)
                            _stmt_stack[-1].append(value_933)
                            value_934 = _Cell(True)
                            _stmt_stack[-1].append(value_934)
                            def value_935():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_5af5d82508(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_935()
                                return _Function(unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_5af5d82508, invoke, clone, state._function_code(unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_5af5d82508), (state, ))
                            value_936 = _roots.keep(value_935())
                            value_937 = _Cell(value_936)
                            _stmt_stack[-1].append(value_937)
                            value_938 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_930, value_931, value_932, value_933, value_934, value_937)
                            _stmt_stack[-1].append(value_938)
                            value_939 = _Cell(value_938)
                            _stmt_stack[-1].append(value_939)
                            value_940 = _roots.keep(_Vector([value_929, value_939], 2))
                            local_t2p_l91_73f9084c56_940 = _roots.bind(_Cell(value_940))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_942 = _roots.keep(local_t2p_l91_73f9084c56_940)
                        value_943 = value_942
                    value_944 = _Cell(value_943)
                    _stmt_stack[-1].append(value_944)
                    value_945 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_922, value_924, value_926, value_944)
                    _stmt_stack[-1].append(value_945)
                    value_946 = value_945
                value_947 = _Cell(value_946)
                _stmt_stack[-1].append(value_947)
                value_948 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_903, value_947)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_949 = state.global____npm_cache_packages_e149b34141797f1bdf_51d7f1fa2f.get()
                _stmt_stack[-1].append(value_949)
                value_950 = _Cell(value_949)
                _stmt_stack[-1].append(value_950)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_951 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                        _stmt_stack[-1].append(value_951)
                        value_952 = _Cell(value_951)
                        _stmt_stack[-1].append(value_952)
                        value_953 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_952)
                        _stmt_stack[-1].append(value_953)
                        local_t2p_l92_887e886a3b_953 = value_953
                        _roots.scopes[-1].append(local_t2p_l92_887e886a3b_953)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_955 = local_t2p_l92_887e886a3b_953
                        value_956 = _Cell(value_955)
                        _stmt_stack[-1].append(value_956)
                        value_957 = "$constructor"
                        value_958 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_957,))
                        _stmt_stack[-1].append(value_958)
                        value_959 = _Cell(value_958)
                        _stmt_stack[-1].append(value_959)
                        value_960 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_956, value_959)
                        _stmt_stack[-1].append(value_960)
                        local_t2p_l93_bae8f70828_960 = value_960
                        _roots.scopes[-1].append(local_t2p_l93_bae8f70828_960)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_962 = local_t2p_l92_887e886a3b_953
                        value_963 = _Cell(value_962)
                        _stmt_stack[-1].append(value_963)
                        value_964 = local_t2p_l93_bae8f70828_960
                        value_965 = _Cell(value_964)
                        _stmt_stack[-1].append(value_965)
                        value_966 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_963, value_965)
                        _stmt_stack[-1].append(value_966)
                        local_t2p_l94_457d2acd90_966 = value_966
                        _roots.scopes[-1].append(local_t2p_l94_457d2acd90_966)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_968 = local_t2p_l94_457d2acd90_966
                    value_969 = _Cell(value_968)
                    _stmt_stack[-1].append(value_969)
                    value_970 = local_t2p_l92_887e886a3b_953
                    value_971 = _Cell(value_970)
                    _stmt_stack[-1].append(value_971)
                    value_972 = local_t2p_l93_bae8f70828_960
                    value_973 = _Cell(value_972)
                    _stmt_stack[-1].append(value_973)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_974 = "$ZodCheckProperty"
                            value_975 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_974,))
                            _stmt_stack[-1].append(value_975)
                            value_976 = _Cell(value_975)
                            _stmt_stack[-1].append(value_976)
                            value_977 = _Cell("")
                            _stmt_stack[-1].append(value_977)
                            value_978 = _Cell(2.0)
                            _stmt_stack[-1].append(value_978)
                            value_979 = _Cell("(inst, def) => {\n    $ZodCheck.init(inst, def);\n    inst._zod.check = (payload) => {\n        const result = def.schema._zod.run({\n            value: payload.value[def.property],\n            issues: [],\n        }, {});\n        if (result instanceof Promise) {\n            return result.then((result) => handleCheckPropertyResult(result, payload, def.property));\n        }\n        handleCheckPropertyResult(result, payload, def.property);\n        return;\n    };\n}")
                            _stmt_stack[-1].append(value_979)
                            value_980 = _Cell(False)
                            _stmt_stack[-1].append(value_980)
                            value_981 = _Cell(True)
                            _stmt_stack[-1].append(value_981)
                            def value_982():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_1ecf3afdf6fe.fn____npm_cache_packages_e149b34141797f1bdf_dd14691245(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_982()
                                return _Function(unit_1ecf3afdf6fe.fn____npm_cache_packages_e149b34141797f1bdf_dd14691245, invoke, clone, state._function_code(unit_1ecf3afdf6fe.fn____npm_cache_packages_e149b34141797f1bdf_dd14691245), (state, ))
                            value_983 = _roots.keep(value_982())
                            value_984 = _Cell(value_983)
                            _stmt_stack[-1].append(value_984)
                            value_985 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_977, value_978, value_979, value_980, value_981, value_984)
                            _stmt_stack[-1].append(value_985)
                            value_986 = _Cell(value_985)
                            _stmt_stack[-1].append(value_986)
                            value_987 = _roots.keep(_Vector([value_976, value_986], 2))
                            local_t2p_l95_83189293b8_987 = _roots.bind(_Cell(value_987))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_989 = _roots.keep(local_t2p_l95_83189293b8_987)
                        value_990 = value_989
                    value_991 = _Cell(value_990)
                    _stmt_stack[-1].append(value_991)
                    value_992 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_969, value_971, value_973, value_991)
                    _stmt_stack[-1].append(value_992)
                    value_993 = value_992
                value_994 = _Cell(value_993)
                _stmt_stack[-1].append(value_994)
                value_995 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_950, value_994)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_996 = state.global____npm_cache_packages_e149b34141797f1bdf_65c4dc2d87.get()
                _stmt_stack[-1].append(value_996)
                value_997 = _Cell(value_996)
                _stmt_stack[-1].append(value_997)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_998 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                        _stmt_stack[-1].append(value_998)
                        value_999 = _Cell(value_998)
                        _stmt_stack[-1].append(value_999)
                        value_1000 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_999)
                        _stmt_stack[-1].append(value_1000)
                        local_t2p_l96_15cb31a92e_1000 = value_1000
                        _roots.scopes[-1].append(local_t2p_l96_15cb31a92e_1000)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1002 = local_t2p_l96_15cb31a92e_1000
                        value_1003 = _Cell(value_1002)
                        _stmt_stack[-1].append(value_1003)
                        value_1004 = "$constructor"
                        value_1005 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1004,))
                        _stmt_stack[-1].append(value_1005)
                        value_1006 = _Cell(value_1005)
                        _stmt_stack[-1].append(value_1006)
                        value_1007 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1003, value_1006)
                        _stmt_stack[-1].append(value_1007)
                        local_t2p_l97_710aa6b62f_1007 = value_1007
                        _roots.scopes[-1].append(local_t2p_l97_710aa6b62f_1007)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1009 = local_t2p_l96_15cb31a92e_1000
                        value_1010 = _Cell(value_1009)
                        _stmt_stack[-1].append(value_1010)
                        value_1011 = local_t2p_l97_710aa6b62f_1007
                        value_1012 = _Cell(value_1011)
                        _stmt_stack[-1].append(value_1012)
                        value_1013 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1010, value_1012)
                        _stmt_stack[-1].append(value_1013)
                        local_t2p_l98_fb80d8a83a_1013 = value_1013
                        _roots.scopes[-1].append(local_t2p_l98_fb80d8a83a_1013)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1015 = local_t2p_l98_fb80d8a83a_1013
                    value_1016 = _Cell(value_1015)
                    _stmt_stack[-1].append(value_1016)
                    value_1017 = local_t2p_l96_15cb31a92e_1000
                    value_1018 = _Cell(value_1017)
                    _stmt_stack[-1].append(value_1018)
                    value_1019 = local_t2p_l97_710aa6b62f_1007
                    value_1020 = _Cell(value_1019)
                    _stmt_stack[-1].append(value_1020)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1021 = "$ZodCheckProperties"
                            value_1022 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1021,))
                            _stmt_stack[-1].append(value_1022)
                            value_1023 = _Cell(value_1022)
                            _stmt_stack[-1].append(value_1023)
                            value_1024 = _Cell("")
                            _stmt_stack[-1].append(value_1024)
                            value_1025 = _Cell(2.0)
                            _stmt_stack[-1].append(value_1025)
                            value_1026 = _Cell("(inst, def) => {\n    $ZodCheck.init(inst, def);\n    util.hide(inst, Symbol.iterator, function* () {\n        yield inst;\n    });\n    // key and schema snapshotted together: reading one live and the other cached lets a later mutation of the caller's shape object pair a stale key with a missing schema\n    let entries;\n    inst._zod.check = (payload) => {\n        // the base schema already typed the value, so only a nullish one is rejected here: the properties read on a primitive too, matching z.property() on a string's length\n        if (payload.value == null) {\n            payload.issues.push({ expected: \"object\", code: \"invalid_type\", input: payload.value, inst });\n            return undefined;\n        }\n        entries ?? (entries = Reflect.ownKeys(def.shape).map((key) => [key, def.shape[key]]));\n        const input = payload.value;\n        let proms;\n        for (const [key, schema] of entries) {\n            const result = schema._zod.run({ value: input[key], issues: [] }, {});\n            if (result instanceof Promise) {\n                proms ?? (proms = []);\n                proms.push(result.then((result) => handleCheckPropertyResult(result, payload, key)));\n            }\n            else {\n                handleCheckPropertyResult(result, payload, key);\n            }\n        }\n        if (proms)\n            return Promise.all(proms).then(() => undefined);\n        return undefined;\n    };\n}")
                            _stmt_stack[-1].append(value_1026)
                            value_1027 = _Cell(False)
                            _stmt_stack[-1].append(value_1027)
                            value_1028 = _Cell(True)
                            _stmt_stack[-1].append(value_1028)
                            def value_1029():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_44e509802e36.fn____npm_cache_packages_e149b34141797f1bdf_2adb83f889(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_1029()
                                return _Function(unit_44e509802e36.fn____npm_cache_packages_e149b34141797f1bdf_2adb83f889, invoke, clone, state._function_code(unit_44e509802e36.fn____npm_cache_packages_e149b34141797f1bdf_2adb83f889), (state, ))
                            value_1030 = _roots.keep(value_1029())
                            value_1031 = _Cell(value_1030)
                            _stmt_stack[-1].append(value_1031)
                            value_1032 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1024, value_1025, value_1026, value_1027, value_1028, value_1031)
                            _stmt_stack[-1].append(value_1032)
                            value_1033 = _Cell(value_1032)
                            _stmt_stack[-1].append(value_1033)
                            value_1034 = _roots.keep(_Vector([value_1023, value_1033], 2))
                            local_t2p_l99_92f082e013_1034 = _roots.bind(_Cell(value_1034))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1036 = _roots.keep(local_t2p_l99_92f082e013_1034)
                        value_1037 = value_1036
                    value_1038 = _Cell(value_1037)
                    _stmt_stack[-1].append(value_1038)
                    value_1039 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1016, value_1018, value_1020, value_1038)
                    _stmt_stack[-1].append(value_1039)
                    value_1040 = value_1039
                value_1041 = _Cell(value_1040)
                _stmt_stack[-1].append(value_1041)
                value_1042 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_997, value_1041)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_1043 = state.global____npm_cache_packages_e149b34141797f1bdf_ee60e8a6bc.get()
                _stmt_stack[-1].append(value_1043)
                value_1044 = _Cell(value_1043)
                _stmt_stack[-1].append(value_1044)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1045 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                        _stmt_stack[-1].append(value_1045)
                        value_1046 = _Cell(value_1045)
                        _stmt_stack[-1].append(value_1046)
                        value_1047 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_1046)
                        _stmt_stack[-1].append(value_1047)
                        local_t2p_l100_b145b592de_1047 = value_1047
                        _roots.scopes[-1].append(local_t2p_l100_b145b592de_1047)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1049 = local_t2p_l100_b145b592de_1047
                        value_1050 = _Cell(value_1049)
                        _stmt_stack[-1].append(value_1050)
                        value_1051 = "$constructor"
                        value_1052 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1051,))
                        _stmt_stack[-1].append(value_1052)
                        value_1053 = _Cell(value_1052)
                        _stmt_stack[-1].append(value_1053)
                        value_1054 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1050, value_1053)
                        _stmt_stack[-1].append(value_1054)
                        local_t2p_l101_11840e347f_1054 = value_1054
                        _roots.scopes[-1].append(local_t2p_l101_11840e347f_1054)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1056 = local_t2p_l100_b145b592de_1047
                        value_1057 = _Cell(value_1056)
                        _stmt_stack[-1].append(value_1057)
                        value_1058 = local_t2p_l101_11840e347f_1054
                        value_1059 = _Cell(value_1058)
                        _stmt_stack[-1].append(value_1059)
                        value_1060 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1057, value_1059)
                        _stmt_stack[-1].append(value_1060)
                        local_t2p_l102_cfdbf1cea5_1060 = value_1060
                        _roots.scopes[-1].append(local_t2p_l102_cfdbf1cea5_1060)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1062 = local_t2p_l102_cfdbf1cea5_1060
                    value_1063 = _Cell(value_1062)
                    _stmt_stack[-1].append(value_1063)
                    value_1064 = local_t2p_l100_b145b592de_1047
                    value_1065 = _Cell(value_1064)
                    _stmt_stack[-1].append(value_1065)
                    value_1066 = local_t2p_l101_11840e347f_1054
                    value_1067 = _Cell(value_1066)
                    _stmt_stack[-1].append(value_1067)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1068 = "$ZodCheckMimeType"
                            value_1069 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1068,))
                            _stmt_stack[-1].append(value_1069)
                            value_1070 = _Cell(value_1069)
                            _stmt_stack[-1].append(value_1070)
                            value_1071 = _Cell("")
                            _stmt_stack[-1].append(value_1071)
                            value_1072 = _Cell(2.0)
                            _stmt_stack[-1].append(value_1072)
                            value_1073 = _Cell("(inst, def) => {\n    $ZodCheck.init(inst, def);\n    const mimeSet = new Set(def.mime);\n    inst._zod.check = (payload) => {\n        if (mimeSet.has(payload.value.type))\n            return;\n        payload.issues.push({\n            code: \"invalid_value\",\n            values: def.mime,\n            input: payload.value.type,\n            inst,\n            continue: !def.abort,\n        });\n    };\n}")
                            _stmt_stack[-1].append(value_1073)
                            value_1074 = _Cell(False)
                            _stmt_stack[-1].append(value_1074)
                            value_1075 = _Cell(True)
                            _stmt_stack[-1].append(value_1075)
                            def value_1076():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_19a025ef17d0.fn____npm_cache_packages_e149b34141797f1bdf_cb3d08dd88(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_1076()
                                return _Function(unit_19a025ef17d0.fn____npm_cache_packages_e149b34141797f1bdf_cb3d08dd88, invoke, clone, state._function_code(unit_19a025ef17d0.fn____npm_cache_packages_e149b34141797f1bdf_cb3d08dd88), (state, ))
                            value_1077 = _roots.keep(value_1076())
                            value_1078 = _Cell(value_1077)
                            _stmt_stack[-1].append(value_1078)
                            value_1079 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1071, value_1072, value_1073, value_1074, value_1075, value_1078)
                            _stmt_stack[-1].append(value_1079)
                            value_1080 = _Cell(value_1079)
                            _stmt_stack[-1].append(value_1080)
                            value_1081 = _roots.keep(_Vector([value_1070, value_1080], 2))
                            local_t2p_l103_c6600a5705_1081 = _roots.bind(_Cell(value_1081))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1083 = _roots.keep(local_t2p_l103_c6600a5705_1081)
                        value_1084 = value_1083
                    value_1085 = _Cell(value_1084)
                    _stmt_stack[-1].append(value_1085)
                    value_1086 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1063, value_1065, value_1067, value_1085)
                    _stmt_stack[-1].append(value_1086)
                    value_1087 = value_1086
                value_1088 = _Cell(value_1087)
                _stmt_stack[-1].append(value_1088)
                value_1089 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1044, value_1088)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_1090 = state.global____npm_cache_packages_e149b34141797f1bdf_026d46d150.get()
                _stmt_stack[-1].append(value_1090)
                value_1091 = _Cell(value_1090)
                _stmt_stack[-1].append(value_1091)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1092 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                        _stmt_stack[-1].append(value_1092)
                        value_1093 = _Cell(value_1092)
                        _stmt_stack[-1].append(value_1093)
                        value_1094 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_1093)
                        _stmt_stack[-1].append(value_1094)
                        local_t2p_l104_7e36effbcb_1094 = value_1094
                        _roots.scopes[-1].append(local_t2p_l104_7e36effbcb_1094)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1096 = local_t2p_l104_7e36effbcb_1094
                        value_1097 = _Cell(value_1096)
                        _stmt_stack[-1].append(value_1097)
                        value_1098 = "$constructor"
                        value_1099 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1098,))
                        _stmt_stack[-1].append(value_1099)
                        value_1100 = _Cell(value_1099)
                        _stmt_stack[-1].append(value_1100)
                        value_1101 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1097, value_1100)
                        _stmt_stack[-1].append(value_1101)
                        local_t2p_l105_94afa48e74_1101 = value_1101
                        _roots.scopes[-1].append(local_t2p_l105_94afa48e74_1101)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1103 = local_t2p_l104_7e36effbcb_1094
                        value_1104 = _Cell(value_1103)
                        _stmt_stack[-1].append(value_1104)
                        value_1105 = local_t2p_l105_94afa48e74_1101
                        value_1106 = _Cell(value_1105)
                        _stmt_stack[-1].append(value_1106)
                        value_1107 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1104, value_1106)
                        _stmt_stack[-1].append(value_1107)
                        local_t2p_l106_ce297db04e_1107 = value_1107
                        _roots.scopes[-1].append(local_t2p_l106_ce297db04e_1107)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1109 = local_t2p_l106_ce297db04e_1107
                    value_1110 = _Cell(value_1109)
                    _stmt_stack[-1].append(value_1110)
                    value_1111 = local_t2p_l104_7e36effbcb_1094
                    value_1112 = _Cell(value_1111)
                    _stmt_stack[-1].append(value_1112)
                    value_1113 = local_t2p_l105_94afa48e74_1101
                    value_1114 = _Cell(value_1113)
                    _stmt_stack[-1].append(value_1114)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1115 = "$ZodCheckOverwrite"
                            value_1116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1115,))
                            _stmt_stack[-1].append(value_1116)
                            value_1117 = _Cell(value_1116)
                            _stmt_stack[-1].append(value_1117)
                            value_1118 = _Cell("")
                            _stmt_stack[-1].append(value_1118)
                            value_1119 = _Cell(2.0)
                            _stmt_stack[-1].append(value_1119)
                            value_1120 = _Cell("(inst, def) => {\n    $ZodCheck.init(inst, def);\n    inst._zod.check = (payload) => {\n        payload.value = def.tx(payload.value);\n    };\n}")
                            _stmt_stack[-1].append(value_1120)
                            value_1121 = _Cell(False)
                            _stmt_stack[-1].append(value_1121)
                            value_1122 = _Cell(True)
                            _stmt_stack[-1].append(value_1122)
                            def value_1123():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_a3ec58c45c64.fn____npm_cache_packages_e149b34141797f1bdf_5fe419a5e0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_1123()
                                return _Function(unit_a3ec58c45c64.fn____npm_cache_packages_e149b34141797f1bdf_5fe419a5e0, invoke, clone, state._function_code(unit_a3ec58c45c64.fn____npm_cache_packages_e149b34141797f1bdf_5fe419a5e0), (state, ))
                            value_1124 = _roots.keep(value_1123())
                            value_1125 = _Cell(value_1124)
                            _stmt_stack[-1].append(value_1125)
                            value_1126 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1118, value_1119, value_1120, value_1121, value_1122, value_1125)
                            _stmt_stack[-1].append(value_1126)
                            value_1127 = _Cell(value_1126)
                            _stmt_stack[-1].append(value_1127)
                            value_1128 = _roots.keep(_Vector([value_1117, value_1127], 2))
                            local_t2p_l107_4e12ac27c8_1128 = _roots.bind(_Cell(value_1128))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1130 = _roots.keep(local_t2p_l107_4e12ac27c8_1128)
                        value_1131 = value_1130
                    value_1132 = _Cell(value_1131)
                    _stmt_stack[-1].append(value_1132)
                    value_1133 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1110, value_1112, value_1114, value_1132)
                    _stmt_stack[-1].append(value_1133)
                    value_1134 = value_1133
                value_1135 = _Cell(value_1134)
                _stmt_stack[-1].append(value_1135)
                value_1136 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1091, value_1135)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_eba815eed6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_eba815eed6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_eba815eed6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_eba815eed6, unit_05c5b9600a1d
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_eba815eed6:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_eba815eed6 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9e6fd711d6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9e6fd711d6(state, local_t2p_l131_8161343142_0, local_t2p_l132_5f21fb8a24_1, local_t2p_l133_93c8fd8dd5_2, local_t2p_l134_a802cd0be7_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9e6fd711d6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9e6fd711d6, unit_a92caf34bf34, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9e6fd711d6:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_8 as unit_a92caf34bf34
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9e6fd711d6 = True
    with state._heap.frame(state, (local_t2p_l131_8161343142_0, local_t2p_l132_5f21fb8a24_1, local_t2p_l133_93c8fd8dd5_2, local_t2p_l134_a802cd0be7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l134_a802cd0be7_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l131_8161343142_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l132_5f21fb8a24_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l134_a802cd0be7_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l134_a802cd0be7_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a92caf34bf34.fn____npm_cache_packages_e149b34141797f1bdf_e51eb19105(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1a8d03565a = False
def fn____npm_cache_packages_e149b34141797f1bdf_1a8d03565a(state, local_t2p_l221_d6c300ab65_0, local_t2p_l222_6f0d581dde_1, local_t2p_l223_5ab93ccfa9_2, local_t2p_l224_cf6aece5de_3, local_t2p_l225_a8efe57cb0_4, local_t2p_l226_6c9e9c148d_5, local_t2p_l227_2d4d13c241_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1a8d03565a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a8d03565a, unit_3b63b15b2615, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a8d03565a:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_2 as unit_3b63b15b2615
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a8d03565a = True
    with state._heap.frame(state, (local_t2p_l221_d6c300ab65_0, local_t2p_l222_6f0d581dde_1, local_t2p_l223_5ab93ccfa9_2, local_t2p_l224_cf6aece5de_3, local_t2p_l225_a8efe57cb0_4, local_t2p_l226_6c9e9c148d_5, local_t2p_l227_2d4d13c241_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l221_d6c300ab65_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l222_6f0d581dde_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l223_5ab93ccfa9_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l227_2d4d13c241_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l224_cf6aece5de_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l225_a8efe57cb0_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l227_2d4d13c241_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_3b63b15b2615.fn____npm_cache_packages_e149b34141797f1bdf_1f2a8b6f3e(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bdbc0a17fb = False
def fn____npm_cache_packages_e149b34141797f1bdf_bdbc0a17fb(state, local_t2p_l398_6356d2a8f4_0, local_t2p_l399_3667e9a70a_1, local_t2p_l400_502dc902b0_2, local_t2p_l401_708029a851_3, local_t2p_l402_f15f260e94_4, local_t2p_l403_6b35d8057f_5, local_t2p_l404_5f22ac6c13_6, local_t2p_l405_1e5446f27f_7):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bdbc0a17fb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bdbc0a17fb, unit_c5fed1039dd5, unit_fe3700ffc78b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bdbc0a17fb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_9 as unit_fe3700ffc78b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bdbc0a17fb = True
    with state._heap.frame(state, (local_t2p_l398_6356d2a8f4_0, local_t2p_l399_3667e9a70a_1, local_t2p_l400_502dc902b0_2, local_t2p_l401_708029a851_3, local_t2p_l402_f15f260e94_4, local_t2p_l403_6b35d8057f_5, local_t2p_l404_5f22ac6c13_6, local_t2p_l405_1e5446f27f_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l398_6356d2a8f4_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l399_3667e9a70a_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l400_502dc902b0_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l401_708029a851_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l405_1e5446f27f_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l402_f15f260e94_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l403_6b35d8057f_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l405_1e5446f27f_7.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(0.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_fe3700ffc78b.fn____npm_cache_packages_e149b34141797f1bdf_dc9f9fa7d1(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_27)
                _stmt_stack[-1].append(value_28)
                _roots.operands[0].append(value_28)
                return value_28
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f1a1bb40ba = False
def fn____npm_cache_packages_e149b34141797f1bdf_f1a1bb40ba(state, local_t2p_l474_1c07885d0b_0, local_t2p_l475_7e914a0058_1, local_t2p_l476_ffeb3cef7b_2, local_t2p_l477_c38470c0d3_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f1a1bb40ba"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f1a1bb40ba, unit_ac97b36f10d7, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f1a1bb40ba:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_4 as unit_ac97b36f10d7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f1a1bb40ba = True
    with state._heap.frame(state, (local_t2p_l474_1c07885d0b_0, local_t2p_l475_7e914a0058_1, local_t2p_l476_ffeb3cef7b_2, local_t2p_l477_c38470c0d3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l477_c38470c0d3_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l474_1c07885d0b_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l475_7e914a0058_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l477_c38470c0d3_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l477_c38470c0d3_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_eab18a265e(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_04a078a3e0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_04a078a3e0(state, local_t2p_l653_07b27e793e_0, local_t2p_l654_678a640f03_1, local_t2p_l655_353af15445_2, local_t2p_l656_cd98ff9fb5_3, local_t2p_l657_7d4f4a1a81_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_04a078a3e0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_04a078a3e0, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_ac97b36f10d7, unit_cf0af30de88f, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_04a078a3e0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_4 as unit_ac97b36f10d7
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_04a078a3e0 = True
    with state._heap.frame(state, (local_t2p_l653_07b27e793e_0, local_t2p_l654_678a640f03_1, local_t2p_l655_353af15445_2, local_t2p_l656_cd98ff9fb5_3, local_t2p_l657_7d4f4a1a81_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("_a")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l658_63d3135f75_8 = value_8
                _roots.scopes[-1].append(local_t2p_l658_63d3135f75_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l658_63d3135f75_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_15 = state.global____npm_cache_packages_e149b34141797f1bdf_60155db9a6.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell("$ZodCheck")
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_16, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l659_baca5b472a_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l659_baca5b472a_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l659_baca5b472a_18
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = "init"
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_21, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l660_4f8a1c8e3f_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l660_4f8a1c8e3f_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l659_baca5b472a_18
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l660_4f8a1c8e3f_25
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_28, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l661_e945fede9b_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l661_e945fede9b_31)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = local_t2p_l661_e945fede9b_31
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = local_t2p_l659_baca5b472a_18
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = local_t2p_l660_4f8a1c8e3f_25
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    with _roots.heap.scope_context:
                        try:
                            value_39 = local_t2p_l656_cd98ff9fb5_3.get()
                            value_40 = _Cell(value_39)
                            value_41 = local_t2p_l657_7d4f4a1a81_4.get()
                            value_42 = _Cell(value_41)
                            value_43 = _Vector([value_40, value_42], 2)
                            local_t2p_l662_a458eb8ed8_43 = _roots.bind(_Cell(value_43))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_45 = _roots.keep(local_t2p_l662_a458eb8ed8_43)
                        value_46 = value_45
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_34, value_36, value_38, value_47)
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_50 = local_t2p_l656_cd98ff9fb5_3.get()
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell("_zod")
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_51, value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _Cell("def")
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_54, value_55)
                                    _stmt_stack[-1].append(value_56)
                                    local_t2p_l663_97fcd78a94_56 = value_56
                                    _roots.scopes[-1].append(local_t2p_l663_97fcd78a94_56)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_58 = local_t2p_l658_63d3135f75_8
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = local_t2p_l663_97fcd78a94_56
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_59, value_61)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_63 = local_t2p_l663_97fcd78a94_56
                                value_64 = value_63
                            value_65 = _roots.keep(value_64)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell("when")
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_66, value_67)
                        _stmt_stack[-1].append(value_68)
                        local_t2p_l664_0e5f0726fa_68 = value_68
                        _roots.scopes[-1].append(local_t2p_l664_0e5f0726fa_68)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_70 = local_t2p_l664_0e5f0726fa_68
                    value_71 = value_70.tag
                    value_72 = value_71 == 0
                    value_73 = value_72
                    if not value_72:
                        value_74 = local_t2p_l664_0e5f0726fa_68
                        value_75 = value_74.tag
                        value_76 = value_75 == 1
                        value_73 = value_76
                    if value_73:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_78 = local_t2p_l658_63d3135f75_8
                                value_79 = _Cell(value_78)
                                _stmt_stack[-1].append(value_79)
                                value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_79)
                                _stmt_stack[-1].append(value_80)
                                local_t2p_l665_f03452befc_80 = value_80
                                _roots.scopes[-1].append(local_t2p_l665_f03452befc_80)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_82 = "when"
                                value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
                                local_t2p_l666_e16dd55cc3_83 = value_83
                                _roots.scopes[-1].append(local_t2p_l666_e16dd55cc3_83)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_85 = state.global____npm_cache_packages_e149b34141797f1bdf_96892c0266.get()
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = _Cell("_whenHasLength")
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_86, value_87)
                                    _stmt_stack[-1].append(value_88)
                                    local_t2p_l667_78a377b956_88 = value_88
                                    _roots.scopes[-1].append(local_t2p_l667_78a377b956_88)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_90 = local_t2p_l665_f03452befc_80
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = local_t2p_l666_e16dd55cc3_83
                                    value_93 = _Cell(value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = local_t2p_l667_78a377b956_88
                                    value_95 = _Cell(value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _Cell(True)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_91, value_93, value_95, value_96)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_98 = local_t2p_l667_78a377b956_88
                                value_99 = value_98
                            value_100 = _roots.keep(value_99)
                        value_77 = value_100
                    else:
                        value_101 = local_t2p_l664_0e5f0726fa_68
                        value_77 = value_101
                    value_102 = _roots.keep(value_77)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_103 = local_t2p_l656_cd98ff9fb5_3.get()
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell("_zod")
                        _stmt_stack[-1].append(value_105)
                        value_106 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_104, value_105)
                        _stmt_stack[-1].append(value_106)
                        local_t2p_l668_105b601752_106 = value_106
                        _roots.scopes[-1].append(local_t2p_l668_105b601752_106)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_108 = "check"
                        value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_108,))
                        local_t2p_l669_b5eb9cb06d_109 = value_109
                        _roots.scopes[-1].append(local_t2p_l669_b5eb9cb06d_109)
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
                            value_113 = _Cell("(payload) => {\n        const input = payload.value;\n        const units = input.length;\n        // A code point is one or two UTF-16 units, so fewer units than the floor can never reach it and twice the floor always clears it. Only in between is the exact count in doubt.\n        const length = typeof input === \"string\" && units >= def.minimum && units < def.minimum * 2\n            ? util.codePointLength(input)\n            : units;\n        if (length >= def.minimum)\n            return;\n        const origin = util.getLengthableOrigin(input);\n        payload.issues.push({\n            origin,\n            code: \"too_small\",\n            minimum: def.minimum,\n            inclusive: true,\n            input,\n            inst,\n            continue: !def.abort,\n        });\n    }")
                            _stmt_stack[-1].append(value_113)
                            value_114 = _Cell(False)
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell(True)
                            _stmt_stack[-1].append(value_115)
                            value_116 = local_t2p_l656_cd98ff9fb5_3.get()
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = local_t2p_l657_7d4f4a1a81_4.get()
                            _stmt_stack[-1].append(value_118)
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            def value_120(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_d39dabd039(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_121 = capture0.get()
                                    value_122 = _storage._copy_e18b50ad06c684(value_121, True)
                                    value_123 = _Cell(value_122)
                                    value_124 = capture1.get()
                                    value_125 = _storage._copy_e18b50ad06c684(value_124, True)
                                    value_126 = _Cell(value_125)
                                    return value_120(value_123, value_126)
                                return _Function(unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_d39dabd039, invoke, clone, state._function_code(unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_d39dabd039), (state, capture0, capture1,))
                            value_127 = _roots.keep(value_120(value_117, value_119))
                            value_128 = _Cell(value_127)
                            _stmt_stack[-1].append(value_128)
                            value_129 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_111, value_112, value_113, value_114, value_115, value_128)
                            _stmt_stack[-1].append(value_129)
                            local_t2p_l670_82db0306ec_129 = value_129
                            _roots.scopes[-1].append(local_t2p_l670_82db0306ec_129)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_131 = local_t2p_l668_105b601752_106
                            value_132 = _Cell(value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = local_t2p_l669_b5eb9cb06d_109
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = local_t2p_l670_82db0306ec_129
                            value_136 = _Cell(value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = _Cell(True)
                            _stmt_stack[-1].append(value_137)
                            value_138 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_132, value_134, value_136, value_137)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_139 = local_t2p_l670_82db0306ec_129
                        value_140 = value_139
                    value_141 = _roots.keep(value_140)
            except (_Return, _Thrown) as _stmt_error:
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
                value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_142)
                return value_142
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fde6d27e6f = False
def fn____npm_cache_packages_e149b34141797f1bdf_fde6d27e6f(state, local_t2p_l885_4a798794b6_0, local_t2p_l886_1e2d09f06c_1, local_t2p_l887_cde8f3ad78_2, local_t2p_l888_2e85d73c00_3, local_t2p_l889_49782b2e23_4, local_t2p_l890_81eec5714b_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fde6d27e6f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fde6d27e6f, unit_ac97b36f10d7, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fde6d27e6f:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_4 as unit_ac97b36f10d7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fde6d27e6f = True
    with state._heap.frame(state, (local_t2p_l885_4a798794b6_0, local_t2p_l886_1e2d09f06c_1, local_t2p_l887_cde8f3ad78_2, local_t2p_l888_2e85d73c00_3, local_t2p_l889_49782b2e23_4, local_t2p_l890_81eec5714b_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l885_4a798794b6_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l886_1e2d09f06c_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l890_81eec5714b_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l887_cde8f3ad78_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l888_2e85d73c00_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l890_81eec5714b_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_261ff63531(state, value_8, value_10, value_12, value_14, value_16, value_21)
                _stmt_stack[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2c94457f35 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2c94457f35(state, local_t2p_l1073_d3f4cd62d8_0, local_t2p_l1074_a84142884e_1) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2c94457f35"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2c94457f35, unit_700acde97527, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2c94457f35:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_a as unit_700acde97527
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2c94457f35 = True
    with state._heap.frame(state, (local_t2p_l1073_d3f4cd62d8_0, local_t2p_l1074_a84142884e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1074_a84142884e_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1073_d3f4cd62d8_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_700acde97527.fn____npm_cache_packages_e149b34141797f1bdf_301b3880f3(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _storage._copy_e18b50ad06c684(value_8, True)
                        value_10 = _Cell(value_9)
                        return value_7(value_10)
                    return _Function(unit_700acde97527.fn____npm_cache_packages_e149b34141797f1bdf_301b3880f3, invoke, clone, state._function_code(unit_700acde97527.fn____npm_cache_packages_e149b34141797f1bdf_301b3880f3), (state, capture0,))
                value_11 = _roots.keep(value_7(value_6))
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_12)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0a4fe4212b = False
def fn____npm_cache_packages_e149b34141797f1bdf_0a4fe4212b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0a4fe4212b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a4fe4212b, unit_cf0af30de88f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a4fe4212b:
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a4fe4212b = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_d07f18a2d0.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cff15823c6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cff15823c6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cff15823c6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cff15823c6, unit_cf0af30de88f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cff15823c6:
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cff15823c6 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_30d38e177b.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3d4057cbb8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3d4057cbb8(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3d4057cbb8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3d4057cbb8, unit_cf0af30de88f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3d4057cbb8:
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3d4057cbb8 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_ee60e8a6bc.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2c7b1c38a9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2c7b1c38a9(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2c7b1c38a9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2c7b1c38a9, unit_cf0af30de88f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2c7b1c38a9:
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2c7b1c38a9 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_026d46d150.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_60570ba400 = False
def fn____npm_cache_packages_e149b34141797f1bdf_60570ba400(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_60570ba400"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_60570ba400, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_60570ba400:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_60570ba400 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodCheckLengthEquals")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b568190735 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b568190735(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b568190735"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b568190735, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b568190735:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b568190735 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodCheckProperties")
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
