# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_e72acc8d2a = False
def fn____npm_cache_packages_e149b34141797f1bdf_e72acc8d2a(state, local_t2p_l139_5521bc3a57_0, local_t2p_l140_e536a2cffc_1, local_t2p_l141_870182163f_2, local_t2p_l142_7614050236_3, local_t2p_l143_6d81c35155_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e72acc8d2a"
    if not _by_value:
        local_t2p_l142_7614050236_3 = local_t2p_l142_7614050236_3._value if not local_t2p_l142_7614050236_3._state else local_t2p_l142_7614050236_3.get()
        local_t2p_l143_6d81c35155_4 = local_t2p_l143_6d81c35155_4._value if not local_t2p_l143_6d81c35155_4._state else local_t2p_l143_6d81c35155_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e72acc8d2a, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8b34cb6ffd73, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e72acc8d2a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core import memoizer_1af7200af7 as unit_8b34cb6ffd73
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e72acc8d2a = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "backEdges", False, True)
        local_t2p_l144_afba9a0f90_6 = value_6
        value_8 = local_t2p_l144_afba9a0f90_6
        value_9 = local_t2p_l142_7614050236_3
        value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_8b7296fc35
        value_10 = value_10._value if not value_10._state else value_10.get()
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_10, "STATE", True)
        value_12 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_9, value_11, True)
        local_t2p_l145_0cd52f4c23_12 = value_12
        value_14 = local_t2p_l145_0cd52f4c23_12
        value_15 = value_14.tag
        value_16 = value_15 == 0
        value_17 = value_16
        if not value_16:
            value_18 = local_t2p_l145_0cd52f4c23_12
            value_19 = value_18.tag
            value_20 = value_19 == 1
            value_17 = value_20
        if value_17:
            value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_21 = value_22
        else:
            value_23 = local_t2p_l145_0cd52f4c23_12
            value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "backEdges", True)
            value_21 = value_24
        value_25 = value_21
        value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_25, True)
        value_27 = local_t2p_l144_afba9a0f90_6
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_27, True)
        value_29 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_28, value_29, True)
        value_31 = not (value_30)
        value_32 = value_31
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_32,))
        local_t2p_l146_e0c98ecf34_33 = _Cell(value_33)
        while True:
            value_35 = True
            if not value_35:
                break
            try:
                value_36 = local_t2p_l146_e0c98ecf34_33._value if not local_t2p_l146_e0c98ecf34_33._state else local_t2p_l146_e0c98ecf34_33.get()
                value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_36, True)
                if value_37:
                    def value_38():
                        def invoke(argument0, argument1, argument2, argument3):
                            return fn____npm_cache_packages_e149b34141797f1bdf_94e06c4ff4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_38()
                        return _Function(fn____npm_cache_packages_e149b34141797f1bdf_94e06c4ff4, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_94e06c4ff4), (state, ))
                    value_39 = value_38()
                    value_40 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_memoizer_js:401", "isRef", 1.0, "function isRef(value) {\n    return value !== null && typeof value === \"object\";\n}", True, True, value_39, True)
                    value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_42 = local_t2p_l143_6d81c35155_4
                    value_43 = _Cell(value_42)
                    value_44 = _Vector([value_43], 1)
                    local_t2p_l147_f90dc91665_44 = _Cell(value_44)
                    value_46 = local_t2p_l147_f90dc91665_44
                    value_47 = value_46
                    value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_40, value_41, value_47, "isRef", True, True)
                    local_t2p_l146_e0c98ecf34_33._value = value_48
                    local_t2p_l146_e0c98ecf34_33._state = 0
                else:
                    raise _Break()
                value_49 = local_t2p_l146_e0c98ecf34_33._value if not local_t2p_l146_e0c98ecf34_33._state else local_t2p_l146_e0c98ecf34_33.get()
                value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_49, True)
                if value_50:
                    value_51 = local_t2p_l144_afba9a0f90_6
                    value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51, True)
                    local_t2p_l148_6d4368a803_52 = value_52
                    value_54 = local_t2p_l148_6d4368a803_52
                    value_55 = "has"
                    value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
                    value_57 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_54, value_56, True)
                    local_t2p_l149_a3697c3e83_57 = value_57
                    value_59 = local_t2p_l148_6d4368a803_52
                    value_60 = local_t2p_l149_a3697c3e83_57
                    value_61 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_59, value_60, True)
                    local_t2p_l150_e87f8ce08f_61 = value_61
                    value_63 = local_t2p_l150_e87f8ce08f_61
                    value_64 = local_t2p_l148_6d4368a803_52
                    value_65 = local_t2p_l149_a3697c3e83_57
                    value_66 = local_t2p_l143_6d81c35155_4
                    value_67 = _Cell(value_66)
                    value_68 = _Vector([value_67], 1)
                    local_t2p_l151_9fc4f6207a_68 = _Cell(value_68)
                    value_70 = local_t2p_l151_9fc4f6207a_68
                    value_71 = value_70
                    value_72 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_63, value_64, value_65, value_71, True)
                    value_73 = value_72
                    local_t2p_l146_e0c98ecf34_33._value = value_73
                    local_t2p_l146_e0c98ecf34_33._state = 0
                else:
                    raise _Break()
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
        value_74 = local_t2p_l146_e0c98ecf34_33._value if not local_t2p_l146_e0c98ecf34_33._state else local_t2p_l146_e0c98ecf34_33.get()
        value_75 = value_74
        return value_75
        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_76
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5245326d4e = False
def fn____npm_cache_packages_e149b34141797f1bdf_5245326d4e(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5245326d4e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5245326d4e, unit_5f1acd6a945c, unit_8b34cb6ffd73, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5245326d4e:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import memoizer_1af7200af7 as unit_8b34cb6ffd73
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5245326d4e = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_3ee6bd47ec
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_3ee6bd47ec
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_3ee6bd47ec
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0d7e669368 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0d7e669368(state, local_t2p_l252_8ef0626be3_0, local_t2p_l253_976a7ba71d_1, local_t2p_l254_9eb1c5a67d_2, local_t2p_l255_f3b5395029_3, local_t2p_l256_f6bd75e590_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0d7e669368"
    if not _by_value:
        local_t2p_l252_8ef0626be3_0 = local_t2p_l252_8ef0626be3_0._value if not local_t2p_l252_8ef0626be3_0._state else local_t2p_l252_8ef0626be3_0.get()
        local_t2p_l253_976a7ba71d_1 = local_t2p_l253_976a7ba71d_1._value if not local_t2p_l253_976a7ba71d_1._state else local_t2p_l253_976a7ba71d_1.get()
        local_t2p_l254_9eb1c5a67d_2 = local_t2p_l254_9eb1c5a67d_2._value if not local_t2p_l254_9eb1c5a67d_2._state else local_t2p_l254_9eb1c5a67d_2.get()
        local_t2p_l256_f6bd75e590_4 = local_t2p_l256_f6bd75e590_4._value if not local_t2p_l256_f6bd75e590_4._state else local_t2p_l256_f6bd75e590_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0d7e669368, unit_51fda80c043a, unit_dd267c808d1e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0d7e669368:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_e as unit_dd267c808d1e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0d7e669368 = True
    try:
        value_6 = local_t2p_l252_8ef0626be3_0
        value_7 = local_t2p_l256_f6bd75e590_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l253_976a7ba71d_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l254_9eb1c5a67d_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l256_f6bd75e590_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_dd267c808d1e.fn____npm_cache_packages_e149b34141797f1bdf_e2a69deb56(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_94e06c4ff4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_94e06c4ff4(state, local_t2p_l340_8671252379_0, local_t2p_l341_e05c5baa67_1, local_t2p_l342_b343c6b969_2, local_t2p_l343_a5205c3b57_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_94e06c4ff4"
    if not _by_value:
        local_t2p_l340_8671252379_0 = local_t2p_l340_8671252379_0._value if not local_t2p_l340_8671252379_0._state else local_t2p_l340_8671252379_0.get()
        local_t2p_l341_e05c5baa67_1 = local_t2p_l341_e05c5baa67_1._value if not local_t2p_l341_e05c5baa67_1._state else local_t2p_l341_e05c5baa67_1.get()
        local_t2p_l343_a5205c3b57_3 = local_t2p_l343_a5205c3b57_3._value if not local_t2p_l343_a5205c3b57_3._state else local_t2p_l343_a5205c3b57_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_94e06c4ff4, unit_51fda80c043a, unit_5ab74dba4ee6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_94e06c4ff4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_1 as unit_5ab74dba4ee6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_94e06c4ff4 = True
    try:
        value_5 = local_t2p_l341_e05c5baa67_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l343_a5205c3b57_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l340_8671252379_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l343_a5205c3b57_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_5ab74dba4ee6.fn____npm_cache_packages_e149b34141797f1bdf_c4232a743a(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value
