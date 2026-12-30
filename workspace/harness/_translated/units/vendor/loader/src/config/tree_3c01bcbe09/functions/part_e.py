# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_b5c6eb2e5b = False
def fn_vendor_loader_src_config_tree_ts_t2p_mod_b5c6eb2e5b(state):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_mod_b5c6eb2e5b"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_b5c6eb2e5b, unit_015e0cf98f5c, unit_02e8c38ac988, unit_3e7029cebb62, unit_5f1acd6a945c
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_b5c6eb2e5b:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_a as unit_015e0cf98f5c
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_0 as unit_3e7029cebb62
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_b5c6eb2e5b = True
    try:
        value_1 = state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_exp_657f01d0b5(state)
            def clone():
                return value_2()
            return _Function(unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_exp_657f01d0b5, invoke, clone, state._function_code(unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_exp_657f01d0b5), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "ModuleNotFoundError", value_1, "ModuleNotFoundError_1303", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360
        value_6 = value_6._value if not value_6._state else value_6.get()
        def value_7():
            def invoke():
                return unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_exp_702b5d4d5c(state)
            def clone():
                return value_7()
            return _Function(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_exp_702b5d4d5c, invoke, clone, state._function_code(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_exp_702b5d4d5c), (state, ))
        value_8 = value_7()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "EntryTree", value_6, "EntryTree_3027", value_8, True)
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_5, value_10], 2)
        local_t2p_l73_0c46b7f83c_11 = _Cell(value_11)
        value_13 = local_t2p_l73_0c46b7f83c_11
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_6484732609 = False
def fn_vendor_loader_src_config_tree_ts_t2p_gen_6484732609(state, local_t2p_l118_0f6ac37989_0, local_t2p_l119_ee62bc8e3f_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_gen_6484732609"
    if not _by_value:
        local_t2p_l118_0f6ac37989_0 = local_t2p_l118_0f6ac37989_0._value if not local_t2p_l118_0f6ac37989_0._state else local_t2p_l118_0f6ac37989_0.get()
        local_t2p_l119_ee62bc8e3f_1 = local_t2p_l119_ee62bc8e3f_1._value if not local_t2p_l119_ee62bc8e3f_1._state else local_t2p_l119_ee62bc8e3f_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_6484732609, unit_a28d0c353178, unit_b3bec980459e
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_6484732609:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_1 as unit_b3bec980459e
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_6484732609 = True
    try:
        value_3 = local_t2p_l119_ee62bc8e3f_1
        value_4 = local_t2p_l119_ee62bc8e3f_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "entry_3582", value_5, True)
        value_7 = local_t2p_l119_ee62bc8e3f_1
        value_8 = local_t2p_l118_0f6ac37989_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_gen_ff0bcde348(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_gen_ff0bcde348, invoke, clone, state._function_code(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_gen_ff0bcde348), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6c118fef6c = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_6c118fef6c(state, local_t2p_l175_9a4619eb6b_0, local_t2p_l176_e12fe5541c_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_6c118fef6c"
    if not _by_value:
        local_t2p_l175_9a4619eb6b_0 = local_t2p_l175_9a4619eb6b_0._value if not local_t2p_l175_9a4619eb6b_0._state else local_t2p_l175_9a4619eb6b_0.get()
        local_t2p_l176_e12fe5541c_1 = local_t2p_l176_e12fe5541c_1._value if not local_t2p_l176_e12fe5541c_1._state else local_t2p_l176_e12fe5541c_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6c118fef6c, unit_76d469c7caf5, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6c118fef6c:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_2 as unit_76d469c7caf5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_6c118fef6c = True
    try:
        value_3 = local_t2p_l176_e12fe5541c_1
        value_4 = True
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_4,))
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l176_e12fe5541c_1
        value_8 = local_t2p_l175_9a4619eb6b_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_25c1b44385(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_25c1b44385, invoke, clone, state._function_code(unit_76d469c7caf5.fn_vendor_loader_src_config_tree_ts_t2p_asy_25c1b44385), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_d509a35232 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_d509a35232(state, local_t2p_l191_cb775d94fb_0, local_t2p_l192_b4c235048b_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_d509a35232"
    if not _by_value:
        local_t2p_l191_cb775d94fb_0 = local_t2p_l191_cb775d94fb_0._value if not local_t2p_l191_cb775d94fb_0._state else local_t2p_l191_cb775d94fb_0.get()
        local_t2p_l192_b4c235048b_1 = local_t2p_l192_b4c235048b_1._value if not local_t2p_l192_b4c235048b_1._state else local_t2p_l192_b4c235048b_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_d509a35232, unit_285ef597c7ac, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_d509a35232:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_8 as unit_285ef597c7ac
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_d509a35232 = True
    try:
        value_3 = local_t2p_l192_b4c235048b_1
        value_4 = local_t2p_l192_b4c235048b_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "tasks_4054", value_5, True)
        value_7 = local_t2p_l192_b4c235048b_1
        value_8 = local_t2p_l191_cb775d94fb_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_b14a05d68c(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_b14a05d68c, invoke, clone, state._function_code(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_b14a05d68c), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_met_5380d8489c = False
def fn_vendor_loader_src_config_tree_ts_t2p_met_5380d8489c(state, local_t2p_l210_0f00f135c2_0, local_t2p_l211_804722c2e7_1, local_t2p_l212_c44a312e45_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_met_5380d8489c"
    if not _by_value:
        local_t2p_l211_804722c2e7_1 = local_t2p_l211_804722c2e7_1._value if not local_t2p_l211_804722c2e7_1._state else local_t2p_l211_804722c2e7_1.get()
        local_t2p_l212_c44a312e45_2 = local_t2p_l212_c44a312e45_2._value if not local_t2p_l212_c44a312e45_2._state else local_t2p_l212_c44a312e45_2.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_5380d8489c, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_5380d8489c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_5380d8489c = True
    try:
        value_4 = local_t2p_l212_c44a312e45_2
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "id", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_5, True)
        value_7 = not (value_6)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_9, True)
        if value_10:
            local_t2p_l213_82c75efeee_10 = True
            while True:
                value_12 = local_t2p_l213_82c75efeee_10
                value_13 = value_12
                if not value_12:
                    value_14 = local_t2p_l211_804722c2e7_1
                    value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "store", True)
                    value_16 = local_t2p_l212_c44a312e45_2
                    value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "id", True)
                    value_18 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_15, value_17, True)
                    value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_18, True)
                    value_13 = value_19
                value_20 = value_13
                if not value_20:
                    break
                try:
                    local_t2p_l213_82c75efeee_10 = False
                    value_21 = local_t2p_l212_c44a312e45_2
                    local_t2p_l214_0cab2ba1c0_21 = value_21
                    value_23 = "id"
                    value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
                    local_t2p_l215_d22d0faa12_24 = value_24
                    def value_26():
                        nonlocal local_t2p_l211_804722c2e7_1, local_t2p_l212_c44a312e45_2, local_t2p_l213_82c75efeee_10
                        value_27 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Math", True, True)
                        local_t2p_l216_8c17a7d239_27 = value_27
                        value_29 = local_t2p_l216_8c17a7d239_27
                        value_30 = "random"
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
                        local_t2p_l217_b4ca42f6f8_32 = value_32
                        value_34 = local_t2p_l216_8c17a7d239_27
                        value_35 = local_t2p_l217_b4ca42f6f8_32
                        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
                        local_t2p_l218_d0778f7314_36 = value_36
                        value_38 = local_t2p_l218_d0778f7314_36
                        value_39 = local_t2p_l216_8c17a7d239_27
                        value_40 = local_t2p_l217_b4ca42f6f8_32
                        value_41 = _Vector([], 0)
                        local_t2p_l219_02df5149c4_41 = _Cell(value_41)
                        value_43 = local_t2p_l219_02df5149c4_41
                        value_44 = value_43
                        value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_44, True)
                        value_46 = value_45
                        return value_46
                    value_47 = value_26()
                    local_t2p_l220_e44eb8cb0e_47 = value_47
                    value_49 = local_t2p_l220_e44eb8cb0e_47
                    value_50 = "toString"
                    value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
                    value_52 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_49, value_51, True)
                    local_t2p_l221_d6c300ab65_52 = value_52
                    value_54 = local_t2p_l220_e44eb8cb0e_47
                    value_55 = local_t2p_l221_d6c300ab65_52
                    value_56 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_54, value_55, True)
                    local_t2p_l222_6f0d581dde_56 = value_56
                    value_58 = local_t2p_l222_6f0d581dde_56
                    value_59 = local_t2p_l220_e44eb8cb0e_47
                    value_60 = local_t2p_l221_d6c300ab65_52
                    def value_61():
                        nonlocal local_t2p_l211_804722c2e7_1, local_t2p_l212_c44a312e45_2, local_t2p_l213_82c75efeee_10
                        value_62 = 16.0
                        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_62,))
                        value_64 = _Cell(value_63)
                        value_65 = _Vector([value_64], 1)
                        local_t2p_l223_5ab93ccfa9_65 = _Cell(value_65)
                        value_67 = local_t2p_l223_5ab93ccfa9_65
                        value_68 = value_67
                        return value_68
                    value_69 = value_61()
                    value_70 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_58, value_59, value_60, value_69, True)
                    value_71 = value_70
                    local_t2p_l224_cf6aece5de_71 = value_71
                    value_73 = local_t2p_l224_cf6aece5de_71
                    value_74 = "slice"
                    value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
                    value_76 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_73, value_75, True)
                    local_t2p_l225_a8efe57cb0_76 = value_76
                    value_78 = local_t2p_l224_cf6aece5de_71
                    value_79 = local_t2p_l225_a8efe57cb0_76
                    value_80 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_78, value_79, True)
                    local_t2p_l226_6c9e9c148d_80 = value_80
                    value_82 = local_t2p_l226_6c9e9c148d_80
                    value_83 = local_t2p_l224_cf6aece5de_71
                    value_84 = local_t2p_l225_a8efe57cb0_76
                    value_85 = 2.0
                    value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_85,))
                    value_87 = _Cell(value_86)
                    value_88 = 10.0
                    value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_88,))
                    value_90 = _Cell(value_89)
                    value_91 = _Vector([value_87, value_90], 2)
                    local_t2p_l227_2d4d13c241_91 = _Cell(value_91)
                    value_93 = local_t2p_l227_2d4d13c241_91
                    value_94 = value_93
                    value_95 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_82, value_83, value_84, value_94, True)
                    value_96 = value_95
                    local_t2p_l228_6a7fb1bc94_96 = value_96
                    value_98 = local_t2p_l214_0cab2ba1c0_21
                    value_99 = local_t2p_l215_d22d0faa12_24
                    value_100 = local_t2p_l228_6a7fb1bc94_96
                    value_101 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_98, value_99, value_100, True, True)
                    value_102 = local_t2p_l228_6a7fb1bc94_96
                    value_103 = value_102
                    value_104 = value_103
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
            pass
        value_105 = local_t2p_l212_c44a312e45_2
        value_106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_105, "id", True)
        return value_106
        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_107
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_063235abd7 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_063235abd7(state, local_t2p_l271_bf8de92c10_0, local_t2p_l272_de3e04135b_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_063235abd7"
    if not _by_value:
        local_t2p_l272_de3e04135b_1 = local_t2p_l272_de3e04135b_1._value if not local_t2p_l272_de3e04135b_1._state else local_t2p_l272_de3e04135b_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_063235abd7, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_063235abd7:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_063235abd7 = True
    try:
        value_3 = local_t2p_l272_de3e04135b_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a5c7e61938 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_a5c7e61938(state, local_t2p_l281_864fd093f5_0, local_t2p_l282_eccd916f33_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_a5c7e61938"
    if not _by_value:
        local_t2p_l281_864fd093f5_0 = local_t2p_l281_864fd093f5_0._value if not local_t2p_l281_864fd093f5_0._state else local_t2p_l281_864fd093f5_0.get()
        local_t2p_l282_eccd916f33_1 = local_t2p_l282_eccd916f33_1._value if not local_t2p_l282_eccd916f33_1._state else local_t2p_l282_eccd916f33_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a5c7e61938, unit_11f35dc89608, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a5c7e61938:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_3 as unit_11f35dc89608
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_a5c7e61938 = True
    try:
        value_3 = local_t2p_l282_eccd916f33_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "group_5563", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "tree", True)
        local_t2p_l283_a60f7df81f_5 = value_5
        value_7 = local_t2p_l283_a60f7df81f_5
        value_8 = "commit"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l284_dfa7d30a39_10 = value_10
        value_12 = local_t2p_l283_a60f7df81f_5
        value_13 = local_t2p_l284_dfa7d30a39_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l285_2425caa580_14 = value_14
        value_16 = local_t2p_l285_2425caa580_14
        value_17 = local_t2p_l283_a60f7df81f_5
        value_18 = local_t2p_l284_dfa7d30a39_10
        value_19 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l286_8dc26dbca8_19 = value_19
        value_21 = local_t2p_l286_8dc26dbca8_19
        value_22 = local_t2p_l282_eccd916f33_1
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, "id_5734", True)
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "id", value_23, True)
        value_25 = local_t2p_l286_8dc26dbca8_19
        value_26 = local_t2p_l282_eccd916f33_1
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_26, "group_5563", True)
        value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_25, "group", value_27, True)
        value_29 = local_t2p_l286_8dc26dbca8_19
        value_30 = local_t2p_l282_eccd916f33_1
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_30, "options_5465", True)
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_29, "options", value_31, True)
        value_33 = local_t2p_l286_8dc26dbca8_19
        value_34 = value_33
        value_35 = _Cell(value_34)
        value_36 = _Vector([value_35], 1)
        local_t2p_l287_01dde00aec_36 = _Cell(value_36)
        value_38 = local_t2p_l287_01dde00aec_36
        value_39 = value_38
        value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_39, True)
        value_41 = value_40
        value_42 = local_t2p_l282_eccd916f33_1
        value_43 = local_t2p_l281_864fd093f5_0
        value_44 = _Cell(value_43)
        def value_45(capture0):
            def invoke(argument1):
                return unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_da3883ddac(state, capture0, _Cell(argument1))
            def clone():
                value_46 = capture0._value if not capture0._state else capture0.get()
                value_47 = _Cell(value_46)
                return value_45(value_47)
            return _Function(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_da3883ddac, invoke, clone, state._function_code(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_da3883ddac), (state, capture0,))
        value_48 = value_45(value_44)
        value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_42, value_48, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c4dd0d17cc = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_c4dd0d17cc(state, local_t2p_l302_10e8864d93_0, local_t2p_l303_3e82642130_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_c4dd0d17cc"
    if not _by_value:
        local_t2p_l303_3e82642130_1 = local_t2p_l303_3e82642130_1._value if not local_t2p_l303_3e82642130_1._state else local_t2p_l303_3e82642130_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c4dd0d17cc, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c4dd0d17cc:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c4dd0d17cc = True
    try:
        value_3 = local_t2p_l303_3e82642130_1
        value_4 = local_t2p_l303_3e82642130_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_3, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_2ca95b43f2 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_2ca95b43f2(state, local_t2p_l326_c078a6d1d4_0, local_t2p_l327_e6eb69a503_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_2ca95b43f2"
    if not _by_value:
        local_t2p_l326_c078a6d1d4_0 = local_t2p_l326_c078a6d1d4_0._value if not local_t2p_l326_c078a6d1d4_0._state else local_t2p_l326_c078a6d1d4_0.get()
        local_t2p_l327_e6eb69a503_1 = local_t2p_l327_e6eb69a503_1._value if not local_t2p_l327_e6eb69a503_1._state else local_t2p_l327_e6eb69a503_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_2ca95b43f2, unit_3839177a7474, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_2ca95b43f2:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_b as unit_3839177a7474
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_2ca95b43f2 = True
    try:
        value_3 = local_t2p_l327_e6eb69a503_1
        value_4 = local_t2p_l327_e6eb69a503_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "position_5530", value_5, True)
        value_7 = local_t2p_l327_e6eb69a503_1
        value_8 = local_t2p_l326_c078a6d1d4_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_72bfdbf8e0(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_72bfdbf8e0, invoke, clone, state._function_code(unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_72bfdbf8e0), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_99c072989b = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_99c072989b(state, local_t2p_l330_a7a556d2e6_0, local_t2p_l331_04a0b96ad3_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_99c072989b"
    if not _by_value:
        local_t2p_l330_a7a556d2e6_0 = local_t2p_l330_a7a556d2e6_0._value if not local_t2p_l330_a7a556d2e6_0._state else local_t2p_l330_a7a556d2e6_0.get()
        local_t2p_l331_04a0b96ad3_1 = local_t2p_l331_04a0b96ad3_1._value if not local_t2p_l331_04a0b96ad3_1._state else local_t2p_l331_04a0b96ad3_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_99c072989b, unit_3e7029cebb62, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_99c072989b:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_0 as unit_3e7029cebb62
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_99c072989b = True
    try:
        value_3 = local_t2p_l331_04a0b96ad3_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_6 = _storage._equal_e18b50ad06c684(value_4, value_5)
        if value_6:
            value_7 = local_t2p_l331_04a0b96ad3_1
            value_8 = local_t2p_l330_a7a556d2e6_0
            value_9 = _Cell(value_8)
            def value_10(capture0):
                def invoke(argument1):
                    return unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_82abc09919(state, capture0, _Cell(argument1))
                def clone():
                    value_11 = capture0._value if not capture0._state else capture0.get()
                    value_12 = _Cell(value_11)
                    return value_10(value_12)
                return _Function(unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_82abc09919, invoke, clone, state._function_code(unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_82abc09919), (state, capture0,))
            value_13 = value_10(value_9)
            value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        else:
            value_15 = local_t2p_l331_04a0b96ad3_1
            value_16 = local_t2p_l330_a7a556d2e6_0
            value_17 = _Cell(value_16)
            def value_18(capture0):
                def invoke(argument1):
                    return fn_vendor_loader_src_config_tree_ts_t2p_asy_2ca95b43f2(state, capture0, _Cell(argument1))
                def clone():
                    value_19 = capture0._value if not capture0._state else capture0.get()
                    value_20 = _Cell(value_19)
                    return value_18(value_20)
                return _Function(fn_vendor_loader_src_config_tree_ts_t2p_asy_2ca95b43f2, invoke, clone, state._function_code(fn_vendor_loader_src_config_tree_ts_t2p_asy_2ca95b43f2), (state, capture0,))
            value_21 = value_18(value_17)
            value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_21, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_e7165ae451 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_e7165ae451(state, local_t2p_l375_d66d67585e_0, local_t2p_l376_fb16f85676_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_e7165ae451"
    if not _by_value:
        local_t2p_l376_fb16f85676_1 = local_t2p_l376_fb16f85676_1._value if not local_t2p_l376_fb16f85676_1._state else local_t2p_l376_fb16f85676_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_e7165ae451, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_e7165ae451:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_e7165ae451 = True
    try:
        value_3 = local_t2p_l376_fb16f85676_1
        value_4 = local_t2p_l376_fb16f85676_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7eec5b5875 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_7eec5b5875(state, local_t2p_l443_7cdff1acde_0, local_t2p_l444_0c7325cf67_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_7eec5b5875"
    if not _by_value:
        local_t2p_l443_7cdff1acde_0 = local_t2p_l443_7cdff1acde_0._value if not local_t2p_l443_7cdff1acde_0._state else local_t2p_l443_7cdff1acde_0.get()
        local_t2p_l444_0c7325cf67_1 = local_t2p_l444_0c7325cf67_1._value if not local_t2p_l444_0c7325cf67_1._state else local_t2p_l444_0c7325cf67_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7eec5b5875, unit_015e0cf98f5c, unit_285ef597c7ac, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7eec5b5875:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_a as unit_015e0cf98f5c
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_8 as unit_285ef597c7ac
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7eec5b5875 = True
    try:
        value_3 = local_t2p_l444_0c7325cf67_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, value_3, True)
        if value_4:
            value_5 = local_t2p_l444_0c7325cf67_1
            value_6 = local_t2p_l443_7cdff1acde_0
            value_7 = _Cell(value_6)
            def value_8(capture0):
                def invoke(argument1):
                    return unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_asy_d15ac9731a(state, capture0, _Cell(argument1))
                def clone():
                    value_9 = capture0._value if not capture0._state else capture0.get()
                    value_10 = _Cell(value_9)
                    return value_8(value_10)
                return _Function(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_asy_d15ac9731a, invoke, clone, state._function_code(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_asy_d15ac9731a), (state, capture0,))
            value_11 = value_8(value_7)
            value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_11, True)
        else:
            value_13 = local_t2p_l444_0c7325cf67_1
            value_14 = local_t2p_l443_7cdff1acde_0
            value_15 = _Cell(value_14)
            def value_16(capture0):
                def invoke(argument1):
                    return unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_33f097d57c(state, capture0, _Cell(argument1))
                def clone():
                    value_17 = capture0._value if not capture0._state else capture0.get()
                    value_18 = _Cell(value_17)
                    return value_16(value_18)
                return _Function(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_33f097d57c, invoke, clone, state._function_code(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_33f097d57c), (state, capture0,))
            value_19 = value_16(value_15)
            value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_19, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_3631211a6c = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_3631211a6c(state, local_t2p_l551_4aa9d21e64_0, local_t2p_l552_26016538c9_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_3631211a6c"
    if not _by_value:
        local_t2p_l551_4aa9d21e64_0 = local_t2p_l551_4aa9d21e64_0._value if not local_t2p_l551_4aa9d21e64_0._state else local_t2p_l551_4aa9d21e64_0.get()
        local_t2p_l552_26016538c9_1 = local_t2p_l552_26016538c9_1._value if not local_t2p_l552_26016538c9_1._state else local_t2p_l552_26016538c9_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_3631211a6c, unit_11f35dc89608, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_3631211a6c:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_3 as unit_11f35dc89608
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_3631211a6c = True
    try:
        value_3 = local_t2p_l552_26016538c9_1
        value_4 = local_t2p_l552_26016538c9_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "entry_6397", value_5, True)
        value_7 = local_t2p_l552_26016538c9_1
        value_8 = local_t2p_l551_4aa9d21e64_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_1956ee117e(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_1956ee117e, invoke, clone, state._function_code(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_1956ee117e), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4139aa4a45 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_4139aa4a45(state, local_t2p_l569_e4066fede4_0, local_t2p_l570_031a6232cd_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_4139aa4a45"
    if not _by_value:
        local_t2p_l569_e4066fede4_0 = local_t2p_l569_e4066fede4_0._value if not local_t2p_l569_e4066fede4_0._state else local_t2p_l569_e4066fede4_0.get()
        local_t2p_l570_031a6232cd_1 = local_t2p_l570_031a6232cd_1._value if not local_t2p_l570_031a6232cd_1._state else local_t2p_l570_031a6232cd_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4139aa4a45, unit_a28d0c353178, unit_e7e08a2a10f5
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4139aa4a45:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_f as unit_e7e08a2a10f5
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4139aa4a45 = True
    try:
        value_3 = local_t2p_l570_031a6232cd_1
        value_4 = local_t2p_l570_031a6232cd_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "options_6298", value_5, True)
        value_7 = local_t2p_l570_031a6232cd_1
        value_8 = local_t2p_l569_e4066fede4_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_e9ca0c972e(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_e9ca0c972e, invoke, clone, state._function_code(unit_e7e08a2a10f5.fn_vendor_loader_src_config_tree_ts_t2p_asy_e9ca0c972e), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_25da915f73 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_25da915f73(state, local_t2p_l577_ad277bd12b_0, local_t2p_l578_3cf192e1e4_1, local_t2p_l579_5663c96628_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_25da915f73"
    if not _by_value:
        local_t2p_l577_ad277bd12b_0 = local_t2p_l577_ad277bd12b_0._value if not local_t2p_l577_ad277bd12b_0._state else local_t2p_l577_ad277bd12b_0.get()
        local_t2p_l578_3cf192e1e4_1 = local_t2p_l578_3cf192e1e4_1._value if not local_t2p_l578_3cf192e1e4_1._state else local_t2p_l578_3cf192e1e4_1.get()
        local_t2p_l579_5663c96628_2 = local_t2p_l579_5663c96628_2._value if not local_t2p_l579_5663c96628_2._state else local_t2p_l579_5663c96628_2.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_25da915f73, unit_11f35dc89608, unit_51fda80c043a, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_25da915f73:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_3 as unit_11f35dc89608
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_25da915f73 = True
    try:
        value_4 = local_t2p_l578_3cf192e1e4_1
        value_5 = local_t2p_l579_5663c96628_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_4, value_5, True)
        local_t2p_l580_2e3b90f1e5_6 = value_6
        value_8 = None
        try:
            try:
                value_10 = local_t2p_l580_2e3b90f1e5_6
                value_11 = local_t2p_l579_5663c96628_2
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_10, "@t2:async:6286:6296:parameterInput", value_12, True)
                value_14 = local_t2p_l580_2e3b90f1e5_6
                value_15 = local_t2p_l579_5663c96628_2
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_14, "@t2:async:6298:6340:parameterInput", value_16, True)
                value_18 = local_t2p_l580_2e3b90f1e5_6
                value_19 = local_t2p_l579_5663c96628_2
                value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 2.0, True)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_18, "@t2:async:6342:6364:parameterInput", value_20, True)
                value_22 = local_t2p_l580_2e3b90f1e5_6
                value_23 = local_t2p_l579_5663c96628_2
                value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, 3.0, True)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_22, "@t2:async:6366:6383:parameterInput", value_24, True)
                value_26 = local_t2p_l580_2e3b90f1e5_6
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_26, "id_6286", "id", True, True)
                value_28 = local_t2p_l580_2e3b90f1e5_6
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_28, "options_6298", "options", True, True)
                value_30 = local_t2p_l580_2e3b90f1e5_6
                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_30, "parent_6342", "parent", True, True)
                value_32 = local_t2p_l580_2e3b90f1e5_6
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_32, "position_6366", "position", True, True)
                value_34 = local_t2p_l580_2e3b90f1e5_6
                value_35 = local_t2p_l577_ad277bd12b_0
                value_36 = _Cell(value_35)
                def value_37(capture0):
                    def invoke(argument1):
                        return unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_f6352774c3(state, capture0, _Cell(argument1))
                    def clone():
                        value_38 = capture0._value if not capture0._state else capture0.get()
                        value_39 = _Cell(value_38)
                        return value_37(value_39)
                    return _Function(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_f6352774c3, invoke, clone, state._function_code(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_f6352774c3), (state, capture0,))
                value_40 = value_37(value_36)
                value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_34, value_40, True)
                raise _Return(value_41)
            except _Thrown as value_9:
                if value_9.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l581_a21ccbd132_41 = _Cell(value_9.value)
                    value_43 = local_t2p_l580_2e3b90f1e5_6
                    value_44 = local_t2p_l581_a21ccbd132_41._value if not local_t2p_l581_a21ccbd132_41._state else local_t2p_l581_a21ccbd132_41.get()
                    value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_43, value_44, True)
                    value_46 = local_t2p_l580_2e3b90f1e5_6
                    value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_46, True)
                    raise _Return(value_47)
                else:
                    raise
        except BaseException as value_9:
            value_8 = value_9
        if not isinstance(value_8, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_8):
                    pass
            except BaseException as value_9:
                value_8 = value_9
        if value_8 is not None:
            raise value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_da7f2033b7 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_da7f2033b7(state, local_t2p_l691_23161ab220_0, local_t2p_l692_134db50d7d_1, local_t2p_l693_291882e2f9_2, local_t2p_l694_4663863b8a_3, local_t2p_l695_c036deef79_4, local_t2p_l696_cdc11a75b6_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_da7f2033b7"
    if not _by_value:
        local_t2p_l696_cdc11a75b6_5 = local_t2p_l696_cdc11a75b6_5._value if not local_t2p_l696_cdc11a75b6_5._state else local_t2p_l696_cdc11a75b6_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_da7f2033b7, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_da7f2033b7:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_da7f2033b7 = True
    try:
        value_7 = local_t2p_l696_cdc11a75b6_5
        value_8 = local_t2p_l696_cdc11a75b6_5
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8, True)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_7, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_met_930582663b = False
def fn_vendor_loader_src_config_tree_ts_t2p_met_930582663b(state, local_t2p_l951_11288e5c97_0, local_t2p_l952_472874aa9d_1, local_t2p_l953_200146000a_2, local_t2p_l954_f29885f9c6_3):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_met_930582663b"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_930582663b, unit_9cf40e83cb9a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_930582663b:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_930582663b = True
    try:
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        return value_5
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_c644ca1844 = False
def fn_vendor_loader_src_config_tree_ts_t2p_cal_c644ca1844(state, local_t2p_l955_ed4038ec66_0, local_t2p_l956_b36f784e82_1, local_t2p_l957_c869e195b8_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_cal_c644ca1844"
    if not _by_value:
        local_t2p_l955_ed4038ec66_0 = local_t2p_l955_ed4038ec66_0._value if not local_t2p_l955_ed4038ec66_0._state else local_t2p_l955_ed4038ec66_0.get()
        local_t2p_l956_b36f784e82_1 = local_t2p_l956_b36f784e82_1._value if not local_t2p_l956_b36f784e82_1._state else local_t2p_l956_b36f784e82_1.get()
        local_t2p_l957_c869e195b8_2 = local_t2p_l957_c869e195b8_2._value if not local_t2p_l957_c869e195b8_2._state else local_t2p_l957_c869e195b8_2.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_c644ca1844, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_c644ca1844:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_c644ca1844 = True
    try:
        value_4 = local_t2p_l955_ed4038ec66_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l956_b36f784e82_1
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l957_c869e195b8_2
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, 0.0, True)
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l957_c869e195b8_2
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 1.0, True)
        value_13 = _Cell(value_12)
        value_14 = fn_vendor_loader_src_config_tree_ts_t2p_met_930582663b(state, value_5, value_7, value_10, value_13)
        return value_14
        return None
    except _Return as returned:
        return returned.value
