# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_tree_ts_toPath__1e8f187d87 = False
def fn_vendor_loader_src_config_tree_ts_toPath__1e8f187d87(state, local_t2p_l28_fa5f01525c_0, local_t2p_l29_4c5d1997b2_1, local_t2p_l30_f4b3324412_2, local_t2p_l31_c45a39a612_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_tree_ts_toPath__1e8f187d87"
    if not _by_value:
        local_t2p_l31_c45a39a612_3 = local_t2p_l31_c45a39a612_3._value if not local_t2p_l31_c45a39a612_3._state else local_t2p_l31_c45a39a612_3.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_toPath__1e8f187d87, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fed040b8f04d
    if not _linked_fn_vendor_loader_src_config_tree_ts_toPath__1e8f187d87:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.compiler import vite_external_9aeb8d59b4d483ca6298e9a450fbf37dfd2b4c63990135ab1d040d76314087ec_c585472cee as unit_fed040b8f04d
        _linked_fn_vendor_loader_src_config_tree_ts_toPath__1e8f187d87 = True
    try:
        value_5 = None
        try:
            try:
                value_7 = local_t2p_l31_c45a39a612_3
                local_t2p_l32_adacdc6612_7 = value_7
                value_9 = local_t2p_l32_adacdc6612_7
                value_10 = "startsWith"
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
                local_t2p_l33_2273933e52_12 = value_12
                value_14 = local_t2p_l32_adacdc6612_7
                value_15 = local_t2p_l33_2273933e52_12
                value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
                local_t2p_l34_ff37ecc8ca_16 = value_16
                value_18 = local_t2p_l34_ff37ecc8ca_16
                value_19 = local_t2p_l32_adacdc6612_7
                value_20 = local_t2p_l33_2273933e52_12
                value_21 = "file:"
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                value_23 = _Cell(value_22)
                value_24 = _Vector([value_23], 1)
                local_t2p_l35_b2aa569bbd_24 = _Cell(value_24)
                value_26 = local_t2p_l35_b2aa569bbd_24
                value_27 = value_26
                value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_27, True)
                value_29 = value_28
                value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_29, True)
                if value_30:
                    value_32 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee
                    value_32 = value_32._value if not value_32._state else value_32.get()
                    value_33 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_32, "default", "url", True)
                    local_t2p_l36_817f2a98e4_33 = value_33
                    value_35 = local_t2p_l36_817f2a98e4_33
                    value_36 = "fileURLToPath"
                    value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                    value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_35, value_37, True)
                    local_t2p_l37_91a9f6584d_38 = value_38
                    value_40 = local_t2p_l36_817f2a98e4_33
                    value_41 = local_t2p_l37_91a9f6584d_38
                    value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_40, value_41, True)
                    local_t2p_l38_1ba6fabe56_42 = value_42
                    value_44 = local_t2p_l38_1ba6fabe56_42
                    value_45 = local_t2p_l36_817f2a98e4_33
                    value_46 = local_t2p_l37_91a9f6584d_38
                    value_47 = local_t2p_l31_c45a39a612_3
                    value_48 = _Cell(value_47)
                    value_49 = _Vector([value_48], 1)
                    local_t2p_l39_f5e4bdac94_49 = _Cell(value_49)
                    value_51 = local_t2p_l39_f5e4bdac94_49
                    value_52 = value_51
                    value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_44, value_45, value_46, value_52, True)
                    value_54 = value_53
                    value_31 = value_54
                else:
                    value_55 = local_t2p_l31_c45a39a612_3
                    value_31 = value_55
                raise _Return(value_31)
            except _Thrown as value_6:
                if value_6.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l40_8779ef86a9_55 = _Cell(value_6.value)
                    value_57 = local_t2p_l31_c45a39a612_3
                    raise _Return(value_57)
                else:
                    raise
        except BaseException as value_6:
            value_5 = value_6
        if not isinstance(value_5, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_5):
                    pass
            except BaseException as value_6:
                value_5 = value_6
        if value_5 is not None:
            raise value_5
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_58)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_35abb763df = False
def fn_vendor_loader_src_config_tree_ts_t2p_mod_35abb763df(state) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_mod_35abb763df"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_35abb763df, unit_02e8c38ac988, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_35abb763df:
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_35abb763df = True
    try:
        value_1 = state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_6bf109c3a9 = False
def fn_vendor_loader_src_config_tree_ts_t2p_mod_6bf109c3a9(state):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_mod_6bf109c3a9"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_6bf109c3a9, unit_fed040b8f04d
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_6bf109c3a9:
        from harness._translated.units.compiler import vite_external_9aeb8d59b4d483ca6298e9a450fbf37dfd2b4c63990135ab1d040d76314087ec_c585472cee as unit_fed040b8f04d
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_6bf109c3a9 = True
    _leaf_result = None
    value_1 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_5d22fc442e = False
