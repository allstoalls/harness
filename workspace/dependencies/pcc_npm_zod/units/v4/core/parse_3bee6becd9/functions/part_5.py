# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_fc09e0d34d = False
def fn____npm_cache_packages_e149b34141797f1bdf_fc09e0d34d(state, local_t2p_l143_6d81c35155_0, local_t2p_l144_afba9a0f90_1, local_t2p_l145_0cd52f4c23_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fc09e0d34d"
    if not _by_value:
        local_t2p_l145_0cd52f4c23_2 = local_t2p_l145_0cd52f4c23_2._value if not local_t2p_l145_0cd52f4c23_2._state else local_t2p_l145_0cd52f4c23_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fc09e0d34d, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fc09e0d34d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fc09e0d34d = True
    try:
        value_4 = local_t2p_l145_0cd52f4c23_2
        value_5 = local_t2p_l145_0cd52f4c23_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6aa8155752 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6aa8155752(state, local_t2p_l373_fd1ef3ff75_0, local_t2p_l374_9ec5c4477e_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6aa8155752"
    if not _by_value:
        local_t2p_l374_9ec5c4477e_1 = local_t2p_l374_9ec5c4477e_1._value if not local_t2p_l374_9ec5c4477e_1._state else local_t2p_l374_9ec5c4477e_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6aa8155752, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6aa8155752:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6aa8155752 = True
    try:
        value_3 = local_t2p_l374_9ec5c4477e_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3d31dae81a = False
def fn____npm_cache_packages_e149b34141797f1bdf_3d31dae81a(state, local_t2p_l412_d6f2a82f83_0, local_t2p_l413_db0194291d_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3d31dae81a"
    if not _by_value:
        local_t2p_l412_d6f2a82f83_0 = local_t2p_l412_d6f2a82f83_0._value if not local_t2p_l412_d6f2a82f83_0._state else local_t2p_l412_d6f2a82f83_0.get()
        local_t2p_l413_db0194291d_1 = local_t2p_l413_db0194291d_1._value if not local_t2p_l413_db0194291d_1._state else local_t2p_l413_db0194291d_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3d31dae81a, unit_2bd129bcdd53, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3d31dae81a:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_e as unit_2bd129bcdd53
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3d31dae81a = True
    try:
        value_3 = local_t2p_l413_db0194291d_1
        value_4 = local_t2p_l413_db0194291d_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "@t2:async:3351:3355:parameterInput", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l413_db0194291d_1
        value_8 = local_t2p_l412_d6f2a82f83_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_2bd129bcdd53.fn____npm_cache_packages_e149b34141797f1bdf_3daa35176f(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                value_13 = _Cell(value_12)
                return value_10(value_13)
            return _Function(unit_2bd129bcdd53.fn____npm_cache_packages_e149b34141797f1bdf_3daa35176f, invoke, clone, state._function_code(unit_2bd129bcdd53.fn____npm_cache_packages_e149b34141797f1bdf_3daa35176f), (state, capture0,))
        value_14 = value_10(value_9)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bfd6ff2f07 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bfd6ff2f07(state, local_t2p_l439_3c123da189_0, local_t2p_l440_8d797c0d3a_1, local_t2p_l441_8510a59661_2, local_t2p_l442_981916214f_3, local_t2p_l443_7cdff1acde_4, local_t2p_l444_0c7325cf67_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bfd6ff2f07"
    if not _by_value:
        local_t2p_l442_981916214f_3 = local_t2p_l442_981916214f_3._value if not local_t2p_l442_981916214f_3._state else local_t2p_l442_981916214f_3.get()
        local_t2p_l443_7cdff1acde_4 = local_t2p_l443_7cdff1acde_4._value if not local_t2p_l443_7cdff1acde_4._state else local_t2p_l443_7cdff1acde_4.get()
        local_t2p_l444_0c7325cf67_5 = local_t2p_l444_0c7325cf67_5._value if not local_t2p_l444_0c7325cf67_5._state else local_t2p_l444_0c7325cf67_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bfd6ff2f07, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_b46ff0af19d6, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_dbbe94e869d8, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bfd6ff2f07:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_6 as unit_dbbe94e869d8
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bfd6ff2f07 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "validator", False, True)
        local_t2p_l445_8af2c7bced_7 = value_7
        value_9 = local_t2p_l445_8af2c7bced_7
        value_10 = local_t2p_l442_981916214f_3
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "_zod", True)
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "bag", True)
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "validator", True)
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_13, True)
        value_15 = local_t2p_l445_8af2c7bced_7
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_15, True)
        value_17 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_16, value_17, True)
        value_19 = not (value_18)
        value_20 = value_19
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_21, True)
        if value_22:
            value_23 = local_t2p_l445_8af2c7bced_7
            value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23, True)
            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_26 = local_t2p_l443_7cdff1acde_4
            value_27 = _Cell(value_26)
            value_28 = _Vector([value_27], 1)
            local_t2p_l446_a340583acc_28 = _Cell(value_28)
            value_30 = local_t2p_l446_a340583acc_28
            value_31 = value_30
            value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_24, value_25, value_31, "validator", True, True)
            value_33 = state.global____npm_cache_packages_e149b34141797f1bdf_b3f285fecb
            value_33 = value_33._value if not value_33._state else value_33.get()
            value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_33, "COMPILE_INVALID", True)
            value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_32, value_34, True)
            value_36 = not (value_35)
            value_37 = value_36
            value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_37,))
            value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_38, True)
            if value_39:
                value_40 = True
                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_40,))
                return value_41
            else:
                pass
            value_42 = local_t2p_l445_8af2c7bced_7
            value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42, True)
            value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_43, "definite", True)
            value_45 = True
            value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_45,))
            value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_44, value_46, True)
            value_48 = value_47
            value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_48,))
            local_t2p_l447_55e12650b7_49 = value_49
            value_51 = local_t2p_l447_55e12650b7_49
            value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_51, True)
            if value_52:
                value_54 = local_t2p_l444_0c7325cf67_5
                value_55 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
                value_56 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_54, value_55, True)
                value_57 = value_56
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_57,))
                value_53 = value_58
            else:
                value_59 = local_t2p_l447_55e12650b7_49
                value_53 = value_59
            value_60 = value_53
            value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_60, True)
            if value_61:
                value_62 = False
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_62,))
                return value_63
            else:
                pass
        else:
            pass
        def value_64():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_dbaeb561c9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_64()
            return _Function(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_dbaeb561c9, invoke, clone, state._function_code(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_dbaeb561c9), (state, ))
        value_65 = value_64()
        value_66 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_parse_js:4716", "validateFallback", 3.0, "function validateFallback(schema, value, _ctx) {\n    const ctx = _ctx\n        ? { ..._ctx, async: false, abortEarly: true }\n        : { async: false, abortEarly: true };\n    const fallbackRun = schema._zod.bag.fallbackRun;\n    let result;\n    if (fallbackRun) {\n        // skip nested fast paths on the fallback, so user callbacks keep the at-most-twice bound\n        ctx[COMPILE_FALLBACK] = true;\n        result = fallbackRun({ value, issues: [] }, ctx);\n    }\n    else {\n        result = schema._zod.run({ value, issues: [] }, ctx);\n    }\n    if (result instanceof Promise) {\n        throw new core.$ZodAsyncError();\n    }\n    return result.issues.length === 0;\n}", True, True, value_65, True)
        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_68 = local_t2p_l442_981916214f_3
        value_69 = _Cell(value_68)
        value_70 = local_t2p_l443_7cdff1acde_4
        value_71 = _Cell(value_70)
        value_72 = local_t2p_l444_0c7325cf67_5
        value_73 = _Cell(value_72)
        value_74 = _Vector([value_69, value_71, value_73], 3)
        local_t2p_l448_5962b1b3fa_74 = _Cell(value_74)
        value_76 = local_t2p_l448_5962b1b3fa_74
        value_77 = value_76
        value_78 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_66, value_67, value_77, "validateFallback", True, True)
        return value_78
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_79
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_149d271fa3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_149d271fa3(state, local_t2p_l475_7e914a0058_0, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_149d271fa3"
    if not _by_value:
        local_t2p_l475_7e914a0058_0 = local_t2p_l475_7e914a0058_0._value if not local_t2p_l475_7e914a0058_0._state else local_t2p_l475_7e914a0058_0.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_149d271fa3, unit_02428befb117, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_149d271fa3:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_a as unit_02428befb117
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_149d271fa3 = True
    try:
        value_2 = local_t2p_l475_7e914a0058_0
        value_3 = local_t2p_l475_7e914a0058_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "_ctx_5573", value_4, True)
        value_6 = local_t2p_l475_7e914a0058_0
        def value_7():
            def invoke(argument0):
                return unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_bda21cdbed(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_bda21cdbed, invoke, clone, state._function_code(unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_bda21cdbed), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_45081ebca1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_45081ebca1(state, local_t2p_l537_b6bbef3564_0, local_t2p_l538_5b7157ca52_1, local_t2p_l539_8d81df9e6d_2, local_t2p_l540_bee0969299_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_45081ebca1"
    if not _by_value:
        local_t2p_l540_bee0969299_3 = local_t2p_l540_bee0969299_3._value if not local_t2p_l540_bee0969299_3._state else local_t2p_l540_bee0969299_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_45081ebca1, unit_36bc92ef753e, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_b46ff0af19d6, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_45081ebca1:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_0 as unit_36bc92ef753e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_45081ebca1 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "parse", False, True)
        local_t2p_l541_21c83f85b0_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "fn", False, True)
        local_t2p_l542_38d677de85_7 = value_7
        value_9 = local_t2p_l541_21c83f85b0_5
        value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_ce482f7658
        value_10 = value_10._value if not value_10._state else value_10.get()
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_10, "_parse", True)
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = local_t2p_l540_bee0969299_3
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_14], 1)
        local_t2p_l543_2f6cc98940_15 = _Cell(value_15)
        value_17 = local_t2p_l543_2f6cc98940_15
        value_18 = value_17
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_11, value_12, value_18, "_parse", True, True)
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_19, True)
        value_21 = local_t2p_l542_38d677de85_7
        value_22 = local_t2p_l541_21c83f85b0_5
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l542_38d677de85_7
        value_25 = _Cell(value_24)
        def value_26(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_36bc92ef753e.fn____npm_cache_packages_e149b34141797f1bdf_8991815dc2(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_27 = capture0._value if not capture0._state else capture0.get()
                value_28 = _Cell(value_27)
                value_29 = capture1._value if not capture1._state else capture1.get()
                value_30 = _Cell(value_29)
                return value_26(value_28, value_30)
            return _Function(unit_36bc92ef753e.fn____npm_cache_packages_e149b34141797f1bdf_8991815dc2, invoke, clone, state._function_code(unit_36bc92ef753e.fn____npm_cache_packages_e149b34141797f1bdf_8991815dc2), (state, capture0, capture1,))
        value_31 = value_26(value_23, value_25)
        value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "fn", 4.0, "(schema, value, _ctx, _params) => {\n        return parse(schema, value, _ctx, finalizeParams(fn, _params));\n    }", False, True, value_31, True)
        value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_32, True)
        value_34 = local_t2p_l542_38d677de85_7
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34, True)
        return value_35
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_36
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c88d355445 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c88d355445(state, local_t2p_l551_4aa9d21e64_0, local_t2p_l552_26016538c9_1, local_t2p_l553_2a47907632_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c88d355445"
    if not _by_value:
        local_t2p_l553_2a47907632_2 = local_t2p_l553_2a47907632_2._value if not local_t2p_l553_2a47907632_2._state else local_t2p_l553_2a47907632_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c88d355445, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c88d355445:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c88d355445 = True
    try:
        value_4 = local_t2p_l553_2a47907632_2
        value_5 = local_t2p_l553_2a47907632_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_152181d344 = False
def fn____npm_cache_packages_e149b34141797f1bdf_152181d344(state, local_t2p_l573_faea95a5e7_0, local_t2p_l574_0796ad2be3_1, local_t2p_l575_47f4bb310b_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_152181d344"
    if not _by_value:
        local_t2p_l573_faea95a5e7_0 = local_t2p_l573_faea95a5e7_0._value if not local_t2p_l573_faea95a5e7_0._state else local_t2p_l573_faea95a5e7_0.get()
        local_t2p_l574_0796ad2be3_1 = local_t2p_l574_0796ad2be3_1._value if not local_t2p_l574_0796ad2be3_1._state else local_t2p_l574_0796ad2be3_1.get()
        local_t2p_l575_47f4bb310b_2 = local_t2p_l575_47f4bb310b_2._value if not local_t2p_l575_47f4bb310b_2._state else local_t2p_l575_47f4bb310b_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_152181d344, unit_16dadfa55a66, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_152181d344:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_f as unit_16dadfa55a66
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_152181d344 = True
    try:
        value_4 = local_t2p_l575_47f4bb310b_2
        value_5 = local_t2p_l575_47f4bb310b_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, "_params_6654", value_6, True)
        value_8 = local_t2p_l575_47f4bb310b_2
        value_9 = local_t2p_l573_faea95a5e7_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l574_0796ad2be3_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return unit_16dadfa55a66.fn____npm_cache_packages_e149b34141797f1bdf_78d8995297(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                return value_13(value_15, value_17)
            return _Function(unit_16dadfa55a66.fn____npm_cache_packages_e149b34141797f1bdf_78d8995297, invoke, clone, state._function_code(unit_16dadfa55a66.fn____npm_cache_packages_e149b34141797f1bdf_78d8995297), (state, capture0, capture1,))
        value_18 = value_13(value_10, value_12)
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_18, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9921058888 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9921058888(state, local_t2p_l576_40d0b7954d_0, local_t2p_l577_ad277bd12b_1, local_t2p_l578_3cf192e1e4_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9921058888"
    if not _by_value:
        local_t2p_l576_40d0b7954d_0 = local_t2p_l576_40d0b7954d_0._value if not local_t2p_l576_40d0b7954d_0._state else local_t2p_l576_40d0b7954d_0.get()
        local_t2p_l577_ad277bd12b_1 = local_t2p_l577_ad277bd12b_1._value if not local_t2p_l577_ad277bd12b_1._state else local_t2p_l577_ad277bd12b_1.get()
        local_t2p_l578_3cf192e1e4_2 = local_t2p_l578_3cf192e1e4_2._value if not local_t2p_l578_3cf192e1e4_2._state else local_t2p_l578_3cf192e1e4_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9921058888, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9921058888:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9921058888 = True
    try:
        value_4 = local_t2p_l578_3cf192e1e4_2
        value_5 = local_t2p_l578_3cf192e1e4_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "@t2:async:6654:6661:parameterInput", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_6, True)
        value_8 = local_t2p_l578_3cf192e1e4_2
        value_9 = local_t2p_l576_40d0b7954d_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l577_ad277bd12b_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return fn____npm_cache_packages_e149b34141797f1bdf_152181d344(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                return value_13(value_15, value_17)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_152181d344, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_152181d344), (state, capture0, capture1,))
        value_18 = value_13(value_10, value_12)
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_18, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_10c9758d9e = False
def fn____npm_cache_packages_e149b34141797f1bdf_10c9758d9e(state, local_t2p_l579_5663c96628_0, local_t2p_l580_2e3b90f1e5_1, local_t2p_l581_a21ccbd132_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_10c9758d9e"
    if not _by_value:
        local_t2p_l579_5663c96628_0 = local_t2p_l579_5663c96628_0._value if not local_t2p_l579_5663c96628_0._state else local_t2p_l579_5663c96628_0.get()
        local_t2p_l580_2e3b90f1e5_1 = local_t2p_l580_2e3b90f1e5_1._value if not local_t2p_l580_2e3b90f1e5_1._state else local_t2p_l580_2e3b90f1e5_1.get()
        local_t2p_l581_a21ccbd132_2 = local_t2p_l581_a21ccbd132_2._value if not local_t2p_l581_a21ccbd132_2._state else local_t2p_l581_a21ccbd132_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_10c9758d9e, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_10c9758d9e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_10c9758d9e = True
    try:
        value_4 = local_t2p_l581_a21ccbd132_2
        value_5 = local_t2p_l581_a21ccbd132_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, "_ctx_6648", value_6, True)
        value_8 = local_t2p_l581_a21ccbd132_2
        value_9 = local_t2p_l579_5663c96628_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l580_2e3b90f1e5_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return fn____npm_cache_packages_e149b34141797f1bdf_9921058888(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                return value_13(value_15, value_17)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_9921058888, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_9921058888), (state, capture0, capture1,))
        value_18 = value_13(value_10, value_12)
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_18, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bacde09177 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bacde09177(state, local_t2p_l640_85f8367caa_0, local_t2p_l641_85da2fe7a1_1, local_t2p_l642_998f1173c8_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bacde09177"
    if not _by_value:
        local_t2p_l640_85f8367caa_0 = local_t2p_l640_85f8367caa_0._value if not local_t2p_l640_85f8367caa_0._state else local_t2p_l640_85f8367caa_0.get()
        local_t2p_l641_85da2fe7a1_1 = local_t2p_l641_85da2fe7a1_1._value if not local_t2p_l641_85da2fe7a1_1._state else local_t2p_l641_85da2fe7a1_1.get()
        local_t2p_l642_998f1173c8_2 = local_t2p_l642_998f1173c8_2._value if not local_t2p_l642_998f1173c8_2._state else local_t2p_l642_998f1173c8_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bacde09177, unit_0c8101eb7a9e, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bacde09177:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_1 as unit_0c8101eb7a9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bacde09177 = True
    try:
        value_4 = local_t2p_l642_998f1173c8_2
        value_5 = local_t2p_l642_998f1173c8_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "@t2:async:7065:7069:parameterInput", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_6, True)
        value_8 = local_t2p_l642_998f1173c8_2
        value_9 = local_t2p_l640_85f8367caa_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l641_85da2fe7a1_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_80badf243f(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                return value_13(value_15, value_17)
            return _Function(unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_80badf243f, invoke, clone, state._function_code(unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_80badf243f), (state, capture0, capture1,))
        value_18 = value_13(value_10, value_12)
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_18, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d447421254 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d447421254(state, local_t2p_l655_353af15445_0, local_t2p_l656_cd98ff9fb5_1, local_t2p_l657_7d4f4a1a81_2, local_t2p_l658_63d3135f75_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d447421254"
    if not _by_value:
        local_t2p_l655_353af15445_0 = local_t2p_l655_353af15445_0._value if not local_t2p_l655_353af15445_0._state else local_t2p_l655_353af15445_0.get()
        local_t2p_l656_cd98ff9fb5_1 = local_t2p_l656_cd98ff9fb5_1._value if not local_t2p_l656_cd98ff9fb5_1._state else local_t2p_l656_cd98ff9fb5_1.get()
        local_t2p_l657_7d4f4a1a81_2 = local_t2p_l657_7d4f4a1a81_2._value if not local_t2p_l657_7d4f4a1a81_2._state else local_t2p_l657_7d4f4a1a81_2.get()
        local_t2p_l658_63d3135f75_3 = local_t2p_l658_63d3135f75_3._value if not local_t2p_l658_63d3135f75_3._state else local_t2p_l658_63d3135f75_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d447421254, unit_51fda80c043a, unit_a28d0c353178, unit_dbbe94e869d8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d447421254:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_6 as unit_dbbe94e869d8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d447421254 = True
    try:
        value_5 = local_t2p_l657_7d4f4a1a81_2
        value_6 = local_t2p_l658_63d3135f75_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_5, value_6, True)
        local_t2p_l659_baca5b472a_7 = value_7
        value_9 = None
        try:
            try:
                value_11 = local_t2p_l659_baca5b472a_7
                value_12 = local_t2p_l658_63d3135f75_3
                value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, 0.0, True)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_11, "@t2:async:7050:7056:parameterInput", value_13, True)
                value_15 = local_t2p_l659_baca5b472a_7
                value_16 = local_t2p_l658_63d3135f75_3
                value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 1.0, True)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_15, "@t2:async:7058:7063:parameterInput", value_17, True)
                value_19 = local_t2p_l659_baca5b472a_7
                value_20 = local_t2p_l658_63d3135f75_3
                value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, 2.0, True)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_19, "@t2:async:7065:7069:parameterInput", value_21, True)
                value_23 = local_t2p_l659_baca5b472a_7
                value_24 = local_t2p_l658_63d3135f75_3
                value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_24, 3.0, True)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_23, "@t2:async:7071:7078:parameterInput", value_25, True)
                value_27 = local_t2p_l659_baca5b472a_7
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_27, "schema_7050", "schema", True, True)
                value_29 = local_t2p_l659_baca5b472a_7
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_29, "value_7058", "value", True, True)
                value_31 = local_t2p_l659_baca5b472a_7
                value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_31, "_ctx_7065", "_ctx", True, True)
                value_33 = local_t2p_l659_baca5b472a_7
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_33, "_params_7071", "_params", True, True)
                value_35 = local_t2p_l659_baca5b472a_7
                value_36 = local_t2p_l655_353af15445_0
                value_37 = _Cell(value_36)
                value_38 = local_t2p_l656_cd98ff9fb5_1
                value_39 = _Cell(value_38)
                def value_40(capture0, capture1):
                    def invoke(argument2):
                        return unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_33edb1d715(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_41 = capture0._value if not capture0._state else capture0.get()
                        value_42 = _Cell(value_41)
                        value_43 = capture1._value if not capture1._state else capture1.get()
                        value_44 = _Cell(value_43)
                        return value_40(value_42, value_44)
                    return _Function(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_33edb1d715, invoke, clone, state._function_code(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_33edb1d715), (state, capture0, capture1,))
                value_45 = value_40(value_37, value_39)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_35, value_45, True)
                raise _Return(value_46)
            except _Thrown as value_10:
                if value_10.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l660_4f8a1c8e3f_46 = _Cell(value_10.value)
                    value_48 = local_t2p_l659_baca5b472a_7
                    value_49 = local_t2p_l660_4f8a1c8e3f_46._value if not local_t2p_l660_4f8a1c8e3f_46._state else local_t2p_l660_4f8a1c8e3f_46.get()
                    value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_48, value_49, True)
                    value_51 = local_t2p_l659_baca5b472a_7
                    value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_51, True)
                    raise _Return(value_52)
                else:
                    raise
        except BaseException as value_10:
            value_9 = value_10
        if not isinstance(value_9, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_9):
                    pass
            except BaseException as value_10:
                value_9 = value_10
        if value_9 is not None:
            raise value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ffcb4bc436 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ffcb4bc436(state, local_t2p_l715_cfe8407563_0, local_t2p_l716_627dc18c6e_1, local_t2p_l717_52e2ccf3b4_2, local_t2p_l718_7619bdef54_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ffcb4bc436"
    if not _by_value:
        local_t2p_l715_cfe8407563_0 = local_t2p_l715_cfe8407563_0._value if not local_t2p_l715_cfe8407563_0._state else local_t2p_l715_cfe8407563_0.get()
        local_t2p_l716_627dc18c6e_1 = local_t2p_l716_627dc18c6e_1._value if not local_t2p_l716_627dc18c6e_1._state else local_t2p_l716_627dc18c6e_1.get()
        local_t2p_l718_7619bdef54_3 = local_t2p_l718_7619bdef54_3._value if not local_t2p_l718_7619bdef54_3._state else local_t2p_l718_7619bdef54_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ffcb4bc436, unit_2bd129bcdd53, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ffcb4bc436:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_e as unit_2bd129bcdd53
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ffcb4bc436 = True
    try:
        value_5 = local_t2p_l718_7619bdef54_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l715_cfe8407563_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l716_627dc18c6e_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l718_7619bdef54_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_2bd129bcdd53.fn____npm_cache_packages_e149b34141797f1bdf_dc3450bd6e(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_50fc8c8d9d = False
def fn____npm_cache_packages_e149b34141797f1bdf_50fc8c8d9d(state, local_t2p_l743_aba8945b7f_0, local_t2p_l744_2ee26dfba0_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_50fc8c8d9d"
    if not _by_value:
        local_t2p_l743_aba8945b7f_0 = local_t2p_l743_aba8945b7f_0._value if not local_t2p_l743_aba8945b7f_0._state else local_t2p_l743_aba8945b7f_0.get()
        local_t2p_l744_2ee26dfba0_1 = local_t2p_l744_2ee26dfba0_1._value if not local_t2p_l744_2ee26dfba0_1._state else local_t2p_l744_2ee26dfba0_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_50fc8c8d9d, unit_0260a531f05d, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_50fc8c8d9d:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_9 as unit_0260a531f05d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_50fc8c8d9d = True
    try:
        value_3 = local_t2p_l744_2ee26dfba0_1
        value_4 = local_t2p_l744_2ee26dfba0_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "schema_7792", value_5, True)
        value_7 = local_t2p_l744_2ee26dfba0_1
        value_8 = local_t2p_l743_aba8945b7f_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_a9172a0b5e(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                value_13 = _Cell(value_12)
                return value_10(value_13)
            return _Function(unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_a9172a0b5e, invoke, clone, state._function_code(unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_a9172a0b5e), (state, capture0,))
        value_14 = value_10(value_9)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c1ea50dd75 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c1ea50dd75(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c1ea50dd75"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c1ea50dd75, unit_b46ff0af19d6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c1ea50dd75:
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c1ea50dd75 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_8afb393646
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_10fa299487 = False
def fn____npm_cache_packages_e149b34141797f1bdf_10fa299487(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_10fa299487"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_10fa299487, unit_b46ff0af19d6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_10fa299487:
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_10fa299487 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_3629f582c1
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
