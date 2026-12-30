# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_da4ae9067b = False
def fn____npm_cache_packages_e149b34141797f1bdf_da4ae9067b(state, local_t2p_l845_203952d32f_0, local_t2p_l846_4f06959680_1, local_t2p_l847_6e7a22aa7c_2, local_t2p_l848_a567c30fd7_3, local_t2p_l849_f06c4e3c00_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_da4ae9067b"
    if not _by_value:
        local_t2p_l848_a567c30fd7_3 = local_t2p_l848_a567c30fd7_3._value if not local_t2p_l848_a567c30fd7_3._state else local_t2p_l848_a567c30fd7_3.get()
        local_t2p_l849_f06c4e3c00_4 = local_t2p_l849_f06c4e3c00_4._value if not local_t2p_l849_f06c4e3c00_4._state else local_t2p_l849_f06c4e3c00_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_da4ae9067b, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_da4ae9067b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_da4ae9067b = True
    try:
        value_6 = local_t2p_l848_a567c30fd7_3
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "issues", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "length", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_8, True)
        if value_9:
            value_10 = local_t2p_l849_f06c4e3c00_4
            value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "issues", True)
            local_t2p_l850_0b696ecda2_11 = value_11
            value_13 = local_t2p_l850_0b696ecda2_11
            value_14 = "push"
            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
            value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_13, value_15, True)
            local_t2p_l851_e0ba5d4a20_16 = value_16
            value_18 = local_t2p_l850_0b696ecda2_11
            value_19 = local_t2p_l851_e0ba5d4a20_16
            value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_18, value_19, True)
            local_t2p_l852_424eb2d74c_20 = value_20
            value_22 = local_t2p_l852_424eb2d74c_20
            value_23 = local_t2p_l850_0b696ecda2_11
            value_24 = local_t2p_l851_e0ba5d4a20_16
            value_25 = _Vector([], 0)
            local_t2p_l853_a16b08583d_25 = _Cell(value_25)
            value_27 = local_t2p_l853_a16b08583d_25
            value_28 = local_t2p_l848_a567c30fd7_3
            value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, "issues", True)
            value_30 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_27, value_29, True)
            value_31 = local_t2p_l853_a16b08583d_25
            value_32 = value_31
            value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_22, value_23, value_24, value_32, True)
            value_34 = value_33
        else:
            pass
        value_35 = local_t2p_l849_f06c4e3c00_4
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, "value", True)
        local_t2p_l854_15d1a88b43_36 = value_36
        value_38 = local_t2p_l854_15d1a88b43_36
        value_39 = "add"
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
        value_41 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_38, value_40, True)
        local_t2p_l855_9448e4b991_41 = value_41
        value_43 = local_t2p_l854_15d1a88b43_36
        value_44 = local_t2p_l855_9448e4b991_41
        value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_43, value_44, True)
        local_t2p_l856_5b0935ece8_45 = value_45
        value_47 = local_t2p_l856_5b0935ece8_45
        value_48 = local_t2p_l854_15d1a88b43_36
        value_49 = local_t2p_l855_9448e4b991_41
        value_50 = local_t2p_l848_a567c30fd7_3
        value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_50, "value", True)
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_52], 1)
        local_t2p_l857_d26d744a14_53 = _Cell(value_53)
        value_55 = local_t2p_l857_d26d744a14_53
        value_56 = value_55
        value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_47, value_48, value_49, value_56, True)
        value_58 = value_57
        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_59
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a9b07aca18 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a9b07aca18(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a9b07aca18"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a9b07aca18, unit_5f1acd6a945c, unit_cf4162918c00, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a9b07aca18:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a9b07aca18 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_237dba6535 = False
def fn____npm_cache_packages_e149b34141797f1bdf_237dba6535(state, local_t2p_l1858_9f52d502c9_0, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_237dba6535"
    if not _by_value:
        local_t2p_l1858_9f52d502c9_0 = local_t2p_l1858_9f52d502c9_0._value if not local_t2p_l1858_9f52d502c9_0._state else local_t2p_l1858_9f52d502c9_0.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_237dba6535, unit_3d8dc11f01f2, unit_a28d0c353178, unit_cf4162918c00, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_237dba6535:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_5 as unit_3d8dc11f01f2
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_237dba6535 = True
    try:
        value_2 = local_t2p_l1858_9f52d502c9_0
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_f6423941fa
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_3, "toStandardResult", True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_2, "@t2:async:5651:5667:head", value_4, True)
        value_6 = local_t2p_l1858_9f52d502c9_0
        def value_7():
            def invoke(argument0):
                return unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_87edf9c4eb(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_87edf9c4eb, invoke, clone, state._function_code(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_87edf9c4eb), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_22436b8a0a = False
def fn____npm_cache_packages_e149b34141797f1bdf_22436b8a0a(state, local_t2p_l2032_92ed1c5f80_0, local_t2p_l2033_b77441ff6e_1, local_t2p_l2034_c298b8b38f_2, local_t2p_l2035_adac0e9c46_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_22436b8a0a"
    if not _by_value:
        local_t2p_l2032_92ed1c5f80_0 = local_t2p_l2032_92ed1c5f80_0._value if not local_t2p_l2032_92ed1c5f80_0._state else local_t2p_l2032_92ed1c5f80_0.get()
        local_t2p_l2033_b77441ff6e_1 = local_t2p_l2033_b77441ff6e_1._value if not local_t2p_l2033_b77441ff6e_1._state else local_t2p_l2033_b77441ff6e_1.get()
        local_t2p_l2035_adac0e9c46_3 = local_t2p_l2035_adac0e9c46_3._value if not local_t2p_l2035_adac0e9c46_3._state else local_t2p_l2035_adac0e9c46_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_22436b8a0a, unit_31a6101285ef, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_22436b8a0a:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_e as unit_31a6101285ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_22436b8a0a = True
    try:
        value_5 = local_t2p_l2033_b77441ff6e_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2035_adac0e9c46_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2032_92ed1c5f80_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2035_adac0e9c46_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2035_adac0e9c46_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_ab6ae5437a(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_71fab9f2a6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_71fab9f2a6(state, local_t2p_l2040_d7a048bb7f_0, local_t2p_l2041_07167ea18e_1, local_t2p_l2042_9a17d679af_2, local_t2p_l2043_6d6c4dfcc7_3, local_t2p_l2044_452e0118f2_4, local_t2p_l2045_ad1b40c91f_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_71fab9f2a6"
    if not _by_value:
        local_t2p_l2040_d7a048bb7f_0 = local_t2p_l2040_d7a048bb7f_0._value if not local_t2p_l2040_d7a048bb7f_0._state else local_t2p_l2040_d7a048bb7f_0.get()
        local_t2p_l2041_07167ea18e_1 = local_t2p_l2041_07167ea18e_1._value if not local_t2p_l2041_07167ea18e_1._state else local_t2p_l2041_07167ea18e_1.get()
        local_t2p_l2045_ad1b40c91f_5 = local_t2p_l2045_ad1b40c91f_5._value if not local_t2p_l2045_ad1b40c91f_5._state else local_t2p_l2045_ad1b40c91f_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_71fab9f2a6, unit_15117e683c2d, unit_2128f912f635, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_6b0841f9b1e1, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_71fab9f2a6:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_0 as unit_15117e683c2d
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_c as unit_2128f912f635
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_71fab9f2a6 = True
    try:
        value_7 = None
        try:
            try:
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "trimmed", False, True)
                local_t2p_l2046_ee3d8f2565_9 = value_9
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "url", False, True)
                local_t2p_l2047_e24c85f04c_11 = value_11
                value_13 = local_t2p_l2046_ee3d8f2565_9
                value_14 = local_t2p_l2045_ad1b40c91f_5
                value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "value", True)
                local_t2p_l2048_d7dbde51e2_15 = value_15
                value_17 = local_t2p_l2048_d7dbde51e2_15
                value_18 = "trim"
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_17, value_19, True)
                local_t2p_l2049_64bdd6372b_20 = value_20
                value_22 = local_t2p_l2048_d7dbde51e2_15
                value_23 = local_t2p_l2049_64bdd6372b_20
                value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_22, value_23, True)
                local_t2p_l2050_4153e5699b_24 = value_24
                value_26 = local_t2p_l2050_4153e5699b_24
                value_27 = local_t2p_l2048_d7dbde51e2_15
                value_28 = local_t2p_l2049_64bdd6372b_20
                value_29 = _Vector([], 0)
                local_t2p_l2051_e7ca4a2013_29 = _Cell(value_29)
                value_31 = local_t2p_l2051_e7ca4a2013_29
                value_32 = value_31
                value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_26, value_27, value_28, value_32, True)
                value_34 = value_33
                value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_34, True)
                value_36 = local_t2p_l2047_e24c85f04c_11
                def value_37():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_71a0259406(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_37()
                    return _Function(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_71a0259406, invoke, clone, state._function_code(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_71a0259406), (state, ))
                value_38 = value_37()
                value_39 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:8705", "validateURL", 2.0, "function validateURL(trimmed, def) {\n    if (!(\"normalize\" in def) && !(\"hostname\" in def) && !(\"protocol\" in def)) {\n        return canParseURL(trimmed) || URL_UNPARSEABLE;\n    }\n    return parseURLObject(trimmed, def);\n}", True, True, value_38, True)
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_41 = local_t2p_l2046_ee3d8f2565_9
                value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_41, True)
                value_43 = _Cell(value_42)
                value_44 = local_t2p_l2041_07167ea18e_1
                value_45 = _Cell(value_44)
                value_46 = _Vector([value_43, value_45], 2)
                local_t2p_l2052_3fc2f58468_46 = _Cell(value_46)
                value_48 = local_t2p_l2052_3fc2f58468_46
                value_49 = value_48
                value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_39, value_40, value_49, "validateURL", True, True)
                value_51 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_36, value_50, True)
                value_52 = local_t2p_l2047_e24c85f04c_11
                value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_52, True)
                value_54 = state.global____npm_cache_packages_e149b34141797f1bdf_642e6e5b20
                value_54 = value_54._value if not value_54._state else value_54.get()
                value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_54, "URL_BAD_FORMAT", True)
                value_56 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_53, value_55, True)
                value_57 = value_56
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_57,))
                value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_58, True)
                if value_59:
                    def value_60():
                        nonlocal local_t2p_l2040_d7a048bb7f_0, local_t2p_l2041_07167ea18e_1, local_t2p_l2045_ad1b40c91f_5
                        value_61 = local_t2p_l2045_ad1b40c91f_5
                        value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_61, "issues", True)
                        local_t2p_l2053_417bc2a860_62 = value_62
                        value_64 = local_t2p_l2053_417bc2a860_62
                        value_65 = "push"
                        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
                        value_67 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_64, value_66, True)
                        local_t2p_l2054_6957ba8b43_67 = value_67
                        value_69 = local_t2p_l2053_417bc2a860_62
                        value_70 = local_t2p_l2054_6957ba8b43_67
                        value_71 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_69, value_70, True)
                        local_t2p_l2055_903339b70d_71 = value_71
                        value_73 = local_t2p_l2055_903339b70d_71
                        value_74 = local_t2p_l2053_417bc2a860_62
                        value_75 = local_t2p_l2054_6957ba8b43_67
                        value_76 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        local_t2p_l2056_5152425bb9_76 = value_76
                        value_78 = local_t2p_l2056_5152425bb9_76
                        value_79 = "invalid_format"
                        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
                        value_81 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_78, "code", value_80, True)
                        value_82 = local_t2p_l2056_5152425bb9_76
                        value_83 = "url"
                        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
                        value_85 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_82, "format", value_84, True)
                        value_86 = local_t2p_l2056_5152425bb9_76
                        value_87 = "Invalid URL format"
                        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
                        value_89 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_86, "note", value_88, True)
                        value_90 = local_t2p_l2056_5152425bb9_76
                        value_91 = local_t2p_l2045_ad1b40c91f_5
                        value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_91, "value", True)
                        value_93 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_90, "input", value_92, True)
                        value_94 = local_t2p_l2056_5152425bb9_76
                        value_95 = local_t2p_l2040_d7a048bb7f_0
                        value_96 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_94, "inst", value_95, True)
                        value_97 = local_t2p_l2056_5152425bb9_76
                        value_98 = local_t2p_l2041_07167ea18e_1
                        value_99 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_98, "abort", True)
                        value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_99, True)
                        value_101 = not (value_100)
                        value_102 = value_101
                        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_102,))
                        value_104 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_97, "continue", value_103, True)
                        value_105 = local_t2p_l2056_5152425bb9_76
                        value_106 = value_105
                        value_107 = _Cell(value_106)
                        value_108 = _Vector([value_107], 1)
                        local_t2p_l2057_144e9cf091_108 = _Cell(value_108)
                        value_110 = local_t2p_l2057_144e9cf091_108
                        value_111 = value_110
                        value_112 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_73, value_74, value_75, value_111, True)
                        value_113 = value_112
                        return value_113
                    value_114 = value_60()
                    value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    raise _Return(value_115)
                else:
                    pass
                value_116 = local_t2p_l2047_e24c85f04c_11
                value_117 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_116, True)
                value_118 = state.global____npm_cache_packages_e149b34141797f1bdf_bfe07b4d66
                value_118 = value_118._value if not value_118._state else value_118.get()
                value_119 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_118, "URL_UNPARSEABLE", True)
                value_120 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_117, value_119, True)
                value_121 = value_120
                value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_121,))
                value_123 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_122, True)
                if value_123:
                    def value_124():
                        nonlocal local_t2p_l2040_d7a048bb7f_0, local_t2p_l2041_07167ea18e_1, local_t2p_l2045_ad1b40c91f_5
                        value_125 = local_t2p_l2045_ad1b40c91f_5
                        value_126 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_125, "issues", True)
                        local_t2p_l2058_19d22b17ee_126 = value_126
                        value_128 = local_t2p_l2058_19d22b17ee_126
                        value_129 = "push"
                        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_129,))
                        value_131 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_128, value_130, True)
                        local_t2p_l2059_8a28fed5bd_131 = value_131
                        value_133 = local_t2p_l2058_19d22b17ee_126
                        value_134 = local_t2p_l2059_8a28fed5bd_131
                        value_135 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_133, value_134, True)
                        local_t2p_l2060_27627d0809_135 = value_135
                        value_137 = local_t2p_l2060_27627d0809_135
                        value_138 = local_t2p_l2058_19d22b17ee_126
                        value_139 = local_t2p_l2059_8a28fed5bd_131
                        value_140 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        local_t2p_l2061_8bd6a5e5f5_140 = value_140
                        value_142 = local_t2p_l2061_8bd6a5e5f5_140
                        value_143 = "invalid_format"
                        value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_143,))
                        value_145 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_142, "code", value_144, True)
                        value_146 = local_t2p_l2061_8bd6a5e5f5_140
                        value_147 = "url"
                        value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_147,))
                        value_149 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_146, "format", value_148, True)
                        value_150 = local_t2p_l2061_8bd6a5e5f5_140
                        value_151 = local_t2p_l2045_ad1b40c91f_5
                        value_152 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_151, "value", True)
                        value_153 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_150, "input", value_152, True)
                        value_154 = local_t2p_l2061_8bd6a5e5f5_140
                        value_155 = local_t2p_l2040_d7a048bb7f_0
                        value_156 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_154, "inst", value_155, True)
                        value_157 = local_t2p_l2061_8bd6a5e5f5_140
                        value_158 = local_t2p_l2041_07167ea18e_1
                        value_159 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_158, "abort", True)
                        value_160 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_159, True)
                        value_161 = not (value_160)
                        value_162 = value_161
                        value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_162,))
                        value_164 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_157, "continue", value_163, True)
                        value_165 = local_t2p_l2061_8bd6a5e5f5_140
                        value_166 = value_165
                        value_167 = _Cell(value_166)
                        value_168 = _Vector([value_167], 1)
                        local_t2p_l2062_97c7cb64ef_168 = _Cell(value_168)
                        value_170 = local_t2p_l2062_97c7cb64ef_168
                        value_171 = value_170
                        value_172 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_137, value_138, value_139, value_171, True)
                        value_173 = value_172
                        return value_173
                    value_174 = value_124()
                    value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    raise _Return(value_175)
                else:
                    pass
                value_176 = local_t2p_l2047_e24c85f04c_11
                value_177 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_176, True)
                value_178 = True
                value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_178,))
                value_180 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_177, value_179, True)
                value_181 = value_180
                value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_181,))
                value_183 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_182, True)
                if value_183:
                    def value_184():
                        nonlocal local_t2p_l2040_d7a048bb7f_0, local_t2p_l2041_07167ea18e_1, local_t2p_l2045_ad1b40c91f_5
                        value_185 = local_t2p_l2045_ad1b40c91f_5
                        local_t2p_l2063_eb7db15486_185 = value_185
                        value_187 = "value"
                        value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_187,))
                        local_t2p_l2064_4787004fb5_188 = value_188
                        def value_190():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_433572f969(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_190()
                            return _Function(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_433572f969, invoke, clone, state._function_code(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_433572f969), (state, ))
                        value_191 = value_190()
                        value_192 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:10066", "stripTabAndNewline", 1.0, "function stripTabAndNewline(value) {\n    return value.replace(asciiTabOrNewline, \"\");\n}", True, True, value_191, True)
                        value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_194 = local_t2p_l2046_ee3d8f2565_9
                        value_195 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_194, True)
                        value_196 = _Cell(value_195)
                        value_197 = _Vector([value_196], 1)
                        local_t2p_l2065_f818bd569b_197 = _Cell(value_197)
                        value_199 = local_t2p_l2065_f818bd569b_197
                        value_200 = value_199
                        value_201 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_192, value_193, value_200, "stripTabAndNewline", True, True)
                        local_t2p_l2066_d5a66c5a64_201 = value_201
                        value_203 = local_t2p_l2063_eb7db15486_185
                        value_204 = local_t2p_l2064_4787004fb5_188
                        value_205 = local_t2p_l2066_d5a66c5a64_201
                        value_206 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_203, value_204, value_205, True, True)
                        value_207 = local_t2p_l2066_d5a66c5a64_201
                        value_208 = value_207
                        value_209 = value_208
                        return value_209
                    value_210 = value_184()
                    value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    raise _Return(value_211)
                else:
                    pass
                value_212 = local_t2p_l2041_07167ea18e_1
                value_213 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_212, "hostname", True)
                local_t2p_l2067_d8eca857ac_213 = value_213
                value_215 = local_t2p_l2067_d8eca857ac_213
                value_216 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_215, True)
                if value_216:
                    def value_218():
                        def invoke(argument0, argument1, argument2, argument3):
                            return fn____npm_cache_packages_e149b34141797f1bdf_22436b8a0a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_218()
                        return _Function(fn____npm_cache_packages_e149b34141797f1bdf_22436b8a0a, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_22436b8a0a), (state, ))
                    value_219 = value_218()
                    value_220 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:10161", "urlHostnameOk", 2.0, "function urlHostnameOk(url, hostname) {\n    hostname.lastIndex = 0;\n    return hostname.test(url.hostname);\n}", True, True, value_219, True)
                    value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    def value_222():
                        nonlocal local_t2p_l2040_d7a048bb7f_0, local_t2p_l2041_07167ea18e_1, local_t2p_l2045_ad1b40c91f_5
                        value_223 = local_t2p_l2047_e24c85f04c_11
                        value_224 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_223, True)
                        value_225 = _Cell(value_224)
                        value_226 = local_t2p_l2041_07167ea18e_1
                        value_227 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_226, "hostname", True)
                        value_228 = _Cell(value_227)
                        value_229 = _Vector([value_225, value_228], 2)
                        local_t2p_l2068_5377bab668_229 = _Cell(value_229)
                        value_231 = local_t2p_l2068_5377bab668_229
                        value_232 = value_231
                        return value_232
                    value_233 = value_222()
                    value_234 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_220, value_221, value_233, "urlHostnameOk", True, True)
                    value_235 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_234, True)
                    value_236 = not (value_235)
                    value_237 = value_236
                    value_238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_237,))
                    value_217 = value_238
                else:
                    value_239 = local_t2p_l2067_d8eca857ac_213
                    value_217 = value_239
                value_240 = value_217
                value_241 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_240, True)
                if value_241:
                    def value_242():
                        nonlocal local_t2p_l2040_d7a048bb7f_0, local_t2p_l2041_07167ea18e_1, local_t2p_l2045_ad1b40c91f_5
                        value_243 = local_t2p_l2045_ad1b40c91f_5
                        value_244 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_243, "issues", True)
                        local_t2p_l2069_8a3b829e20_244 = value_244
                        value_246 = local_t2p_l2069_8a3b829e20_244
                        value_247 = "push"
                        value_248 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_247,))
                        value_249 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_246, value_248, True)
                        local_t2p_l2070_dfad6d69bb_249 = value_249
                        value_251 = local_t2p_l2069_8a3b829e20_244
                        value_252 = local_t2p_l2070_dfad6d69bb_249
                        value_253 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_251, value_252, True)
                        local_t2p_l2071_b6da5a1728_253 = value_253
                        value_255 = local_t2p_l2071_b6da5a1728_253
                        value_256 = local_t2p_l2069_8a3b829e20_244
                        value_257 = local_t2p_l2070_dfad6d69bb_249
                        value_258 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        local_t2p_l2072_1a51a01082_258 = value_258
                        value_260 = local_t2p_l2072_1a51a01082_258
                        value_261 = "invalid_format"
                        value_262 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_261,))
                        value_263 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_260, "code", value_262, True)
                        value_264 = local_t2p_l2072_1a51a01082_258
                        value_265 = "url"
                        value_266 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_265,))
                        value_267 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_264, "format", value_266, True)
                        value_268 = local_t2p_l2072_1a51a01082_258
                        value_269 = "Invalid hostname"
                        value_270 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_269,))
                        value_271 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_268, "note", value_270, True)
                        value_272 = local_t2p_l2072_1a51a01082_258
                        value_273 = local_t2p_l2041_07167ea18e_1
                        value_274 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_273, "hostname", True)
                        value_275 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_274, "source", True)
                        value_276 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_272, "pattern", value_275, True)
                        value_277 = local_t2p_l2072_1a51a01082_258
                        value_278 = local_t2p_l2045_ad1b40c91f_5
                        value_279 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_278, "value", True)
                        value_280 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_277, "input", value_279, True)
                        value_281 = local_t2p_l2072_1a51a01082_258
                        value_282 = local_t2p_l2040_d7a048bb7f_0
                        value_283 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_281, "inst", value_282, True)
                        value_284 = local_t2p_l2072_1a51a01082_258
                        value_285 = local_t2p_l2041_07167ea18e_1
                        value_286 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_285, "abort", True)
                        value_287 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_286, True)
                        value_288 = not (value_287)
                        value_289 = value_288
                        value_290 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_289,))
                        value_291 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_284, "continue", value_290, True)
                        value_292 = local_t2p_l2072_1a51a01082_258
                        value_293 = value_292
                        value_294 = _Cell(value_293)
                        value_295 = _Vector([value_294], 1)
                        local_t2p_l2073_d9ae32f1cd_295 = _Cell(value_295)
                        value_297 = local_t2p_l2073_d9ae32f1cd_295
                        value_298 = value_297
                        value_299 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_255, value_256, value_257, value_298, True)
                        value_300 = value_299
                        return value_300
                    value_301 = value_242()
                else:
                    pass
                value_302 = local_t2p_l2041_07167ea18e_1
                value_303 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_302, "protocol", True)
                local_t2p_l2074_aa09c032c7_303 = value_303
                value_305 = local_t2p_l2074_aa09c032c7_303
                value_306 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_305, True)
                if value_306:
                    def value_308():
                        def invoke(argument0, argument1, argument2, argument3):
                            return unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_8f9c24cde4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_308()
                        return _Function(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_8f9c24cde4, invoke, clone, state._function_code(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_8f9c24cde4), (state, ))
                    value_309 = value_308()
                    value_310 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:10278", "urlProtocolOk", 2.0, "function urlProtocolOk(url, protocol) {\n    protocol.lastIndex = 0;\n    return protocol.test(url.protocol.endsWith(\":\") ? url.protocol.slice(0, -1) : url.protocol);\n}", True, True, value_309, True)
                    value_311 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    def value_312():
                        nonlocal local_t2p_l2040_d7a048bb7f_0, local_t2p_l2041_07167ea18e_1, local_t2p_l2045_ad1b40c91f_5
                        value_313 = local_t2p_l2047_e24c85f04c_11
                        value_314 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_313, True)
                        value_315 = _Cell(value_314)
                        value_316 = local_t2p_l2041_07167ea18e_1
                        value_317 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_316, "protocol", True)
                        value_318 = _Cell(value_317)
                        value_319 = _Vector([value_315, value_318], 2)
                        local_t2p_l2075_a1551d4a7a_319 = _Cell(value_319)
                        value_321 = local_t2p_l2075_a1551d4a7a_319
                        value_322 = value_321
                        return value_322
                    value_323 = value_312()
                    value_324 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_310, value_311, value_323, "urlProtocolOk", True, True)
                    value_325 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_324, True)
                    value_326 = not (value_325)
                    value_327 = value_326
                    value_328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_327,))
                    value_307 = value_328
                else:
                    value_329 = local_t2p_l2074_aa09c032c7_303
                    value_307 = value_329
                value_330 = value_307
                value_331 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_330, True)
                if value_331:
                    def value_332():
                        nonlocal local_t2p_l2040_d7a048bb7f_0, local_t2p_l2041_07167ea18e_1, local_t2p_l2045_ad1b40c91f_5
                        value_333 = local_t2p_l2045_ad1b40c91f_5
                        value_334 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_333, "issues", True)
                        local_t2p_l2076_9111a9729a_334 = value_334
                        value_336 = local_t2p_l2076_9111a9729a_334
                        value_337 = "push"
                        value_338 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_337,))
                        value_339 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_336, value_338, True)
                        local_t2p_l2077_098d73c45b_339 = value_339
                        value_341 = local_t2p_l2076_9111a9729a_334
                        value_342 = local_t2p_l2077_098d73c45b_339
                        value_343 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_341, value_342, True)
                        local_t2p_l2078_8b5896a18e_343 = value_343
                        value_345 = local_t2p_l2078_8b5896a18e_343
                        value_346 = local_t2p_l2076_9111a9729a_334
                        value_347 = local_t2p_l2077_098d73c45b_339
                        value_348 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        local_t2p_l2079_8512047026_348 = value_348
                        value_350 = local_t2p_l2079_8512047026_348
                        value_351 = "invalid_format"
                        value_352 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_351,))
                        value_353 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_350, "code", value_352, True)
                        value_354 = local_t2p_l2079_8512047026_348
                        value_355 = "url"
                        value_356 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_355,))
                        value_357 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_354, "format", value_356, True)
                        value_358 = local_t2p_l2079_8512047026_348
                        value_359 = "Invalid protocol"
                        value_360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_359,))
                        value_361 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_358, "note", value_360, True)
                        value_362 = local_t2p_l2079_8512047026_348
                        value_363 = local_t2p_l2041_07167ea18e_1
                        value_364 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_363, "protocol", True)
                        value_365 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_364, "source", True)
                        value_366 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_362, "pattern", value_365, True)
                        value_367 = local_t2p_l2079_8512047026_348
                        value_368 = local_t2p_l2045_ad1b40c91f_5
                        value_369 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_368, "value", True)
                        value_370 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_367, "input", value_369, True)
                        value_371 = local_t2p_l2079_8512047026_348
                        value_372 = local_t2p_l2040_d7a048bb7f_0
                        value_373 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_371, "inst", value_372, True)
                        value_374 = local_t2p_l2079_8512047026_348
                        value_375 = local_t2p_l2041_07167ea18e_1
                        value_376 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_375, "abort", True)
                        value_377 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_376, True)
                        value_378 = not (value_377)
                        value_379 = value_378
                        value_380 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_379,))
                        value_381 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_374, "continue", value_380, True)
                        value_382 = local_t2p_l2079_8512047026_348
                        value_383 = value_382
                        value_384 = _Cell(value_383)
                        value_385 = _Vector([value_384], 1)
                        local_t2p_l2080_34b6c3a29c_385 = _Cell(value_385)
                        value_387 = local_t2p_l2080_34b6c3a29c_385
                        value_388 = value_387
                        value_389 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_345, value_346, value_347, value_388, True)
                        value_390 = value_389
                        return value_390
                    value_391 = value_332()
                else:
                    pass
                value_392 = local_t2p_l2045_ad1b40c91f_5
                local_t2p_l2081_91e746e817_392 = value_392
                value_394 = "value"
                value_395 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_394,))
                local_t2p_l2082_b133ec412f_395 = value_395
                value_397 = local_t2p_l2041_07167ea18e_1
                value_398 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_397, "normalize", True)
                value_399 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_398, True)
                if value_399:
                    value_401 = local_t2p_l2047_e24c85f04c_11
                    value_402 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_401, True)
                    value_403 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_402, "href", True)
                    value_400 = value_403
                else:
                    def value_404():
                        def invoke(argument0, argument1, argument2, argument3):
                            return unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_433572f969(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_404()
                        return _Function(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_433572f969, invoke, clone, state._function_code(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_433572f969), (state, ))
                    value_405 = value_404()
                    value_406 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:10066", "stripTabAndNewline", 1.0, "function stripTabAndNewline(value) {\n    return value.replace(asciiTabOrNewline, \"\");\n}", True, True, value_405, True)
                    value_407 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    def value_408():
                        nonlocal local_t2p_l2040_d7a048bb7f_0, local_t2p_l2041_07167ea18e_1, local_t2p_l2045_ad1b40c91f_5
                        value_409 = local_t2p_l2046_ee3d8f2565_9
                        value_410 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_409, True)
                        value_411 = _Cell(value_410)
                        value_412 = _Vector([value_411], 1)
                        local_t2p_l2083_eb28528119_412 = _Cell(value_412)
                        value_414 = local_t2p_l2083_eb28528119_412
                        value_415 = value_414
                        return value_415
                    value_416 = value_408()
                    value_417 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_406, value_407, value_416, "stripTabAndNewline", True, True)
                    value_400 = value_417
                local_t2p_l2084_d8c24e59da_417 = value_400
                value_419 = local_t2p_l2081_91e746e817_392
                value_420 = local_t2p_l2082_b133ec412f_395
                value_421 = local_t2p_l2084_d8c24e59da_417
                value_422 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_419, value_420, value_421, True, True)
                value_423 = local_t2p_l2084_d8c24e59da_417
                value_424 = value_423
                value_425 = value_424
                value_426 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                raise _Return(value_426)
            except _Thrown as value_8:
                if value_8.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l2085_1636a98ccb_426 = _Cell(value_8.value)
                    value_428 = local_t2p_l2045_ad1b40c91f_5
                    value_429 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_428, "issues", True)
                    local_t2p_l2086_1afdb1e639_429 = value_429
                    value_431 = local_t2p_l2086_1afdb1e639_429
                    value_432 = "push"
                    value_433 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_432,))
                    value_434 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_431, value_433, True)
                    local_t2p_l2087_7ab6240dc0_434 = value_434
                    value_436 = local_t2p_l2086_1afdb1e639_429
                    value_437 = local_t2p_l2087_7ab6240dc0_434
                    value_438 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_436, value_437, True)
                    local_t2p_l2088_c9c74dd12a_438 = value_438
                    value_440 = local_t2p_l2088_c9c74dd12a_438
                    value_441 = local_t2p_l2086_1afdb1e639_429
                    value_442 = local_t2p_l2087_7ab6240dc0_434
                    def value_443():
                        nonlocal local_t2p_l2040_d7a048bb7f_0, local_t2p_l2041_07167ea18e_1, local_t2p_l2045_ad1b40c91f_5
                        value_444 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        local_t2p_l2089_45b0b1a2e8_444 = value_444
                        value_446 = local_t2p_l2089_45b0b1a2e8_444
                        value_447 = "invalid_format"
                        value_448 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_447,))
                        value_449 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_446, "code", value_448, True)
                        value_450 = local_t2p_l2089_45b0b1a2e8_444
                        value_451 = "url"
                        value_452 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_451,))
                        value_453 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_450, "format", value_452, True)
                        value_454 = local_t2p_l2089_45b0b1a2e8_444
                        value_455 = local_t2p_l2045_ad1b40c91f_5
                        value_456 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_455, "value", True)
                        value_457 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_454, "input", value_456, True)
                        value_458 = local_t2p_l2089_45b0b1a2e8_444
                        value_459 = local_t2p_l2040_d7a048bb7f_0
                        value_460 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_458, "inst", value_459, True)
                        value_461 = local_t2p_l2089_45b0b1a2e8_444
                        value_462 = local_t2p_l2041_07167ea18e_1
                        value_463 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_462, "abort", True)
                        value_464 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_463, True)
                        value_465 = not (value_464)
                        value_466 = value_465
                        value_467 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_466,))
                        value_468 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_461, "continue", value_467, True)
                        value_469 = local_t2p_l2089_45b0b1a2e8_444
                        value_470 = value_469
                        value_471 = _Cell(value_470)
                        value_472 = _Vector([value_471], 1)
                        local_t2p_l2090_40d09093cb_472 = _Cell(value_472)
                        value_474 = local_t2p_l2090_40d09093cb_472
                        value_475 = value_474
                        return value_475
                    value_476 = value_443()
                    value_477 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_440, value_441, value_442, value_476, True)
                    value_478 = value_477
                else:
                    raise
        except BaseException as value_8:
            value_7 = value_8
        if not isinstance(value_7, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_7):
                    pass
            except BaseException as value_8:
                value_7 = value_8
        if value_7 is not None:
            raise value_7
        value_479 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_479)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6756b3b3db = False