def fn_vendor_loader_src_config_tree_ts_t2p_gen_5d22fc442e(state, local_t2p_l98_fb80d8a83a_0, local_t2p_l99_92f082e013_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_gen_5d22fc442e"
    if not _by_value:
        local_t2p_l98_fb80d8a83a_0 = local_t2p_l98_fb80d8a83a_0._value if not local_t2p_l98_fb80d8a83a_0._state else local_t2p_l98_fb80d8a83a_0.get()
        local_t2p_l99_92f082e013_1 = local_t2p_l99_92f082e013_1._value if not local_t2p_l99_92f082e013_1._state else local_t2p_l99_92f082e013_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_5d22fc442e, unit_015e0cf98f5c, unit_9c1b629d12e9, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_5d22fc442e:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_a as unit_015e0cf98f5c
        from pcc_js.runtime.units.runtime_source import generator_efec86af95 as unit_9c1b629d12e9
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_5d22fc442e = True
    try:
        value_3 = local_t2p_l99_92f082e013_1
        value_4 = local_t2p_l99_92f082e013_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l98_fb80d8a83a_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_gen_59d36b4888(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_gen_59d36b4888, invoke, clone, state._function_code(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_gen_59d36b4888), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_9c1b629d12e9.fn_t2p_rt_generator_ts_jsGeneratorDelegate__1a6d039771(state, value_3, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4e87ec9ad5 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_4e87ec9ad5(state, local_t2p_l177_6943ff4e80_0, local_t2p_l178_3fae759af4_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_4e87ec9ad5"
    if not _by_value:
        local_t2p_l177_6943ff4e80_0 = local_t2p_l177_6943ff4e80_0._value if not local_t2p_l177_6943ff4e80_0._state else local_t2p_l177_6943ff4e80_0.get()
        local_t2p_l178_3fae759af4_1 = local_t2p_l178_3fae759af4_1._value if not local_t2p_l178_3fae759af4_1._state else local_t2p_l178_3fae759af4_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4e87ec9ad5, unit_1aaeea0ca1e1, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4e87ec9ad5:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_e as unit_1aaeea0ca1e1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4e87ec9ad5 = True
    try:
        value_3 = local_t2p_l178_3fae759af4_1
        value_4 = local_t2p_l178_3fae759af4_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l177_6943ff4e80_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_6c118fef6c(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_6c118fef6c, invoke, clone, state._function_code(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_6c118fef6c), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_37f58fc7df = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_37f58fc7df(state, local_t2p_l179_3f91bb9e57_0, local_t2p_l180_1b5db7117d_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_37f58fc7df"
    if not _by_value:
        local_t2p_l179_3f91bb9e57_0 = local_t2p_l179_3f91bb9e57_0._value if not local_t2p_l179_3f91bb9e57_0._state else local_t2p_l179_3f91bb9e57_0.get()
        local_t2p_l180_1b5db7117d_1 = local_t2p_l180_1b5db7117d_1._value if not local_t2p_l180_1b5db7117d_1._state else local_t2p_l180_1b5db7117d_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_37f58fc7df, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_37f58fc7df:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_37f58fc7df = True
    try:
        value_3 = local_t2p_l180_1b5db7117d_1
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
        local_t2p_l181_d33c509333_4 = value_4
        value_6 = local_t2p_l181_d33c509333_4
        value_7 = "allSettled"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l182_cadb927072_9 = value_9
        value_11 = local_t2p_l181_d33c509333_4
        value_12 = local_t2p_l182_cadb927072_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l183_c8ce4b4dfb_13 = value_13
        value_15 = local_t2p_l183_c8ce4b4dfb_13
        value_16 = local_t2p_l181_d33c509333_4
        value_17 = local_t2p_l182_cadb927072_9
        value_18 = local_t2p_l180_1b5db7117d_1
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_18, "tasks_4054", True)
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_20], 1)
        local_t2p_l184_b59a86a168_21 = _Cell(value_21)
        value_23 = local_t2p_l184_b59a86a168_21
        value_24 = value_23
        value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_24, True)
        value_26 = value_25
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_26, True)
        value_28 = local_t2p_l180_1b5db7117d_1
        value_29 = local_t2p_l179_3f91bb9e57_0
        value_30 = _Cell(value_29)
        def value_31(capture0):
            def invoke(argument1):
                return fn_vendor_loader_src_config_tree_ts_t2p_asy_4e87ec9ad5(state, capture0, _Cell(argument1))
            def clone():
                value_32 = capture0._value if not capture0._state else capture0.get()
                value_33 = _Cell(value_32)
                return value_31(value_33)
            return _Function(fn_vendor_loader_src_config_tree_ts_t2p_asy_4e87ec9ad5, invoke, clone, state._function_code(fn_vendor_loader_src_config_tree_ts_t2p_asy_4e87ec9ad5), (state, capture0,))
        value_34 = value_31(value_30)
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_34, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_da3883ddac = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_da3883ddac(state, local_t2p_l275_13f950b6f8_0, local_t2p_l276_55f02fefb6_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_da3883ddac"
    if not _by_value:
        local_t2p_l275_13f950b6f8_0 = local_t2p_l275_13f950b6f8_0._value if not local_t2p_l275_13f950b6f8_0._state else local_t2p_l275_13f950b6f8_0.get()
        local_t2p_l276_55f02fefb6_1 = local_t2p_l276_55f02fefb6_1._value if not local_t2p_l276_55f02fefb6_1._state else local_t2p_l276_55f02fefb6_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_da3883ddac, unit_015e0cf98f5c, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_da3883ddac:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_a as unit_015e0cf98f5c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_da3883ddac = True
    try:
        value_3 = local_t2p_l276_55f02fefb6_1
        value_4 = local_t2p_l276_55f02fefb6_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "group_5563", True)
        local_t2p_l277_0aa4415d08_5 = value_5
        value_7 = local_t2p_l277_0aa4415d08_5
        value_8 = "create"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l278_ed361bf816_10 = value_10
        value_12 = local_t2p_l277_0aa4415d08_5
        value_13 = local_t2p_l278_ed361bf816_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l279_6d31a1df08_14 = value_14
        value_16 = local_t2p_l279_6d31a1df08_14
        value_17 = local_t2p_l277_0aa4415d08_5
        value_18 = local_t2p_l278_ed361bf816_10
        value_19 = local_t2p_l276_55f02fefb6_1
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_19, "options_5465", True)
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l280_ccb2842d97_22 = _Cell(value_22)
        value_24 = local_t2p_l280_ccb2842d97_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_25, True)
        value_27 = value_26
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_27, True)
        value_29 = local_t2p_l276_55f02fefb6_1
        value_30 = local_t2p_l275_13f950b6f8_0
        value_31 = _Cell(value_30)
        def value_32(capture0):
            def invoke(argument1):
                return unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_asy_73ea11424d(state, capture0, _Cell(argument1))
            def clone():
                value_33 = capture0._value if not capture0._state else capture0.get()
                value_34 = _Cell(value_33)
                return value_32(value_34)
            return _Function(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_asy_73ea11424d, invoke, clone, state._function_code(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_asy_73ea11424d), (state, capture0,))
        value_35 = value_32(value_31)
        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_29, value_35, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a867fa6434 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_a867fa6434(state, local_t2p_l435_db9aa165d2_0, local_t2p_l436_f9299e6a57_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_a867fa6434"
    if not _by_value:
        local_t2p_l435_db9aa165d2_0 = local_t2p_l435_db9aa165d2_0._value if not local_t2p_l435_db9aa165d2_0._state else local_t2p_l435_db9aa165d2_0.get()
        local_t2p_l436_f9299e6a57_1 = local_t2p_l436_f9299e6a57_1._value if not local_t2p_l436_f9299e6a57_1._state else local_t2p_l436_f9299e6a57_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a867fa6434, unit_3e7029cebb62, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a867fa6434:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_0 as unit_3e7029cebb62
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a867fa6434 = True
    try:
        value_3 = local_t2p_l436_f9299e6a57_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "source_6432", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "tree", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "store", True)
        value_7 = local_t2p_l436_f9299e6a57_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, "member_7278", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "options", True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "id", True)
        value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b(state, value_6, value_10, True, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        value_14 = local_t2p_l436_f9299e6a57_1
        value_15 = local_t2p_l435_db9aa165d2_0
        value_16 = _Cell(value_15)
        def value_17(capture0):
            def invoke(argument1):
                return unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_bc5c43c140(state, capture0, _Cell(argument1))
            def clone():
                value_18 = capture0._value if not capture0._state else capture0.get()
                value_19 = _Cell(value_18)
                return value_17(value_19)
            return _Function(unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_bc5c43c140, invoke, clone, state._function_code(unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_bc5c43c140), (state, capture0,))
        value_20 = value_17(value_16)
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a5bec4fea1 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_a5bec4fea1(state, local_t2p_l439_3c123da189_0, local_t2p_l440_8d797c0d3a_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_a5bec4fea1"
    if not _by_value:
        local_t2p_l439_3c123da189_0 = local_t2p_l439_3c123da189_0._value if not local_t2p_l439_3c123da189_0._state else local_t2p_l439_3c123da189_0.get()
        local_t2p_l440_8d797c0d3a_1 = local_t2p_l440_8d797c0d3a_1._value if not local_t2p_l440_8d797c0d3a_1._state else local_t2p_l440_8d797c0d3a_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a5bec4fea1, unit_a28d0c353178, unit_e7e08a2a10f5
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a5bec4fea1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_f as unit_e7e08a2a10f5
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a5bec4fea1 = True
    try:
        value_3 = local_t2p_l440_8d797c0d3a_1
        value_4 = local_t2p_l440_8d797c0d3a_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "member_7278", value_5, True)
        value_7 = local_t2p_l440_8d797c0d3a_1
        value_8 = local_t2p_l439_3c123da189_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_fb86319e41(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_fb86319e41, invoke, clone, state._function_code(unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_fb86319e41), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_14a970241f = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_14a970241f(state, local_t2p_l445_8af2c7bced_0, local_t2p_l446_a340583acc_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_14a970241f"
    if not _by_value:
        local_t2p_l445_8af2c7bced_0 = local_t2p_l445_8af2c7bced_0._value if not local_t2p_l445_8af2c7bced_0._state else local_t2p_l445_8af2c7bced_0.get()
        local_t2p_l446_a340583acc_1 = local_t2p_l446_a340583acc_1._value if not local_t2p_l446_a340583acc_1._state else local_t2p_l446_a340583acc_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_14a970241f, unit_1aaeea0ca1e1, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_14a970241f:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_e as unit_1aaeea0ca1e1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_14a970241f = True
    try:
        value_3 = local_t2p_l446_a340583acc_1
        value_4 = local_t2p_l446_a340583acc_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829(state, value_3, value_5, "moved is not iterable", True)
        value_7 = local_t2p_l446_a340583acc_1
        value_8 = local_t2p_l445_8af2c7bced_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_7eec5b5875(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_7eec5b5875, invoke, clone, state._function_code(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_7eec5b5875), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_35224948ba = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_35224948ba(state, local_t2p_l471_c83676c4ec_0, local_t2p_l472_0e053d156a_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_35224948ba"
    if not _by_value:
        local_t2p_l471_c83676c4ec_0 = local_t2p_l471_c83676c4ec_0._value if not local_t2p_l471_c83676c4ec_0._state else local_t2p_l471_c83676c4ec_0.get()
        local_t2p_l472_0e053d156a_1 = local_t2p_l472_0e053d156a_1._value if not local_t2p_l472_0e053d156a_1._state else local_t2p_l472_0e053d156a_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_35224948ba, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_b3bec980459e, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_35224948ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_1 as unit_b3bec980459e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_35224948ba = True
    try:
        value_3 = local_t2p_l472_0e053d156a_1
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
        value_5 = "entry "
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
        value_7 = local_t2p_l472_0e053d156a_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, "id_6850", True)
        value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_8, True)
        value_10 = " already exists in the target tree"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_9, value_11, True)
        value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_6, value_12, True)
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_14], 1)
        local_t2p_l473_c953517ffb_15 = _Cell(value_15)
        value_17 = local_t2p_l473_c953517ffb_15
        value_18 = value_17
        value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_4, value_18, True)
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_19, True)
        value_21 = local_t2p_l472_0e053d156a_1
        value_22 = local_t2p_l471_c83676c4ec_0
        value_23 = _Cell(value_22)
        def value_24(capture0):
            def invoke(argument1):
                return unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_c379a1eb93(state, capture0, _Cell(argument1))
            def clone():
                value_25 = capture0._value if not capture0._state else capture0.get()
                value_26 = _Cell(value_25)
                return value_24(value_26)
            return _Function(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_c379a1eb93, invoke, clone, state._function_code(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_c379a1eb93), (state, capture0,))
        value_27 = value_24(value_23)
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_21, value_27, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_33eb06f6b8 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_33eb06f6b8(state, local_t2p_l485_5c45851d91_0, local_t2p_l486_cac44bebe9_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_33eb06f6b8"
    if not _by_value:
        local_t2p_l485_5c45851d91_0 = local_t2p_l485_5c45851d91_0._value if not local_t2p_l485_5c45851d91_0._state else local_t2p_l485_5c45851d91_0.get()
        local_t2p_l486_cac44bebe9_1 = local_t2p_l486_cac44bebe9_1._value if not local_t2p_l486_cac44bebe9_1._state else local_t2p_l486_cac44bebe9_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_33eb06f6b8, unit_285ef597c7ac, unit_73e301235121, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_33eb06f6b8:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_8 as unit_285ef597c7ac
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_33eb06f6b8 = True
    try:
        value_3 = local_t2p_l486_cac44bebe9_1
        value_4 = local_t2p_l486_cac44bebe9_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_5, True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_3, "@t2:async:6848:6854:objectPattern", value_6, True)
        value_8 = local_t2p_l486_cac44bebe9_1
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNewArguments_7692_a040473dd3(state, value_8, "@t2:async:6848:6854:excludedKeys", True)
        value_10 = local_t2p_l486_cac44bebe9_1
        value_11 = local_t2p_l485_5c45851d91_0
        value_12 = _Cell(value_11)
        def value_13(capture0):
            def invoke(argument1):
                return unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_9d9c0d10bc(state, capture0, _Cell(argument1))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                return value_13(value_15)
            return _Function(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_9d9c0d10bc, invoke, clone, state._function_code(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_9d9c0d10bc), (state, capture0,))
        value_16 = value_13(value_12)
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_16, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_1ff288f62c = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_1ff288f62c(state, local_t2p_l501_1fb8749e80_0, local_t2p_l502_99e128b1e4_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_1ff288f62c"
    if not _by_value:
        local_t2p_l501_1fb8749e80_0 = local_t2p_l501_1fb8749e80_0._value if not local_t2p_l501_1fb8749e80_0._state else local_t2p_l501_1fb8749e80_0.get()
        local_t2p_l502_99e128b1e4_1 = local_t2p_l502_99e128b1e4_1._value if not local_t2p_l502_99e128b1e4_1._state else local_t2p_l502_99e128b1e4_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_1ff288f62c, unit_285ef597c7ac, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_1ff288f62c:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_8 as unit_285ef597c7ac
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_1ff288f62c = True
    try:
        value_3 = local_t2p_l502_99e128b1e4_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "member_6815", "member", False, True)
        value_5 = local_t2p_l502_99e128b1e4_1
        value_6 = local_t2p_l501_1fb8749e80_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_10318f1906(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_10318f1906, invoke, clone, state._function_code(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_10318f1906), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_377de68bd8 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_377de68bd8(state, local_t2p_l534_4bfc2a95c8_0, local_t2p_l535_ce7ac7303c_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_377de68bd8"
    if not _by_value:
        local_t2p_l534_4bfc2a95c8_0 = local_t2p_l534_4bfc2a95c8_0._value if not local_t2p_l534_4bfc2a95c8_0._state else local_t2p_l534_4bfc2a95c8_0.get()
        local_t2p_l535_ce7ac7303c_1 = local_t2p_l535_ce7ac7303c_1._value if not local_t2p_l535_ce7ac7303c_1._state else local_t2p_l535_ce7ac7303c_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_377de68bd8, unit_232313f05355, unit_285ef597c7ac, unit_51fda80c043a, unit_5f1acd6a945c, unit_74c57addc6ff, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f0ba9b9a908a, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_377de68bd8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_8 as unit_285ef597c7ac
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.loader.src.config import entry_b2658ad0dc as unit_74c57addc6ff
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_377de68bd8 = True
    try:
        value_3 = local_t2p_l535_ce7ac7303c_1
        value_4 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7
        value_4 = value_4._value if not value_4._state else value_4.get()
        value_5 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_4, "validateOptions", "validateOptions", True)
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = state.global_vendor_loader_src_config_entry_ts_t2p_mo_d3ca4d3e8b
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_7, "Entry", "Entry", True)
        local_t2p_l536_9efe786c56_8 = value_8
        value_10 = local_t2p_l536_9efe786c56_8
        value_11 = "merge"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l537_b6bbef3564_13 = value_13
        value_15 = local_t2p_l536_9efe786c56_8
        value_16 = local_t2p_l537_b6bbef3564_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l538_5b7157ca52_17 = value_17
        value_19 = local_t2p_l538_5b7157ca52_17
        value_20 = local_t2p_l536_9efe786c56_8
        value_21 = local_t2p_l537_b6bbef3564_13
        value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l539_8d81df9e6d_22 = value_22
        value_24 = local_t2p_l539_8d81df9e6d_22
        value_25 = local_t2p_l535_ce7ac7303c_1
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_25, "legacy_6464", True)
        value_27 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_24, value_26, True)
        value_28 = local_t2p_l539_8d81df9e6d_22
        value_29 = value_28
        value_30 = _Cell(value_29)
        value_31 = local_t2p_l535_ce7ac7303c_1
        value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_31, "options_6298", True)
        value_33 = _Cell(value_32)
        value_34 = _Vector([value_30, value_33], 2)
        local_t2p_l540_bee0969299_34 = _Cell(value_34)
        value_36 = local_t2p_l540_bee0969299_34
        value_37 = value_36
        value_38 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_37, True)
        value_39 = value_38
        value_40 = _Cell(value_39)
        value_41 = local_t2p_l534_4bfc2a95c8_0
        value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_41, "EntryTree", True)
        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, "sep", True)
        value_44 = _Cell(value_43)
        value_45 = True
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_45,))
        value_47 = _Cell(value_46)
        value_48 = _Vector([value_40, value_44, value_47], 3)
        local_t2p_l541_21c83f85b0_48 = _Cell(value_48)
        value_50 = local_t2p_l541_21c83f85b0_48
        value_51 = value_50
        value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_5, value_6, value_51, "validateOptions", True, True)
        value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_52, True)
        value_54 = local_t2p_l535_ce7ac7303c_1
        value_55 = local_t2p_l534_4bfc2a95c8_0
        value_56 = _Cell(value_55)
        def value_57(capture0):
            def invoke(argument1):
                return unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_012c2fbaba(state, capture0, _Cell(argument1))
            def clone():
                value_58 = capture0._value if not capture0._state else capture0.get()
                value_59 = _Cell(value_58)
                return value_57(value_59)
            return _Function(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_012c2fbaba, invoke, clone, state._function_code(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_012c2fbaba), (state, capture0,))
        value_60 = value_57(value_56)
        value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_54, value_60, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_1956ee117e = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_1956ee117e(state, local_t2p_l549_ee579b0f4e_0, local_t2p_l550_f2642d36b1_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_1956ee117e"
    if not _by_value:
        local_t2p_l549_ee579b0f4e_0 = local_t2p_l549_ee579b0f4e_0._value if not local_t2p_l549_ee579b0f4e_0._state else local_t2p_l549_ee579b0f4e_0.get()
        local_t2p_l550_f2642d36b1_1 = local_t2p_l550_f2642d36b1_1._value if not local_t2p_l550_f2642d36b1_1._state else local_t2p_l550_f2642d36b1_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_1956ee117e, unit_4ff413ae5149, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_1956ee117e:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_d as unit_4ff413ae5149
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_1956ee117e = True
    try:
        value_3 = local_t2p_l550_f2642d36b1_1
        value_4 = local_t2p_l550_f2642d36b1_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "entry_6397", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "parent", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_6, True)
        value_8 = local_t2p_l550_f2642d36b1_1
        value_9 = local_t2p_l549_ee579b0f4e_0
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1):
                return unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_0ace2cd396(state, capture0, _Cell(argument1))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                return value_11(value_13)
            return _Function(unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_0ace2cd396, invoke, clone, state._function_code(unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_0ace2cd396), (state, capture0,))
        value_14 = value_11(value_10)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_1c71646800 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_1c71646800(state, local_t2p_l559_2c535902bc_0, local_t2p_l560_5d6fc149fa_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_1c71646800"
    if not _by_value:
        local_t2p_l559_2c535902bc_0 = local_t2p_l559_2c535902bc_0._value if not local_t2p_l559_2c535902bc_0._state else local_t2p_l559_2c535902bc_0.get()
        local_t2p_l560_5d6fc149fa_1 = local_t2p_l560_5d6fc149fa_1._value if not local_t2p_l560_5d6fc149fa_1._state else local_t2p_l560_5d6fc149fa_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_1c71646800, unit_4ff413ae5149, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_1c71646800:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_d as unit_4ff413ae5149
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_1c71646800 = True
    try:
        value_3 = local_t2p_l560_5d6fc149fa_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "entry_6397", "entry", False, True)
        value_5 = local_t2p_l560_5d6fc149fa_1
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_5, "source_6432", "source", False, True)
        value_7 = local_t2p_l560_5d6fc149fa_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_7, "legacy_6464", "legacy", False, True)
        value_9 = local_t2p_l560_5d6fc149fa_1
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_9, "issues_6504", "issues", False, True)
        value_11 = local_t2p_l560_5d6fc149fa_1
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_11, "task_7660", "task", False, True)
        value_13 = local_t2p_l560_5d6fc149fa_1
        value_14 = local_t2p_l559_2c535902bc_0
        value_15 = _Cell(value_14)
        def value_16(capture0):
            def invoke(argument1):
                return unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_ef4b6a92b1(state, capture0, _Cell(argument1))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _Cell(value_17)
                return value_16(value_18)
            return _Function(unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_ef4b6a92b1, invoke, clone, state._function_code(unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_ef4b6a92b1), (state, capture0,))
        value_19 = value_16(value_15)
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_19, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f6352774c3 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_f6352774c3(state, local_t2p_l575_47f4bb310b_0, local_t2p_l576_40d0b7954d_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_f6352774c3"
    if not _by_value:
        local_t2p_l575_47f4bb310b_0 = local_t2p_l575_47f4bb310b_0._value if not local_t2p_l575_47f4bb310b_0._state else local_t2p_l575_47f4bb310b_0.get()
        local_t2p_l576_40d0b7954d_1 = local_t2p_l576_40d0b7954d_1._value if not local_t2p_l576_40d0b7954d_1._state else local_t2p_l576_40d0b7954d_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f6352774c3, unit_a28d0c353178, unit_e7e08a2a10f5
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f6352774c3:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_f as unit_e7e08a2a10f5
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f6352774c3 = True
    try:
        value_3 = local_t2p_l576_40d0b7954d_1
        value_4 = local_t2p_l576_40d0b7954d_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "@t2:async:6286:6296:parameterInput", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l576_40d0b7954d_1
        value_8 = local_t2p_l575_47f4bb310b_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_670f50e49c(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_670f50e49c, invoke, clone, state._function_code(unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_670f50e49c), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_df9c35d670 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_df9c35d670(state, local_t2p_l630_3cf3c6f06c_0, local_t2p_l631_a651988f89_1, local_t2p_l632_8be0073996_2, local_t2p_l633_e0a42c7c9f_3, local_t2p_l634_a026369f9e_4, local_t2p_l635_82f0ee5a18_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_df9c35d670"
    if not _by_value:
        local_t2p_l630_3cf3c6f06c_0 = local_t2p_l630_3cf3c6f06c_0._value if not local_t2p_l630_3cf3c6f06c_0._state else local_t2p_l630_3cf3c6f06c_0.get()
        local_t2p_l631_a651988f89_1 = local_t2p_l631_a651988f89_1._value if not local_t2p_l631_a651988f89_1._state else local_t2p_l631_a651988f89_1.get()
        local_t2p_l632_8be0073996_2 = local_t2p_l632_8be0073996_2._value if not local_t2p_l632_8be0073996_2._state else local_t2p_l632_8be0073996_2.get()
        local_t2p_l633_e0a42c7c9f_3 = local_t2p_l633_e0a42c7c9f_3._value if not local_t2p_l633_e0a42c7c9f_3._state else local_t2p_l633_e0a42c7c9f_3.get()
        local_t2p_l634_a026369f9e_4 = local_t2p_l634_a026369f9e_4._value if not local_t2p_l634_a026369f9e_4._state else local_t2p_l634_a026369f9e_4.get()
        local_t2p_l635_82f0ee5a18_5 = local_t2p_l635_82f0ee5a18_5._value if not local_t2p_l635_82f0ee5a18_5._state else local_t2p_l635_82f0ee5a18_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_df9c35d670, unit_4ff413ae5149, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_df9c35d670:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_d as unit_4ff413ae5149
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_df9c35d670 = True
    try:
        value_7 = local_t2p_l635_82f0ee5a18_5
        value_8 = local_t2p_l635_82f0ee5a18_5
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8, True)
        value_10 = local_t2p_l630_3cf3c6f06c_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l631_a651988f89_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l632_8be0073996_2
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l633_e0a42c7c9f_3
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l634_a026369f9e_4
        value_19 = _Cell(value_18)
        def value_20(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_4921248531(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_21 = capture0._value if not capture0._state else capture0.get()
                value_22 = _storage._copy_e18b50ad06c684(value_21, True)
                value_23 = _Cell(value_22)
                value_24 = capture1._value if not capture1._state else capture1.get()
                value_25 = _Cell(value_24)
                value_26 = capture2._value if not capture2._state else capture2.get()
                value_27 = _Cell(value_26)
                value_28 = capture3._value if not capture3._state else capture3.get()
                value_29 = _Cell(value_28)
                value_30 = capture4._value if not capture4._state else capture4.get()
                value_31 = _Cell(value_30)
                return value_20(value_23, value_25, value_27, value_29, value_31)
            return _Function(unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_4921248531, invoke, clone, state._function_code(unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_4921248531), (state, capture0, capture1, capture2, capture3, capture4,))
        value_32 = value_20(value_11, value_13, value_15, value_17, value_19)
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_7, value_9, value_32, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_388e90d2f5 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_388e90d2f5(state, local_t2p_l652_5894f26a25_0, local_t2p_l653_07b27e793e_1, local_t2p_l654_678a640f03_2, local_t2p_l655_353af15445_3, local_t2p_l656_cd98ff9fb5_4, local_t2p_l657_7d4f4a1a81_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_388e90d2f5"
    if not _by_value:
        local_t2p_l652_5894f26a25_0 = local_t2p_l652_5894f26a25_0._value if not local_t2p_l652_5894f26a25_0._state else local_t2p_l652_5894f26a25_0.get()
        local_t2p_l653_07b27e793e_1 = local_t2p_l653_07b27e793e_1._value if not local_t2p_l653_07b27e793e_1._state else local_t2p_l653_07b27e793e_1.get()
        local_t2p_l654_678a640f03_2 = local_t2p_l654_678a640f03_2._value if not local_t2p_l654_678a640f03_2._state else local_t2p_l654_678a640f03_2.get()
        local_t2p_l655_353af15445_3 = local_t2p_l655_353af15445_3._value if not local_t2p_l655_353af15445_3._state else local_t2p_l655_353af15445_3.get()
        local_t2p_l656_cd98ff9fb5_4 = local_t2p_l656_cd98ff9fb5_4._value if not local_t2p_l656_cd98ff9fb5_4._state else local_t2p_l656_cd98ff9fb5_4.get()
        local_t2p_l657_7d4f4a1a81_5 = local_t2p_l657_7d4f4a1a81_5._value if not local_t2p_l657_7d4f4a1a81_5._state else local_t2p_l657_7d4f4a1a81_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_388e90d2f5, unit_a28d0c353178, unit_ebc3f4144a38
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_388e90d2f5:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_4 as unit_ebc3f4144a38
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_388e90d2f5 = True
    try:
        value_7 = local_t2p_l657_7d4f4a1a81_5
        value_8 = local_t2p_l652_5894f26a25_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l653_07b27e793e_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l654_678a640f03_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l655_353af15445_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l656_cd98ff9fb5_4
        value_17 = _Cell(value_16)
        def value_18(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_asy_24699d12e6(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_19 = capture0._value if not capture0._state else capture0.get()
                value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                value_21 = _Cell(value_20)
                value_22 = capture1._value if not capture1._state else capture1.get()
                value_23 = _Cell(value_22)
                value_24 = capture2._value if not capture2._state else capture2.get()
                value_25 = _Cell(value_24)
                value_26 = capture3._value if not capture3._state else capture3.get()
                value_27 = _Cell(value_26)
                value_28 = capture4._value if not capture4._state else capture4.get()
                value_29 = _Cell(value_28)
                return value_18(value_21, value_23, value_25, value_27, value_29)
            return _Function(unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_asy_24699d12e6, invoke, clone, state._function_code(unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_asy_24699d12e6), (state, capture0, capture1, capture2, capture3, capture4,))
        value_30 = value_18(value_9, value_11, value_13, value_15, value_17)
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_30, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_41cf0c70b1 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_41cf0c70b1(state, local_t2p_l831_ccd751c3fb_0, local_t2p_l832_11000a4a39_1, local_t2p_l833_1647a4a6e9_2, local_t2p_l834_20f6b72b5c_3, local_t2p_l835_11a38ffe53_4, local_t2p_l836_70b0063153_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_41cf0c70b1"
    if not _by_value:
        local_t2p_l831_ccd751c3fb_0 = local_t2p_l831_ccd751c3fb_0._value if not local_t2p_l831_ccd751c3fb_0._state else local_t2p_l831_ccd751c3fb_0.get()
        local_t2p_l832_11000a4a39_1 = local_t2p_l832_11000a4a39_1._value if not local_t2p_l832_11000a4a39_1._state else local_t2p_l832_11000a4a39_1.get()
        local_t2p_l833_1647a4a6e9_2 = local_t2p_l833_1647a4a6e9_2._value if not local_t2p_l833_1647a4a6e9_2._state else local_t2p_l833_1647a4a6e9_2.get()
        local_t2p_l834_20f6b72b5c_3 = local_t2p_l834_20f6b72b5c_3._value if not local_t2p_l834_20f6b72b5c_3._state else local_t2p_l834_20f6b72b5c_3.get()
        local_t2p_l835_11a38ffe53_4 = local_t2p_l835_11a38ffe53_4._value if not local_t2p_l835_11a38ffe53_4._state else local_t2p_l835_11a38ffe53_4.get()
        local_t2p_l836_70b0063153_5 = local_t2p_l836_70b0063153_5._value if not local_t2p_l836_70b0063153_5._state else local_t2p_l836_70b0063153_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_41cf0c70b1, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_940be905919c, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_41cf0c70b1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_6 as unit_940be905919c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_41cf0c70b1 = True
    try:
        value_7 = local_t2p_l836_70b0063153_5
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, "info_9022", True)
        local_t2p_l837_b176fe1916_8 = value_8
        value_10 = "offset"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        local_t2p_l838_d87e7a1018_11 = value_11
        value_13 = local_t2p_l837_b176fe1916_8
        value_14 = local_t2p_l838_d87e7a1018_11
        value_15 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_13, value_14, True)
        local_t2p_l839_a396722b54_15 = value_15
        value_17 = local_t2p_l839_a396722b54_15
        value_18 = 3.0
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_18,))
        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_17, value_19, True)
        local_t2p_l840_306f836722_20 = value_20
        value_22 = local_t2p_l837_b176fe1916_8
        value_23 = local_t2p_l838_d87e7a1018_11
        value_24 = local_t2p_l840_306f836722_20
        value_25 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_22, value_23, value_24, True, True)
        value_26 = local_t2p_l840_306f836722_20
        value_27 = value_26
        value_28 = value_27
        value_29 = value_28
        value_30 = local_t2p_l836_70b0063153_5
        value_31 = local_t2p_l831_ccd751c3fb_0
        value_32 = _Cell(value_31)
        value_33 = local_t2p_l832_11000a4a39_1
        value_34 = _Cell(value_33)
        value_35 = local_t2p_l833_1647a4a6e9_2
        value_36 = _Cell(value_35)
        value_37 = local_t2p_l834_20f6b72b5c_3
        value_38 = _Cell(value_37)
        value_39 = local_t2p_l835_11a38ffe53_4
        value_40 = _Cell(value_39)
        def value_41(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_b8a3540b72(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_42 = capture0._value if not capture0._state else capture0.get()
                value_43 = _storage._copy_e18b50ad06c684(value_42, True)
                value_44 = _Cell(value_43)
                value_45 = capture1._value if not capture1._state else capture1.get()
                value_46 = _Cell(value_45)
                value_47 = capture2._value if not capture2._state else capture2.get()
                value_48 = _Cell(value_47)
                value_49 = capture3._value if not capture3._state else capture3.get()
                value_50 = _Cell(value_49)
                value_51 = capture4._value if not capture4._state else capture4.get()
                value_52 = _Cell(value_51)
                return value_41(value_44, value_46, value_48, value_50, value_52)
            return _Function(unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_b8a3540b72, invoke, clone, state._function_code(unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_asy_b8a3540b72), (state, capture0, capture1, capture2, capture3, capture4,))
        value_53 = value_41(value_32, value_34, value_36, value_38, value_40)
        value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_30, value_53, True)
        return None
    except _Return as returned:
        return returned.value
