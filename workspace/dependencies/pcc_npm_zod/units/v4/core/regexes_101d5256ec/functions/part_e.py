# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_39ca3195c7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_39ca3195c7(state, local_t2p_l54_0591951947_0, local_t2p_l55_88de113ff7_1, local_t2p_l56_3eec12e389_2, local_t2p_l57_b6d032597d_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_39ca3195c7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_39ca3195c7, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_39ca3195c7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_39ca3195c7 = True
    with state._heap.frame(state, (local_t2p_l54_0591951947_0, local_t2p_l55_88de113ff7_1, local_t2p_l56_3eec12e389_2, local_t2p_l57_b6d032597d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("RegExp")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_9 = "^[A-Za-z0-9_-]{"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l57_b6d032597d_3.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = "}$"
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_15, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_11, value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _roots.keep(_Vector([value_22], 1))
                        local_t2p_l58_6c79e4146d_23 = _roots.bind(_Cell(value_23))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l58_6c79e4146d_23)
                    value_26 = value_25
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_8, value_27)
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
            try:
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_29)
                return value_29
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a332b65a58 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a332b65a58(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a332b65a58"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a332b65a58, unit_0fd696333616, unit_1f26d5d692bc, unit_27013d748957, unit_2ebef5f2b51b, unit_3505004750d2, unit_3f4e06fa61c5, unit_5f1acd6a945c, unit_7a76fddd24ed, unit_84a3b08d1640, unit_9418e6777684, unit_9e33e257110f, unit_b3959dd5d24e, unit_b831b87eabba, unit_bfa99d506545, unit_c5462e96061e, unit_dd358a107152, unit_f897812d1b32
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a332b65a58:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_2 as unit_1f26d5d692bc
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_3 as unit_27013d748957
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_7 as unit_2ebef5f2b51b
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_4 as unit_3505004750d2
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_8 as unit_3f4e06fa61c5
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_0 as unit_7a76fddd24ed
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_6 as unit_84a3b08d1640
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_c as unit_9418e6777684
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_f as unit_9e33e257110f
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_1 as unit_b3959dd5d24e
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_b as unit_b831b87eabba
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_d as unit_bfa99d506545
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_a as unit_c5462e96061e
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_5 as unit_dd358a107152
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_9 as unit_f897812d1b32
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a332b65a58 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("cuid")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("cuid_244")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_44f445c847(state)
                    def clone():
                        return value_5()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_44f445c847, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_44f445c847), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("cuid2")
                _stmt_stack[-1].append(value_10)
                value_11 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("cuid2_286")
                _stmt_stack[-1].append(value_13)
                def value_14():
                    def invoke():
                        return unit_7a76fddd24ed.fn____npm_cache_packages_e149b34141797f1bdf_81c40b281b(state)
                    def clone():
                        return value_14()
                    return _Function(unit_7a76fddd24ed.fn____npm_cache_packages_e149b34141797f1bdf_81c40b281b, invoke, clone, state._function_code(unit_7a76fddd24ed.fn____npm_cache_packages_e149b34141797f1bdf_81c40b281b), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_10, value_12, value_13, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("ulid")
                _stmt_stack[-1].append(value_19)
                value_20 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("ulid_322")
                _stmt_stack[-1].append(value_22)
                def value_23():
                    def invoke():
                        return unit_2ebef5f2b51b.fn____npm_cache_packages_e149b34141797f1bdf_b4b0938c7a(state)
                    def clone():
                        return value_23()
                    return _Function(unit_2ebef5f2b51b.fn____npm_cache_packages_e149b34141797f1bdf_b4b0938c7a, invoke, clone, state._function_code(unit_2ebef5f2b51b.fn____npm_cache_packages_e149b34141797f1bdf_b4b0938c7a), (state, ))
                value_24 = _roots.keep(value_23())
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_19, value_21, value_22, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("xid")
                _stmt_stack[-1].append(value_28)
                value_29 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("xid_388")
                _stmt_stack[-1].append(value_31)
                def value_32():
                    def invoke():
                        return unit_b3959dd5d24e.fn____npm_cache_packages_e149b34141797f1bdf_771173f2ab(state)
                    def clone():
                        return value_32()
                    return _Function(unit_b3959dd5d24e.fn____npm_cache_packages_e149b34141797f1bdf_771173f2ab, invoke, clone, state._function_code(unit_b3959dd5d24e.fn____npm_cache_packages_e149b34141797f1bdf_771173f2ab), (state, ))
                value_33 = _roots.keep(value_32())
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_28, value_30, value_31, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("ksuid")
                _stmt_stack[-1].append(value_37)
                value_38 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("ksuid_428")
                _stmt_stack[-1].append(value_40)
                def value_41():
                    def invoke():
                        return unit_2ebef5f2b51b.fn____npm_cache_packages_e149b34141797f1bdf_8a09d27ac9(state)
                    def clone():
                        return value_41()
                    return _Function(unit_2ebef5f2b51b.fn____npm_cache_packages_e149b34141797f1bdf_8a09d27ac9, invoke, clone, state._function_code(unit_2ebef5f2b51b.fn____npm_cache_packages_e149b34141797f1bdf_8a09d27ac9), (state, ))
                value_42 = _roots.keep(value_41())
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_37, value_39, value_40, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("nanoid")
                _stmt_stack[-1].append(value_46)
                value_47 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("nanoid_470")
                _stmt_stack[-1].append(value_49)
                def value_50():
                    def invoke():
                        return unit_bfa99d506545.fn____npm_cache_packages_e149b34141797f1bdf_a5f9e7d5c5(state)
                    def clone():
                        return value_50()
                    return _Function(unit_bfa99d506545.fn____npm_cache_packages_e149b34141797f1bdf_a5f9e7d5c5, invoke, clone, state._function_code(unit_bfa99d506545.fn____npm_cache_packages_e149b34141797f1bdf_a5f9e7d5c5), (state, ))
                value_51 = _roots.keep(value_50())
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_46, value_48, value_49, value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("nanoidOfLength")
                _stmt_stack[-1].append(value_55)
                value_56 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("nanoidOfLength_518")
                _stmt_stack[-1].append(value_58)
                def value_59():
                    def invoke():
                        return unit_3505004750d2.fn____npm_cache_packages_e149b34141797f1bdf_e0ab270b54(state)
                    def clone():
                        return value_59()
                    return _Function(unit_3505004750d2.fn____npm_cache_packages_e149b34141797f1bdf_e0ab270b54, invoke, clone, state._function_code(unit_3505004750d2.fn____npm_cache_packages_e149b34141797f1bdf_e0ab270b54), (state, ))
                value_60 = _roots.keep(value_59())
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_55, value_57, value_58, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("duration")
                _stmt_stack[-1].append(value_64)
                value_65 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell("duration_743")
                _stmt_stack[-1].append(value_67)
                def value_68():
                    def invoke():
                        return unit_3f4e06fa61c5.fn____npm_cache_packages_e149b34141797f1bdf_a2285f39e7(state)
                    def clone():
                        return value_68()
                    return _Function(unit_3f4e06fa61c5.fn____npm_cache_packages_e149b34141797f1bdf_a2285f39e7, invoke, clone, state._function_code(unit_3f4e06fa61c5.fn____npm_cache_packages_e149b34141797f1bdf_a2285f39e7), (state, ))
                value_69 = _roots.keep(value_68())
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_64, value_66, value_67, value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell("extendedDuration")
                _stmt_stack[-1].append(value_73)
                value_74 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell("extendedDuration_998")
                _stmt_stack[-1].append(value_76)
                def value_77():
                    def invoke():
                        return unit_b3959dd5d24e.fn____npm_cache_packages_e149b34141797f1bdf_1be4451525(state)
                    def clone():
                        return value_77()
                    return _Function(unit_b3959dd5d24e.fn____npm_cache_packages_e149b34141797f1bdf_1be4451525, invoke, clone, state._function_code(unit_b3959dd5d24e.fn____npm_cache_packages_e149b34141797f1bdf_1be4451525), (state, ))
                value_78 = _roots.keep(value_77())
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_73, value_75, value_76, value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell("guid")
                _stmt_stack[-1].append(value_82)
                value_83 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell("guid_1398")
                _stmt_stack[-1].append(value_85)
                def value_86():
                    def invoke():
                        return unit_7a76fddd24ed.fn____npm_cache_packages_e149b34141797f1bdf_24d9e0c386(state)
                    def clone():
                        return value_86()
                    return _Function(unit_7a76fddd24ed.fn____npm_cache_packages_e149b34141797f1bdf_24d9e0c386, invoke, clone, state._function_code(unit_7a76fddd24ed.fn____npm_cache_packages_e149b34141797f1bdf_24d9e0c386), (state, ))
                value_87 = _roots.keep(value_86())
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_82, value_84, value_85, value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell("uuid")
                _stmt_stack[-1].append(value_91)
                value_92 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell("uuid_1673")
                _stmt_stack[-1].append(value_94)
                def value_95():
                    def invoke():
                        return unit_b831b87eabba.fn____npm_cache_packages_e149b34141797f1bdf_38eec1f29a(state)
                    def clone():
                        return value_95()
                    return _Function(unit_b831b87eabba.fn____npm_cache_packages_e149b34141797f1bdf_38eec1f29a, invoke, clone, state._function_code(unit_b831b87eabba.fn____npm_cache_packages_e149b34141797f1bdf_38eec1f29a), (state, ))
                value_96 = _roots.keep(value_95())
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_91, value_93, value_94, value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell("uuid4")
                _stmt_stack[-1].append(value_100)
                value_101 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell("uuid4_2038")
                _stmt_stack[-1].append(value_103)
                def value_104():
                    def invoke():
                        return unit_9e33e257110f.fn____npm_cache_packages_e149b34141797f1bdf_a706f0e632(state)
                    def clone():
                        return value_104()
                    return _Function(unit_9e33e257110f.fn____npm_cache_packages_e149b34141797f1bdf_a706f0e632, invoke, clone, state._function_code(unit_9e33e257110f.fn____npm_cache_packages_e149b34141797f1bdf_a706f0e632), (state, ))
                value_105 = _roots.keep(value_104())
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_100, value_102, value_103, value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell("uuid6")
                _stmt_stack[-1].append(value_109)
                value_110 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell("uuid6_2082")
                _stmt_stack[-1].append(value_112)
                def value_113():
                    def invoke():
                        return unit_b3959dd5d24e.fn____npm_cache_packages_e149b34141797f1bdf_edf488dcdd(state)
                    def clone():
                        return value_113()
                    return _Function(unit_b3959dd5d24e.fn____npm_cache_packages_e149b34141797f1bdf_edf488dcdd, invoke, clone, state._function_code(unit_b3959dd5d24e.fn____npm_cache_packages_e149b34141797f1bdf_edf488dcdd), (state, ))
                value_114 = _roots.keep(value_113())
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_109, value_111, value_112, value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell("uuid7")
                _stmt_stack[-1].append(value_118)
                value_119 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell("uuid7_2126")
                _stmt_stack[-1].append(value_121)
                def value_122():
                    def invoke():
                        return unit_27013d748957.fn____npm_cache_packages_e149b34141797f1bdf_8faa52ba45(state)
                    def clone():
                        return value_122()
                    return _Function(unit_27013d748957.fn____npm_cache_packages_e149b34141797f1bdf_8faa52ba45, invoke, clone, state._function_code(unit_27013d748957.fn____npm_cache_packages_e149b34141797f1bdf_8faa52ba45), (state, ))
                value_123 = _roots.keep(value_122())
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_118, value_120, value_121, value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell("email")
                _stmt_stack[-1].append(value_127)
                value_128 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell("email_2204")
                _stmt_stack[-1].append(value_130)
                def value_131():
                    def invoke():
                        return unit_27013d748957.fn____npm_cache_packages_e149b34141797f1bdf_106ab9f4a6(state)
                    def clone():
                        return value_131()
                    return _Function(unit_27013d748957.fn____npm_cache_packages_e149b34141797f1bdf_106ab9f4a6, invoke, clone, state._function_code(unit_27013d748957.fn____npm_cache_packages_e149b34141797f1bdf_106ab9f4a6), (state, ))
                value_132 = _roots.keep(value_131())
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_127, value_129, value_130, value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell("html5Email")
                _stmt_stack[-1].append(value_136)
                value_137 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell("html5Email_2494")
                _stmt_stack[-1].append(value_139)
                def value_140():
                    def invoke():
                        return unit_b3959dd5d24e.fn____npm_cache_packages_e149b34141797f1bdf_ca58fdc4e2(state)
                    def clone():
                        return value_140()
                    return _Function(unit_b3959dd5d24e.fn____npm_cache_packages_e149b34141797f1bdf_ca58fdc4e2, invoke, clone, state._function_code(unit_b3959dd5d24e.fn____npm_cache_packages_e149b34141797f1bdf_ca58fdc4e2), (state, ))
                value_141 = _roots.keep(value_140())
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_136, value_138, value_139, value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell("rfc5322Email")
                _stmt_stack[-1].append(value_145)
                value_146 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell("rfc5322Email_2726")
                _stmt_stack[-1].append(value_148)
                def value_149():
                    def invoke():
                        return unit_27013d748957.fn____npm_cache_packages_e149b34141797f1bdf_3ad0b7ec02(state)
                    def clone():
                        return value_149()
                    return _Function(unit_27013d748957.fn____npm_cache_packages_e149b34141797f1bdf_3ad0b7ec02, invoke, clone, state._function_code(unit_27013d748957.fn____npm_cache_packages_e149b34141797f1bdf_3ad0b7ec02), (state, ))
                value_150 = _roots.keep(value_149())
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_145, value_147, value_148, value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell("unicodeEmail")
                _stmt_stack[-1].append(value_154)
                value_155 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell("unicodeEmail_3006")
                _stmt_stack[-1].append(value_157)
                def value_158():
                    def invoke():
                        return unit_3f4e06fa61c5.fn____npm_cache_packages_e149b34141797f1bdf_08cd829a62(state)
                    def clone():
                        return value_158()
                    return _Function(unit_3f4e06fa61c5.fn____npm_cache_packages_e149b34141797f1bdf_08cd829a62, invoke, clone, state._function_code(unit_3f4e06fa61c5.fn____npm_cache_packages_e149b34141797f1bdf_08cd829a62), (state, ))
                value_159 = _roots.keep(value_158())
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_154, value_156, value_157, value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = _Cell("idnEmail")
                _stmt_stack[-1].append(value_163)
                value_164 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell("idnEmail_3068")
                _stmt_stack[-1].append(value_166)
                def value_167():
                    def invoke():
                        return unit_3f4e06fa61c5.fn____npm_cache_packages_e149b34141797f1bdf_9eda018b52(state)
                    def clone():
                        return value_167()
                    return _Function(unit_3f4e06fa61c5.fn____npm_cache_packages_e149b34141797f1bdf_9eda018b52, invoke, clone, state._function_code(unit_3f4e06fa61c5.fn____npm_cache_packages_e149b34141797f1bdf_9eda018b52), (state, ))
                value_168 = _roots.keep(value_167())
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_163, value_165, value_166, value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell("browserEmail")
                _stmt_stack[-1].append(value_172)
                value_173 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell(value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell("browserEmail_3106")
                _stmt_stack[-1].append(value_175)
                def value_176():
                    def invoke():
                        return unit_c5462e96061e.fn____npm_cache_packages_e149b34141797f1bdf_20c11d10f9(state)
                    def clone():
                        return value_176()
                    return _Function(unit_c5462e96061e.fn____npm_cache_packages_e149b34141797f1bdf_20c11d10f9, invoke, clone, state._function_code(unit_c5462e96061e.fn____npm_cache_packages_e149b34141797f1bdf_20c11d10f9), (state, ))
                value_177 = _roots.keep(value_176())
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_172, value_174, value_175, value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = _Cell("emoji")
                _stmt_stack[-1].append(value_181)
                value_182 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_182)
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = _Cell("emoji_3926")
                _stmt_stack[-1].append(value_184)
                def value_185():
                    def invoke():
                        return unit_1f26d5d692bc.fn____npm_cache_packages_e149b34141797f1bdf_994f0a12d8(state)
                    def clone():
                        return value_185()
                    return _Function(unit_1f26d5d692bc.fn____npm_cache_packages_e149b34141797f1bdf_994f0a12d8, invoke, clone, state._function_code(unit_1f26d5d692bc.fn____npm_cache_packages_e149b34141797f1bdf_994f0a12d8), (state, ))
                value_186 = _roots.keep(value_185())
                value_187 = _Cell(value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_181, value_183, value_184, value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                value_190 = _Cell("ipv4")
                _stmt_stack[-1].append(value_190)
                value_191 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell("ipv4_3987")
                _stmt_stack[-1].append(value_193)
                def value_194():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_d82c96a41e(state)
                    def clone():
                        return value_194()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_d82c96a41e, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_d82c96a41e), (state, ))
                value_195 = _roots.keep(value_194())
                value_196 = _Cell(value_195)
                _stmt_stack[-1].append(value_196)
                value_197 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_190, value_192, value_193, value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = _Cell(value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = _Cell("ipv6")
                _stmt_stack[-1].append(value_199)
                value_200 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_200)
                value_201 = _Cell(value_200)
                _stmt_stack[-1].append(value_201)
                value_202 = _Cell("ipv6_4126")
                _stmt_stack[-1].append(value_202)
                def value_203():
                    def invoke():
                        return unit_27013d748957.fn____npm_cache_packages_e149b34141797f1bdf_b0d9f0a77e(state)
                    def clone():
                        return value_203()
                    return _Function(unit_27013d748957.fn____npm_cache_packages_e149b34141797f1bdf_b0d9f0a77e, invoke, clone, state._function_code(unit_27013d748957.fn____npm_cache_packages_e149b34141797f1bdf_b0d9f0a77e), (state, ))
                value_204 = _roots.keep(value_203())
                value_205 = _Cell(value_204)
                _stmt_stack[-1].append(value_205)
                value_206 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_199, value_201, value_202, value_205)
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell(value_206)
                _stmt_stack[-1].append(value_207)
                value_208 = _Cell("mac")
                _stmt_stack[-1].append(value_208)
                value_209 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_209)
                value_210 = _Cell(value_209)
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell("mac_4530")
                _stmt_stack[-1].append(value_211)
                def value_212():
                    def invoke():
                        return unit_9e33e257110f.fn____npm_cache_packages_e149b34141797f1bdf_eb4e9671e8(state)
                    def clone():
                        return value_212()
                    return _Function(unit_9e33e257110f.fn____npm_cache_packages_e149b34141797f1bdf_eb4e9671e8, invoke, clone, state._function_code(unit_9e33e257110f.fn____npm_cache_packages_e149b34141797f1bdf_eb4e9671e8), (state, ))
                value_213 = _roots.keep(value_212())
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_208, value_210, value_211, value_214)
                _stmt_stack[-1].append(value_215)
                value_216 = _Cell(value_215)
                _stmt_stack[-1].append(value_216)
                value_217 = _Cell("cidrv4")
                _stmt_stack[-1].append(value_217)
                value_218 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_218)
                value_219 = _Cell(value_218)
                _stmt_stack[-1].append(value_219)
                value_220 = _Cell("cidrv4_4750")
                _stmt_stack[-1].append(value_220)
                def value_221():
                    def invoke():
                        return unit_c5462e96061e.fn____npm_cache_packages_e149b34141797f1bdf_17c1ca7164(state)
                    def clone():
                        return value_221()
                    return _Function(unit_c5462e96061e.fn____npm_cache_packages_e149b34141797f1bdf_17c1ca7164, invoke, clone, state._function_code(unit_c5462e96061e.fn____npm_cache_packages_e149b34141797f1bdf_17c1ca7164), (state, ))
                value_222 = _roots.keep(value_221())
                value_223 = _Cell(value_222)
                _stmt_stack[-1].append(value_223)
                value_224 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_217, value_219, value_220, value_223)
                _stmt_stack[-1].append(value_224)
                value_225 = _Cell(value_224)
                _stmt_stack[-1].append(value_225)
                value_226 = _Cell("cidrv6")
                _stmt_stack[-1].append(value_226)
                value_227 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_227)
                value_228 = _Cell(value_227)
                _stmt_stack[-1].append(value_228)
                value_229 = _Cell("cidrv6_4912")
                _stmt_stack[-1].append(value_229)
                def value_230():
                    def invoke():
                        return unit_3505004750d2.fn____npm_cache_packages_e149b34141797f1bdf_8e5a1cf931(state)
                    def clone():
                        return value_230()
                    return _Function(unit_3505004750d2.fn____npm_cache_packages_e149b34141797f1bdf_8e5a1cf931, invoke, clone, state._function_code(unit_3505004750d2.fn____npm_cache_packages_e149b34141797f1bdf_8e5a1cf931), (state, ))
                value_231 = _roots.keep(value_230())
                value_232 = _Cell(value_231)
                _stmt_stack[-1].append(value_232)
                value_233 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_226, value_228, value_229, value_232)
                _stmt_stack[-1].append(value_233)
                value_234 = _Cell(value_233)
                _stmt_stack[-1].append(value_234)
                value_235 = _Cell("base64")
                _stmt_stack[-1].append(value_235)
                value_236 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_236)
                value_237 = _Cell(value_236)
                _stmt_stack[-1].append(value_237)
                value_238 = _Cell("base64_5449")
                _stmt_stack[-1].append(value_238)
                def value_239():
                    def invoke():
                        return unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_fa7912abfb(state)
                    def clone():
                        return value_239()
                    return _Function(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_fa7912abfb, invoke, clone, state._function_code(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_fa7912abfb), (state, ))
                value_240 = _roots.keep(value_239())
                value_241 = _Cell(value_240)
                _stmt_stack[-1].append(value_241)
                value_242 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_235, value_237, value_238, value_241)
                _stmt_stack[-1].append(value_242)
                value_243 = _Cell(value_242)
                _stmt_stack[-1].append(value_243)
                value_244 = _Cell("base64url")
                _stmt_stack[-1].append(value_244)
                value_245 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_245)
                value_246 = _Cell(value_245)
                _stmt_stack[-1].append(value_246)
                value_247 = _Cell("base64url_5550")
                _stmt_stack[-1].append(value_247)
                def value_248():
                    def invoke():
                        return unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_aa4f7c4789(state)
                    def clone():
                        return value_248()
                    return _Function(unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_aa4f7c4789, invoke, clone, state._function_code(unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_aa4f7c4789), (state, ))
                value_249 = _roots.keep(value_248())
                value_250 = _Cell(value_249)
                _stmt_stack[-1].append(value_250)
                value_251 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_244, value_246, value_247, value_250)
                _stmt_stack[-1].append(value_251)
                value_252 = _Cell(value_251)
                _stmt_stack[-1].append(value_252)
                value_253 = _Cell("hostname")
                _stmt_stack[-1].append(value_253)
                value_254 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_254)
                value_255 = _Cell(value_254)
                _stmt_stack[-1].append(value_255)
                value_256 = _Cell("hostname_5807")
                _stmt_stack[-1].append(value_256)
                def value_257():
                    def invoke():
                        return unit_27013d748957.fn____npm_cache_packages_e149b34141797f1bdf_f93736d8f0(state)
                    def clone():
                        return value_257()
                    return _Function(unit_27013d748957.fn____npm_cache_packages_e149b34141797f1bdf_f93736d8f0, invoke, clone, state._function_code(unit_27013d748957.fn____npm_cache_packages_e149b34141797f1bdf_f93736d8f0), (state, ))
                value_258 = _roots.keep(value_257())
                value_259 = _Cell(value_258)
                _stmt_stack[-1].append(value_259)
                value_260 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_253, value_255, value_256, value_259)
                _stmt_stack[-1].append(value_260)
                value_261 = _Cell(value_260)
                _stmt_stack[-1].append(value_261)
                value_262 = _Cell("domain")
                _stmt_stack[-1].append(value_262)
                value_263 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_263)
                value_264 = _Cell(value_263)
                _stmt_stack[-1].append(value_264)
                value_265 = _Cell("domain_5953")
                _stmt_stack[-1].append(value_265)
                def value_266():
                    def invoke():
                        return unit_f897812d1b32.fn____npm_cache_packages_e149b34141797f1bdf_e85fa6c876(state)
                    def clone():
                        return value_266()
                    return _Function(unit_f897812d1b32.fn____npm_cache_packages_e149b34141797f1bdf_e85fa6c876, invoke, clone, state._function_code(unit_f897812d1b32.fn____npm_cache_packages_e149b34141797f1bdf_e85fa6c876), (state, ))
                value_267 = _roots.keep(value_266())
                value_268 = _Cell(value_267)
                _stmt_stack[-1].append(value_268)
                value_269 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_262, value_264, value_265, value_268)
                _stmt_stack[-1].append(value_269)
                value_270 = _Cell(value_269)
                _stmt_stack[-1].append(value_270)
                value_271 = _Cell("httpProtocol")
                _stmt_stack[-1].append(value_271)
                value_272 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_272)
                value_273 = _Cell(value_272)
                _stmt_stack[-1].append(value_273)
                value_274 = _Cell("httpProtocol_6058")
                _stmt_stack[-1].append(value_274)
                def value_275():
                    def invoke():
                        return unit_f897812d1b32.fn____npm_cache_packages_e149b34141797f1bdf_5e4e43d213(state)
                    def clone():
                        return value_275()
                    return _Function(unit_f897812d1b32.fn____npm_cache_packages_e149b34141797f1bdf_5e4e43d213, invoke, clone, state._function_code(unit_f897812d1b32.fn____npm_cache_packages_e149b34141797f1bdf_5e4e43d213), (state, ))
                value_276 = _roots.keep(value_275())
                value_277 = _Cell(value_276)
                _stmt_stack[-1].append(value_277)
                value_278 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_271, value_273, value_274, value_277)
                _stmt_stack[-1].append(value_278)
                value_279 = _Cell(value_278)
                _stmt_stack[-1].append(value_279)
                value_280 = _Cell("e164")
                _stmt_stack[-1].append(value_280)
                value_281 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_281)
                value_282 = _Cell(value_281)
                _stmt_stack[-1].append(value_282)
                value_283 = _Cell("e164_6265")
                _stmt_stack[-1].append(value_283)
                def value_284():
                    def invoke():
                        return unit_2ebef5f2b51b.fn____npm_cache_packages_e149b34141797f1bdf_a5cf9b81d3(state)
                    def clone():
                        return value_284()
                    return _Function(unit_2ebef5f2b51b.fn____npm_cache_packages_e149b34141797f1bdf_a5cf9b81d3, invoke, clone, state._function_code(unit_2ebef5f2b51b.fn____npm_cache_packages_e149b34141797f1bdf_a5cf9b81d3), (state, ))
                value_285 = _roots.keep(value_284())
                value_286 = _Cell(value_285)
                _stmt_stack[-1].append(value_286)
                value_287 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_280, value_282, value_283, value_286)
                _stmt_stack[-1].append(value_287)
                value_288 = _Cell(value_287)
                _stmt_stack[-1].append(value_288)
                value_289 = _Cell("creditCard")
                _stmt_stack[-1].append(value_289)
                value_290 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_290)
                value_291 = _Cell(value_290)
                _stmt_stack[-1].append(value_291)
                value_292 = _Cell("creditCard_6485")
                _stmt_stack[-1].append(value_292)
                def value_293():
                    def invoke():
                        return unit_3f4e06fa61c5.fn____npm_cache_packages_e149b34141797f1bdf_a889c5d4a2(state)
                    def clone():
                        return value_293()
                    return _Function(unit_3f4e06fa61c5.fn____npm_cache_packages_e149b34141797f1bdf_a889c5d4a2, invoke, clone, state._function_code(unit_3f4e06fa61c5.fn____npm_cache_packages_e149b34141797f1bdf_a889c5d4a2), (state, ))
                value_294 = _roots.keep(value_293())
                value_295 = _Cell(value_294)
                _stmt_stack[-1].append(value_295)
                value_296 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_289, value_291, value_292, value_295)
                _stmt_stack[-1].append(value_296)
                value_297 = _Cell(value_296)
                _stmt_stack[-1].append(value_297)
                value_298 = _Cell("currencyCode")
                _stmt_stack[-1].append(value_298)
                value_299 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_299)
                value_300 = _Cell(value_299)
                _stmt_stack[-1].append(value_300)
                value_301 = _Cell("currencyCode_6622")
                _stmt_stack[-1].append(value_301)
                def value_302():
                    def invoke():
                        return unit_c5462e96061e.fn____npm_cache_packages_e149b34141797f1bdf_03d31752fc(state)
                    def clone():
                        return value_302()
                    return _Function(unit_c5462e96061e.fn____npm_cache_packages_e149b34141797f1bdf_03d31752fc, invoke, clone, state._function_code(unit_c5462e96061e.fn____npm_cache_packages_e149b34141797f1bdf_03d31752fc), (state, ))
                value_303 = _roots.keep(value_302())
                value_304 = _Cell(value_303)
                _stmt_stack[-1].append(value_304)
                value_305 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_298, value_300, value_301, value_304)
                _stmt_stack[-1].append(value_305)
                value_306 = _Cell(value_305)
                _stmt_stack[-1].append(value_306)
                value_307 = _Cell("iban")
                _stmt_stack[-1].append(value_307)
                value_308 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_308)
                value_309 = _Cell(value_308)
                _stmt_stack[-1].append(value_309)
                value_310 = _Cell("iban_7505")
                _stmt_stack[-1].append(value_310)
                def value_311():
                    def invoke():
                        return unit_f897812d1b32.fn____npm_cache_packages_e149b34141797f1bdf_8e8dd38450(state)
                    def clone():
                        return value_311()
                    return _Function(unit_f897812d1b32.fn____npm_cache_packages_e149b34141797f1bdf_8e8dd38450, invoke, clone, state._function_code(unit_f897812d1b32.fn____npm_cache_packages_e149b34141797f1bdf_8e8dd38450), (state, ))
                value_312 = _roots.keep(value_311())
                value_313 = _Cell(value_312)
                _stmt_stack[-1].append(value_313)
                value_314 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_307, value_309, value_310, value_313)
                _stmt_stack[-1].append(value_314)
                value_315 = _Cell(value_314)
                _stmt_stack[-1].append(value_315)
                value_316 = _Cell("date")
                _stmt_stack[-1].append(value_316)
                value_317 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_317)
                value_318 = _Cell(value_317)
                _stmt_stack[-1].append(value_318)
                value_319 = _Cell("date_8151")
                _stmt_stack[-1].append(value_319)
                def value_320():
                    def invoke():
                        return unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_0d96a22c0b(state)
                    def clone():
                        return value_320()
                    return _Function(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_0d96a22c0b, invoke, clone, state._function_code(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_0d96a22c0b), (state, ))
                value_321 = _roots.keep(value_320())
                value_322 = _Cell(value_321)
                _stmt_stack[-1].append(value_322)
                value_323 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_316, value_318, value_319, value_322)
                _stmt_stack[-1].append(value_323)
                value_324 = _Cell(value_323)
                _stmt_stack[-1].append(value_324)
                value_325 = _Cell("time")
                _stmt_stack[-1].append(value_325)
                value_326 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_326)
                value_327 = _Cell(value_326)
                _stmt_stack[-1].append(value_327)
                value_328 = _Cell("time_8666")
                _stmt_stack[-1].append(value_328)
                def value_329():
                    def invoke():
                        return unit_dd358a107152.fn____npm_cache_packages_e149b34141797f1bdf_1e97d1230f(state)
                    def clone():
                        return value_329()
                    return _Function(unit_dd358a107152.fn____npm_cache_packages_e149b34141797f1bdf_1e97d1230f, invoke, clone, state._function_code(unit_dd358a107152.fn____npm_cache_packages_e149b34141797f1bdf_1e97d1230f), (state, ))
                value_330 = _roots.keep(value_329())
                value_331 = _Cell(value_330)
                _stmt_stack[-1].append(value_331)
                value_332 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_325, value_327, value_328, value_331)
                _stmt_stack[-1].append(value_332)
                value_333 = _Cell(value_332)
                _stmt_stack[-1].append(value_333)
                value_334 = _Cell("datetime")
                _stmt_stack[-1].append(value_334)
                value_335 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_335)
                value_336 = _Cell(value_335)
                _stmt_stack[-1].append(value_336)
                value_337 = _Cell("datetime_8797")
                _stmt_stack[-1].append(value_337)
                def value_338():
                    def invoke():
                        return unit_dd358a107152.fn____npm_cache_packages_e149b34141797f1bdf_d88588e8f8(state)
                    def clone():
                        return value_338()
                    return _Function(unit_dd358a107152.fn____npm_cache_packages_e149b34141797f1bdf_d88588e8f8, invoke, clone, state._function_code(unit_dd358a107152.fn____npm_cache_packages_e149b34141797f1bdf_d88588e8f8), (state, ))
                value_339 = _roots.keep(value_338())
                value_340 = _Cell(value_339)
                _stmt_stack[-1].append(value_340)
                value_341 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_334, value_336, value_337, value_340)
                _stmt_stack[-1].append(value_341)
                value_342 = _Cell(value_341)
                _stmt_stack[-1].append(value_342)
                value_343 = _Cell("anyString")
                _stmt_stack[-1].append(value_343)
                value_344 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_344)
                value_345 = _Cell(value_344)
                _stmt_stack[-1].append(value_345)
                value_346 = _Cell("anyString_9516")
                _stmt_stack[-1].append(value_346)
                def value_347():
                    def invoke():
                        return unit_2ebef5f2b51b.fn____npm_cache_packages_e149b34141797f1bdf_6b055ae6b9(state)
                    def clone():
                        return value_347()
                    return _Function(unit_2ebef5f2b51b.fn____npm_cache_packages_e149b34141797f1bdf_6b055ae6b9, invoke, clone, state._function_code(unit_2ebef5f2b51b.fn____npm_cache_packages_e149b34141797f1bdf_6b055ae6b9), (state, ))
                value_348 = _roots.keep(value_347())
                value_349 = _Cell(value_348)
                _stmt_stack[-1].append(value_349)
                value_350 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_343, value_345, value_346, value_349)
                _stmt_stack[-1].append(value_350)
                value_351 = _Cell(value_350)
                _stmt_stack[-1].append(value_351)
                value_352 = _Cell("string")
                _stmt_stack[-1].append(value_352)
                value_353 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_353)
                value_354 = _Cell(value_353)
                _stmt_stack[-1].append(value_354)
                value_355 = _Cell("string_9557")
                _stmt_stack[-1].append(value_355)
                def value_356():
                    def invoke():
                        return unit_b3959dd5d24e.fn____npm_cache_packages_e149b34141797f1bdf_34c74ff07e(state)
                    def clone():
                        return value_356()
                    return _Function(unit_b3959dd5d24e.fn____npm_cache_packages_e149b34141797f1bdf_34c74ff07e, invoke, clone, state._function_code(unit_b3959dd5d24e.fn____npm_cache_packages_e149b34141797f1bdf_34c74ff07e), (state, ))
                value_357 = _roots.keep(value_356())
                value_358 = _Cell(value_357)
                _stmt_stack[-1].append(value_358)
                value_359 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_352, value_354, value_355, value_358)
                _stmt_stack[-1].append(value_359)
                value_360 = _Cell(value_359)
                _stmt_stack[-1].append(value_360)
                value_361 = _Cell("bigint")
                _stmt_stack[-1].append(value_361)
                value_362 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_362)
                value_363 = _Cell(value_362)
                _stmt_stack[-1].append(value_363)
                value_364 = _Cell("bigint_9736")
                _stmt_stack[-1].append(value_364)
                def value_365():
                    def invoke():
                        return unit_c5462e96061e.fn____npm_cache_packages_e149b34141797f1bdf_4799edb0a4(state)
                    def clone():
                        return value_365()
                    return _Function(unit_c5462e96061e.fn____npm_cache_packages_e149b34141797f1bdf_4799edb0a4, invoke, clone, state._function_code(unit_c5462e96061e.fn____npm_cache_packages_e149b34141797f1bdf_4799edb0a4), (state, ))
                value_366 = _roots.keep(value_365())
                value_367 = _Cell(value_366)
                _stmt_stack[-1].append(value_367)
                value_368 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_361, value_363, value_364, value_367)
                _stmt_stack[-1].append(value_368)
                value_369 = _Cell(value_368)
                _stmt_stack[-1].append(value_369)
                value_370 = _Cell("integer")
                _stmt_stack[-1].append(value_370)
                value_371 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_371)
                value_372 = _Cell(value_371)
                _stmt_stack[-1].append(value_372)
                value_373 = _Cell("integer_9771")
                _stmt_stack[-1].append(value_373)
                def value_374():
                    def invoke():
                        return unit_3505004750d2.fn____npm_cache_packages_e149b34141797f1bdf_c918e50362(state)
                    def clone():
                        return value_374()
                    return _Function(unit_3505004750d2.fn____npm_cache_packages_e149b34141797f1bdf_c918e50362, invoke, clone, state._function_code(unit_3505004750d2.fn____npm_cache_packages_e149b34141797f1bdf_c918e50362), (state, ))
                value_375 = _roots.keep(value_374())
                value_376 = _Cell(value_375)
                _stmt_stack[-1].append(value_376)
                value_377 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_370, value_372, value_373, value_376)
                _stmt_stack[-1].append(value_377)
                value_378 = _Cell(value_377)
                _stmt_stack[-1].append(value_378)
                value_379 = _Cell("number")
                _stmt_stack[-1].append(value_379)
                value_380 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_380)
                value_381 = _Cell(value_380)
                _stmt_stack[-1].append(value_381)
                value_382 = _Cell("number_9805")
                _stmt_stack[-1].append(value_382)
                def value_383():
                    def invoke():
                        return unit_b831b87eabba.fn____npm_cache_packages_e149b34141797f1bdf_1f507ae672(state)
                    def clone():
                        return value_383()
                    return _Function(unit_b831b87eabba.fn____npm_cache_packages_e149b34141797f1bdf_1f507ae672, invoke, clone, state._function_code(unit_b831b87eabba.fn____npm_cache_packages_e149b34141797f1bdf_1f507ae672), (state, ))
                value_384 = _roots.keep(value_383())
                value_385 = _Cell(value_384)
                _stmt_stack[-1].append(value_385)
                value_386 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_379, value_381, value_382, value_385)
                _stmt_stack[-1].append(value_386)
                value_387 = _Cell(value_386)
                _stmt_stack[-1].append(value_387)
                value_388 = _Cell("boolean")
                _stmt_stack[-1].append(value_388)
                value_389 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_389)
                value_390 = _Cell(value_389)
                _stmt_stack[-1].append(value_390)
                value_391 = _Cell("boolean_9848")
                _stmt_stack[-1].append(value_391)
                def value_392():
                    def invoke():
                        return unit_27013d748957.fn____npm_cache_packages_e149b34141797f1bdf_c0f4f79be9(state)
                    def clone():
                        return value_392()
                    return _Function(unit_27013d748957.fn____npm_cache_packages_e149b34141797f1bdf_c0f4f79be9, invoke, clone, state._function_code(unit_27013d748957.fn____npm_cache_packages_e149b34141797f1bdf_c0f4f79be9), (state, ))
                value_393 = _roots.keep(value_392())
                value_394 = _Cell(value_393)
                _stmt_stack[-1].append(value_394)
                value_395 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_388, value_390, value_391, value_394)
                _stmt_stack[-1].append(value_395)
                value_396 = _Cell(value_395)
                _stmt_stack[-1].append(value_396)
                value_397 = _Cell("null")
                _stmt_stack[-1].append(value_397)
                value_398 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_398)
                value_399 = _Cell(value_398)
                _stmt_stack[-1].append(value_399)
                value_400 = _Cell("_null_9885")
                _stmt_stack[-1].append(value_400)
                def value_401():
                    def invoke():
                        return unit_7a76fddd24ed.fn____npm_cache_packages_e149b34141797f1bdf_75dfdb07f1(state)
                    def clone():
                        return value_401()
                    return _Function(unit_7a76fddd24ed.fn____npm_cache_packages_e149b34141797f1bdf_75dfdb07f1, invoke, clone, state._function_code(unit_7a76fddd24ed.fn____npm_cache_packages_e149b34141797f1bdf_75dfdb07f1), (state, ))
                value_402 = _roots.keep(value_401())
                value_403 = _Cell(value_402)
                _stmt_stack[-1].append(value_403)
                value_404 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_397, value_399, value_400, value_403)
                _stmt_stack[-1].append(value_404)
                value_405 = _Cell(value_404)
                _stmt_stack[-1].append(value_405)
                value_406 = _Cell("undefined")
                _stmt_stack[-1].append(value_406)
                value_407 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_407)
                value_408 = _Cell(value_407)
                _stmt_stack[-1].append(value_408)
                value_409 = _Cell("_undefined_9936")
                _stmt_stack[-1].append(value_409)
                def value_410():
                    def invoke():
                        return unit_7a76fddd24ed.fn____npm_cache_packages_e149b34141797f1bdf_e32162666c(state)
                    def clone():
                        return value_410()
                    return _Function(unit_7a76fddd24ed.fn____npm_cache_packages_e149b34141797f1bdf_e32162666c, invoke, clone, state._function_code(unit_7a76fddd24ed.fn____npm_cache_packages_e149b34141797f1bdf_e32162666c), (state, ))
                value_411 = _roots.keep(value_410())
                value_412 = _Cell(value_411)
                _stmt_stack[-1].append(value_412)
                value_413 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_406, value_408, value_409, value_412)
                _stmt_stack[-1].append(value_413)
                value_414 = _Cell(value_413)
                _stmt_stack[-1].append(value_414)
                value_415 = _Cell("lowercase")
                _stmt_stack[-1].append(value_415)
                value_416 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_416)
                value_417 = _Cell(value_416)
                _stmt_stack[-1].append(value_417)
                value_418 = _Cell("lowercase_10060")
                _stmt_stack[-1].append(value_418)
                def value_419():
                    def invoke():
                        return unit_1f26d5d692bc.fn____npm_cache_packages_e149b34141797f1bdf_517df34d0b(state)
                    def clone():
                        return value_419()
                    return _Function(unit_1f26d5d692bc.fn____npm_cache_packages_e149b34141797f1bdf_517df34d0b, invoke, clone, state._function_code(unit_1f26d5d692bc.fn____npm_cache_packages_e149b34141797f1bdf_517df34d0b), (state, ))
                value_420 = _roots.keep(value_419())
                value_421 = _Cell(value_420)
                _stmt_stack[-1].append(value_421)
                value_422 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_415, value_417, value_418, value_421)
                _stmt_stack[-1].append(value_422)
                value_423 = _Cell(value_422)
                _stmt_stack[-1].append(value_423)
                value_424 = _Cell("uppercase")
                _stmt_stack[-1].append(value_424)
                value_425 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_425)
                value_426 = _Cell(value_425)
                _stmt_stack[-1].append(value_426)
                value_427 = _Cell("uppercase_10144")
                _stmt_stack[-1].append(value_427)
                def value_428():
                    def invoke():
                        return unit_1f26d5d692bc.fn____npm_cache_packages_e149b34141797f1bdf_30b5b4c4c7(state)
                    def clone():
                        return value_428()
                    return _Function(unit_1f26d5d692bc.fn____npm_cache_packages_e149b34141797f1bdf_30b5b4c4c7, invoke, clone, state._function_code(unit_1f26d5d692bc.fn____npm_cache_packages_e149b34141797f1bdf_30b5b4c4c7), (state, ))
                value_429 = _roots.keep(value_428())
                value_430 = _Cell(value_429)
                _stmt_stack[-1].append(value_430)
                value_431 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_424, value_426, value_427, value_430)
                _stmt_stack[-1].append(value_431)
                value_432 = _Cell(value_431)
                _stmt_stack[-1].append(value_432)
                value_433 = _Cell("hex")
                _stmt_stack[-1].append(value_433)
                value_434 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_434)
                value_435 = _Cell(value_434)
                _stmt_stack[-1].append(value_435)
                value_436 = _Cell("hex_10228")
                _stmt_stack[-1].append(value_436)
                def value_437():
                    def invoke():
                        return unit_27013d748957.fn____npm_cache_packages_e149b34141797f1bdf_34b96392ec(state)
                    def clone():
                        return value_437()
                    return _Function(unit_27013d748957.fn____npm_cache_packages_e149b34141797f1bdf_34b96392ec, invoke, clone, state._function_code(unit_27013d748957.fn____npm_cache_packages_e149b34141797f1bdf_34b96392ec), (state, ))
                value_438 = _roots.keep(value_437())
                value_439 = _Cell(value_438)
                _stmt_stack[-1].append(value_439)
                value_440 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_433, value_435, value_436, value_439)
                _stmt_stack[-1].append(value_440)
                value_441 = _Cell(value_440)
                _stmt_stack[-1].append(value_441)
                value_442 = _Cell("md5_hex")
                _stmt_stack[-1].append(value_442)
                value_443 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_443)
                value_444 = _Cell(value_443)
                _stmt_stack[-1].append(value_444)
                value_445 = _Cell("md5_hex_10725")
                _stmt_stack[-1].append(value_445)
                def value_446():
                    def invoke():
                        return unit_b831b87eabba.fn____npm_cache_packages_e149b34141797f1bdf_dade082128(state)
                    def clone():
                        return value_446()
                    return _Function(unit_b831b87eabba.fn____npm_cache_packages_e149b34141797f1bdf_dade082128, invoke, clone, state._function_code(unit_b831b87eabba.fn____npm_cache_packages_e149b34141797f1bdf_dade082128), (state, ))
                value_447 = _roots.keep(value_446())
                value_448 = _Cell(value_447)
                _stmt_stack[-1].append(value_448)
                value_449 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_442, value_444, value_445, value_448)
                _stmt_stack[-1].append(value_449)
                value_450 = _Cell(value_449)
                _stmt_stack[-1].append(value_450)
                value_451 = _Cell("md5_base64")
                _stmt_stack[-1].append(value_451)
                value_452 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_452)
                value_453 = _Cell(value_452)
                _stmt_stack[-1].append(value_453)
                value_454 = _Cell("md5_base64_10769")
                _stmt_stack[-1].append(value_454)
                def value_455():
                    def invoke():
                        return unit_1f26d5d692bc.fn____npm_cache_packages_e149b34141797f1bdf_1c00aaafa5(state)
                    def clone():
                        return value_455()
                    return _Function(unit_1f26d5d692bc.fn____npm_cache_packages_e149b34141797f1bdf_1c00aaafa5, invoke, clone, state._function_code(unit_1f26d5d692bc.fn____npm_cache_packages_e149b34141797f1bdf_1c00aaafa5), (state, ))
                value_456 = _roots.keep(value_455())
                value_457 = _Cell(value_456)
                _stmt_stack[-1].append(value_457)
                value_458 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_451, value_453, value_454, value_457)
                _stmt_stack[-1].append(value_458)
                value_459 = _Cell(value_458)
                _stmt_stack[-1].append(value_459)
                value_460 = _Cell("md5_base64url")
                _stmt_stack[-1].append(value_460)
                value_461 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_461)
                value_462 = _Cell(value_461)
                _stmt_stack[-1].append(value_462)
                value_463 = _Cell("md5_base64url_10832")
                _stmt_stack[-1].append(value_463)
                def value_464():
                    def invoke():
                        return unit_7a76fddd24ed.fn____npm_cache_packages_e149b34141797f1bdf_83f4288c95(state)
                    def clone():
                        return value_464()
                    return _Function(unit_7a76fddd24ed.fn____npm_cache_packages_e149b34141797f1bdf_83f4288c95, invoke, clone, state._function_code(unit_7a76fddd24ed.fn____npm_cache_packages_e149b34141797f1bdf_83f4288c95), (state, ))
                value_465 = _roots.keep(value_464())
                value_466 = _Cell(value_465)
                _stmt_stack[-1].append(value_466)
                value_467 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_460, value_462, value_463, value_466)
                _stmt_stack[-1].append(value_467)
                value_468 = _Cell(value_467)
                _stmt_stack[-1].append(value_468)
                value_469 = _Cell("sha1_hex")
                _stmt_stack[-1].append(value_469)
                value_470 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_470)
                value_471 = _Cell(value_470)
                _stmt_stack[-1].append(value_471)
                value_472 = _Cell("sha1_hex_10950")
                _stmt_stack[-1].append(value_472)
                def value_473():
                    def invoke():
                        return unit_b831b87eabba.fn____npm_cache_packages_e149b34141797f1bdf_10c0d2cdd7(state)
                    def clone():
                        return value_473()
                    return _Function(unit_b831b87eabba.fn____npm_cache_packages_e149b34141797f1bdf_10c0d2cdd7, invoke, clone, state._function_code(unit_b831b87eabba.fn____npm_cache_packages_e149b34141797f1bdf_10c0d2cdd7), (state, ))
                value_474 = _roots.keep(value_473())
                value_475 = _Cell(value_474)
                _stmt_stack[-1].append(value_475)
                value_476 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_469, value_471, value_472, value_475)
                _stmt_stack[-1].append(value_476)
                value_477 = _Cell(value_476)
                _stmt_stack[-1].append(value_477)
                value_478 = _Cell("sha1_base64")
                _stmt_stack[-1].append(value_478)
                value_479 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_479)
                value_480 = _Cell(value_479)
                _stmt_stack[-1].append(value_480)
                value_481 = _Cell("sha1_base64_10995")
                _stmt_stack[-1].append(value_481)
                def value_482():
                    def invoke():
                        return unit_27013d748957.fn____npm_cache_packages_e149b34141797f1bdf_732bff738e(state)
                    def clone():
                        return value_482()
                    return _Function(unit_27013d748957.fn____npm_cache_packages_e149b34141797f1bdf_732bff738e, invoke, clone, state._function_code(unit_27013d748957.fn____npm_cache_packages_e149b34141797f1bdf_732bff738e), (state, ))
                value_483 = _roots.keep(value_482())
                value_484 = _Cell(value_483)
                _stmt_stack[-1].append(value_484)
                value_485 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_478, value_480, value_481, value_484)
                _stmt_stack[-1].append(value_485)
                value_486 = _Cell(value_485)
                _stmt_stack[-1].append(value_486)
                value_487 = _Cell("sha1_base64url")
                _stmt_stack[-1].append(value_487)
                value_488 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_488)
                value_489 = _Cell(value_488)
                _stmt_stack[-1].append(value_489)
                value_490 = _Cell("sha1_base64url_11058")
                _stmt_stack[-1].append(value_490)
                def value_491():
                    def invoke():
                        return unit_dd358a107152.fn____npm_cache_packages_e149b34141797f1bdf_35b5890050(state)
                    def clone():
                        return value_491()
                    return _Function(unit_dd358a107152.fn____npm_cache_packages_e149b34141797f1bdf_35b5890050, invoke, clone, state._function_code(unit_dd358a107152.fn____npm_cache_packages_e149b34141797f1bdf_35b5890050), (state, ))
                value_492 = _roots.keep(value_491())
                value_493 = _Cell(value_492)
                _stmt_stack[-1].append(value_493)
                value_494 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_487, value_489, value_490, value_493)
                _stmt_stack[-1].append(value_494)
                value_495 = _Cell(value_494)
                _stmt_stack[-1].append(value_495)
                value_496 = _Cell("sha256_hex")
                _stmt_stack[-1].append(value_496)
                value_497 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_497)
                value_498 = _Cell(value_497)
                _stmt_stack[-1].append(value_498)
                value_499 = _Cell("sha256_hex_11179")
                _stmt_stack[-1].append(value_499)
                def value_500():
                    def invoke():
                        return unit_3505004750d2.fn____npm_cache_packages_e149b34141797f1bdf_6d2a0a5934(state)
                    def clone():
                        return value_500()
                    return _Function(unit_3505004750d2.fn____npm_cache_packages_e149b34141797f1bdf_6d2a0a5934, invoke, clone, state._function_code(unit_3505004750d2.fn____npm_cache_packages_e149b34141797f1bdf_6d2a0a5934), (state, ))
                value_501 = _roots.keep(value_500())
                value_502 = _Cell(value_501)
                _stmt_stack[-1].append(value_502)
                value_503 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_496, value_498, value_499, value_502)
                _stmt_stack[-1].append(value_503)
                value_504 = _Cell(value_503)
                _stmt_stack[-1].append(value_504)
                value_505 = _Cell("sha256_base64")
                _stmt_stack[-1].append(value_505)
                value_506 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_506)
                value_507 = _Cell(value_506)
                _stmt_stack[-1].append(value_507)
                value_508 = _Cell("sha256_base64_11226")
                _stmt_stack[-1].append(value_508)
                def value_509():
                    def invoke():
                        return unit_3f4e06fa61c5.fn____npm_cache_packages_e149b34141797f1bdf_74baf22a05(state)
                    def clone():
                        return value_509()
                    return _Function(unit_3f4e06fa61c5.fn____npm_cache_packages_e149b34141797f1bdf_74baf22a05, invoke, clone, state._function_code(unit_3f4e06fa61c5.fn____npm_cache_packages_e149b34141797f1bdf_74baf22a05), (state, ))
                value_510 = _roots.keep(value_509())
                value_511 = _Cell(value_510)
                _stmt_stack[-1].append(value_511)
                value_512 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_505, value_507, value_508, value_511)
                _stmt_stack[-1].append(value_512)
                value_513 = _Cell(value_512)
                _stmt_stack[-1].append(value_513)
                value_514 = _Cell("sha256_base64url")
                _stmt_stack[-1].append(value_514)
                value_515 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_515)
                value_516 = _Cell(value_515)
                _stmt_stack[-1].append(value_516)
                value_517 = _Cell("sha256_base64url_11291")
                _stmt_stack[-1].append(value_517)
                def value_518():
                    def invoke():
                        return unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_4c4aee9bba(state)
                    def clone():
                        return value_518()
                    return _Function(unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_4c4aee9bba, invoke, clone, state._function_code(unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_4c4aee9bba), (state, ))
                value_519 = _roots.keep(value_518())
                value_520 = _Cell(value_519)
                _stmt_stack[-1].append(value_520)
                value_521 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_514, value_516, value_517, value_520)
                _stmt_stack[-1].append(value_521)
                value_522 = _Cell(value_521)
                _stmt_stack[-1].append(value_522)
                value_523 = _Cell("sha384_hex")
                _stmt_stack[-1].append(value_523)
                value_524 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_524)
                value_525 = _Cell(value_524)
                _stmt_stack[-1].append(value_525)
                value_526 = _Cell("sha384_hex_11416")
                _stmt_stack[-1].append(value_526)
                def value_527():
                    def invoke():
                        return unit_2ebef5f2b51b.fn____npm_cache_packages_e149b34141797f1bdf_846abedc0b(state)
                    def clone():
                        return value_527()
                    return _Function(unit_2ebef5f2b51b.fn____npm_cache_packages_e149b34141797f1bdf_846abedc0b, invoke, clone, state._function_code(unit_2ebef5f2b51b.fn____npm_cache_packages_e149b34141797f1bdf_846abedc0b), (state, ))
                value_528 = _roots.keep(value_527())
                value_529 = _Cell(value_528)
                _stmt_stack[-1].append(value_529)
                value_530 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_523, value_525, value_526, value_529)
                _stmt_stack[-1].append(value_530)
                value_531 = _Cell(value_530)
                _stmt_stack[-1].append(value_531)
                value_532 = _Cell("sha384_base64")
                _stmt_stack[-1].append(value_532)
                value_533 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_533)
                value_534 = _Cell(value_533)
                _stmt_stack[-1].append(value_534)
                value_535 = _Cell("sha384_base64_11463")
                _stmt_stack[-1].append(value_535)
                def value_536():
                    def invoke():
                        return unit_dd358a107152.fn____npm_cache_packages_e149b34141797f1bdf_c0da5eec57(state)
                    def clone():
                        return value_536()
                    return _Function(unit_dd358a107152.fn____npm_cache_packages_e149b34141797f1bdf_c0da5eec57, invoke, clone, state._function_code(unit_dd358a107152.fn____npm_cache_packages_e149b34141797f1bdf_c0da5eec57), (state, ))
                value_537 = _roots.keep(value_536())
                value_538 = _Cell(value_537)
                _stmt_stack[-1].append(value_538)
                value_539 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_532, value_534, value_535, value_538)
                _stmt_stack[-1].append(value_539)
                value_540 = _Cell(value_539)
                _stmt_stack[-1].append(value_540)
                value_541 = _Cell("sha384_base64url")
                _stmt_stack[-1].append(value_541)
                value_542 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_542)
                value_543 = _Cell(value_542)
                _stmt_stack[-1].append(value_543)
                value_544 = _Cell("sha384_base64url_11527")
                _stmt_stack[-1].append(value_544)
                def value_545():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_0ed4b28d54(state)
                    def clone():
                        return value_545()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_0ed4b28d54, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_0ed4b28d54), (state, ))
                value_546 = _roots.keep(value_545())
                value_547 = _Cell(value_546)
                _stmt_stack[-1].append(value_547)
                value_548 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_541, value_543, value_544, value_547)
                _stmt_stack[-1].append(value_548)
                value_549 = _Cell(value_548)
                _stmt_stack[-1].append(value_549)
                value_550 = _Cell("sha512_hex")
                _stmt_stack[-1].append(value_550)
                value_551 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_551)
                value_552 = _Cell(value_551)
                _stmt_stack[-1].append(value_552)
                value_553 = _Cell("sha512_hex_11651")
                _stmt_stack[-1].append(value_553)
                def value_554():
                    def invoke():
                        return unit_c5462e96061e.fn____npm_cache_packages_e149b34141797f1bdf_ccbf561824(state)
                    def clone():
                        return value_554()
                    return _Function(unit_c5462e96061e.fn____npm_cache_packages_e149b34141797f1bdf_ccbf561824, invoke, clone, state._function_code(unit_c5462e96061e.fn____npm_cache_packages_e149b34141797f1bdf_ccbf561824), (state, ))
                value_555 = _roots.keep(value_554())
                value_556 = _Cell(value_555)
                _stmt_stack[-1].append(value_556)
                value_557 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_550, value_552, value_553, value_556)
                _stmt_stack[-1].append(value_557)
                value_558 = _Cell(value_557)
                _stmt_stack[-1].append(value_558)
                value_559 = _Cell("sha512_base64")
                _stmt_stack[-1].append(value_559)
                value_560 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_560)
                value_561 = _Cell(value_560)
                _stmt_stack[-1].append(value_561)
                value_562 = _Cell("sha512_base64_11699")
                _stmt_stack[-1].append(value_562)
                def value_563():
                    def invoke():
                        return unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_5b17a1fed4(state)
                    def clone():
                        return value_563()
                    return _Function(unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_5b17a1fed4, invoke, clone, state._function_code(unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_5b17a1fed4), (state, ))
                value_564 = _roots.keep(value_563())
                value_565 = _Cell(value_564)
                _stmt_stack[-1].append(value_565)
                value_566 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_559, value_561, value_562, value_565)
                _stmt_stack[-1].append(value_566)
                value_567 = _Cell(value_566)
                _stmt_stack[-1].append(value_567)
                value_568 = _Cell("sha512_base64url")
                _stmt_stack[-1].append(value_568)
                value_569 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                _stmt_stack[-1].append(value_569)
                value_570 = _Cell(value_569)
                _stmt_stack[-1].append(value_570)
                value_571 = _Cell("sha512_base64url_11765")
                _stmt_stack[-1].append(value_571)
                def value_572():
                    def invoke():
                        return unit_b3959dd5d24e.fn____npm_cache_packages_e149b34141797f1bdf_75ff2390cd(state)
                    def clone():
                        return value_572()
                    return _Function(unit_b3959dd5d24e.fn____npm_cache_packages_e149b34141797f1bdf_75ff2390cd, invoke, clone, state._function_code(unit_b3959dd5d24e.fn____npm_cache_packages_e149b34141797f1bdf_75ff2390cd), (state, ))
                value_573 = _roots.keep(value_572())
                value_574 = _Cell(value_573)
                _stmt_stack[-1].append(value_574)
                value_575 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_568, value_570, value_571, value_574)
                _stmt_stack[-1].append(value_575)
                value_576 = _Cell(value_575)
                _stmt_stack[-1].append(value_576)
                value_577 = _roots.keep(_Vector([value_9, value_18, value_27, value_36, value_45, value_54, value_63, value_72, value_81, value_90, value_99, value_108, value_117, value_126, value_135, value_144, value_153, value_162, value_171, value_180, value_189, value_198, value_207, value_216, value_225, value_234, value_243, value_252, value_261, value_270, value_279, value_288, value_297, value_306, value_315, value_324, value_333, value_342, value_351, value_360, value_369, value_378, value_387, value_396, value_405, value_414, value_423, value_432, value_441, value_450, value_459, value_468, value_477, value_486, value_495, value_504, value_513, value_522, value_531, value_540, value_549, value_558, value_567, value_576], 64))
                local_t2p_l74_dfd2936577_577 = _roots.bind(_Cell(value_577))
            except (_Return, _Thrown) as _stmt_error:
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
                value_579 = local_t2p_l74_dfd2936577_577
                _roots.operands[0].append(value_579)
                return value_579
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_44f445c847 = False
def fn____npm_cache_packages_e149b34141797f1bdf_44f445c847(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_44f445c847"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_44f445c847, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_44f445c847:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_44f445c847 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9bb73cf830.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d82c96a41e = False
def fn____npm_cache_packages_e149b34141797f1bdf_d82c96a41e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d82c96a41e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d82c96a41e, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d82c96a41e:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d82c96a41e = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_1f42664699.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0ed4b28d54 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0ed4b28d54(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0ed4b28d54"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0ed4b28d54, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0ed4b28d54:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0ed4b28d54 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_8148d91400.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_138969fd44 = False
def fn____npm_cache_packages_e149b34141797f1bdf_138969fd44(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_138969fd44"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_138969fd44, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_138969fd44:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_138969fd44 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("uuid6")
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