def fn____npm_cache_packages_e149b34141797f1bdf_6756b3b3db(state, local_t2p_l2091_43a546c83e_0, local_t2p_l2092_76ee652a21_1, local_t2p_l2093_ff2a4a20bf_2, local_t2p_l2094_42c33c169c_3, local_t2p_l2095_3d3e3e9249_4, local_t2p_l2096_4af9f99203_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6756b3b3db"
    if not _by_value:
        local_t2p_l2091_43a546c83e_0 = local_t2p_l2091_43a546c83e_0._value if not local_t2p_l2091_43a546c83e_0._state else local_t2p_l2091_43a546c83e_0.get()
        local_t2p_l2092_76ee652a21_1 = local_t2p_l2092_76ee652a21_1._value if not local_t2p_l2092_76ee652a21_1._state else local_t2p_l2092_76ee652a21_1.get()
        local_t2p_l2093_ff2a4a20bf_2 = local_t2p_l2093_ff2a4a20bf_2._value if not local_t2p_l2093_ff2a4a20bf_2._state else local_t2p_l2093_ff2a4a20bf_2.get()
        local_t2p_l2094_42c33c169c_3 = local_t2p_l2094_42c33c169c_3._value if not local_t2p_l2094_42c33c169c_3._state else local_t2p_l2094_42c33c169c_3.get()
        local_t2p_l2096_4af9f99203_5 = local_t2p_l2096_4af9f99203_5._value if not local_t2p_l2096_4af9f99203_5._state else local_t2p_l2096_4af9f99203_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6756b3b3db, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6756b3b3db:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6756b3b3db = True
    try:
        value_7 = local_t2p_l2091_43a546c83e_0
        value_8 = local_t2p_l2092_76ee652a21_1
        value_9 = local_t2p_l2096_4af9f99203_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2093_ff2a4a20bf_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2094_42c33c169c_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l2096_4af9f99203_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = fn____npm_cache_packages_e149b34141797f1bdf_71fab9f2a6(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_eb1f149c18 = False
def fn____npm_cache_packages_e149b34141797f1bdf_eb1f149c18(state, local_t2p_l2109_5d405c40ec_0, local_t2p_l2110_cc7109ba0f_1, local_t2p_l2111_6ade49251f_2, local_t2p_l2112_efb6af0976_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_eb1f149c18"
    if not _by_value:
        local_t2p_l2109_5d405c40ec_0 = local_t2p_l2109_5d405c40ec_0._value if not local_t2p_l2109_5d405c40ec_0._state else local_t2p_l2109_5d405c40ec_0.get()
        local_t2p_l2110_cc7109ba0f_1 = local_t2p_l2110_cc7109ba0f_1._value if not local_t2p_l2110_cc7109ba0f_1._state else local_t2p_l2110_cc7109ba0f_1.get()
        local_t2p_l2112_efb6af0976_3 = local_t2p_l2112_efb6af0976_3._value if not local_t2p_l2112_efb6af0976_3._state else local_t2p_l2112_efb6af0976_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb1f149c18, unit_51fda80c043a, unit_ed7ded5195a6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb1f149c18:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_4 as unit_ed7ded5195a6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb1f149c18 = True
    try:
        value_5 = local_t2p_l2112_efb6af0976_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2109_5d405c40ec_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2110_cc7109ba0f_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2112_efb6af0976_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2112_efb6af0976_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_e616158c65(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2908f73270 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2908f73270(state, local_t2p_l2130_58ab0aff0d_0, local_t2p_l2131_81d0144348_1, local_t2p_l2132_a3de062bdb_2, local_t2p_l2133_a1f614e70a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2908f73270"
    if not _by_value:
        local_t2p_l2130_58ab0aff0d_0 = local_t2p_l2130_58ab0aff0d_0._value if not local_t2p_l2130_58ab0aff0d_0._state else local_t2p_l2130_58ab0aff0d_0.get()
        local_t2p_l2131_81d0144348_1 = local_t2p_l2131_81d0144348_1._value if not local_t2p_l2131_81d0144348_1._state else local_t2p_l2131_81d0144348_1.get()
        local_t2p_l2133_a1f614e70a_3 = local_t2p_l2133_a1f614e70a_3._value if not local_t2p_l2133_a1f614e70a_3._state else local_t2p_l2133_a1f614e70a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2908f73270, unit_51fda80c043a, unit_f22fe843b75e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2908f73270:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_f as unit_f22fe843b75e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2908f73270 = True
    try:
        value_5 = local_t2p_l2133_a1f614e70a_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2130_58ab0aff0d_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2131_81d0144348_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2133_a1f614e70a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2133_a1f614e70a_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_5cd7502876(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_94bf5c4eb4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_94bf5c4eb4(state, local_t2p_l2158_8e8c6bef3e_0, local_t2p_l2159_dafe2c5c42_1, local_t2p_l2160_492c193f66_2, local_t2p_l2161_f4c16a19cc_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_94bf5c4eb4"
    if not _by_value:
        local_t2p_l2158_8e8c6bef3e_0 = local_t2p_l2158_8e8c6bef3e_0._value if not local_t2p_l2158_8e8c6bef3e_0._state else local_t2p_l2158_8e8c6bef3e_0.get()
        local_t2p_l2159_dafe2c5c42_1 = local_t2p_l2159_dafe2c5c42_1._value if not local_t2p_l2159_dafe2c5c42_1._state else local_t2p_l2159_dafe2c5c42_1.get()
        local_t2p_l2161_f4c16a19cc_3 = local_t2p_l2161_f4c16a19cc_3._value if not local_t2p_l2161_f4c16a19cc_3._state else local_t2p_l2161_f4c16a19cc_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_94bf5c4eb4, unit_51fda80c043a, unit_571c9e1ba29a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_94bf5c4eb4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_2 as unit_571c9e1ba29a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_94bf5c4eb4 = True
    try:
        value_5 = local_t2p_l2161_f4c16a19cc_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2158_8e8c6bef3e_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2159_dafe2c5c42_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2161_f4c16a19cc_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2161_f4c16a19cc_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_bc14522cb4(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d818fa5475 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d818fa5475(state, local_t2p_l2306_b959f12cc5_0, local_t2p_l2307_84702502d9_1, local_t2p_l2308_5d6e7580c6_2, local_t2p_l2309_38f76ef0db_3, local_t2p_l2310_c8dde78b63_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d818fa5475"
    if not _by_value:
        local_t2p_l2309_38f76ef0db_3 = local_t2p_l2309_38f76ef0db_3._value if not local_t2p_l2309_38f76ef0db_3._state else local_t2p_l2309_38f76ef0db_3.get()
        local_t2p_l2310_c8dde78b63_4 = local_t2p_l2310_c8dde78b63_4._value if not local_t2p_l2310_c8dde78b63_4._state else local_t2p_l2310_c8dde78b63_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d818fa5475, unit_0fd696333616, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d818fa5475:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d818fa5475 = True
    try:
        value_6 = local_t2p_l2310_c8dde78b63_4
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "pattern", True)
        local_t2p_l2311_e24e86dba7_7 = value_7
        value_9 = local_t2p_l2311_e24e86dba7_7
        value_10 = value_9.tag
        value_11 = value_10 == 0
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l2311_e24e86dba7_7
            value_14 = value_13.tag
            value_15 = value_14 == 1
            value_12 = value_15
        if value_12:
            value_17 = local_t2p_l2310_c8dde78b63_4
            local_t2p_l2312_39f143f72d_17 = value_17
            value_19 = "pattern"
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
            local_t2p_l2313_f76e56e56b_20 = value_20
            value_22 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814
            value_22 = value_22._value if not value_22._state else value_22.get()
            value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_22, True)
            value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "duration", True)
            local_t2p_l2314_7dab02c903_24 = value_24
            value_26 = local_t2p_l2312_39f143f72d_17
            value_27 = local_t2p_l2313_f76e56e56b_20
            value_28 = local_t2p_l2314_7dab02c903_24
            value_29 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_26, value_27, value_28, True, True)
            value_30 = local_t2p_l2314_7dab02c903_24
            value_31 = value_30
            value_32 = value_31
            value_16 = value_32
        else:
            value_33 = local_t2p_l2311_e24e86dba7_7
            value_16 = value_33
        value_34 = value_16
        value_35 = state.global____npm_cache_packages_e149b34141797f1bdf_5ea312309b
        value_35 = value_35._value if not value_35._state else value_35.get()
        value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_35, "$ZodStringFormat", True)
        local_t2p_l2315_05af16211f_36 = value_36
        value_38 = local_t2p_l2315_05af16211f_36
        value_39 = "init"
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
        value_41 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_38, value_40, True)
        local_t2p_l2316_c84f0e425d_41 = value_41
        value_43 = local_t2p_l2315_05af16211f_36
        value_44 = local_t2p_l2316_c84f0e425d_41
        value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_43, value_44, True)
        local_t2p_l2317_ae34ba79f8_45 = value_45
        value_47 = local_t2p_l2317_ae34ba79f8_45
        value_48 = local_t2p_l2315_05af16211f_36
        value_49 = local_t2p_l2316_c84f0e425d_41
        value_50 = local_t2p_l2309_38f76ef0db_3
        value_51 = _Cell(value_50)
        value_52 = local_t2p_l2310_c8dde78b63_4
        value_53 = _Cell(value_52)
        value_54 = _Vector([value_51, value_53], 2)
        local_t2p_l2318_98d28950ba_54 = _Cell(value_54)
        value_56 = local_t2p_l2318_98d28950ba_54
        value_57 = value_56
        value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_47, value_48, value_49, value_57, True)
        value_59 = value_58
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_60
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dd5e5025ec = False
def fn____npm_cache_packages_e149b34141797f1bdf_dd5e5025ec(state, local_t2p_l2403_13502bb314_0, local_t2p_l2404_3c43f612dd_1, local_t2p_l2405_4b627aeded_2, local_t2p_l2406_fa14c38769_3, local_t2p_l2407_7f7a6a023f_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dd5e5025ec"
    if not _by_value:
        local_t2p_l2406_fa14c38769_3 = local_t2p_l2406_fa14c38769_3._value if not local_t2p_l2406_fa14c38769_3._state else local_t2p_l2406_fa14c38769_3.get()
        local_t2p_l2407_7f7a6a023f_4 = local_t2p_l2407_7f7a6a023f_4._value if not local_t2p_l2407_7f7a6a023f_4._state else local_t2p_l2407_7f7a6a023f_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dd5e5025ec, unit_0fd696333616, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dd5e5025ec:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dd5e5025ec = True
    try:
        value_6 = local_t2p_l2407_7f7a6a023f_4
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "pattern", True)
        local_t2p_l2408_d4fd08d81c_7 = value_7
        value_9 = local_t2p_l2408_d4fd08d81c_7
        value_10 = value_9.tag
        value_11 = value_10 == 0
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l2408_d4fd08d81c_7
            value_14 = value_13.tag
            value_15 = value_14 == 1
            value_12 = value_15
        if value_12:
            value_17 = local_t2p_l2407_7f7a6a023f_4
            local_t2p_l2409_3809eed3a7_17 = value_17
            value_19 = "pattern"
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
            local_t2p_l2410_073e2042a6_20 = value_20
            value_22 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814
            value_22 = value_22._value if not value_22._state else value_22.get()
            value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_22, True)
            value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "cidrv4", True)
            local_t2p_l2411_6b69dab564_24 = value_24
            value_26 = local_t2p_l2409_3809eed3a7_17
            value_27 = local_t2p_l2410_073e2042a6_20
            value_28 = local_t2p_l2411_6b69dab564_24
            value_29 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_26, value_27, value_28, True, True)
            value_30 = local_t2p_l2411_6b69dab564_24
            value_31 = value_30
            value_32 = value_31
            value_16 = value_32
        else:
            value_33 = local_t2p_l2408_d4fd08d81c_7
            value_16 = value_33
        value_34 = value_16
        value_35 = state.global____npm_cache_packages_e149b34141797f1bdf_5ea312309b
        value_35 = value_35._value if not value_35._state else value_35.get()
        value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_35, "$ZodStringFormat", True)
        local_t2p_l2412_688feffcb4_36 = value_36
        value_38 = local_t2p_l2412_688feffcb4_36
        value_39 = "init"
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
        value_41 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_38, value_40, True)
        local_t2p_l2413_9752f6d49a_41 = value_41
        value_43 = local_t2p_l2412_688feffcb4_36
        value_44 = local_t2p_l2413_9752f6d49a_41
        value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_43, value_44, True)
        local_t2p_l2414_3b0b36a685_45 = value_45
        value_47 = local_t2p_l2414_3b0b36a685_45
        value_48 = local_t2p_l2412_688feffcb4_36
        value_49 = local_t2p_l2413_9752f6d49a_41
        value_50 = local_t2p_l2406_fa14c38769_3
        value_51 = _Cell(value_50)
        value_52 = local_t2p_l2407_7f7a6a023f_4
        value_53 = _Cell(value_52)
        value_54 = _Vector([value_51, value_53], 2)
        local_t2p_l2415_94af04defd_54 = _Cell(value_54)
        value_56 = local_t2p_l2415_94af04defd_54
        value_57 = value_56
        value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_47, value_48, value_49, value_57, True)
        value_59 = value_58
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_60
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_312554776f = False
def fn____npm_cache_packages_e149b34141797f1bdf_312554776f(state, local_t2p_l2478_b2fda79303_0, local_t2p_l2479_deeb509f92_1, local_t2p_l2480_39ca7350e3_2, local_t2p_l2481_fb58b9ced0_3, local_t2p_l2482_0eba94ae0f_4, local_t2p_l2483_0218ec63cd_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_312554776f"
    if not _by_value:
        local_t2p_l2478_b2fda79303_0 = local_t2p_l2478_b2fda79303_0._value if not local_t2p_l2478_b2fda79303_0._state else local_t2p_l2478_b2fda79303_0.get()
        local_t2p_l2479_deeb509f92_1 = local_t2p_l2479_deeb509f92_1._value if not local_t2p_l2479_deeb509f92_1._state else local_t2p_l2479_deeb509f92_1.get()
        local_t2p_l2480_39ca7350e3_2 = local_t2p_l2480_39ca7350e3_2._value if not local_t2p_l2480_39ca7350e3_2._state else local_t2p_l2480_39ca7350e3_2.get()
        local_t2p_l2481_fb58b9ced0_3 = local_t2p_l2481_fb58b9ced0_3._value if not local_t2p_l2481_fb58b9ced0_3._state else local_t2p_l2481_fb58b9ced0_3.get()
        local_t2p_l2483_0218ec63cd_5 = local_t2p_l2483_0218ec63cd_5._value if not local_t2p_l2483_0218ec63cd_5._state else local_t2p_l2483_0218ec63cd_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_312554776f, unit_15117e683c2d, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_312554776f:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_0 as unit_15117e683c2d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_312554776f = True
    try:
        value_7 = local_t2p_l2478_b2fda79303_0
        value_8 = local_t2p_l2479_deeb509f92_1
        value_9 = local_t2p_l2483_0218ec63cd_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2480_39ca7350e3_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2481_fb58b9ced0_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l2483_0218ec63cd_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_072e219176(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_eae1920e8f = False
def fn____npm_cache_packages_e149b34141797f1bdf_eae1920e8f(state, local_t2p_l2579_b61526281f_0, local_t2p_l2580_19b44a1460_1, local_t2p_l2581_f154437e68_2, local_t2p_l2582_efe31122bf_3, local_t2p_l2583_dabd083a48_4, local_t2p_l2584_b154e8de5a_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_eae1920e8f"
    if not _by_value:
        local_t2p_l2579_b61526281f_0 = local_t2p_l2579_b61526281f_0._value if not local_t2p_l2579_b61526281f_0._state else local_t2p_l2579_b61526281f_0.get()
        local_t2p_l2580_19b44a1460_1 = local_t2p_l2580_19b44a1460_1._value if not local_t2p_l2580_19b44a1460_1._state else local_t2p_l2580_19b44a1460_1.get()
        local_t2p_l2584_b154e8de5a_5 = local_t2p_l2584_b154e8de5a_5._value if not local_t2p_l2584_b154e8de5a_5._state else local_t2p_l2584_b154e8de5a_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_eae1920e8f, unit_2128f912f635, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_eae1920e8f:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_c as unit_2128f912f635
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_eae1920e8f = True
    try:
        def value_7():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_e5981fe557(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_7()
            return _Function(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_e5981fe557, invoke, clone, state._function_code(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_e5981fe557), (state, ))
        value_8 = value_7()
        value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:20746", "isValidCreditCard", 1.0, "function isValidCreditCard(input) {\n    if (!regexes.creditCard.test(input))\n        return false;\n    return isLuhnAlgo(input.replace(CC_SANITIZE, \"\"));\n}", True, True, value_8, True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = local_t2p_l2584_b154e8de5a_5
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "value", True)
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_13], 1)
        local_t2p_l2585_fc2b3daa9a_14 = _Cell(value_14)
        value_16 = local_t2p_l2585_fc2b3daa9a_14
        value_17 = value_16
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_17, "isValidCreditCard", True, True)
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_18, True)
        if value_19:
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_20
        else:
            pass
        value_21 = local_t2p_l2584_b154e8de5a_5
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "issues", True)
        local_t2p_l2586_cf1c9b0c7a_22 = value_22
        value_24 = local_t2p_l2586_cf1c9b0c7a_22
        value_25 = "push"
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
        value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_24, value_26, True)
        local_t2p_l2587_8e0a1c6a47_27 = value_27
        value_29 = local_t2p_l2586_cf1c9b0c7a_22
        value_30 = local_t2p_l2587_8e0a1c6a47_27
        value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_29, value_30, True)
        local_t2p_l2588_fa62c119a8_31 = value_31
        value_33 = local_t2p_l2588_fa62c119a8_31
        value_34 = local_t2p_l2586_cf1c9b0c7a_22
        value_35 = local_t2p_l2587_8e0a1c6a47_27
        value_36 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l2589_df2f43f6e6_36 = value_36
        value_38 = local_t2p_l2589_df2f43f6e6_36
        value_39 = "invalid_format"
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
        value_41 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_38, "code", value_40, True)
        value_42 = local_t2p_l2589_df2f43f6e6_36
        value_43 = "credit_card"
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
        value_45 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_42, "format", value_44, True)
        value_46 = local_t2p_l2589_df2f43f6e6_36
        value_47 = local_t2p_l2584_b154e8de5a_5
        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_47, "value", True)
        value_49 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_46, "input", value_48, True)
        value_50 = local_t2p_l2589_df2f43f6e6_36
        value_51 = local_t2p_l2579_b61526281f_0
        value_52 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_50, "inst", value_51, True)
        value_53 = local_t2p_l2589_df2f43f6e6_36
        value_54 = local_t2p_l2580_19b44a1460_1
        value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_54, "abort", True)
        value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_55, True)
        value_57 = not (value_56)
        value_58 = value_57
        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_58,))
        value_60 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_53, "continue", value_59, True)
        value_61 = local_t2p_l2589_df2f43f6e6_36
        value_62 = value_61
        value_63 = _Cell(value_62)
        value_64 = _Vector([value_63], 1)
        local_t2p_l2590_bb4a26d32c_64 = _Cell(value_64)
        value_66 = local_t2p_l2590_bb4a26d32c_64
        value_67 = value_66
        value_68 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_33, value_34, value_35, value_67, True)
        value_69 = value_68
        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_70
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ee5164d90b = False
def fn____npm_cache_packages_e149b34141797f1bdf_ee5164d90b(state, local_t2p_l2597_9d3a32059e_0, local_t2p_l2598_5110a52ad7_1, local_t2p_l2599_945dfb595f_2, local_t2p_l2600_2d595c7e9d_3, local_t2p_l2601_3d6a60b0eb_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ee5164d90b"
    if not _by_value:
        local_t2p_l2600_2d595c7e9d_3 = local_t2p_l2600_2d595c7e9d_3._value if not local_t2p_l2600_2d595c7e9d_3._state else local_t2p_l2600_2d595c7e9d_3.get()
        local_t2p_l2601_3d6a60b0eb_4 = local_t2p_l2601_3d6a60b0eb_4._value if not local_t2p_l2601_3d6a60b0eb_4._state else local_t2p_l2601_3d6a60b0eb_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ee5164d90b, unit_0fd696333616, unit_31a6101285ef, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ee5164d90b:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_e as unit_31a6101285ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ee5164d90b = True
    try:
        value_6 = local_t2p_l2601_3d6a60b0eb_4
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "pattern", True)
        local_t2p_l2602_68ee85f8b3_7 = value_7
        value_9 = local_t2p_l2602_68ee85f8b3_7
        value_10 = value_9.tag
        value_11 = value_10 == 0
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l2602_68ee85f8b3_7
            value_14 = value_13.tag
            value_15 = value_14 == 1
            value_12 = value_15
        if value_12:
            value_17 = local_t2p_l2601_3d6a60b0eb_4
            local_t2p_l2603_084089738a_17 = value_17
            value_19 = "pattern"
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
            local_t2p_l2604_3f0dd93e69_20 = value_20
            value_22 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814
            value_22 = value_22._value if not value_22._state else value_22.get()
            value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_22, True)
            value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "creditCard", True)
            local_t2p_l2605_62ffa0b13a_24 = value_24
            value_26 = local_t2p_l2603_084089738a_17
            value_27 = local_t2p_l2604_3f0dd93e69_20
            value_28 = local_t2p_l2605_62ffa0b13a_24
            value_29 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_26, value_27, value_28, True, True)
            value_30 = local_t2p_l2605_62ffa0b13a_24
            value_31 = value_30
            value_32 = value_31
            value_16 = value_32
        else:
            value_33 = local_t2p_l2602_68ee85f8b3_7
            value_16 = value_33
        value_34 = value_16
        value_35 = state.global____npm_cache_packages_e149b34141797f1bdf_5ea312309b
        value_35 = value_35._value if not value_35._state else value_35.get()
        value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_35, "$ZodStringFormat", True)
        local_t2p_l2606_482246a2f6_36 = value_36
        value_38 = local_t2p_l2606_482246a2f6_36
        value_39 = "init"
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
        value_41 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_38, value_40, True)
        local_t2p_l2607_9cdcf8c05f_41 = value_41
        value_43 = local_t2p_l2606_482246a2f6_36
        value_44 = local_t2p_l2607_9cdcf8c05f_41
        value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_43, value_44, True)
        local_t2p_l2608_4d9e846211_45 = value_45
        value_47 = local_t2p_l2608_4d9e846211_45
        value_48 = local_t2p_l2606_482246a2f6_36
        value_49 = local_t2p_l2607_9cdcf8c05f_41
        value_50 = local_t2p_l2600_2d595c7e9d_3
        value_51 = _Cell(value_50)
        value_52 = local_t2p_l2601_3d6a60b0eb_4
        value_53 = _Cell(value_52)
        value_54 = _Vector([value_51, value_53], 2)
        local_t2p_l2609_de61bbf02c_54 = _Cell(value_54)
        value_56 = local_t2p_l2609_de61bbf02c_54
        value_57 = value_56
        value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_47, value_48, value_49, value_57, True)
        value_59 = value_58
        value_60 = local_t2p_l2600_2d595c7e9d_3
        value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_60, "_zod", True)
        local_t2p_l2610_fca7191765_61 = value_61
        value_63 = "check"
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
        local_t2p_l2611_006dd8deff_64 = value_64
        value_66 = local_t2p_l2600_2d595c7e9d_3
        value_67 = _Cell(value_66)
        value_68 = local_t2p_l2601_3d6a60b0eb_4
        value_69 = _Cell(value_68)
        def value_70(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_f85237da1d(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_71 = capture0._value if not capture0._state else capture0.get()
                value_72 = _storage._copy_e18b50ad06c684(value_71, True)
                value_73 = _Cell(value_72)
                value_74 = capture1._value if not capture1._state else capture1.get()
                value_75 = _storage._copy_e18b50ad06c684(value_74, True)
                value_76 = _Cell(value_75)
                return value_70(value_73, value_76)
            return _Function(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_f85237da1d, invoke, clone, state._function_code(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_f85237da1d), (state, capture0, capture1,))
        value_77 = value_70(value_67, value_69)
        value_78 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(payload) => {\n        if (isValidCreditCard(payload.value))\n            return;\n        payload.issues.push({\n            code: \"invalid_format\",\n            format: \"credit_card\",\n            input: payload.value,\n            inst,\n            continue: !def.abort,\n        });\n    }", False, True, value_77, True)
        local_t2p_l2612_d68874409b_78 = value_78
        value_80 = local_t2p_l2610_fca7191765_61
        value_81 = local_t2p_l2611_006dd8deff_64
        value_82 = local_t2p_l2612_d68874409b_78
        value_83 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_80, value_81, value_82, True, True)
        value_84 = local_t2p_l2612_d68874409b_78
        value_85 = value_84
        value_86 = value_85
        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_87
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8c057f6b09 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8c057f6b09(state, local_t2p_l2621_c967de8961_0, local_t2p_l2622_3b5bba7ef5_1, local_t2p_l2623_4d66d539eb_2, local_t2p_l2624_5b39513ebe_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8c057f6b09"
    if not _by_value:
        local_t2p_l2621_c967de8961_0 = local_t2p_l2621_c967de8961_0._value if not local_t2p_l2621_c967de8961_0._state else local_t2p_l2621_c967de8961_0.get()
        local_t2p_l2622_3b5bba7ef5_1 = local_t2p_l2622_3b5bba7ef5_1._value if not local_t2p_l2622_3b5bba7ef5_1._state else local_t2p_l2622_3b5bba7ef5_1.get()
        local_t2p_l2624_5b39513ebe_3 = local_t2p_l2624_5b39513ebe_3._value if not local_t2p_l2624_5b39513ebe_3._state else local_t2p_l2624_5b39513ebe_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c057f6b09, unit_51fda80c043a, unit_af5bb352bec5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c057f6b09:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_6 as unit_af5bb352bec5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c057f6b09 = True
    try:
        value_5 = local_t2p_l2622_3b5bba7ef5_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2624_5b39513ebe_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2621_c967de8961_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2624_5b39513ebe_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_93bbad8180(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ddc1113487 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ddc1113487(state, local_t2p_l2734_635ad4ada6_0, local_t2p_l2735_c034ba3038_1, local_t2p_l2736_cb9a03fa13_2, local_t2p_l2737_844783ef6a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ddc1113487"
    if not _by_value:
        local_t2p_l2734_635ad4ada6_0 = local_t2p_l2734_635ad4ada6_0._value if not local_t2p_l2734_635ad4ada6_0._state else local_t2p_l2734_635ad4ada6_0.get()
        local_t2p_l2735_c034ba3038_1 = local_t2p_l2735_c034ba3038_1._value if not local_t2p_l2735_c034ba3038_1._state else local_t2p_l2735_c034ba3038_1.get()
        local_t2p_l2737_844783ef6a_3 = local_t2p_l2737_844783ef6a_3._value if not local_t2p_l2737_844783ef6a_3._state else local_t2p_l2737_844783ef6a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ddc1113487, unit_51fda80c043a, unit_af5bb352bec5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ddc1113487:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_6 as unit_af5bb352bec5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ddc1113487 = True
    try:
        value_5 = local_t2p_l2737_844783ef6a_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2734_635ad4ada6_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2735_c034ba3038_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2737_844783ef6a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2737_844783ef6a_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_98b303ad36(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e3c6ba6a15 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e3c6ba6a15(state, local_t2p_l3032_3e7ef5a2b5_0, local_t2p_l3033_914104506e_1, local_t2p_l3034_9f4bb6f805_2, local_t2p_l3035_32874fe6b3_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e3c6ba6a15"
    if not _by_value:
        local_t2p_l3032_3e7ef5a2b5_0 = local_t2p_l3032_3e7ef5a2b5_0._value if not local_t2p_l3032_3e7ef5a2b5_0._state else local_t2p_l3032_3e7ef5a2b5_0.get()
        local_t2p_l3033_914104506e_1 = local_t2p_l3033_914104506e_1._value if not local_t2p_l3033_914104506e_1._state else local_t2p_l3033_914104506e_1.get()
        local_t2p_l3035_32874fe6b3_3 = local_t2p_l3035_32874fe6b3_3._value if not local_t2p_l3035_32874fe6b3_3._state else local_t2p_l3035_32874fe6b3_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e3c6ba6a15, unit_4232b63ffcb1, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e3c6ba6a15:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_b as unit_4232b63ffcb1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e3c6ba6a15 = True
    try:
        value_5 = local_t2p_l3035_32874fe6b3_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l3032_3e7ef5a2b5_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l3033_914104506e_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l3035_32874fe6b3_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l3035_32874fe6b3_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_fc9b382ad1(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_46f42a51ad = False
def fn____npm_cache_packages_e149b34141797f1bdf_46f42a51ad(state, local_t2p_l3084_f685f97cf2_0, local_t2p_l3085_63f9d12ae0_1, local_t2p_l3086_892418af40_2, local_t2p_l3087_7b0a48139a_3, local_t2p_l3088_7b8e00f3dc_4, local_t2p_l3089_6c67b09c7d_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_46f42a51ad"
    if not _by_value:
        local_t2p_l3084_f685f97cf2_0 = local_t2p_l3084_f685f97cf2_0._value if not local_t2p_l3084_f685f97cf2_0._state else local_t2p_l3084_f685f97cf2_0.get()
        local_t2p_l3088_7b8e00f3dc_4 = local_t2p_l3088_7b8e00f3dc_4._value if not local_t2p_l3088_7b8e00f3dc_4._state else local_t2p_l3088_7b8e00f3dc_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_46f42a51ad, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_46f42a51ad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_46f42a51ad = True
    try:
        value_7 = local_t2p_l3088_7b8e00f3dc_4
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "issues", True)
        local_t2p_l3090_17efc0000e_8 = value_8
        value_10 = local_t2p_l3090_17efc0000e_8
        value_11 = "push"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l3091_0ba2c82943_13 = value_13
        value_15 = local_t2p_l3090_17efc0000e_8
        value_16 = local_t2p_l3091_0ba2c82943_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l3092_494ca6ec88_17 = value_17
        value_19 = local_t2p_l3092_494ca6ec88_17
        value_20 = local_t2p_l3090_17efc0000e_8
        value_21 = local_t2p_l3091_0ba2c82943_13
        value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l3093_cf4d473430_22 = value_22
        value_24 = local_t2p_l3093_cf4d473430_22
        value_25 = "never"
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
        value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_24, "expected", value_26, True)
        value_28 = local_t2p_l3093_cf4d473430_22
        value_29 = "invalid_type"
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
        value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_28, "code", value_30, True)
        value_32 = local_t2p_l3093_cf4d473430_22
        value_33 = local_t2p_l3088_7b8e00f3dc_4
        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_33, "value", True)
        value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_32, "input", value_34, True)
        value_36 = local_t2p_l3093_cf4d473430_22
        value_37 = local_t2p_l3084_f685f97cf2_0
        value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_36, "inst", value_37, True)
        value_39 = local_t2p_l3093_cf4d473430_22
        value_40 = value_39
        value_41 = _Cell(value_40)
        value_42 = _Vector([value_41], 1)
        local_t2p_l3094_66de9611a2_42 = _Cell(value_42)
        value_44 = local_t2p_l3094_66de9611a2_42
        value_45 = value_44
        value_46 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_45, True)
        value_47 = value_46
        value_48 = local_t2p_l3088_7b8e00f3dc_4
        return value_48
        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_49
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8af9aab6f7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8af9aab6f7(state, local_t2p_l3202_703f550d76_0, local_t2p_l3203_dc7cdf746b_1, local_t2p_l3204_6d3c2657b4_2, local_t2p_l3205_57510d8be1_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8af9aab6f7"
    if not _by_value:
        local_t2p_l3205_57510d8be1_3 = local_t2p_l3205_57510d8be1_3._value if not local_t2p_l3205_57510d8be1_3._state else local_t2p_l3205_57510d8be1_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8af9aab6f7, unit_3d0c4d3b503e, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8af9aab6f7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8af9aab6f7 = True
    try:
        value_5 = local_t2p_l3205_57510d8be1_3
        value_6 = 0.0
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_6,))
        value_8 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_5, value_7, True)
        return value_8
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_83bacb3cde(state, local_t2p_l3314_2cf82e7b8c_0, local_t2p_l3315_861362f56d_1, local_t2p_l3316_a145409be9_2, local_t2p_l3317_e2ce9b9b63_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_83bacb3cde"
    if not _by_value:
        local_t2p_l3314_2cf82e7b8c_0 = local_t2p_l3314_2cf82e7b8c_0._value if not local_t2p_l3314_2cf82e7b8c_0._state else local_t2p_l3314_2cf82e7b8c_0.get()
    _leaf_result = None
    value_5 = local_t2p_l3314_2cf82e7b8c_0
    _leaf_result = value_5
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_752e2aa630 = False
def fn____npm_cache_packages_e149b34141797f1bdf_752e2aa630(state, local_t2p_l3469_9b2211ab75_0, local_t2p_l3470_fcc3c1e2c8_1, local_t2p_l3471_cc85743ba9_2, local_t2p_l3472_a9e5dc2c64_3, local_t2p_l3473_7292f3eb38_4, local_t2p_l3474_a584154a04_5, local_t2p_l3475_2c9769854e_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_752e2aa630"
    if not _by_value:
        local_t2p_l3469_9b2211ab75_0 = local_t2p_l3469_9b2211ab75_0._value if not local_t2p_l3469_9b2211ab75_0._state else local_t2p_l3469_9b2211ab75_0.get()
        local_t2p_l3470_fcc3c1e2c8_1 = local_t2p_l3470_fcc3c1e2c8_1._value if not local_t2p_l3470_fcc3c1e2c8_1._state else local_t2p_l3470_fcc3c1e2c8_1.get()
        local_t2p_l3471_cc85743ba9_2 = local_t2p_l3471_cc85743ba9_2._value if not local_t2p_l3471_cc85743ba9_2._state else local_t2p_l3471_cc85743ba9_2.get()
        local_t2p_l3472_a9e5dc2c64_3 = local_t2p_l3472_a9e5dc2c64_3._value if not local_t2p_l3472_a9e5dc2c64_3._state else local_t2p_l3472_a9e5dc2c64_3.get()
        local_t2p_l3473_7292f3eb38_4 = local_t2p_l3473_7292f3eb38_4._value if not local_t2p_l3473_7292f3eb38_4._state else local_t2p_l3473_7292f3eb38_4.get()
        local_t2p_l3475_2c9769854e_6 = local_t2p_l3475_2c9769854e_6._value if not local_t2p_l3475_2c9769854e_6._state else local_t2p_l3475_2c9769854e_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_752e2aa630, unit_fb61c2c6814e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_752e2aa630:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_7 as unit_fb61c2c6814e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_752e2aa630 = True
    try:
        value_8 = local_t2p_l3469_9b2211ab75_0
        value_9 = local_t2p_l3470_fcc3c1e2c8_1
        value_10 = local_t2p_l3471_cc85743ba9_2
        value_11 = local_t2p_l3475_2c9769854e_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l3472_a9e5dc2c64_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l3473_7292f3eb38_4
        value_16 = _Cell(value_15)
        value_17 = unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_3e2e70f79e(state, value_8, value_9, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3ce7ae039c = False
def fn____npm_cache_packages_e149b34141797f1bdf_3ce7ae039c(state, local_t2p_l3869_0722a4e760_0, local_t2p_l3870_f0ca896722_1, local_t2p_l3871_512b1a6e06_2, local_t2p_l3872_e74b92c07b_3, local_t2p_l3873_eddbc3eac8_4, local_t2p_l3874_b49b831bde_5, local_t2p_l3875_7d3782a292_6, local_t2p_l3876_9e67303504_7, local_t2p_l3877_898598f1f3_8, local_t2p_l3878_0b55a940d4_9, local_t2p_l3879_8f0a91fd1c_10, local_t2p_l3880_8562d86ede_11, local_t2p_l3881_7c32a11c9d_12, local_t2p_l3882_dec969d01c_13, local_t2p_l3883_43b2620de2_14, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3ce7ae039c"
    if not _by_value:
        local_t2p_l3869_0722a4e760_0 = local_t2p_l3869_0722a4e760_0._value if not local_t2p_l3869_0722a4e760_0._state else local_t2p_l3869_0722a4e760_0.get()
        local_t2p_l3870_f0ca896722_1 = local_t2p_l3870_f0ca896722_1._value if not local_t2p_l3870_f0ca896722_1._state else local_t2p_l3870_f0ca896722_1.get()
        local_t2p_l3871_512b1a6e06_2 = local_t2p_l3871_512b1a6e06_2._value if not local_t2p_l3871_512b1a6e06_2._state else local_t2p_l3871_512b1a6e06_2.get()
        local_t2p_l3872_e74b92c07b_3 = local_t2p_l3872_e74b92c07b_3._value if not local_t2p_l3872_e74b92c07b_3._state else local_t2p_l3872_e74b92c07b_3.get()
        local_t2p_l3873_eddbc3eac8_4 = local_t2p_l3873_eddbc3eac8_4._value if not local_t2p_l3873_eddbc3eac8_4._state else local_t2p_l3873_eddbc3eac8_4.get()
        local_t2p_l3874_b49b831bde_5 = local_t2p_l3874_b49b831bde_5._value if not local_t2p_l3874_b49b831bde_5._state else local_t2p_l3874_b49b831bde_5.get()
        local_t2p_l3875_7d3782a292_6 = local_t2p_l3875_7d3782a292_6._value if not local_t2p_l3875_7d3782a292_6._state else local_t2p_l3875_7d3782a292_6.get()
        local_t2p_l3876_9e67303504_7 = local_t2p_l3876_9e67303504_7._value if not local_t2p_l3876_9e67303504_7._state else local_t2p_l3876_9e67303504_7.get()
        local_t2p_l3877_898598f1f3_8 = local_t2p_l3877_898598f1f3_8._value if not local_t2p_l3877_898598f1f3_8._state else local_t2p_l3877_898598f1f3_8.get()
        local_t2p_l3878_0b55a940d4_9 = local_t2p_l3878_0b55a940d4_9._value if not local_t2p_l3878_0b55a940d4_9._state else local_t2p_l3878_0b55a940d4_9.get()
        local_t2p_l3879_8f0a91fd1c_10 = local_t2p_l3879_8f0a91fd1c_10._value if not local_t2p_l3879_8f0a91fd1c_10._state else local_t2p_l3879_8f0a91fd1c_10.get()
        local_t2p_l3880_8562d86ede_11 = local_t2p_l3880_8562d86ede_11._value if not local_t2p_l3880_8562d86ede_11._state else local_t2p_l3880_8562d86ede_11.get()
        local_t2p_l3881_7c32a11c9d_12 = local_t2p_l3881_7c32a11c9d_12._value if not local_t2p_l3881_7c32a11c9d_12._state else local_t2p_l3881_7c32a11c9d_12.get()
        local_t2p_l3883_43b2620de2_14 = local_t2p_l3883_43b2620de2_14._value if not local_t2p_l3883_43b2620de2_14._state else local_t2p_l3883_43b2620de2_14.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ce7ae039c, unit_51fda80c043a, unit_ed7ded5195a6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ce7ae039c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_4 as unit_ed7ded5195a6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ce7ae039c = True
    try:
        value_16 = local_t2p_l3869_0722a4e760_0
        value_17 = local_t2p_l3870_f0ca896722_1
        value_18 = local_t2p_l3871_512b1a6e06_2
        value_19 = local_t2p_l3872_e74b92c07b_3
        value_20 = local_t2p_l3873_eddbc3eac8_4
        value_21 = local_t2p_l3874_b49b831bde_5
        value_22 = local_t2p_l3875_7d3782a292_6
        value_23 = local_t2p_l3876_9e67303504_7
        value_24 = local_t2p_l3877_898598f1f3_8
        value_25 = local_t2p_l3878_0b55a940d4_9
        value_26 = local_t2p_l3879_8f0a91fd1c_10
        value_27 = local_t2p_l3883_43b2620de2_14
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l3880_8562d86ede_11
        value_30 = _Cell(value_29)
        value_31 = local_t2p_l3881_7c32a11c9d_12
        value_32 = _Cell(value_31)
        value_33 = local_t2p_l3883_43b2620de2_14
        value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_33, 0.0, True)
        value_35 = _Cell(value_34)
        value_36 = local_t2p_l3883_43b2620de2_14
        value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_36, 1.0, True)
        value_38 = unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_a7e73f40b3(state, value_16, value_17, value_18, value_19, value_20, value_21, value_22, value_23, value_24, value_25, value_26, value_28, value_30, value_32, value_35, value_37, True)
        return value_38
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_89d5747e3c = False
def fn____npm_cache_packages_e149b34141797f1bdf_89d5747e3c(state, local_t2p_l3916_7db7851cf3_0, local_t2p_l3917_4b74573181_1, local_t2p_l3918_19034430cf_2, local_t2p_l3919_3be00460d1_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_89d5747e3c"
    if not _by_value:
        local_t2p_l3919_3be00460d1_3 = local_t2p_l3919_3be00460d1_3._value if not local_t2p_l3919_3be00460d1_3._state else local_t2p_l3919_3be00460d1_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_89d5747e3c, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_89d5747e3c:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_89d5747e3c = True
    try:
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_5, True)
        local_t2p_l3920_6a8fe6e781_6 = value_6
        value_8 = local_t2p_l3920_6a8fe6e781_6
        value_9 = "aborted"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l3921_6d73e42237_11 = value_11
        value_13 = local_t2p_l3920_6a8fe6e781_6
        value_14 = local_t2p_l3921_6d73e42237_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l3922_792b88b390_15 = value_15
        value_17 = local_t2p_l3922_792b88b390_15
        value_18 = local_t2p_l3920_6a8fe6e781_6
        value_19 = local_t2p_l3921_6d73e42237_11
        value_20 = local_t2p_l3919_3be00460d1_3
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l3923_2cd0086d05_22 = _Cell(value_22)
        value_24 = local_t2p_l3923_2cd0086d05_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_25, True)
        value_27 = value_26
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_27, True)
        value_29 = not (value_28)
        value_30 = value_29
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_30,))
        return value_31
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_19fae01045 = False
def fn____npm_cache_packages_e149b34141797f1bdf_19fae01045(state, local_t2p_l4171_68c8411e73_0, local_t2p_l4172_856d0072eb_1, local_t2p_l4173_52b6423e01_2, local_t2p_l4174_f3975c7735_3, local_t2p_l4175_535f7753a5_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_19fae01045"
    if not _by_value:
        local_t2p_l4174_f3975c7735_3 = local_t2p_l4174_f3975c7735_3._value if not local_t2p_l4174_f3975c7735_3._state else local_t2p_l4174_f3975c7735_3.get()
        local_t2p_l4175_535f7753a5_4 = local_t2p_l4175_535f7753a5_4._value if not local_t2p_l4175_535f7753a5_4._state else local_t2p_l4175_535f7753a5_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_19fae01045, unit_27fa1200fdb8, unit_31a6101285ef, unit_31bab27ef392, unit_3d0c4d3b503e, unit_3d8dc11f01f2, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_cf4162918c00, unit_d2a563a02b60, unit_d79bc5f7d0bd, unit_ed7ded5195a6, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_19fae01045:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_e as unit_31a6101285ef
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_d as unit_31bab27ef392
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_5 as unit_3d8dc11f01f2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_9 as unit_d2a563a02b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_4 as unit_ed7ded5195a6
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_19fae01045 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "first", False, True)
        local_t2p_l4176_2c010a75e2_6 = value_6
        value_8 = state.global____npm_cache_packages_e149b34141797f1bdf_89a613e8f2
        value_8 = value_8._value if not value_8._state else value_8.get()
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_8, "$ZodType", True)
        local_t2p_l4177_5b6026507c_9 = value_9
        value_11 = local_t2p_l4177_5b6026507c_9
        value_12 = "init"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l4178_84265dcc3b_14 = value_14
        value_16 = local_t2p_l4177_5b6026507c_9
        value_17 = local_t2p_l4178_84265dcc3b_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l4179_ded4bc8d5d_18 = value_18
        value_20 = local_t2p_l4179_ded4bc8d5d_18
        value_21 = local_t2p_l4177_5b6026507c_9
        value_22 = local_t2p_l4178_84265dcc3b_14
        value_23 = local_t2p_l4174_f3975c7735_3
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l4175_535f7753a5_4
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_24, value_26], 2)
        local_t2p_l4180_df8b8fd982_27 = _Cell(value_27)
        value_29 = local_t2p_l4180_df8b8fd982_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_30, True)
        value_32 = value_31
        value_33 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_33 = value_33._value if not value_33._state else value_33.get()
        value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_33, True)
        local_t2p_l4181_a0673abf6f_34 = value_34
        value_36 = local_t2p_l4181_a0673abf6f_34
        value_37 = "defineLazyInternal"
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
        value_39 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_36, value_38, True)
        local_t2p_l4182_87862a8851_39 = value_39
        value_41 = local_t2p_l4181_a0673abf6f_34
        value_42 = local_t2p_l4182_87862a8851_39
        value_43 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_41, value_42, True)
        local_t2p_l4183_916ea17806_43 = value_43
        value_45 = local_t2p_l4183_916ea17806_43
        value_46 = local_t2p_l4181_a0673abf6f_34
        value_47 = local_t2p_l4182_87862a8851_39
        value_48 = local_t2p_l4174_f3975c7735_3
        value_49 = _Cell(value_48)
        value_50 = "optin"
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
        value_52 = _Cell(value_51)
        def value_53():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_c27ac2dd32(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_53()
            return _Function(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_c27ac2dd32, invoke, clone, state._function_code(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_c27ac2dd32), (state, ))
        value_54 = value_53()
        value_55 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(zod) => zod.def.options.some((o) => o._zod.optin === \"defaulted\")\n        ? \"defaulted\"\n        : zod.def.options.some((o) => o._zod.optin !== undefined)\n            ? \"optional\"\n            : undefined", False, True, value_54, True)
        value_56 = _Cell(value_55)
        value_57 = _Vector([value_49, value_52, value_56], 3)
        local_t2p_l4184_63dc3320e4_57 = _Cell(value_57)
        value_59 = local_t2p_l4184_63dc3320e4_57
        value_60 = value_59
        value_61 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_45, value_46, value_47, value_60, True)
        value_62 = value_61
        value_63 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_63 = value_63._value if not value_63._state else value_63.get()
        value_64 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_63, True)
        local_t2p_l4185_80fcf13c7b_64 = value_64
        value_66 = local_t2p_l4185_80fcf13c7b_64
        value_67 = "defineLazyInternal"
        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
        value_69 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_66, value_68, True)
        local_t2p_l4186_0db3545368_69 = value_69
        value_71 = local_t2p_l4185_80fcf13c7b_64
        value_72 = local_t2p_l4186_0db3545368_69
        value_73 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_71, value_72, True)
        local_t2p_l4187_3975e7154c_73 = value_73
        value_75 = local_t2p_l4187_3975e7154c_73
        value_76 = local_t2p_l4185_80fcf13c7b_64
        value_77 = local_t2p_l4186_0db3545368_69
        value_78 = local_t2p_l4174_f3975c7735_3
        value_79 = _Cell(value_78)
        value_80 = "optout"
        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_80,))
        value_82 = _Cell(value_81)
        def value_83():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_835fd51e6b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_83()
            return _Function(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_835fd51e6b, invoke, clone, state._function_code(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_835fd51e6b), (state, ))
        value_84 = value_83()
        value_85 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(zod) => zod.def.options.some((o) => o._zod.optout === \"optional\") ? \"optional\" : undefined", False, True, value_84, True)
        value_86 = _Cell(value_85)
        value_87 = _Vector([value_79, value_82, value_86], 3)
        local_t2p_l4188_57a07224e6_87 = _Cell(value_87)
        value_89 = local_t2p_l4188_57a07224e6_87
        value_90 = value_89
        value_91 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_75, value_76, value_77, value_90, True)
        value_92 = value_91
        value_93 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_93 = value_93._value if not value_93._state else value_93.get()
        value_94 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_93, True)
        local_t2p_l4189_d29c797048_94 = value_94
        value_96 = local_t2p_l4189_d29c797048_94
        value_97 = "defineLazyInternal"
        value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_97,))
        value_99 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_96, value_98, True)
        local_t2p_l4190_c6f3de03d6_99 = value_99
        value_101 = local_t2p_l4189_d29c797048_94
        value_102 = local_t2p_l4190_c6f3de03d6_99
        value_103 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_101, value_102, True)
        local_t2p_l4191_8fe4024c4d_103 = value_103
        value_105 = local_t2p_l4191_8fe4024c4d_103
        value_106 = local_t2p_l4189_d29c797048_94
        value_107 = local_t2p_l4190_c6f3de03d6_99
        value_108 = local_t2p_l4174_f3975c7735_3
        value_109 = _Cell(value_108)
        value_110 = "values"
        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_110,))
        value_112 = _Cell(value_111)
        def value_113():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_9a7624d108(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_113()
            return _Function(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_9a7624d108, invoke, clone, state._function_code(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_9a7624d108), (state, ))
        value_114 = value_113()
        value_115 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(zod) => {\n        if (zod.def.options.every((o) => o._zod.values)) {\n            return new Set(zod.def.options.flatMap((option) => Array.from(option._zod.values)));\n        }\n        return undefined;\n    }", False, True, value_114, True)
        value_116 = _Cell(value_115)
        value_117 = _Vector([value_109, value_112, value_116], 3)
        local_t2p_l4192_b60664d868_117 = _Cell(value_117)
        value_119 = local_t2p_l4192_b60664d868_117
        value_120 = value_119
        value_121 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_105, value_106, value_107, value_120, True)
        value_122 = value_121
        value_123 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_123 = value_123._value if not value_123._state else value_123.get()
        value_124 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_123, True)
        local_t2p_l4193_3af312b69d_124 = value_124
        value_126 = local_t2p_l4193_3af312b69d_124
        value_127 = "defineLazyInternal"
        value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_127,))
        value_129 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_126, value_128, True)
        local_t2p_l4194_6e6c684be9_129 = value_129
        value_131 = local_t2p_l4193_3af312b69d_124
        value_132 = local_t2p_l4194_6e6c684be9_129
        value_133 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_131, value_132, True)
        local_t2p_l4195_26adb01b9e_133 = value_133
        value_135 = local_t2p_l4195_26adb01b9e_133
        value_136 = local_t2p_l4193_3af312b69d_124
        value_137 = local_t2p_l4194_6e6c684be9_129
        value_138 = local_t2p_l4174_f3975c7735_3
        value_139 = _Cell(value_138)
        value_140 = "pattern"
        value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_140,))
        value_142 = _Cell(value_141)
        def value_143():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_ed24e5f002(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_143()
            return _Function(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_ed24e5f002, invoke, clone, state._function_code(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_ed24e5f002), (state, ))
        value_144 = value_143()
        value_145 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(zod) => {\n        if (zod.def.options.every((o) => o._zod.pattern)) {\n            const patterns = zod.def.options.map((o) => o._zod.pattern);\n            return new RegExp(`^(${patterns.map((p) => util.cleanRegex(p.source)).join(\"|\")})$`);\n        }\n        return undefined;\n    }", False, True, value_144, True)
        value_146 = _Cell(value_145)
        value_147 = _Vector([value_139, value_142, value_146], 3)
        local_t2p_l4196_a86c80931f_147 = _Cell(value_147)
        value_149 = local_t2p_l4196_a86c80931f_147
        value_150 = value_149
        value_151 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_135, value_136, value_137, value_150, True)
        value_152 = value_151
        value_153 = local_t2p_l4176_2c010a75e2_6
        value_154 = local_t2p_l4175_535f7753a5_4
        value_155 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_154, "options", True)
        value_156 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_155, "length", True)
        value_157 = 1.0
        value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_157,))
        value_159 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_156, value_158, True)
        value_160 = value_159
        value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_160,))
        value_162 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_161, True)
        if value_162:
            value_164 = local_t2p_l4175_535f7753a5_4
            value_165 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_164, "options", True)
            value_166 = 0.0
            value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_166,))
            value_168 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_165, value_167, True)
            value_169 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_168, "_zod", True)
            value_170 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_169, "run", True)
            value_163 = value_170
        else:
            value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_163 = value_171
        value_172 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_153, value_163, True)
        value_173 = local_t2p_l4174_f3975c7735_3
        value_174 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_173, "_zod", True)
        local_t2p_l4197_5c10c27231_174 = value_174
        value_176 = "parse"
        value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_176,))
        local_t2p_l4198_1b4684e31d_177 = value_177
        value_179 = local_t2p_l4174_f3975c7735_3
        value_180 = _Cell(value_179)
        value_181 = local_t2p_l4175_535f7753a5_4
        value_182 = _Cell(value_181)
        value_183 = local_t2p_l4176_2c010a75e2_6
        value_184 = _Cell(value_183)
        def value_185(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_c3aea00cee(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_186 = capture0._value if not capture0._state else capture0.get()
                value_187 = _storage._copy_e18b50ad06c684(value_186, True)
                value_188 = _Cell(value_187)
                value_189 = capture1._value if not capture1._state else capture1.get()
                value_190 = _storage._copy_e18b50ad06c684(value_189, True)
                value_191 = _Cell(value_190)
                value_192 = capture2._value if not capture2._state else capture2.get()
                value_193 = _Cell(value_192)
                return value_185(value_188, value_191, value_193)
            return _Function(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_c3aea00cee, invoke, clone, state._function_code(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_c3aea00cee), (state, capture0, capture1, capture2,))
        value_194 = value_185(value_180, value_182, value_184)
        value_195 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(payload, ctx) => {\n        if (first) {\n            return first(payload, ctx);\n        }\n        let async = false;\n        const results = [];\n        for (const option of def.options) {\n            const result = option._zod.run({\n                value: payload.value,\n                issues: [],\n            }, ctx);\n            if (result instanceof Promise) {\n                results.push(result);\n                async = true;\n            }\n            else {\n                if (result.issues.length === 0)\n                    return result;\n                results.push(result);\n            }\n        }\n        if (!async)\n            return handleUnionResults(results, payload, inst, ctx);\n        return Promise.all(results).then((results) => {\n            return handleUnionResults(results, payload, inst, ctx);\n        });\n    }", False, True, value_194, True)
        local_t2p_l4199_b8f3c66a10_195 = value_195
        value_197 = local_t2p_l4197_5c10c27231_174
        value_198 = local_t2p_l4198_1b4684e31d_177
        value_199 = local_t2p_l4199_b8f3c66a10_195
        value_200 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_197, value_198, value_199, True, True)
        value_201 = local_t2p_l4199_b8f3c66a10_195
        value_202 = value_201
        value_203 = value_202
        value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_204
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e72cca3a0e = False
def fn____npm_cache_packages_e149b34141797f1bdf_e72cca3a0e(state, local_t2p_l4255_e3bc759354_0, local_t2p_l4256_29536ebe3d_1, local_t2p_l4257_da4c2f2c35_2, local_t2p_l4258_01d19f9eea_3, local_t2p_l4259_aa76fa41b1_4, local_t2p_l4260_1bc4f61d73_5, local_t2p_l4261_c92c6d500f_6, local_t2p_l4262_952a5bf17c_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e72cca3a0e"
    if not _by_value:
        local_t2p_l4255_e3bc759354_0 = local_t2p_l4255_e3bc759354_0._value if not local_t2p_l4255_e3bc759354_0._state else local_t2p_l4255_e3bc759354_0.get()
        local_t2p_l4256_29536ebe3d_1 = local_t2p_l4256_29536ebe3d_1._value if not local_t2p_l4256_29536ebe3d_1._state else local_t2p_l4256_29536ebe3d_1.get()
        local_t2p_l4257_da4c2f2c35_2 = local_t2p_l4257_da4c2f2c35_2._value if not local_t2p_l4257_da4c2f2c35_2._state else local_t2p_l4257_da4c2f2c35_2.get()
        local_t2p_l4261_c92c6d500f_6 = local_t2p_l4261_c92c6d500f_6._value if not local_t2p_l4261_c92c6d500f_6._state else local_t2p_l4261_c92c6d500f_6.get()
        local_t2p_l4262_952a5bf17c_7 = local_t2p_l4262_952a5bf17c_7._value if not local_t2p_l4262_952a5bf17c_7._state else local_t2p_l4262_952a5bf17c_7.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e72cca3a0e, unit_232313f05355, unit_31a6101285ef, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_ed7ded5195a6, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e72cca3a0e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_e as unit_31a6101285ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_4 as unit_ed7ded5195a6
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e72cca3a0e = True
    try:
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "async", True, True)
        local_t2p_l4263_fa0dcd3202_9 = value_9
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "results", False, True)
        local_t2p_l4264_ac292226d6_11 = value_11
        value_13 = local_t2p_l4257_da4c2f2c35_2
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13, True)
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
        if value_15:
            value_16 = local_t2p_l4257_da4c2f2c35_2
            value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16, True)
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_19 = local_t2p_l4261_c92c6d500f_6
            value_20 = _Cell(value_19)
            value_21 = local_t2p_l4262_952a5bf17c_7
            value_22 = _Cell(value_21)
            value_23 = _Vector([value_20, value_22], 2)
            local_t2p_l4265_e10c4480f4_23 = _Cell(value_23)
            value_25 = local_t2p_l4265_e10c4480f4_23
            value_26 = value_25
            value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_17, value_18, value_26, "first", True, True)
            raise _Return(value_27)
        else:
            pass
        value_28 = local_t2p_l4263_fa0dcd3202_9
        value_29 = False
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_29,))
        value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_28, value_30, True)
        value_32 = local_t2p_l4264_ac292226d6_11
        value_33 = _Vector([], 0)
        local_t2p_l4266_b7d53d7eaf_33 = _Cell(value_33)
        value_35 = local_t2p_l4266_b7d53d7eaf_33
        value_36 = value_35
        value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_36, True)
        value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_37, True)
        value_39 = local_t2p_l4256_29536ebe3d_1
        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, "options", True)
        value_41 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_40, True)
        local_t2p_l4267_f1042771cb_41 = value_41
        value_43 = local_t2p_l4267_f1042771cb_41
        value_44 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_43, 0.0, True)
        local_t2p_l4268_6a1e7d0e44_44 = value_44
        value_46 = None
        try:
            try:
                while True:
                    value_48 = local_t2p_l4268_6a1e7d0e44_44
                    value_49 = value_48 >= 0.0
                    value_50 = value_49
                    if not value_50:
                        break
                    try:
                        def value_51():
                            nonlocal local_t2p_l4255_e3bc759354_0, local_t2p_l4256_29536ebe3d_1, local_t2p_l4257_da4c2f2c35_2, local_t2p_l4261_c92c6d500f_6, local_t2p_l4262_952a5bf17c_7, local_t2p_l4268_6a1e7d0e44_44
                            value_52 = local_t2p_l4267_f1042771cb_41
                            value_53 = local_t2p_l4268_6a1e7d0e44_44
                            value_54 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_52, value_53, True)
                            local_t2p_l4269_8145876937_54 = value_54
                            value_56 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
                            local_t2p_l4270_0a9a859562_56 = value_56
                            value_58 = local_t2p_l4270_0a9a859562_56
                            value_59 = local_t2p_l4269_8145876937_54
                            value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_59, "_zod", True)
                            local_t2p_l4271_6545b11008_60 = value_60
                            value_62 = local_t2p_l4271_6545b11008_60
                            value_63 = "run"
                            value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
                            value_65 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_62, value_64, True)
                            local_t2p_l4272_dfcda0a17f_65 = value_65
                            value_67 = local_t2p_l4271_6545b11008_60
                            value_68 = local_t2p_l4272_dfcda0a17f_65
                            value_69 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_67, value_68, True)
                            local_t2p_l4273_33d9de1bca_69 = value_69
                            value_71 = local_t2p_l4273_33d9de1bca_69
                            value_72 = local_t2p_l4271_6545b11008_60
                            value_73 = local_t2p_l4272_dfcda0a17f_65
                            value_74 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                            local_t2p_l4274_301e01ba8d_74 = value_74
                            value_76 = local_t2p_l4274_301e01ba8d_74
                            value_77 = local_t2p_l4261_c92c6d500f_6
                            value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_77, "value", True)
                            value_79 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_76, "value", value_78, True)
                            value_80 = local_t2p_l4274_301e01ba8d_74
                            value_81 = _Vector([], 0)
                            local_t2p_l4275_4887de9b97_81 = _Cell(value_81)
                            value_83 = local_t2p_l4275_4887de9b97_81
                            value_84 = value_83
                            value_85 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_84, True)
                            value_86 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_80, "issues", value_85, True)
                            value_87 = local_t2p_l4274_301e01ba8d_74
                            value_88 = value_87
                            value_89 = _Cell(value_88)
                            value_90 = local_t2p_l4262_952a5bf17c_7
                            value_91 = _Cell(value_90)
                            value_92 = _Vector([value_89, value_91], 2)
                            local_t2p_l4276_2a9bba854d_92 = _Cell(value_92)
                            value_94 = local_t2p_l4276_2a9bba854d_92
                            value_95 = value_94
                            value_96 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_71, value_72, value_73, value_95, True)
                            value_97 = value_96
                            value_98 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_58, value_97, True)
                            value_99 = local_t2p_l4270_0a9a859562_56
                            value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_99, True)
                            value_101 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
                            value_102 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf(state, value_100, value_101, True)
                            value_103 = value_102
                            value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_103,))
                            value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_104, True)
                            if value_105:
                                value_106 = local_t2p_l4264_ac292226d6_11
                                value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_106, True)
                                local_t2p_l4277_f7740a64d2_107 = value_107
                                value_109 = local_t2p_l4277_f7740a64d2_107
                                value_110 = "push"
                                value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_110,))
                                value_112 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_109, value_111, True)
                                local_t2p_l4278_937884eb08_112 = value_112
                                value_114 = local_t2p_l4277_f7740a64d2_107
                                value_115 = local_t2p_l4278_937884eb08_112
                                value_116 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_114, value_115, True)
                                local_t2p_l4279_964c692a8f_116 = value_116
                                value_118 = local_t2p_l4279_964c692a8f_116
                                value_119 = local_t2p_l4277_f7740a64d2_107
                                value_120 = local_t2p_l4278_937884eb08_112
                                value_121 = local_t2p_l4270_0a9a859562_56
                                value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_121, True)
                                value_123 = _Cell(value_122)
                                value_124 = _Vector([value_123], 1)
                                local_t2p_l4280_f484d919b3_124 = _Cell(value_124)
                                value_126 = local_t2p_l4280_f484d919b3_124
                                value_127 = value_126
                                value_128 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_118, value_119, value_120, value_127, True)
                                value_129 = value_128
                                value_130 = True
                                value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_130,))
                                local_t2p_l4281_46d64b3d15_131 = value_131
                                value_133 = local_t2p_l4263_fa0dcd3202_9
                                value_134 = local_t2p_l4281_46d64b3d15_131
                                value_135 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_133, value_134, True)
                                value_136 = local_t2p_l4281_46d64b3d15_131
                                value_137 = value_136
                                value_138 = value_137
                            else:
                                value_139 = local_t2p_l4264_ac292226d6_11
                                value_140 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_139, True)
                                local_t2p_l4282_31a240acd7_140 = value_140
                                value_142 = local_t2p_l4282_31a240acd7_140
                                value_143 = "push"
                                value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_143,))
                                value_145 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_142, value_144, True)
                                local_t2p_l4283_c7fccaae41_145 = value_145
                                value_147 = local_t2p_l4282_31a240acd7_140
                                value_148 = local_t2p_l4283_c7fccaae41_145
                                value_149 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_147, value_148, True)
                                local_t2p_l4284_dab42161b0_149 = value_149
                                value_151 = local_t2p_l4284_dab42161b0_149
                                value_152 = local_t2p_l4282_31a240acd7_140
                                value_153 = local_t2p_l4283_c7fccaae41_145
                                value_154 = local_t2p_l4270_0a9a859562_56
                                value_155 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_154, True)
                                value_156 = _Cell(value_155)
                                value_157 = _Vector([value_156], 1)
                                local_t2p_l4285_a52ad4008d_157 = _Cell(value_157)
                                value_159 = local_t2p_l4285_a52ad4008d_157
                                value_160 = value_159
                                value_161 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_151, value_152, value_153, value_160, True)
                                value_162 = value_161
                        value_51()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_163():
                            nonlocal local_t2p_l4255_e3bc759354_0, local_t2p_l4256_29536ebe3d_1, local_t2p_l4257_da4c2f2c35_2, local_t2p_l4261_c92c6d500f_6, local_t2p_l4262_952a5bf17c_7, local_t2p_l4268_6a1e7d0e44_44
                            value_164 = local_t2p_l4267_f1042771cb_41
                            value_165 = local_t2p_l4268_6a1e7d0e44_44
                            value_166 = value_165 + 1.0
                            value_167 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_164, value_166, True)
                            local_t2p_l4268_6a1e7d0e44_44 = value_167
                        value_163()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_47:
                if value_47.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l4286_514436db6c_167 = _Cell(value_47.value)
                    value_169 = None
                    try:
                        try:
                            def value_171():
                                nonlocal local_t2p_l4255_e3bc759354_0, local_t2p_l4256_29536ebe3d_1, local_t2p_l4257_da4c2f2c35_2, local_t2p_l4261_c92c6d500f_6, local_t2p_l4262_952a5bf17c_7, local_t2p_l4268_6a1e7d0e44_44
                                value_172 = local_t2p_l4267_f1042771cb_41
                                value_173 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_172, True)
                            value_171()
                        except _Thrown as value_170:
                            if value_170.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l4287_78a9bb7e94_173 = _Cell(value_170.value)
                            else:
                                raise
                    except BaseException as value_170:
                        value_169 = value_170
                    if not isinstance(value_169, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_169):
                                pass
                        except BaseException as value_170:
                            value_169 = value_170
                    if value_169 is not None:
                        raise value_169
                    value_175 = local_t2p_l4286_514436db6c_167._value if not local_t2p_l4286_514436db6c_167._state else local_t2p_l4286_514436db6c_167.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_175, True)
                else:
                    raise
        except BaseException as value_47:
            value_46 = value_47
        if not isinstance(value_46, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_46):
                    value_176 = local_t2p_l4267_f1042771cb_41
                    value_177 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_176, True)
            except BaseException as value_47:
                value_46 = value_47
        if value_46 is not None:
            raise value_46
        value_178 = local_t2p_l4263_fa0dcd3202_9
        value_179 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_178, True)
        value_180 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_179, True)
        value_181 = not (value_180)
        value_182 = value_181
        value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_182,))
        value_184 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_183, True)
        if value_184:
            def value_185():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_04644518fb(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_185()
                return _Function(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_04644518fb, invoke, clone, state._function_code(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_04644518fb), (state, ))
            value_186 = value_185()
            value_187 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:49913", "handleExclusiveUnionResults", 4.0, "function handleExclusiveUnionResults(results, final, inst, ctx) {\n    const matches = [];\n    for (let i = 0; i < results.length; i++) {\n        if (results[i].issues.length === 0)\n            matches.push(i);\n    }\n    if (matches.length === 1) {\n        final.value = results[matches[0]].value;\n        return final;\n    }\n    if (matches.length === 0) {\n        // No matches - same as regular union\n        final.issues.push({\n            code: \"invalid_union\",\n            input: final.value,\n            inst,\n            errors: results.map((result) => result.issues.map((iss) => util.finalizeIssue(iss, ctx, core.config()))),\n        });\n    }\n    else {\n        // Multiple matches - exclusive union failure\n        final.issues.push({\n            code: \"invalid_union\",\n            input: final.value,\n            inst,\n            errors: [],\n            inclusive: false,\n            matches,\n        });\n    }\n    return final;\n}", True, True, value_186, True)
            value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_189 = local_t2p_l4264_ac292226d6_11
            value_190 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_189, True)
            value_191 = _Cell(value_190)
            value_192 = local_t2p_l4261_c92c6d500f_6
            value_193 = _Cell(value_192)
            value_194 = local_t2p_l4255_e3bc759354_0
            value_195 = _Cell(value_194)
            value_196 = local_t2p_l4262_952a5bf17c_7
            value_197 = _Cell(value_196)
            value_198 = _Vector([value_191, value_193, value_195, value_197], 4)
            local_t2p_l4288_bb71eeed3c_198 = _Cell(value_198)
            value_200 = local_t2p_l4288_bb71eeed3c_198
            value_201 = value_200
            value_202 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_187, value_188, value_201, "handleExclusiveUnionResults", True, True)
            raise _Return(value_202)
        else:
            pass
        value_203 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
        local_t2p_l4289_96c43f19d3_203 = value_203
        value_205 = local_t2p_l4289_96c43f19d3_203
        value_206 = "all"
        value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_206,))
        value_208 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_205, value_207, True)
        local_t2p_l4290_48f6d03f1f_208 = value_208
        value_210 = local_t2p_l4289_96c43f19d3_203
        value_211 = local_t2p_l4290_48f6d03f1f_208
        value_212 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_210, value_211, True)
        local_t2p_l4291_a93d966478_212 = value_212
        value_214 = local_t2p_l4291_a93d966478_212
        value_215 = local_t2p_l4289_96c43f19d3_203
        value_216 = local_t2p_l4290_48f6d03f1f_208
        value_217 = local_t2p_l4264_ac292226d6_11
        value_218 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_217, True)
        value_219 = _Cell(value_218)
        value_220 = _Vector([value_219], 1)
        local_t2p_l4292_f2f1684746_220 = _Cell(value_220)
        value_222 = local_t2p_l4292_f2f1684746_220
        value_223 = value_222
        value_224 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_214, value_215, value_216, value_223, True)
        value_225 = value_224
        local_t2p_l4293_e9a95daf35_225 = value_225
        value_227 = local_t2p_l4293_e9a95daf35_225
        value_228 = "then"
        value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_228,))
        value_230 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_227, value_229, True)
        local_t2p_l4294_6c49dd3e9d_230 = value_230
        value_232 = local_t2p_l4293_e9a95daf35_225
        value_233 = local_t2p_l4294_6c49dd3e9d_230
        value_234 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_232, value_233, True)
        local_t2p_l4295_72d754f6b5_234 = value_234
        value_236 = local_t2p_l4295_72d754f6b5_234
        value_237 = local_t2p_l4293_e9a95daf35_225
        value_238 = local_t2p_l4294_6c49dd3e9d_230
        value_239 = local_t2p_l4255_e3bc759354_0
        value_240 = _Cell(value_239)
        value_241 = local_t2p_l4261_c92c6d500f_6
        value_242 = _Cell(value_241)
        value_243 = local_t2p_l4262_952a5bf17c_7
        value_244 = _Cell(value_243)
        def value_245(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_5437a3a5fe(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_246 = capture0._value if not capture0._state else capture0.get()
                value_247 = _storage._copy_e18b50ad06c684(value_246, True)
                value_248 = _Cell(value_247)
                value_249 = capture1._value if not capture1._state else capture1.get()
                value_250 = _storage._copy_e18b50ad06c684(value_249, True)
                value_251 = _Cell(value_250)
                value_252 = capture2._value if not capture2._state else capture2.get()
                value_253 = _storage._copy_e18b50ad06c684(value_252, True)
                value_254 = _Cell(value_253)
                return value_245(value_248, value_251, value_254)
            return _Function(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_5437a3a5fe, invoke, clone, state._function_code(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_5437a3a5fe), (state, capture0, capture1, capture2,))
        value_255 = value_245(value_240, value_242, value_244)
        value_256 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(results) => {\n            return handleExclusiveUnionResults(results, payload, inst, ctx);\n        }", False, True, value_255, True)
        value_257 = _Cell(value_256)
        value_258 = _Vector([value_257], 1)
        local_t2p_l4296_4536c748fc_258 = _Cell(value_258)
        value_260 = local_t2p_l4296_4536c748fc_258
        value_261 = value_260
        value_262 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_236, value_237, value_238, value_261, True)
        value_263 = value_262
        raise _Return(value_263)
        value_264 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_264)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5ba395d565 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5ba395d565(state, local_t2p_l4401_57c725273b_0, local_t2p_l4402_077efa9bba_1, local_t2p_l4403_74a76124b8_2, local_t2p_l4404_ab29c744fa_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5ba395d565"
    if not _by_value:
        local_t2p_l4401_57c725273b_0 = local_t2p_l4401_57c725273b_0._value if not local_t2p_l4401_57c725273b_0._state else local_t2p_l4401_57c725273b_0.get()
        local_t2p_l4402_077efa9bba_1 = local_t2p_l4402_077efa9bba_1._value if not local_t2p_l4402_077efa9bba_1._state else local_t2p_l4402_077efa9bba_1.get()
        local_t2p_l4404_ab29c744fa_3 = local_t2p_l4404_ab29c744fa_3._value if not local_t2p_l4404_ab29c744fa_3._state else local_t2p_l4404_ab29c744fa_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5ba395d565, unit_51fda80c043a, unit_fb61c2c6814e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5ba395d565:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_7 as unit_fb61c2c6814e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5ba395d565 = True
    try:
        value_5 = local_t2p_l4404_ab29c744fa_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l4401_57c725273b_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l4402_077efa9bba_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l4404_ab29c744fa_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_0a4368b446(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b168e90c75 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b168e90c75(state, local_t2p_l4437_65bde3bdfe_0, local_t2p_l4438_338a094948_1, local_t2p_l4439_185b0a5e71_2, local_t2p_l4440_a7a454cab8_3, local_t2p_l4441_5b963ab194_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b168e90c75"
    if not _by_value:
        local_t2p_l4437_65bde3bdfe_0 = local_t2p_l4437_65bde3bdfe_0._value if not local_t2p_l4437_65bde3bdfe_0._state else local_t2p_l4437_65bde3bdfe_0.get()
        local_t2p_l4441_5b963ab194_4 = local_t2p_l4441_5b963ab194_4._value if not local_t2p_l4441_5b963ab194_4._state else local_t2p_l4441_5b963ab194_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b168e90c75, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b168e90c75:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b168e90c75 = True
    try:
        value_6 = local_t2p_l4437_65bde3bdfe_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "value", True)
        local_t2p_l4442_47b25af060_8 = value_8
        value_10 = local_t2p_l4442_47b25af060_8
        value_11 = "get"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l4443_34c0fa8164_13 = value_13
        value_15 = local_t2p_l4442_47b25af060_8
        value_16 = local_t2p_l4443_34c0fa8164_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l4444_06de83821a_17 = value_17
        value_19 = local_t2p_l4444_06de83821a_17
        value_20 = local_t2p_l4442_47b25af060_8
        value_21 = local_t2p_l4443_34c0fa8164_13
        value_22 = local_t2p_l4441_5b963ab194_4
        value_23 = _Cell(value_22)
        value_24 = _Vector([value_23], 1)
        local_t2p_l4445_7c1a290d47_24 = _Cell(value_24)
        value_26 = local_t2p_l4445_7c1a290d47_24
        value_27 = value_26
        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_27, True)
        value_29 = value_28
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_29, value_30, True)
        value_32 = not (value_31)
        value_33 = value_32
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_33,))
        return value_34
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_45579643b1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_45579643b1(state, local_t2p_l4512_8901e9e97c_0, local_t2p_l4513_a5a22d5d4c_1, local_t2p_l4514_187b46dc8e_2, local_t2p_l4515_1f396b7a81_3, local_t2p_l4516_251b3b81f4_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_45579643b1"
    if not _by_value:
        local_t2p_l4515_1f396b7a81_3 = local_t2p_l4515_1f396b7a81_3._value if not local_t2p_l4515_1f396b7a81_3._state else local_t2p_l4515_1f396b7a81_3.get()
        local_t2p_l4516_251b3b81f4_4 = local_t2p_l4516_251b3b81f4_4._value if not local_t2p_l4516_251b3b81f4_4._state else local_t2p_l4516_251b3b81f4_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_45579643b1, unit_15117e683c2d, unit_2128f912f635, unit_27fa1200fdb8, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_cf4162918c00, unit_d2a563a02b60, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_45579643b1:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_0 as unit_15117e683c2d
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_c as unit_2128f912f635
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_9 as unit_d2a563a02b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_45579643b1 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_super", False, True)
        local_t2p_l4517_45ab38a1bf_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "disc", False, True)
        local_t2p_l4518_62c946d6df_8 = value_8
        value_10 = local_t2p_l4516_251b3b81f4_4
        local_t2p_l4519_5a986f3b5e_10 = value_10
        value_12 = "inclusive"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        local_t2p_l4520_7aa8b0a0b9_13 = value_13
        value_15 = False
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
        local_t2p_l4521_65b85de87a_16 = value_16
        value_18 = local_t2p_l4519_5a986f3b5e_10
        value_19 = local_t2p_l4520_7aa8b0a0b9_13
        value_20 = local_t2p_l4521_65b85de87a_16
        value_21 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_18, value_19, value_20, True, True)
        value_22 = local_t2p_l4521_65b85de87a_16
        value_23 = value_22
        value_24 = value_23
        value_25 = state.global____npm_cache_packages_e149b34141797f1bdf_99733d6015
        value_25 = value_25._value if not value_25._state else value_25.get()
        value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_25, "$ZodUnion", True)
        local_t2p_l4522_38adb4a76a_26 = value_26
        value_28 = local_t2p_l4522_38adb4a76a_26
        value_29 = "init"
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
        value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_28, value_30, True)
        local_t2p_l4523_58a5d498cf_31 = value_31
        value_33 = local_t2p_l4522_38adb4a76a_26
        value_34 = local_t2p_l4523_58a5d498cf_31
        value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_33, value_34, True)
        local_t2p_l4524_47be673dc3_35 = value_35
        value_37 = local_t2p_l4524_47be673dc3_35
        value_38 = local_t2p_l4522_38adb4a76a_26
        value_39 = local_t2p_l4523_58a5d498cf_31
        value_40 = local_t2p_l4515_1f396b7a81_3
        value_41 = _Cell(value_40)
        value_42 = local_t2p_l4516_251b3b81f4_4
        value_43 = _Cell(value_42)
        value_44 = _Vector([value_41, value_43], 2)
        local_t2p_l4525_1d068e4d55_44 = _Cell(value_44)
        value_46 = local_t2p_l4525_1d068e4d55_44
        value_47 = value_46
        value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_37, value_38, value_39, value_47, True)
        value_49 = value_48
        value_50 = local_t2p_l4517_45ab38a1bf_6
        value_51 = local_t2p_l4515_1f396b7a81_3
        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_51, "_zod", True)
        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_52, "parse", True)
        value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_50, value_53, True)
        value_55 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_55 = value_55._value if not value_55._state else value_55.get()
        value_56 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_55, True)
        local_t2p_l4526_0baa56d533_56 = value_56
        value_58 = local_t2p_l4526_0baa56d533_56
        value_59 = "defineLazyInternal"
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
        value_61 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_58, value_60, True)
        local_t2p_l4527_e616fceab3_61 = value_61
        value_63 = local_t2p_l4526_0baa56d533_56
        value_64 = local_t2p_l4527_e616fceab3_61
        value_65 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_63, value_64, True)
        local_t2p_l4528_44b22341f4_65 = value_65
        value_67 = local_t2p_l4528_44b22341f4_65
        value_68 = local_t2p_l4526_0baa56d533_56
        value_69 = local_t2p_l4527_e616fceab3_61
        value_70 = local_t2p_l4515_1f396b7a81_3
        value_71 = _Cell(value_70)
        value_72 = "propValues"
        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
        value_74 = _Cell(value_73)
        def value_75():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_5ba395d565(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_75()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_5ba395d565, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_5ba395d565), (state, ))
        value_76 = value_75()
        value_77 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(zod) => {\n        const propValues = {};\n        let undefinedCount = 0;\n        for (const option of zod.def.options) {\n            const pv = option._zod.propValues;\n            if (!pv || Object.keys(pv).length === 0)\n                throw new Error(`Invalid discriminated union option at index \"${zod.def.options.indexOf(option)}\"`);\n            if (pv[zod.def.discriminator]?.has(undefined))\n                undefinedCount++;\n            for (const [k, v] of Object.entries(pv)) {\n                if (!Object.prototype.hasOwnProperty.call(propValues, k)) {\n                    util.assignProp(propValues, k, new Set());\n                }\n                for (const val of v) {\n                    propValues[k].add(val);\n                }\n            }\n        }\n        if (!zod.def.unionFallback && undefinedCount > 1)\n            propValues[zod.def.discriminator]?.delete(undefined);\n        return propValues;\n    }", False, True, value_76, True)
        value_78 = _Cell(value_77)
        value_79 = _Vector([value_71, value_74, value_78], 3)
        local_t2p_l4529_3eae8945df_79 = _Cell(value_79)
        value_81 = local_t2p_l4529_3eae8945df_79
        value_82 = value_81
        value_83 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_67, value_68, value_69, value_82, True)
        value_84 = value_83
        value_85 = local_t2p_l4516_251b3b81f4_4
        value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_85, "options", True)
        local_t2p_l4530_f1d904f8d7_86 = value_86
        value_88 = local_t2p_l4530_f1d904f8d7_86
        value_89 = "forEach"
        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
        value_91 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_88, value_90, True)
        local_t2p_l4531_c1134cdb40_91 = value_91
        value_93 = local_t2p_l4530_f1d904f8d7_86
        value_94 = local_t2p_l4531_c1134cdb40_91
        value_95 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_93, value_94, True)
        local_t2p_l4532_5180f175c9_95 = value_95
        value_97 = local_t2p_l4532_5180f175c9_95
        value_98 = local_t2p_l4530_f1d904f8d7_86
        value_99 = local_t2p_l4531_c1134cdb40_91
        value_100 = local_t2p_l4516_251b3b81f4_4
        value_101 = _Cell(value_100)
        def value_102(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_4dc8fc69ef(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_103 = capture0._value if not capture0._state else capture0.get()
                value_104 = _storage._copy_e18b50ad06c684(value_103, True)
                value_105 = _Cell(value_104)
                return value_102(value_105)
            return _Function(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_4dc8fc69ef, invoke, clone, state._function_code(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_4dc8fc69ef), (state, capture0,))
        value_106 = value_102(value_101)
        value_107 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(option, i) => {\n        const propShape = util.rawShape(option._zod.def);\n        if (propShape && !Object.prototype.hasOwnProperty.call(propShape, def.discriminator)) {\n            throw new Error(`Invalid discriminated union option at index \"${i}\"`);\n        }\n    }", False, True, value_106, True)
        value_108 = _Cell(value_107)
        value_109 = _Vector([value_108], 1)
        local_t2p_l4533_9330ac4565_109 = _Cell(value_109)
        value_111 = local_t2p_l4533_9330ac4565_109
        value_112 = value_111
        value_113 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_97, value_98, value_99, value_112, True)
        value_114 = value_113
        value_115 = local_t2p_l4518_62c946d6df_8
        value_116 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_116 = value_116._value if not value_116._state else value_116.get()
        value_117 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_116, True)
        local_t2p_l4534_8d6302beda_117 = value_117
        value_119 = local_t2p_l4534_8d6302beda_117
        value_120 = "cached"
        value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_120,))
        value_122 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_119, value_121, True)
        local_t2p_l4535_51b220a02d_122 = value_122
        value_124 = local_t2p_l4534_8d6302beda_117
        value_125 = local_t2p_l4535_51b220a02d_122
        value_126 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_124, value_125, True)
        local_t2p_l4536_4307c96c5c_126 = value_126
        value_128 = local_t2p_l4536_4307c96c5c_126
        value_129 = local_t2p_l4534_8d6302beda_117
        value_130 = local_t2p_l4535_51b220a02d_122
        value_131 = local_t2p_l4516_251b3b81f4_4
        value_132 = _Cell(value_131)
        def value_133(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_f96c579fe3(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_134 = capture0._value if not capture0._state else capture0.get()
                value_135 = _storage._copy_e18b50ad06c684(value_134, True)
                value_136 = _Cell(value_135)
                return value_133(value_136)
            return _Function(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_f96c579fe3, invoke, clone, state._function_code(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_f96c579fe3), (state, capture0,))
        value_137 = value_133(value_132)
        value_138 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "() => discriminatorMap(def)", False, True, value_137, True)
        value_139 = _Cell(value_138)
        value_140 = _Vector([value_139], 1)
        local_t2p_l4537_0c399c9e35_140 = _Cell(value_140)
        value_142 = local_t2p_l4537_0c399c9e35_140
        value_143 = value_142
        value_144 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_128, value_129, value_130, value_143, True)
        value_145 = value_144
        value_146 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_115, value_145, True)
        value_147 = local_t2p_l4515_1f396b7a81_3
        value_148 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_147, "_zod", True)
        local_t2p_l4538_60415644c0_148 = value_148
        value_150 = "parse"
        value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_150,))
        local_t2p_l4539_0c4fd4752c_151 = value_151
        value_153 = local_t2p_l4515_1f396b7a81_3
        value_154 = _Cell(value_153)
        value_155 = local_t2p_l4516_251b3b81f4_4
        value_156 = _Cell(value_155)
        value_157 = local_t2p_l4517_45ab38a1bf_6
        value_158 = _Cell(value_157)
        value_159 = local_t2p_l4518_62c946d6df_8
        value_160 = _Cell(value_159)
        def value_161(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_2a505fe72c(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_162 = capture0._value if not capture0._state else capture0.get()
                value_163 = _storage._copy_e18b50ad06c684(value_162, True)
                value_164 = _Cell(value_163)
                value_165 = capture1._value if not capture1._state else capture1.get()
                value_166 = _storage._copy_e18b50ad06c684(value_165, True)
                value_167 = _Cell(value_166)
                value_168 = capture2._value if not capture2._state else capture2.get()
                value_169 = _Cell(value_168)
                value_170 = capture3._value if not capture3._state else capture3.get()
                value_171 = _Cell(value_170)
                return value_161(value_164, value_167, value_169, value_171)
            return _Function(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_2a505fe72c, invoke, clone, state._function_code(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_2a505fe72c), (state, capture0, capture1, capture2, capture3,))
        value_172 = value_161(value_154, value_156, value_158, value_160)
        value_173 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(payload, ctx) => {\n        const input = payload.value;\n        if (!util.isObject(input)) {\n            payload.issues.push({\n                code: \"invalid_type\",\n                expected: \"object\",\n                input,\n                inst,\n            });\n            return payload;\n        }\n        const value = input?.[def.discriminator];\n        const opt = disc.value.get(value);\n        // forward metadata cannot choose an encoder for an absent tag\n        if (opt && (value !== undefined || ctx.direction !== \"backward\")) {\n            return opt._zod.run(payload, ctx);\n        }\n        // Fall back to union matching when the fast discriminator path fails:\n        // - explicitly enabled via unionFallback, or\n        // - during backward direction (encode), since codec-based discriminators have different values in forward vs backward directions\n        if (def.unionFallback || ctx.direction === \"backward\") {\n            return _super(payload, ctx);\n        }\n        // no matching discriminator\n        payload.issues.push({\n            code: \"invalid_union\",\n            errors: [],\n            note: \"No matching discriminator\",\n            discriminator: def.discriminator,\n            options: Array.from(disc.value.keys()).filter((value) => disc.value.get(value) !== null),\n            input,\n            path: [def.discriminator],\n            inst,\n        });\n        return payload;\n    }", False, True, value_172, True)
        local_t2p_l4540_e4469d3fb5_173 = value_173
        value_175 = local_t2p_l4538_60415644c0_148
        value_176 = local_t2p_l4539_0c4fd4752c_151
        value_177 = local_t2p_l4540_e4469d3fb5_173
        value_178 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_175, value_176, value_177, True, True)
        value_179 = local_t2p_l4540_e4469d3fb5_173
        value_180 = value_179
        value_181 = value_180
        value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_182
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_df553d24cb = False
def fn____npm_cache_packages_e149b34141797f1bdf_df553d24cb(state, local_t2p_l4737_4a0174d965_0, local_t2p_l4738_14baf4bf8f_1, local_t2p_l4739_af941952d0_2, local_t2p_l4740_3d84062337_3, local_t2p_l4741_d1f910d251_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_df553d24cb"
    if not _by_value:
        local_t2p_l4737_4a0174d965_0 = local_t2p_l4737_4a0174d965_0._value if not local_t2p_l4737_4a0174d965_0._state else local_t2p_l4737_4a0174d965_0.get()
        local_t2p_l4738_14baf4bf8f_1 = local_t2p_l4738_14baf4bf8f_1._value if not local_t2p_l4738_14baf4bf8f_1._state else local_t2p_l4738_14baf4bf8f_1.get()
        local_t2p_l4739_af941952d0_2 = local_t2p_l4739_af941952d0_2._value if not local_t2p_l4739_af941952d0_2._state else local_t2p_l4739_af941952d0_2.get()
        local_t2p_l4741_d1f910d251_4 = local_t2p_l4741_d1f910d251_4._value if not local_t2p_l4741_d1f910d251_4._state else local_t2p_l4741_d1f910d251_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_df553d24cb, unit_51fda80c043a, unit_b2f09dbb9d56
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_df553d24cb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_8 as unit_b2f09dbb9d56
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_df553d24cb = True
    try:
        value_6 = local_t2p_l4737_4a0174d965_0
        value_7 = local_t2p_l4741_d1f910d251_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l4738_14baf4bf8f_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l4739_af941952d0_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l4741_d1f910d251_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_0e40b691b7(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9b0c61ea75 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9b0c61ea75(state, local_t2p_l4930_2d3e7b4f5b_0, local_t2p_l4931_9f3a8d1eba_1, local_t2p_l4932_c7795d406e_2, local_t2p_l4933_c0887b1807_3, local_t2p_l4934_b0ef8b0e14_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9b0c61ea75"
    if not _by_value:
        local_t2p_l4933_c0887b1807_3 = local_t2p_l4933_c0887b1807_3._value if not local_t2p_l4933_c0887b1807_3._state else local_t2p_l4933_c0887b1807_3.get()
        local_t2p_l4934_b0ef8b0e14_4 = local_t2p_l4934_b0ef8b0e14_4._value if not local_t2p_l4934_b0ef8b0e14_4._state else local_t2p_l4934_b0ef8b0e14_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b0c61ea75, unit_05c5b9600a1d, unit_31a6101285ef, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b0c61ea75:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_e as unit_31a6101285ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b0c61ea75 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "items", False, True)
        local_t2p_l4935_12912bcad8_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "memo", False, True)
        local_t2p_l4936_958a568ca7_8 = value_8
        value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_89a613e8f2
        value_10 = value_10._value if not value_10._state else value_10.get()
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_10, "$ZodType", True)
        local_t2p_l4937_4acfc0083f_11 = value_11
        value_13 = local_t2p_l4937_4acfc0083f_11
        value_14 = "init"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_13, value_15, True)
        local_t2p_l4938_5862412e80_16 = value_16
        value_18 = local_t2p_l4937_4acfc0083f_11
        value_19 = local_t2p_l4938_5862412e80_16
        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_18, value_19, True)
        local_t2p_l4939_77e7104d5c_20 = value_20
        value_22 = local_t2p_l4939_77e7104d5c_20
        value_23 = local_t2p_l4937_4acfc0083f_11
        value_24 = local_t2p_l4938_5862412e80_16
        value_25 = local_t2p_l4933_c0887b1807_3
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l4934_b0ef8b0e14_4
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_26, value_28], 2)
        local_t2p_l4940_213d253ea4_29 = _Cell(value_29)
        value_31 = local_t2p_l4940_213d253ea4_29
        value_32 = value_31
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_22, value_23, value_24, value_32, True)
        value_34 = value_33
        value_35 = local_t2p_l4935_12912bcad8_6
        value_36 = local_t2p_l4934_b0ef8b0e14_4
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "items", True)
        value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_35, value_37, True)
        value_39 = local_t2p_l4936_958a568ca7_8
        value_40 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_40 = value_40._value if not value_40._state else value_40.get()
        value_41 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_40, True)
        value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_41, "globalConfig", True)
        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, "memoizer", True)
        value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_39, value_43, True)
        value_45 = local_t2p_l4936_958a568ca7_8
        value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_45, True)
        local_t2p_l4941_a524ad737c_46 = value_46
        value_48 = local_t2p_l4941_a524ad737c_46
        value_49 = value_48.tag
        value_50 = value_49 == 0
        value_51 = value_50
        if not value_50:
            value_52 = local_t2p_l4941_a524ad737c_46
            value_53 = value_52.tag
            value_54 = value_53 == 1
            value_51 = value_54
        if value_51:
            value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_55 = value_56
        else:
            value_57 = local_t2p_l4941_a524ad737c_46
            local_t2p_l4942_9ea2520437_57 = value_57
            value_59 = local_t2p_l4942_9ea2520437_57
            value_60 = "attach"
            value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
            value_62 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_59, value_61, True)
            local_t2p_l4943_e052286dad_62 = value_62
            value_64 = local_t2p_l4942_9ea2520437_57
            value_65 = local_t2p_l4943_e052286dad_62
            value_66 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_64, value_65, True)
            local_t2p_l4944_478401b9e7_66 = value_66
            value_68 = local_t2p_l4944_478401b9e7_66
            value_69 = local_t2p_l4942_9ea2520437_57
            value_70 = local_t2p_l4943_e052286dad_62
            value_71 = local_t2p_l4933_c0887b1807_3
            value_72 = _Cell(value_71)
            value_73 = _Vector([value_72], 1)
            local_t2p_l4945_a45c739e0a_73 = _Cell(value_73)
            value_75 = local_t2p_l4945_a45c739e0a_73
            value_76 = value_75
            value_77 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_68, value_69, value_70, value_76, True)
            value_78 = value_77
            value_55 = value_78
        value_79 = value_55
        value_80 = local_t2p_l4933_c0887b1807_3
        value_81 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_80, "_zod", True)
        local_t2p_l4946_40b3c75e6b_81 = value_81
        value_83 = "parse"
        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
        local_t2p_l4947_44ae5958dd_84 = value_84
        value_86 = local_t2p_l4933_c0887b1807_3
        value_87 = _Cell(value_86)
        value_88 = local_t2p_l4934_b0ef8b0e14_4
        value_89 = _Cell(value_88)
        value_90 = local_t2p_l4935_12912bcad8_6
        value_91 = _Cell(value_90)
        value_92 = local_t2p_l4936_958a568ca7_8
        value_93 = _Cell(value_92)
        def value_94(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_d35f4e08fd(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_95 = capture0._value if not capture0._state else capture0.get()
                value_96 = _storage._copy_e18b50ad06c684(value_95, True)
                value_97 = _Cell(value_96)
                value_98 = capture1._value if not capture1._state else capture1.get()
                value_99 = _storage._copy_e18b50ad06c684(value_98, True)
                value_100 = _Cell(value_99)
                value_101 = capture2._value if not capture2._state else capture2.get()
                value_102 = _Cell(value_101)
                value_103 = capture3._value if not capture3._state else capture3.get()
                value_104 = _Cell(value_103)
                return value_94(value_97, value_100, value_102, value_104)
            return _Function(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_d35f4e08fd, invoke, clone, state._function_code(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_d35f4e08fd), (state, capture0, capture1, capture2, capture3,))
        value_105 = value_94(value_87, value_89, value_91, value_93)
        value_106 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(payload, ctx) => {\n        const input = payload.value;\n        if (!Array.isArray(input)) {\n            payload.issues.push({\n                input,\n                inst,\n                expected: \"tuple\",\n                code: \"invalid_type\",\n            });\n            return payload;\n        }\n        payload.value = memo ? memo.alloc(inst, payload, [], ctx) : [];\n        const proms = [];\n        const optinStart = getTupleOptStart(items, \"optin\");\n        const optoutStart = getTupleOptStart(items, \"optout\");\n        if (!def.rest) {\n            if (input.length < optinStart) {\n                payload.issues.push({\n                    code: \"too_small\",\n                    minimum: optinStart,\n                    inclusive: true,\n                    input,\n                    inst,\n                    origin: \"array\",\n                });\n                return payload;\n            }\n            if (input.length > items.length) {\n                payload.issues.push({\n                    code: \"too_big\",\n                    maximum: items.length,\n                    inclusive: true,\n                    input,\n                    inst,\n                    origin: \"array\",\n                });\n            }\n        }\n        // Run every item in parallel, collecting results into an indexed array. The post-processing in `handleTupleResults` walks them in order so it can decide whether an absent optional-output error can truncate the tail or must be reported to preserve required output.\n        const itemResults = new Array(items.length);\n        // only tracked when there is a rest loop to skip\n        const abortEarly = def.rest ? ctx?.abortEarly : undefined;\n        let itemAborted = false;\n        for (let i = 0; i < items.length; i++) {\n            const r = items[i]._zod.run({ value: input[i], issues: [] }, ctx);\n            if (r instanceof Promise) {\n                proms.push(r.then((rr) => {\n                    itemResults[i] = rr;\n                }));\n            }\n            else {\n                itemResults[i] = r;\n                if (abortEarly && !itemAborted && r.issues.length)\n                    itemAborted = util.aborted(r);\n            }\n        }\n        // sound because rest is non-empty exactly when every fixed index is present, the one case handleTupleResults cannot discard an item's issues\n        if (def.rest && !itemAborted) {\n            let i = items.length - 1;\n            const rest = input.slice(items.length);\n            let seen = payload.issues.length;\n            for (const el of rest) {\n                if (abortEarly && payload.issues.length !== seen) {\n                    if (util.aborted(payload, seen))\n                        break;\n                    seen = payload.issues.length;\n                }\n                i++;\n                const result = def.rest._zod.run({ value: el, issues: [] }, ctx);\n                if (result instanceof Promise) {\n                    proms.push(result.then((r) => handleTupleResult(r, payload, i)));\n                }\n                else {\n                    handleTupleResult(result, payload, i);\n                }\n            }\n        }\n        if (proms.length) {\n            return Promise.all(proms).then(() => handleTupleResults(itemResults, payload, items, input, optoutStart));\n        }\n        return handleTupleResults(itemResults, payload, items, input, optoutStart);\n    }", False, True, value_105, True)
        local_t2p_l4948_13d1a2a316_106 = value_106
        value_108 = local_t2p_l4946_40b3c75e6b_81
        value_109 = local_t2p_l4947_44ae5958dd_84
        value_110 = local_t2p_l4948_13d1a2a316_106
        value_111 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_108, value_109, value_110, True, True)
        value_112 = local_t2p_l4948_13d1a2a316_106
        value_113 = value_112
        value_114 = value_113
        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_115
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_513d508f60 = False
def fn____npm_cache_packages_e149b34141797f1bdf_513d508f60(state, local_t2p_l5828_f2a03b68b7_0, local_t2p_l5829_e3c910705c_1, local_t2p_l5830_ee36f742b8_2, local_t2p_l5831_f3e7e7b334_3, local_t2p_l5832_782c15dc97_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_513d508f60"
    if not _by_value:
        local_t2p_l5831_f3e7e7b334_3 = local_t2p_l5831_f3e7e7b334_3._value if not local_t2p_l5831_f3e7e7b334_3._state else local_t2p_l5831_f3e7e7b334_3.get()
        local_t2p_l5832_782c15dc97_4 = local_t2p_l5832_782c15dc97_4._value if not local_t2p_l5832_782c15dc97_4._state else local_t2p_l5832_782c15dc97_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_513d508f60, unit_15117e683c2d, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_513d508f60:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_0 as unit_15117e683c2d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_513d508f60 = True
    try:
        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_89a613e8f2
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_6, "$ZodType", True)
        local_t2p_l5833_5abdc201ee_7 = value_7
        value_9 = local_t2p_l5833_5abdc201ee_7
        value_10 = "init"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l5834_7ee352d972_12 = value_12
        value_14 = local_t2p_l5833_5abdc201ee_7
        value_15 = local_t2p_l5834_7ee352d972_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l5835_fd032db84b_16 = value_16
        value_18 = local_t2p_l5835_fd032db84b_16
        value_19 = local_t2p_l5833_5abdc201ee_7
        value_20 = local_t2p_l5834_7ee352d972_12
        value_21 = local_t2p_l5831_f3e7e7b334_3
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l5832_782c15dc97_4
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_22, value_24], 2)
        local_t2p_l5836_01c47a89cf_25 = _Cell(value_25)
        value_27 = local_t2p_l5836_01c47a89cf_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_28, True)
        value_30 = value_29
        value_31 = local_t2p_l5831_f3e7e7b334_3
        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_31, "_zod", True)
        local_t2p_l5837_74888d1b07_32 = value_32
        value_34 = "parse"
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
        local_t2p_l5838_e8c518ebb5_35 = value_35
        value_37 = local_t2p_l5831_f3e7e7b334_3
        value_38 = _Cell(value_37)
        def value_39(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_f4ea249758(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_40 = capture0._value if not capture0._state else capture0.get()
                value_41 = _storage._copy_e18b50ad06c684(value_40, True)
                value_42 = _Cell(value_41)
                return value_39(value_42)
            return _Function(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_f4ea249758, invoke, clone, state._function_code(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_f4ea249758), (state, capture0,))
        value_43 = value_39(value_38)
        value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(payload, _ctx) => {\n        const input = payload.value;\n        // @ts-ignore\n        if (input instanceof File)\n            return payload;\n        payload.issues.push({\n            expected: \"file\",\n            code: \"invalid_type\",\n            input,\n            inst,\n        });\n        return payload;\n    }", False, True, value_43, True)
        local_t2p_l5839_4cadc41739_44 = value_44
        value_46 = local_t2p_l5837_74888d1b07_32
        value_47 = local_t2p_l5838_e8c518ebb5_35
        value_48 = local_t2p_l5839_4cadc41739_44
        value_49 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_46, value_47, value_48, True, True)
        value_50 = local_t2p_l5839_4cadc41739_44
        value_51 = value_50
        value_52 = value_51
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_53
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3ba7652a9f = False
def fn____npm_cache_packages_e149b34141797f1bdf_3ba7652a9f(state, local_t2p_l5932_6cd92c6cc8_0, local_t2p_l5933_486bcfd2ea_1, local_t2p_l5934_98eae58daa_2, local_t2p_l5935_e2e5852b2d_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3ba7652a9f"
    if not _by_value:
        local_t2p_l5935_e2e5852b2d_3 = local_t2p_l5935_e2e5852b2d_3._value if not local_t2p_l5935_e2e5852b2d_3._state else local_t2p_l5935_e2e5852b2d_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ba7652a9f, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ba7652a9f:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ba7652a9f = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "pattern", False, True)
        local_t2p_l5936_243fda5e1d_5 = value_5
        value_7 = local_t2p_l5936_243fda5e1d_5
        value_8 = local_t2p_l5935_e2e5852b2d_3
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "def", True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "innerType", True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "_zod", True)
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "pattern", True)
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_12, True)
        value_14 = local_t2p_l5936_243fda5e1d_5
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_14, True)
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15, True)
        if value_16:
            value_18 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "RegExp", True, True)
            value_19 = "^("
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
            value_21 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
            value_21 = value_21._value if not value_21._state else value_21.get()
            value_22 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_21, True)
            local_t2p_l5937_1c150fbd09_22 = value_22
            value_24 = local_t2p_l5937_1c150fbd09_22
            value_25 = "cleanRegex"
            value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
            value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_24, value_26, True)
            local_t2p_l5938_94d185ecb3_27 = value_27
            value_29 = local_t2p_l5937_1c150fbd09_22
            value_30 = local_t2p_l5938_94d185ecb3_27
            value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_29, value_30, True)
            local_t2p_l5939_3f3de6106b_31 = value_31
            value_33 = local_t2p_l5939_3f3de6106b_31
            value_34 = local_t2p_l5937_1c150fbd09_22
            value_35 = local_t2p_l5938_94d185ecb3_27
            value_36 = local_t2p_l5936_243fda5e1d_5
            value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36, True)
            value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, "source", True)
            value_39 = _Cell(value_38)
            value_40 = _Vector([value_39], 1)
            local_t2p_l5940_eb0df4abe3_40 = _Cell(value_40)
            value_42 = local_t2p_l5940_eb0df4abe3_40
            value_43 = value_42
            value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_33, value_34, value_35, value_43, True)
            value_45 = value_44
            value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_45, True)
            value_47 = ")?$"
            value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
            value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_46, value_48, True)
            value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_20, value_49, True)
            value_51 = _Cell(value_50)
            value_52 = _Vector([value_51], 1)
            local_t2p_l5941_928f7c9a0e_52 = _Cell(value_52)
            value_54 = local_t2p_l5941_928f7c9a0e_52
            value_55 = value_54
            value_56 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_18, value_55, True)
            value_17 = value_56
        else:
            value_57 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
            value_17 = value_57
        return value_17
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_58
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d64055e73b = False
def fn____npm_cache_packages_e149b34141797f1bdf_d64055e73b(state, local_t2p_l5950_cedf4a1c17_0, local_t2p_l5951_32f6cdfae4_1, local_t2p_l5952_840c3d9e0c_2, local_t2p_l5953_c1b117d9aa_3, local_t2p_l5954_b89a7905b2_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d64055e73b"
    if not _by_value:
        local_t2p_l5950_cedf4a1c17_0 = local_t2p_l5950_cedf4a1c17_0._value if not local_t2p_l5950_cedf4a1c17_0._state else local_t2p_l5950_cedf4a1c17_0.get()
        local_t2p_l5954_b89a7905b2_4 = local_t2p_l5954_b89a7905b2_4._value if not local_t2p_l5954_b89a7905b2_4._state else local_t2p_l5954_b89a7905b2_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d64055e73b, unit_571c9e1ba29a, unit_73e301235121, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d64055e73b:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_2 as unit_571c9e1ba29a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d64055e73b = True
    try:
        def value_6():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_382f4f5763(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_6()
            return _Function(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_382f4f5763, invoke, clone, state._function_code(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_382f4f5763), (state, ))
        value_7 = value_6()
        value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:82964", "handleOptionalResult", 2.0, "function handleOptionalResult(payload, result) {\n    // A substituting schema that still failed has no usable answer; yield undefined. Its issues are simply dropped: it ran on a payload of its own, so there is no shared array to truncate and nothing of the caller's to lose with it.\n    payload.value = result.issues.length ? undefined : result.value;\n    return payload;\n}", True, True, value_7, True)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = local_t2p_l5950_cedf4a1c17_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l5954_b89a7905b2_4
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_11, value_13], 2)
        local_t2p_l5955_4ddfcebb91_14 = _Cell(value_14)
        value_16 = local_t2p_l5955_4ddfcebb91_14
        value_17 = value_16
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_9, value_17, "handleOptionalResult", True, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4d201567cf = False
def fn____npm_cache_packages_e149b34141797f1bdf_4d201567cf(state, local_t2p_l6019_13d88af7e0_0, local_t2p_l6020_b7742e6d12_1, local_t2p_l6021_f8e8a29c1d_2, local_t2p_l6022_3c17caae3e_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4d201567cf"
    if not _by_value:
        local_t2p_l6022_3c17caae3e_3 = local_t2p_l6022_3c17caae3e_3._value if not local_t2p_l6022_3c17caae3e_3._state else local_t2p_l6022_3c17caae3e_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d201567cf, unit_a3f5c78ce292
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d201567cf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d201567cf = True
    try:
        value_5 = local_t2p_l6022_3c17caae3e_3
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "def", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "innerType", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "_zod", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "values", True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8a86284d83 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8a86284d83(state, local_t2p_l6027_215d7b55d4_0, local_t2p_l6028_e91cc4b31b_1, local_t2p_l6029_0ad33225ae_2, local_t2p_l6030_af92ac0fac_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8a86284d83"
    if not _by_value:
        local_t2p_l6030_af92ac0fac_3 = local_t2p_l6030_af92ac0fac_3._value if not local_t2p_l6030_af92ac0fac_3._state else local_t2p_l6030_af92ac0fac_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a86284d83, unit_a3f5c78ce292
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a86284d83:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a86284d83 = True
    try:
        value_5 = local_t2p_l6030_af92ac0fac_3
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "def", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "innerType", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "_zod", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "pattern", True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b049e0bcf0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b049e0bcf0(state, local_t2p_l6365_7e316e187d_0, local_t2p_l6366_a6c327e867_1, local_t2p_l6367_4376256e81_2, local_t2p_l6368_6d9e5dec76_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b049e0bcf0"
    if not _by_value:
        local_t2p_l6365_7e316e187d_0 = local_t2p_l6365_7e316e187d_0._value if not local_t2p_l6365_7e316e187d_0._state else local_t2p_l6365_7e316e187d_0.get()
        local_t2p_l6366_a6c327e867_1 = local_t2p_l6366_a6c327e867_1._value if not local_t2p_l6366_a6c327e867_1._state else local_t2p_l6366_a6c327e867_1.get()
        local_t2p_l6368_6d9e5dec76_3 = local_t2p_l6368_6d9e5dec76_3._value if not local_t2p_l6368_6d9e5dec76_3._state else local_t2p_l6368_6d9e5dec76_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b049e0bcf0, unit_2128f912f635, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b049e0bcf0:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_c as unit_2128f912f635
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b049e0bcf0 = True
    try:
        value_5 = local_t2p_l6368_6d9e5dec76_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l6365_7e316e187d_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l6366_a6c327e867_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l6368_6d9e5dec76_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l6368_6d9e5dec76_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_8a53c2058f(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_55c492c3b5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_55c492c3b5(state, local_t2p_l6369_290b5fdf21_0, local_t2p_l6370_33a1bad84a_1, local_t2p_l6371_1c981e2214_2, local_t2p_l6372_ceee3d44bb_3, local_t2p_l6373_f0eba7dda6_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_55c492c3b5"
    if not _by_value:
        local_t2p_l6369_290b5fdf21_0 = local_t2p_l6369_290b5fdf21_0._value if not local_t2p_l6369_290b5fdf21_0._state else local_t2p_l6369_290b5fdf21_0.get()
        local_t2p_l6373_f0eba7dda6_4 = local_t2p_l6373_f0eba7dda6_4._value if not local_t2p_l6373_f0eba7dda6_4._state else local_t2p_l6373_f0eba7dda6_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_55c492c3b5, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_55c492c3b5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_55c492c3b5 = True
    try:
        value_6 = local_t2p_l6369_290b5fdf21_0
        local_t2p_l6374_eac352b5fe_6 = value_6
        value_8 = "value"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        local_t2p_l6375_37e60cdd49_9 = value_9
        value_11 = local_t2p_l6373_f0eba7dda6_4
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "issues", True)
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "length", True)
        value_14 = 0.0
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_14,))
        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_13, value_15, True)
        value_17 = value_16
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
        local_t2p_l6376_33e32325a6_18 = value_18
        value_20 = local_t2p_l6374_eac352b5fe_6
        value_21 = local_t2p_l6375_37e60cdd49_9
        value_22 = local_t2p_l6376_33e32325a6_18
        value_23 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_20, value_21, value_22, True, True)
        value_24 = local_t2p_l6376_33e32325a6_18
        value_25 = value_24
        value_26 = value_25
        value_27 = local_t2p_l6369_290b5fdf21_0
        return value_27
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_28
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d7ef092765 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d7ef092765(state, local_t2p_l6559_bf3118e9d6_0, local_t2p_l6560_a4404a44bf_1, local_t2p_l6561_8540b43738_2, local_t2p_l6562_21faeeacf8_3, local_t2p_l6563_25b9b16e88_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d7ef092765"
    if not _by_value:
        local_t2p_l6562_21faeeacf8_3 = local_t2p_l6562_21faeeacf8_3._value if not local_t2p_l6562_21faeeacf8_3._state else local_t2p_l6562_21faeeacf8_3.get()
        local_t2p_l6563_25b9b16e88_4 = local_t2p_l6563_25b9b16e88_4._value if not local_t2p_l6563_25b9b16e88_4._state else local_t2p_l6563_25b9b16e88_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7ef092765, unit_31bab27ef392, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7ef092765:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_d as unit_31bab27ef392
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7ef092765 = True
    try:
        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_89a613e8f2
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_6, "$ZodType", True)
        local_t2p_l6564_95eff74d71_7 = value_7
        value_9 = local_t2p_l6564_95eff74d71_7
        value_10 = "init"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l6565_6888ebfed5_12 = value_12
        value_14 = local_t2p_l6564_95eff74d71_7
        value_15 = local_t2p_l6565_6888ebfed5_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l6566_5b81dd0497_16 = value_16
        value_18 = local_t2p_l6566_5b81dd0497_16
        value_19 = local_t2p_l6564_95eff74d71_7
        value_20 = local_t2p_l6565_6888ebfed5_12
        value_21 = local_t2p_l6562_21faeeacf8_3
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l6563_25b9b16e88_4
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_22, value_24], 2)
        local_t2p_l6567_6e3162f63c_25 = _Cell(value_25)
        value_27 = local_t2p_l6567_6e3162f63c_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_28, True)
        value_30 = value_29
        value_31 = local_t2p_l6562_21faeeacf8_3
        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_31, "_zod", True)
        local_t2p_l6568_319934f613_32 = value_32
        value_34 = "parse"
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
        local_t2p_l6569_33e52f9f5d_35 = value_35
        value_37 = local_t2p_l6562_21faeeacf8_3
        value_38 = _Cell(value_37)
        def value_39(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_3210342d4b(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_40 = capture0._value if not capture0._state else capture0.get()
                value_41 = _storage._copy_e18b50ad06c684(value_40, True)
                value_42 = _Cell(value_41)
                return value_39(value_42)
            return _Function(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_3210342d4b, invoke, clone, state._function_code(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_3210342d4b), (state, capture0,))
        value_43 = value_39(value_38)
        value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(payload, _ctx) => {\n        if (typeof payload.value !== \"number\" || !Number.isNaN(payload.value)) {\n            payload.issues.push({\n                input: payload.value,\n                inst,\n                expected: \"nan\",\n                code: \"invalid_type\",\n            });\n            return payload;\n        }\n        return payload;\n    }", False, True, value_43, True)
        local_t2p_l6570_ef6a40b465_44 = value_44
        value_46 = local_t2p_l6568_319934f613_32
        value_47 = local_t2p_l6569_33e52f9f5d_35
        value_48 = local_t2p_l6570_ef6a40b465_44
        value_49 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_46, value_47, value_48, True, True)
        value_50 = local_t2p_l6570_ef6a40b465_44
        value_51 = value_50
        value_52 = value_51
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_53
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f2c72e4d5b = False
def fn____npm_cache_packages_e149b34141797f1bdf_f2c72e4d5b(state, local_t2p_l6708_e4c04f3b7d_0, local_t2p_l6709_58f17d9fb6_1, local_t2p_l6710_885dd1f18e_2, local_t2p_l6711_329027dbb9_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f2c72e4d5b"
    if not _by_value:
        local_t2p_l6711_329027dbb9_3 = local_t2p_l6711_329027dbb9_3._value if not local_t2p_l6711_329027dbb9_3._state else local_t2p_l6711_329027dbb9_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f2c72e4d5b, unit_a3f5c78ce292
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f2c72e4d5b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f2c72e4d5b = True
    try:
        value_5 = local_t2p_l6711_329027dbb9_3
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "def", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "in", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "_zod", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "values", True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a1f9f36cdc = False
def fn____npm_cache_packages_e149b34141797f1bdf_a1f9f36cdc(state, local_t2p_l7183_6b2b7ba4bd_0, local_t2p_l7184_198ce0e1aa_1, local_t2p_l7185_f49fd77a01_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a1f9f36cdc"
    if not _by_value:
        local_t2p_l7183_6b2b7ba4bd_0 = local_t2p_l7183_6b2b7ba4bd_0._value if not local_t2p_l7183_6b2b7ba4bd_0._state else local_t2p_l7183_6b2b7ba4bd_0.get()
        local_t2p_l7184_198ce0e1aa_1 = local_t2p_l7184_198ce0e1aa_1._value if not local_t2p_l7184_198ce0e1aa_1._state else local_t2p_l7184_198ce0e1aa_1.get()
        local_t2p_l7185_f49fd77a01_2 = local_t2p_l7185_f49fd77a01_2._value if not local_t2p_l7185_f49fd77a01_2._state else local_t2p_l7185_f49fd77a01_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a1f9f36cdc, unit_3d8dc11f01f2, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a1f9f36cdc:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_5 as unit_3d8dc11f01f2
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a1f9f36cdc = True
    try:
        value_4 = local_t2p_l7185_f49fd77a01_2
        value_5 = local_t2p_l7185_f49fd77a01_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, "parsedArgs_103028", value_6, True)
        value_8 = local_t2p_l7185_f49fd77a01_2
        value_9 = local_t2p_l7183_6b2b7ba4bd_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l7184_198ce0e1aa_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_846816e51c(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                value_16 = _Cell(value_15)
                value_17 = capture1._value if not capture1._state else capture1.get()
                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                value_19 = _Cell(value_18)
                return value_13(value_16, value_19)
            return _Function(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_846816e51c, invoke, clone, state._function_code(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_846816e51c), (state, capture0, capture1,))
        value_20 = value_13(value_10, value_12)
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5915b3c036 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5915b3c036(state, local_t2p_l7193_0457cbe106_0, local_t2p_l7194_2e3729dbb4_1, local_t2p_l7195_96f06ecf15_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5915b3c036"
    if not _by_value:
        local_t2p_l7193_0457cbe106_0 = local_t2p_l7193_0457cbe106_0._value if not local_t2p_l7193_0457cbe106_0._state else local_t2p_l7193_0457cbe106_0.get()
        local_t2p_l7194_2e3729dbb4_1 = local_t2p_l7194_2e3729dbb4_1._value if not local_t2p_l7194_2e3729dbb4_1._state else local_t2p_l7194_2e3729dbb4_1.get()
        local_t2p_l7195_96f06ecf15_2 = local_t2p_l7195_96f06ecf15_2._value if not local_t2p_l7195_96f06ecf15_2._state else local_t2p_l7195_96f06ecf15_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5915b3c036, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5915b3c036:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5915b3c036 = True
    try:
        value_4 = local_t2p_l7195_96f06ecf15_2
        value_5 = local_t2p_l7195_96f06ecf15_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "args_103002", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_6, True)
        value_8 = local_t2p_l7195_96f06ecf15_2
        value_9 = local_t2p_l7193_0457cbe106_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l7194_2e3729dbb4_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return fn____npm_cache_packages_e149b34141797f1bdf_a1f9f36cdc(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                value_16 = _Cell(value_15)
                value_17 = capture1._value if not capture1._state else capture1.get()
                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                value_19 = _Cell(value_18)
                return value_13(value_16, value_19)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_a1f9f36cdc, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_a1f9f36cdc), (state, capture0, capture1,))
        value_20 = value_13(value_10, value_12)
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_51506a0ebd = False
def fn____npm_cache_packages_e149b34141797f1bdf_51506a0ebd(state, local_t2p_l7196_032b168592_0, local_t2p_l7197_fe5f37f949_1, local_t2p_l7198_78e6e6fbc1_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_51506a0ebd"
    if not _by_value:
        local_t2p_l7196_032b168592_0 = local_t2p_l7196_032b168592_0._value if not local_t2p_l7196_032b168592_0._state else local_t2p_l7196_032b168592_0.get()
        local_t2p_l7197_fe5f37f949_1 = local_t2p_l7197_fe5f37f949_1._value if not local_t2p_l7197_fe5f37f949_1._state else local_t2p_l7197_fe5f37f949_1.get()
        local_t2p_l7198_78e6e6fbc1_2 = local_t2p_l7198_78e6e6fbc1_2._value if not local_t2p_l7198_78e6e6fbc1_2._state else local_t2p_l7198_78e6e6fbc1_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_51506a0ebd, unit_571c9e1ba29a, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_51506a0ebd:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_2 as unit_571c9e1ba29a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_51506a0ebd = True
    try:
        value_4 = local_t2p_l7198_78e6e6fbc1_2
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_5, True)
        if value_6:
            value_7 = local_t2p_l7198_78e6e6fbc1_2
            value_8 = local_t2p_l7196_032b168592_0
            value_9 = _Cell(value_8)
            value_10 = local_t2p_l7197_fe5f37f949_1
            value_11 = _Cell(value_10)
            def value_12(capture0, capture1):
                def invoke(argument2):
                    return unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_92eb59fd52(state, capture0, capture1, _Cell(argument2))
                def clone():
                    value_13 = capture0._value if not capture0._state else capture0.get()
                    value_14 = _storage._copy_e18b50ad06c684(value_13, True)
                    value_15 = _Cell(value_14)
                    value_16 = capture1._value if not capture1._state else capture1.get()
                    value_17 = _storage._copy_e18b50ad06c684(value_16, True)
                    value_18 = _Cell(value_17)
                    return value_12(value_15, value_18)
                return _Function(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_92eb59fd52, invoke, clone, state._function_code(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_92eb59fd52), (state, capture0, capture1,))
            value_19 = value_12(value_9, value_11)
            value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_19, True)
        else:
            value_21 = local_t2p_l7198_78e6e6fbc1_2
            value_22 = local_t2p_l7196_032b168592_0
            value_23 = _Cell(value_22)
            value_24 = local_t2p_l7197_fe5f37f949_1
            value_25 = _Cell(value_24)
            def value_26(capture0, capture1):
                def invoke(argument2):
                    return fn____npm_cache_packages_e149b34141797f1bdf_5915b3c036(state, capture0, capture1, _Cell(argument2))
                def clone():
                    value_27 = capture0._value if not capture0._state else capture0.get()
                    value_28 = _storage._copy_e18b50ad06c684(value_27, True)
                    value_29 = _Cell(value_28)
                    value_30 = capture1._value if not capture1._state else capture1.get()
                    value_31 = _storage._copy_e18b50ad06c684(value_30, True)
                    value_32 = _Cell(value_31)
                    return value_26(value_29, value_32)
                return _Function(fn____npm_cache_packages_e149b34141797f1bdf_5915b3c036, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_5915b3c036), (state, capture0, capture1,))
            value_33 = value_26(value_23, value_25)
            value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_21, value_33, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_876468dd18 = False
def fn____npm_cache_packages_e149b34141797f1bdf_876468dd18(state, local_t2p_l7294_83f6000f64_0, local_t2p_l7295_6a2dd1a181_1, local_t2p_l7296_53d8086625_2, local_t2p_l7297_2e2e60db0d_3, local_t2p_l7298_f634c51d3f_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_876468dd18"
    if not _by_value:
        local_t2p_l7294_83f6000f64_0 = local_t2p_l7294_83f6000f64_0._value if not local_t2p_l7294_83f6000f64_0._state else local_t2p_l7294_83f6000f64_0.get()
        local_t2p_l7295_6a2dd1a181_1 = local_t2p_l7295_6a2dd1a181_1._value if not local_t2p_l7295_6a2dd1a181_1._state else local_t2p_l7295_6a2dd1a181_1.get()
        local_t2p_l7296_53d8086625_2 = local_t2p_l7296_53d8086625_2._value if not local_t2p_l7296_53d8086625_2._state else local_t2p_l7296_53d8086625_2.get()
        local_t2p_l7298_f634c51d3f_4 = local_t2p_l7298_f634c51d3f_4._value if not local_t2p_l7298_f634c51d3f_4._state else local_t2p_l7298_f634c51d3f_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_876468dd18, unit_51fda80c043a, unit_ed7ded5195a6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_876468dd18:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_4 as unit_ed7ded5195a6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_876468dd18 = True
    try:
        value_6 = local_t2p_l7294_83f6000f64_0
        value_7 = local_t2p_l7298_f634c51d3f_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l7295_6a2dd1a181_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l7296_53d8086625_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l7298_f634c51d3f_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_b2fd2ef814(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e1a682ac07 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e1a682ac07(state, local_t2p_l7299_58485b41fb_0, local_t2p_l7300_6668d7cdf5_1, local_t2p_l7301_189ad529ea_2, local_t2p_l7302_0e9ff3769c_3, local_t2p_l7303_74f98c17ce_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e1a682ac07"
    if not _by_value:
        local_t2p_l7302_0e9ff3769c_3 = local_t2p_l7302_0e9ff3769c_3._value if not local_t2p_l7302_0e9ff3769c_3._state else local_t2p_l7302_0e9ff3769c_3.get()
        local_t2p_l7303_74f98c17ce_4 = local_t2p_l7303_74f98c17ce_4._value if not local_t2p_l7303_74f98c17ce_4._state else local_t2p_l7303_74f98c17ce_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e1a682ac07, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_6b0841f9b1e1, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_af5bb352bec5, unit_b2f09dbb9d56, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_fa6768f26563, unit_fb61c2c6814e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e1a682ac07:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_6 as unit_af5bb352bec5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_8 as unit_b2f09dbb9d56
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_7 as unit_fb61c2c6814e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e1a682ac07 = True
    try:
        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_89a613e8f2
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_6, "$ZodType", True)
        local_t2p_l7304_a0af73dd80_7 = value_7
        value_9 = local_t2p_l7304_a0af73dd80_7
        value_10 = "init"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l7305_4e34bc9974_12 = value_12
        value_14 = local_t2p_l7304_a0af73dd80_7
        value_15 = local_t2p_l7305_4e34bc9974_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l7306_9980376a8d_16 = value_16
        value_18 = local_t2p_l7306_9980376a8d_16
        value_19 = local_t2p_l7304_a0af73dd80_7
        value_20 = local_t2p_l7305_4e34bc9974_12
        value_21 = local_t2p_l7302_0e9ff3769c_3
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l7303_74f98c17ce_4
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_22, value_24], 2)
        local_t2p_l7307_71721f9ba3_25 = _Cell(value_25)
        value_27 = local_t2p_l7307_71721f9ba3_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_28, True)
        value_30 = value_29
        value_31 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l7308_4eec0c69f5_31 = value_31
        value_33 = local_t2p_l7308_4eec0c69f5_31
        value_34 = "defineProperty"
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
        value_36 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_33, value_35, True)
        local_t2p_l7309_f4b5666c0a_36 = value_36
        value_38 = local_t2p_l7308_4eec0c69f5_31
        value_39 = local_t2p_l7309_f4b5666c0a_36
        value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_38, value_39, True)
        local_t2p_l7310_80526497f5_40 = value_40
        value_42 = local_t2p_l7310_80526497f5_40
        value_43 = local_t2p_l7308_4eec0c69f5_31
        value_44 = local_t2p_l7309_f4b5666c0a_36
        value_45 = local_t2p_l7302_0e9ff3769c_3
        value_46 = _Cell(value_45)
        value_47 = "_def"
        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
        value_49 = _Cell(value_48)
        value_50 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l7311_b2c85c1bc9_50 = value_50
        value_52 = local_t2p_l7311_b2c85c1bc9_50
        value_53 = local_t2p_l7303_74f98c17ce_4
        value_54 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_52, "value", value_53, True)
        value_55 = local_t2p_l7311_b2c85c1bc9_50
        value_56 = value_55
        value_57 = _Cell(value_56)
        value_58 = _Vector([value_46, value_49, value_57], 3)
        local_t2p_l7312_970844076a_58 = _Cell(value_58)
        value_60 = local_t2p_l7312_970844076a_58
        value_61 = value_60
        value_62 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_42, value_43, value_44, value_61, True)
        value_63 = value_62
        value_64 = local_t2p_l7302_0e9ff3769c_3
        value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_64, "_zod", True)
        local_t2p_l7313_b8cc8e6036_65 = value_65
        value_67 = "def"
        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
        local_t2p_l7314_b87d432871_68 = value_68
        value_70 = local_t2p_l7303_74f98c17ce_4
        local_t2p_l7315_ad8ff65107_70 = value_70
        value_72 = local_t2p_l7313_b8cc8e6036_65
        value_73 = local_t2p_l7314_b87d432871_68
        value_74 = local_t2p_l7315_ad8ff65107_70
        value_75 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_72, value_73, value_74, True, True)
        value_76 = local_t2p_l7315_ad8ff65107_70
        value_77 = value_76
        value_78 = value_77
        value_79 = local_t2p_l7302_0e9ff3769c_3
        local_t2p_l7316_64e89bc838_79 = value_79
        value_81 = "implement"
        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
        local_t2p_l7317_2cfd6e263d_82 = value_82
        value_84 = local_t2p_l7302_0e9ff3769c_3
        value_85 = _Cell(value_84)
        def value_86(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_296d5162c3(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_87 = capture0._value if not capture0._state else capture0.get()
                value_88 = _storage._copy_e18b50ad06c684(value_87, True)
                value_89 = _Cell(value_88)
                return value_86(value_89)
            return _Function(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_296d5162c3, invoke, clone, state._function_code(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_296d5162c3), (state, capture0,))
        value_90 = value_86(value_85)
        value_91 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(func) => {\n        if (typeof func !== \"function\") {\n            throw new Error(\"implement() must be called with a function\");\n        }\n        // Defined inline so the closure stays anonymous: binding it to a `const` first names it, which costs 256 bytes per implemented function.\n        return Object.defineProperty(function (...args) {\n            const parsedArgs = inst._def.input ? parse(inst._def.input, args) : args;\n            const result = Reflect.apply(func, this, parsedArgs);\n            if (inst._def.output) {\n                return parse(inst._def.output, result);\n            }\n            return result;\n        }, \"_zod\", { value: inst._zod, enumerable: false });\n    }", False, True, value_90, True)
        local_t2p_l7318_7ffcfcc577_91 = value_91
        value_93 = local_t2p_l7316_64e89bc838_79
        value_94 = local_t2p_l7317_2cfd6e263d_82
        value_95 = local_t2p_l7318_7ffcfcc577_91
        value_96 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_93, value_94, value_95, True, True)
        value_97 = local_t2p_l7318_7ffcfcc577_91
        value_98 = value_97
        value_99 = value_98
        value_100 = local_t2p_l7302_0e9ff3769c_3
        local_t2p_l7319_5a6fdb44f0_100 = value_100
        value_102 = "implementAsync"
        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_102,))
        local_t2p_l7320_0839b8923b_103 = value_103
        value_105 = local_t2p_l7302_0e9ff3769c_3
        value_106 = _Cell(value_105)
        def value_107(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_06d4d9a205(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_108 = capture0._value if not capture0._state else capture0.get()
                value_109 = _storage._copy_e18b50ad06c684(value_108, True)
                value_110 = _Cell(value_109)
                return value_107(value_110)
            return _Function(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_06d4d9a205, invoke, clone, state._function_code(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_06d4d9a205), (state, capture0,))
        value_111 = value_107(value_106)
        value_112 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(func) => {\n        if (typeof func !== \"function\") {\n            throw new Error(\"implementAsync() must be called with a function\");\n        }\n        return Object.defineProperty(async function (...args) {\n            const parsedArgs = inst._def.input ? await parseAsync(inst._def.input, args) : args;\n            const result = await Reflect.apply(func, this, parsedArgs);\n            if (inst._def.output) {\n                return await parseAsync(inst._def.output, result);\n            }\n            return result;\n        }, \"_zod\", { value: inst._zod, enumerable: false });\n    }", False, True, value_111, True)
        local_t2p_l7321_01064952c8_112 = value_112
        value_114 = local_t2p_l7319_5a6fdb44f0_100
        value_115 = local_t2p_l7320_0839b8923b_103
        value_116 = local_t2p_l7321_01064952c8_112
        value_117 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_114, value_115, value_116, True, True)
        value_118 = local_t2p_l7321_01064952c8_112
        value_119 = value_118
        value_120 = value_119
        value_121 = local_t2p_l7302_0e9ff3769c_3
        value_122 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_121, "_zod", True)
        local_t2p_l7322_2902c7e7d9_122 = value_122
        value_124 = "parse"
        value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_124,))
        local_t2p_l7323_e1fda51d66_125 = value_125
        value_127 = local_t2p_l7302_0e9ff3769c_3
        value_128 = _Cell(value_127)
        def value_129(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_6f52a560c4(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_130 = capture0._value if not capture0._state else capture0.get()
                value_131 = _storage._copy_e18b50ad06c684(value_130, True)
                value_132 = _Cell(value_131)
                return value_129(value_132)
            return _Function(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_6f52a560c4, invoke, clone, state._function_code(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_6f52a560c4), (state, capture0,))
        value_133 = value_129(value_128)
        value_134 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(payload, _ctx) => {\n        if (typeof payload.value !== \"function\") {\n            payload.issues.push({\n                code: \"invalid_type\",\n                expected: \"function\",\n                input: payload.value,\n                inst,\n            });\n            return payload;\n        }\n        // Check if output is a promise type to determine if we should use async implementation\n        const hasPromiseOutput = inst._def.output && inst._def.output._zod.def.type === \"promise\";\n        if (hasPromiseOutput) {\n            payload.value = inst.implementAsync(payload.value);\n        }\n        else {\n            payload.value = inst.implement(payload.value);\n        }\n        return payload;\n    }", False, True, value_133, True)
        local_t2p_l7324_7b59239125_134 = value_134
        value_136 = local_t2p_l7322_2902c7e7d9_122
        value_137 = local_t2p_l7323_e1fda51d66_125
        value_138 = local_t2p_l7324_7b59239125_134
        value_139 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_136, value_137, value_138, True, True)
        value_140 = local_t2p_l7324_7b59239125_134
        value_141 = value_140
        value_142 = value_141
        value_143 = local_t2p_l7302_0e9ff3769c_3
        local_t2p_l7325_b72902eae5_143 = value_143
        value_145 = "input"
        value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_145,))
        local_t2p_l7326_193e2177ee_146 = value_146
        value_148 = local_t2p_l7302_0e9ff3769c_3
        value_149 = _Cell(value_148)
        def value_150(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_1e5a0f54b5(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_151 = capture0._value if not capture0._state else capture0.get()
                value_152 = _storage._copy_e18b50ad06c684(value_151, True)
                value_153 = _Cell(value_152)
                return value_150(value_153)
            return _Function(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_1e5a0f54b5, invoke, clone, state._function_code(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_1e5a0f54b5), (state, capture0,))
        value_154 = value_150(value_149)
        value_155 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "(...args) => {\n        const F = inst.constructor;\n        if (Array.isArray(args[0])) {\n            return new F({\n                type: \"function\",\n                input: new $ZodTuple({\n                    type: \"tuple\",\n                    items: args[0],\n                    rest: args[1],\n                }),\n                output: inst._def.output,\n            });\n        }\n        return new F({\n            type: \"function\",\n            input: args[0],\n            output: inst._def.output,\n        });\n    }", False, True, value_154, True)
        local_t2p_l7327_f32d59b4aa_155 = value_155
        value_157 = local_t2p_l7325_b72902eae5_143
        value_158 = local_t2p_l7326_193e2177ee_146
        value_159 = local_t2p_l7327_f32d59b4aa_155
        value_160 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_157, value_158, value_159, True, True)
        value_161 = local_t2p_l7327_f32d59b4aa_155
        value_162 = value_161
        value_163 = value_162
        value_164 = local_t2p_l7302_0e9ff3769c_3
        local_t2p_l7328_29e5eebdc1_164 = value_164
        value_166 = "output"
        value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_166,))
        local_t2p_l7329_96ccbf86b0_167 = value_167
        value_169 = local_t2p_l7302_0e9ff3769c_3
        value_170 = _Cell(value_169)
        def value_171(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn____npm_cache_packages_e149b34141797f1bdf_876468dd18(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_172 = capture0._value if not capture0._state else capture0.get()
                value_173 = _storage._copy_e18b50ad06c684(value_172, True)
                value_174 = _Cell(value_173)
                return value_171(value_174)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_876468dd18, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_876468dd18), (state, capture0,))
        value_175 = value_171(value_170)
        value_176 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(output) => {\n        const F = inst.constructor;\n        return new F({\n            type: \"function\",\n            input: inst._def.input,\n            output,\n        });\n    }", False, True, value_175, True)
        local_t2p_l7330_906394dd72_176 = value_176
        value_178 = local_t2p_l7328_29e5eebdc1_164
        value_179 = local_t2p_l7329_96ccbf86b0_167
        value_180 = local_t2p_l7330_906394dd72_176
        value_181 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_178, value_179, value_180, True, True)
        value_182 = local_t2p_l7330_906394dd72_176
        value_183 = value_182
        value_184 = value_183
        value_185 = local_t2p_l7302_0e9ff3769c_3
        return value_185
        value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_186
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f94392d0ef = False
def fn____npm_cache_packages_e149b34141797f1bdf_f94392d0ef(state, local_t2p_l7463_ac96170ecb_0, local_t2p_l7464_72aa16aa80_1, local_t2p_l7465_6255869751_2, local_t2p_l7466_a5ffe1ba1f_3, local_t2p_l7467_1546ada094_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f94392d0ef"
    if not _by_value:
        local_t2p_l7466_a5ffe1ba1f_3 = local_t2p_l7466_a5ffe1ba1f_3._value if not local_t2p_l7466_a5ffe1ba1f_3._state else local_t2p_l7466_a5ffe1ba1f_3.get()
        local_t2p_l7467_1546ada094_4 = local_t2p_l7467_1546ada094_4._value if not local_t2p_l7467_1546ada094_4._state else local_t2p_l7467_1546ada094_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f94392d0ef, unit_15117e683c2d, unit_27fa1200fdb8, unit_3d8dc11f01f2, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_6b0841f9b1e1, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_ed7ded5195a6, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f94392d0ef:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_0 as unit_15117e683c2d
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_5 as unit_3d8dc11f01f2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_4 as unit_ed7ded5195a6
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f94392d0ef = True
    try:
        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_89a613e8f2
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_6, "$ZodType", True)
        local_t2p_l7468_75972f86a6_7 = value_7
        value_9 = local_t2p_l7468_75972f86a6_7
        value_10 = "init"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l7469_e7314b75ab_12 = value_12
        value_14 = local_t2p_l7468_75972f86a6_7
        value_15 = local_t2p_l7469_e7314b75ab_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l7470_ed0b1d2409_16 = value_16
        value_18 = local_t2p_l7470_ed0b1d2409_16
        value_19 = local_t2p_l7468_75972f86a6_7
        value_20 = local_t2p_l7469_e7314b75ab_12
        value_21 = local_t2p_l7466_a5ffe1ba1f_3
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l7467_1546ada094_4
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_22, value_24], 2)
        local_t2p_l7471_824f4533f9_25 = _Cell(value_25)
        value_27 = local_t2p_l7471_824f4533f9_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_28, True)
        value_30 = value_29
        value_31 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_31 = value_31._value if not value_31._state else value_31.get()
        value_32 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_31, True)
        local_t2p_l7472_8f9b81dd03_32 = value_32
        value_34 = local_t2p_l7472_8f9b81dd03_32
        value_35 = "defineLazy"
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
        value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_34, value_36, True)
        local_t2p_l7473_471c6e580f_37 = value_37
        value_39 = local_t2p_l7472_8f9b81dd03_32
        value_40 = local_t2p_l7473_471c6e580f_37
        value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_39, value_40, True)
        local_t2p_l7474_111806bafb_41 = value_41
        value_43 = local_t2p_l7474_111806bafb_41
        value_44 = local_t2p_l7472_8f9b81dd03_32
        value_45 = local_t2p_l7473_471c6e580f_37
        value_46 = local_t2p_l7466_a5ffe1ba1f_3
        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, "_zod", True)
        value_48 = _Cell(value_47)
        value_49 = "innerType"
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
        value_51 = _Cell(value_50)
        value_52 = local_t2p_l7467_1546ada094_4
        value_53 = _Cell(value_52)
        def value_54(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_40fb02a01d(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_55 = capture0._value if not capture0._state else capture0.get()
                value_56 = _storage._copy_e18b50ad06c684(value_55, True)
                value_57 = _Cell(value_56)
                return value_54(value_57)
            return _Function(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_40fb02a01d, invoke, clone, state._function_code(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_40fb02a01d), (state, capture0,))
        value_58 = value_54(value_53)
        value_59 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "() => {\n        const d = def;\n        if (!d._cachedInner)\n            d._cachedInner = def.getter();\n        return d._cachedInner;\n    }", False, True, value_58, True)
        value_60 = _Cell(value_59)
        value_61 = _Vector([value_48, value_51, value_60], 3)
        local_t2p_l7475_cd7045d455_61 = _Cell(value_61)
        value_63 = local_t2p_l7475_cd7045d455_61
        value_64 = value_63
        value_65 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_43, value_44, value_45, value_64, True)
        value_66 = value_65
        value_67 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_67 = value_67._value if not value_67._state else value_67.get()
        value_68 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_67, True)
        local_t2p_l7476_9d07146617_68 = value_68
        value_70 = local_t2p_l7476_9d07146617_68
        value_71 = "defineLazyInternal"
        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_71,))
        value_73 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_70, value_72, True)
        local_t2p_l7477_3bc80ce26a_73 = value_73
        value_75 = local_t2p_l7476_9d07146617_68
        value_76 = local_t2p_l7477_3bc80ce26a_73
        value_77 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_75, value_76, True)
        local_t2p_l7478_180ef6ff50_77 = value_77
        value_79 = local_t2p_l7478_180ef6ff50_77
        value_80 = local_t2p_l7476_9d07146617_68
        value_81 = local_t2p_l7477_3bc80ce26a_73
        value_82 = local_t2p_l7466_a5ffe1ba1f_3
        value_83 = _Cell(value_82)
        value_84 = "pattern"
        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
        value_86 = _Cell(value_85)
        def value_87():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_812d07fb54(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_87()
            return _Function(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_812d07fb54, invoke, clone, state._function_code(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_812d07fb54), (state, ))
        value_88 = value_87()
        value_89 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(zod) => zod.innerType?._zod?.pattern", False, True, value_88, True)
        value_90 = _Cell(value_89)
        value_91 = _Vector([value_83, value_86, value_90], 3)
        local_t2p_l7479_6564d24fbe_91 = _Cell(value_91)
        value_93 = local_t2p_l7479_6564d24fbe_91
        value_94 = value_93
        value_95 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_79, value_80, value_81, value_94, True)
        value_96 = value_95
        value_97 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_97 = value_97._value if not value_97._state else value_97.get()
        value_98 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_97, True)
        local_t2p_l7480_e4d1d38e92_98 = value_98
        value_100 = local_t2p_l7480_e4d1d38e92_98
        value_101 = "defineLazyInternal"
        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_101,))
        value_103 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_100, value_102, True)
        local_t2p_l7481_2a955ec5ae_103 = value_103
        value_105 = local_t2p_l7480_e4d1d38e92_98
        value_106 = local_t2p_l7481_2a955ec5ae_103
        value_107 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_105, value_106, True)
        local_t2p_l7482_7acc9980c1_107 = value_107
        value_109 = local_t2p_l7482_7acc9980c1_107
        value_110 = local_t2p_l7480_e4d1d38e92_98
        value_111 = local_t2p_l7481_2a955ec5ae_103
        value_112 = local_t2p_l7466_a5ffe1ba1f_3
        value_113 = _Cell(value_112)
        value_114 = "propValues"
        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_114,))
        value_116 = _Cell(value_115)
        def value_117():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_8745a1ded7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_117()
            return _Function(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_8745a1ded7, invoke, clone, state._function_code(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_8745a1ded7), (state, ))
        value_118 = value_117()
        value_119 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(zod) => zod.innerType?._zod?.propValues", False, True, value_118, True)
        value_120 = _Cell(value_119)
        value_121 = _Vector([value_113, value_116, value_120], 3)
        local_t2p_l7483_f76a4353f2_121 = _Cell(value_121)
        value_123 = local_t2p_l7483_f76a4353f2_121
        value_124 = value_123
        value_125 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_109, value_110, value_111, value_124, True)
        value_126 = value_125
        value_127 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_127 = value_127._value if not value_127._state else value_127.get()
        value_128 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_127, True)
        local_t2p_l7484_6262309dc8_128 = value_128
        value_130 = local_t2p_l7484_6262309dc8_128
        value_131 = "defineLazyInternal"
        value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_131,))
        value_133 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_130, value_132, True)
        local_t2p_l7485_1d524380dc_133 = value_133
        value_135 = local_t2p_l7484_6262309dc8_128
        value_136 = local_t2p_l7485_1d524380dc_133
        value_137 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_135, value_136, True)
        local_t2p_l7486_7cacc96e7c_137 = value_137
        value_139 = local_t2p_l7486_7cacc96e7c_137
        value_140 = local_t2p_l7484_6262309dc8_128
        value_141 = local_t2p_l7485_1d524380dc_133
        value_142 = local_t2p_l7466_a5ffe1ba1f_3
        value_143 = _Cell(value_142)
        value_144 = "optin"
        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_144,))
        value_146 = _Cell(value_145)
        def value_147():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_a3637356d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_147()
            return _Function(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_a3637356d1, invoke, clone, state._function_code(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_a3637356d1), (state, ))
        value_148 = value_147()
        value_149 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(zod) => zod.innerType?._zod?.optin ?? undefined", False, True, value_148, True)
        value_150 = _Cell(value_149)
        value_151 = _Vector([value_143, value_146, value_150], 3)
        local_t2p_l7487_08335759fa_151 = _Cell(value_151)
        value_153 = local_t2p_l7487_08335759fa_151
        value_154 = value_153
        value_155 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_139, value_140, value_141, value_154, True)
        value_156 = value_155
        value_157 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_157 = value_157._value if not value_157._state else value_157.get()
        value_158 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_157, True)
        local_t2p_l7488_e9b42ede44_158 = value_158
        value_160 = local_t2p_l7488_e9b42ede44_158
        value_161 = "defineLazyInternal"
        value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_161,))
        value_163 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_160, value_162, True)
        local_t2p_l7489_204b7a9b5d_163 = value_163
        value_165 = local_t2p_l7488_e9b42ede44_158
        value_166 = local_t2p_l7489_204b7a9b5d_163
        value_167 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_165, value_166, True)
        local_t2p_l7490_98939331e7_167 = value_167
        value_169 = local_t2p_l7490_98939331e7_167
        value_170 = local_t2p_l7488_e9b42ede44_158
        value_171 = local_t2p_l7489_204b7a9b5d_163
        value_172 = local_t2p_l7466_a5ffe1ba1f_3
        value_173 = _Cell(value_172)
        value_174 = "optout"
        value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_174,))
        value_176 = _Cell(value_175)
        def value_177():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_05ed6dca91(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_177()
            return _Function(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_05ed6dca91, invoke, clone, state._function_code(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_05ed6dca91), (state, ))
        value_178 = value_177()
        value_179 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(zod) => zod.innerType?._zod?.optout ?? undefined", False, True, value_178, True)
        value_180 = _Cell(value_179)
        value_181 = _Vector([value_173, value_176, value_180], 3)
        local_t2p_l7491_aef85b8347_181 = _Cell(value_181)
        value_183 = local_t2p_l7491_aef85b8347_181
        value_184 = value_183
        value_185 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_169, value_170, value_171, value_184, True)
        value_186 = value_185
        value_187 = local_t2p_l7466_a5ffe1ba1f_3
        value_188 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_187, "_zod", True)
        local_t2p_l7492_fd076d68ba_188 = value_188
        value_190 = "parse"
        value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_190,))
        local_t2p_l7493_180d1b6a12_191 = value_191
        value_193 = local_t2p_l7466_a5ffe1ba1f_3
        value_194 = _Cell(value_193)
        def value_195(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_a52a2e1cc6(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_196 = capture0._value if not capture0._state else capture0.get()
                value_197 = _storage._copy_e18b50ad06c684(value_196, True)
                value_198 = _Cell(value_197)
                return value_195(value_198)
            return _Function(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_a52a2e1cc6, invoke, clone, state._function_code(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_a52a2e1cc6), (state, capture0,))
        value_199 = value_195(value_194)
        value_200 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(payload, ctx) => {\n        const inner = inst._zod.innerType;\n        return inner._zod.run(payload, ctx);\n    }", False, True, value_199, True)
        local_t2p_l7494_f48ad28920_200 = value_200
        value_202 = local_t2p_l7492_fd076d68ba_188
        value_203 = local_t2p_l7493_180d1b6a12_191
        value_204 = local_t2p_l7494_f48ad28920_200
        value_205 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_202, value_203, value_204, True, True)
        value_206 = local_t2p_l7494_f48ad28920_200
        value_207 = value_206
        value_208 = value_207
        value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_209
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_56d19cd0de = False
def fn____npm_cache_packages_e149b34141797f1bdf_56d19cd0de(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_56d19cd0de"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_56d19cd0de, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_56d19cd0de:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_56d19cd0de = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_89fed1e493
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_780c6f512d = False
def fn____npm_cache_packages_e149b34141797f1bdf_780c6f512d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_780c6f512d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_780c6f512d, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_780c6f512d:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_780c6f512d = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_f5083c1488
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d2130c57d3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d2130c57d3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d2130c57d3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d2130c57d3, unit_6b0841f9b1e1, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d2130c57d3:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d2130c57d3 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_44feb3f968(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_44feb3f968, invoke, clone, state._function_code(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_44feb3f968), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:15927", "isValidIPv6", 1.0, "function isValidIPv6(value) {\n    if (!ipv6Alphabet.test(value))\n        return false;\n    return canParseURL(`http://[${value}]`);\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_490fd410d6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_490fd410d6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_490fd410d6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_490fd410d6, unit_267b7e6535c3, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_490fd410d6:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_a as unit_267b7e6535c3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_490fd410d6 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_d92750387c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_d92750387c, invoke, clone, state._function_code(unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_d92750387c), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:16931", "isValidCIDRv6", 1.0, "function isValidCIDRv6(value) {\n    const parts = value.split(\"/\");\n    if (parts.length !== 2)\n        return false;\n    const [address, prefix] = parts;\n    if (!prefix)\n        return false;\n    const prefixNum = Number(prefix);\n    if (`${prefixNum}` !== prefix)\n        return false;\n    if (prefixNum < 0 || prefixNum > 128)\n        return false;\n    return isValidIPv6(address);\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a73f2ead6f = False
def fn____npm_cache_packages_e149b34141797f1bdf_a73f2ead6f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a73f2ead6f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a73f2ead6f, unit_2128f912f635, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a73f2ead6f:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_c as unit_2128f912f635
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a73f2ead6f = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_e5981fe557(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_e5981fe557, invoke, clone, state._function_code(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_e5981fe557), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:20746", "isValidCreditCard", 1.0, "function isValidCreditCard(input) {\n    if (!regexes.creditCard.test(input))\n        return false;\n    return isLuhnAlgo(input.replace(CC_SANITIZE, \"\"));\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8ca4a67ce6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8ca4a67ce6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8ca4a67ce6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8ca4a67ce6, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8ca4a67ce6:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8ca4a67ce6 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_1c8f480a44
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_233664b408 = False
def fn____npm_cache_packages_e149b34141797f1bdf_233664b408(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_233664b408"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_233664b408, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_233664b408:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_233664b408 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "$ZodXID", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_14d53c69e5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_14d53c69e5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_14d53c69e5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_14d53c69e5, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_14d53c69e5:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_14d53c69e5 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "$ZodBigInt", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f35d32118c = False
def fn____npm_cache_packages_e149b34141797f1bdf_f35d32118c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f35d32118c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f35d32118c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f35d32118c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f35d32118c = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "$ZodUndefined", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_558b3f5c73 = False
def fn____npm_cache_packages_e149b34141797f1bdf_558b3f5c73(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_558b3f5c73"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_558b3f5c73, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_558b3f5c73:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_558b3f5c73 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "$ZodPipe", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_566e8f0c25 = False
def fn____npm_cache_packages_e149b34141797f1bdf_566e8f0c25(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_566e8f0c25"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_566e8f0c25, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_566e8f0c25:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_566e8f0c25 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "$ZodCustom", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
