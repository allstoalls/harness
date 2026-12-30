# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zustand._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zustand import _values as _storage
def fn____npm_cache_packages_087394cbb9aede56c3_a91a3e0fdd(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_a91a3e0fdd"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l13_7c5e0b83ce_1 = _Cell(value_1)
        value_3 = local_t2p_l13_7c5e0b83ce_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_087394cbb9aede56c3_69b2929636(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_69b2929636"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l15_c11a0aeb31_1 = _Cell(value_1)
        value_3 = local_t2p_l15_c11a0aeb31_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_e5cf526b71 = False
def fn____npm_cache_packages_087394cbb9aede56c3_e5cf526b71(state, local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l19_4c1a73dcb3_3, local_t2p_l20_414de710bd_4, local_t2p_l21_5df930dc86_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_e5cf526b71"
    if not _by_value:
        local_t2p_l16_0ee134e0ea_0 = local_t2p_l16_0ee134e0ea_0._value if not local_t2p_l16_0ee134e0ea_0._state else local_t2p_l16_0ee134e0ea_0.get()
        local_t2p_l17_abcbcd630c_1 = local_t2p_l17_abcbcd630c_1._value if not local_t2p_l17_abcbcd630c_1._state else local_t2p_l17_abcbcd630c_1.get()
        local_t2p_l21_5df930dc86_5 = local_t2p_l21_5df930dc86_5._value if not local_t2p_l21_5df930dc86_5._state else local_t2p_l21_5df930dc86_5.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_e5cf526b71, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_e5cf526b71:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_e5cf526b71 = True
    try:
        value_7 = local_t2p_l16_0ee134e0ea_0
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l21_5df930dc86_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l17_abcbcd630c_1
        value_12 = _Cell(value_11)
        value_13 = _Vector([value_10, value_12], 2)
        local_t2p_l22_ac72df1520_13 = _Cell(value_13)
        value_15 = local_t2p_l22_ac72df1520_13
        value_16 = value_15
        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_16, "reducer", True, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_aa89375fc7 = False
def fn____npm_cache_packages_087394cbb9aede56c3_aa89375fc7(state, local_t2p_l71_410ee583b3_0, local_t2p_l72_8a8b358134_1, local_t2p_l73_0c46b7f83c_2, local_t2p_l74_dfd2936577_3, local_t2p_l75_8904cfc5f1_4, local_t2p_l76_7abea40ec6_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_aa89375fc7"
    if not _by_value:
        local_t2p_l71_410ee583b3_0 = local_t2p_l71_410ee583b3_0._value if not local_t2p_l71_410ee583b3_0._state else local_t2p_l71_410ee583b3_0.get()
        local_t2p_l72_8a8b358134_1 = local_t2p_l72_8a8b358134_1._value if not local_t2p_l72_8a8b358134_1._state else local_t2p_l72_8a8b358134_1.get()
        local_t2p_l73_0c46b7f83c_2 = local_t2p_l73_0c46b7f83c_2._value if not local_t2p_l73_0c46b7f83c_2._state else local_t2p_l73_0c46b7f83c_2.get()
        local_t2p_l74_dfd2936577_3 = local_t2p_l74_dfd2936577_3._value if not local_t2p_l74_dfd2936577_3._state else local_t2p_l74_dfd2936577_3.get()
        local_t2p_l76_7abea40ec6_5 = local_t2p_l76_7abea40ec6_5._value if not local_t2p_l76_7abea40ec6_5._state else local_t2p_l76_7abea40ec6_5.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_aa89375fc7, unit_2f2b66fd17c0, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_aa89375fc7:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_b as unit_2f2b66fd17c0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_aa89375fc7 = True
    try:
        value_7 = local_t2p_l71_410ee583b3_0
        value_8 = local_t2p_l72_8a8b358134_1
        value_9 = local_t2p_l76_7abea40ec6_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l73_0c46b7f83c_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l74_dfd2936577_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l76_7abea40ec6_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l76_7abea40ec6_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l76_7abea40ec6_5
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, 2.0, True)
        value_22 = unit_2f2b66fd17c0.fn____npm_cache_packages_087394cbb9aede56c3_809154e7d2(state, value_7, value_8, value_10, value_12, value_14, value_16, value_19, value_21, True)
        return value_22
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_43cf6df4cc = False
def fn____npm_cache_packages_087394cbb9aede56c3_43cf6df4cc(state, local_t2p_l548_ea772ff224_0, local_t2p_l549_ee579b0f4e_1, local_t2p_l550_f2642d36b1_2, local_t2p_l551_4aa9d21e64_3, local_t2p_l552_26016538c9_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_43cf6df4cc"
    if not _by_value:
        local_t2p_l551_4aa9d21e64_3 = local_t2p_l551_4aa9d21e64_3._value if not local_t2p_l551_4aa9d21e64_3._state else local_t2p_l551_4aa9d21e64_3.get()
        local_t2p_l552_26016538c9_4 = local_t2p_l552_26016538c9_4._value if not local_t2p_l552_26016538c9_4._state else local_t2p_l552_26016538c9_4.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_43cf6df4cc, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_43cf6df4cc:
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
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_43cf6df4cc = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "parsed", True, True)
        local_t2p_l553_2a47907632_6 = value_6
        value_8 = local_t2p_l553_2a47907632_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_9, True)
        value_11 = None
        try:
            try:
                def value_13():
                    nonlocal local_t2p_l551_4aa9d21e64_3, local_t2p_l552_26016538c9_4
                    value_14 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
                    local_t2p_l554_0f472eb6b2_14 = value_14
                    value_16 = local_t2p_l554_0f472eb6b2_14
                    value_17 = "parse"
                    value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                    value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_16, value_18, True)
                    local_t2p_l555_dfdcbc3755_19 = value_19
                    value_21 = local_t2p_l554_0f472eb6b2_14
                    value_22 = local_t2p_l555_dfdcbc3755_19
                    value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_21, value_22, True)
                    local_t2p_l556_15b400df29_23 = value_23
                    value_25 = local_t2p_l556_15b400df29_23
                    value_26 = local_t2p_l554_0f472eb6b2_14
                    value_27 = local_t2p_l555_dfdcbc3755_19
                    value_28 = local_t2p_l551_4aa9d21e64_3
                    value_29 = _Cell(value_28)
                    value_30 = _Vector([value_29], 1)
                    local_t2p_l557_e2803761bd_30 = _Cell(value_30)
                    value_32 = local_t2p_l557_e2803761bd_30
                    value_33 = value_32
                    value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_25, value_26, value_27, value_33, True)
                    value_35 = value_34
                    return value_35
                value_36 = value_13()
                local_t2p_l558_a50ee4c0e6_36 = value_36
                value_38 = local_t2p_l553_2a47907632_6
                value_39 = local_t2p_l558_a50ee4c0e6_36
                value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_38, value_39, True)
                value_41 = local_t2p_l558_a50ee4c0e6_36
                value_42 = value_41
                value_43 = value_42
            except _Thrown as value_12:
                if value_12.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l559_2c535902bc_43 = _Cell(value_12.value)
                    value_45 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "console", True, True)
                    local_t2p_l560_5d6fc149fa_45 = value_45
                    value_47 = local_t2p_l560_5d6fc149fa_45
                    value_48 = "error"
                    value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
                    value_50 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_47, value_49, True)
                    local_t2p_l561_b018810c9d_50 = value_50
                    value_52 = local_t2p_l560_5d6fc149fa_45
                    value_53 = local_t2p_l561_b018810c9d_50
                    value_54 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_52, value_53, True)
                    local_t2p_l562_5ff29ab6b7_54 = value_54
                    value_56 = local_t2p_l562_5ff29ab6b7_54
                    value_57 = local_t2p_l560_5d6fc149fa_45
                    value_58 = local_t2p_l561_b018810c9d_50
                    def value_59():
                        nonlocal local_t2p_l551_4aa9d21e64_3, local_t2p_l552_26016538c9_4
                        value_60 = "[zustand devtools middleware] Could not parse the received json"
                        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
                        value_62 = _Cell(value_61)
                        value_63 = local_t2p_l559_2c535902bc_43._value if not local_t2p_l559_2c535902bc_43._state else local_t2p_l559_2c535902bc_43.get()
                        value_64 = _Cell(value_63)
                        value_65 = _Vector([value_62, value_64], 2)
                        local_t2p_l563_4270d02cdb_65 = _Cell(value_65)
                        value_67 = local_t2p_l563_4270d02cdb_65
                        value_68 = value_67
                        return value_68
                    value_69 = value_59()
                    value_70 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_56, value_57, value_58, value_69, True)
                    value_71 = value_70
                else:
                    raise
        except BaseException as value_12:
            value_11 = value_12
        if not isinstance(value_11, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_11):
                    pass
            except BaseException as value_12:
                value_11 = value_12
        if value_11 is not None:
            raise value_11
        value_72 = local_t2p_l553_2a47907632_6
        value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72, True)
        value_74 = 0.0
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_74,))
        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_77 = value_76
        value_78 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_73, value_77, True)
        value_79 = not (value_78)
        value_80 = value_79
        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_80,))
        value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_81, True)
        if value_82:
            value_83 = local_t2p_l552_26016538c9_4
            value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_85 = local_t2p_l553_2a47907632_6
            value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_85, True)
            value_87 = _Cell(value_86)
            value_88 = _Vector([value_87], 1)
            local_t2p_l564_efa1141083_88 = _Cell(value_88)
            value_90 = local_t2p_l564_efa1141083_88
            value_91 = value_90
            value_92 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_83, value_84, value_91, "f", True, True)
        else:
            pass
        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_93)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_52e89e3257 = False
def fn____npm_cache_packages_087394cbb9aede56c3_52e89e3257(state, local_t2p_l639_d53044111a_0, local_t2p_l640_85f8367caa_1, local_t2p_l641_85da2fe7a1_2, local_t2p_l642_998f1173c8_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_52e89e3257"
    if not _by_value:
        local_t2p_l639_d53044111a_0 = local_t2p_l639_d53044111a_0._value if not local_t2p_l639_d53044111a_0._state else local_t2p_l639_d53044111a_0.get()
        local_t2p_l640_85f8367caa_1 = local_t2p_l640_85f8367caa_1._value if not local_t2p_l640_85f8367caa_1._state else local_t2p_l640_85f8367caa_1.get()
        local_t2p_l642_998f1173c8_3 = local_t2p_l642_998f1173c8_3._value if not local_t2p_l642_998f1173c8_3._state else local_t2p_l642_998f1173c8_3.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_52e89e3257, unit_51fda80c043a, unit_66cd12e18018
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_52e89e3257:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_2 as unit_66cd12e18018
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_52e89e3257 = True
    try:
        value_5 = local_t2p_l642_998f1173c8_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l639_d53044111a_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l640_85f8367caa_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l642_998f1173c8_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_1ebb6c8339(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_f550ab5a5f = False
def fn____npm_cache_packages_087394cbb9aede56c3_f550ab5a5f(state, local_t2p_l906_90092b2cc7_0, local_t2p_l907_a3437a993c_1, local_t2p_l908_7db36b2428_2, local_t2p_l909_909fbe256a_3, local_t2p_l910_a5cac83124_4, local_t2p_l911_219720eed0_5, local_t2p_l912_0f23a44815_6, local_t2p_l913_fad8ad5d81_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_f550ab5a5f"
    if not _by_value:
        local_t2p_l906_90092b2cc7_0 = local_t2p_l906_90092b2cc7_0._value if not local_t2p_l906_90092b2cc7_0._state else local_t2p_l906_90092b2cc7_0.get()
        local_t2p_l907_a3437a993c_1 = local_t2p_l907_a3437a993c_1._value if not local_t2p_l907_a3437a993c_1._state else local_t2p_l907_a3437a993c_1.get()
        local_t2p_l908_7db36b2428_2 = local_t2p_l908_7db36b2428_2._value if not local_t2p_l908_7db36b2428_2._state else local_t2p_l908_7db36b2428_2.get()
        local_t2p_l909_909fbe256a_3 = local_t2p_l909_909fbe256a_3._value if not local_t2p_l909_909fbe256a_3._state else local_t2p_l909_909fbe256a_3.get()
        local_t2p_l910_a5cac83124_4 = local_t2p_l910_a5cac83124_4._value if not local_t2p_l910_a5cac83124_4._state else local_t2p_l910_a5cac83124_4.get()
        local_t2p_l911_219720eed0_5 = local_t2p_l911_219720eed0_5._value if not local_t2p_l911_219720eed0_5._state else local_t2p_l911_219720eed0_5.get()
        local_t2p_l913_fad8ad5d81_7 = local_t2p_l913_fad8ad5d81_7._value if not local_t2p_l913_fad8ad5d81_7._state else local_t2p_l913_fad8ad5d81_7.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_f550ab5a5f, unit_66cd12e18018
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_f550ab5a5f:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_2 as unit_66cd12e18018
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_f550ab5a5f = True
    try:
        value_9 = local_t2p_l906_90092b2cc7_0
        value_10 = local_t2p_l907_a3437a993c_1
        value_11 = local_t2p_l908_7db36b2428_2
        value_12 = local_t2p_l909_909fbe256a_3
        value_13 = local_t2p_l913_fad8ad5d81_7
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l910_a5cac83124_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l911_219720eed0_5
        value_18 = _Cell(value_17)
        value_19 = unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_d9e84f0b8c(state, value_9, value_10, value_11, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_8a818f4c13 = False
def fn____npm_cache_packages_087394cbb9aede56c3_8a818f4c13(state, local_t2p_l1056_07a6cac437_0, local_t2p_l1057_38a370793d_1, local_t2p_l1058_45c2ad1b1e_2, local_t2p_l1059_28710943fe_3, local_t2p_l1060_b52a25be5c_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_8a818f4c13"
    if not _by_value:
        local_t2p_l1056_07a6cac437_0 = local_t2p_l1056_07a6cac437_0._value if not local_t2p_l1056_07a6cac437_0._state else local_t2p_l1056_07a6cac437_0.get()
        local_t2p_l1057_38a370793d_1 = local_t2p_l1057_38a370793d_1._value if not local_t2p_l1057_38a370793d_1._state else local_t2p_l1057_38a370793d_1.get()
        local_t2p_l1058_45c2ad1b1e_2 = local_t2p_l1058_45c2ad1b1e_2._value if not local_t2p_l1058_45c2ad1b1e_2._state else local_t2p_l1058_45c2ad1b1e_2.get()
        local_t2p_l1060_b52a25be5c_4 = local_t2p_l1060_b52a25be5c_4._value if not local_t2p_l1060_b52a25be5c_4._state else local_t2p_l1060_b52a25be5c_4.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_8a818f4c13, unit_071eec8ac670, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_8a818f4c13:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_3 as unit_071eec8ac670
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_8a818f4c13 = True
    try:
        value_6 = local_t2p_l1056_07a6cac437_0
        value_7 = local_t2p_l1060_b52a25be5c_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1057_38a370793d_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1058_45c2ad1b1e_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1060_b52a25be5c_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_071eec8ac670.fn____npm_cache_packages_087394cbb9aede56c3_9e6041f6ac(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_849bb53b9c = False
def fn____npm_cache_packages_087394cbb9aede56c3_849bb53b9c(state, local_t2p_l1061_5e89641294_0, local_t2p_l1062_6b4fc901c6_1, local_t2p_l1063_0832bcb60b_2, local_t2p_l1064_86bb99a3f7_3, local_t2p_l1065_b6437e2bdf_4, local_t2p_l1066_a9cef2f0ee_5, local_t2p_l1067_c3e4b71e2a_6, local_t2p_l1068_9c6f4a6a20_7, local_t2p_l1069_35e641afb9_8, local_t2p_l1070_222e61ecf2_9, local_t2p_l1071_f0f9021633_10, local_t2p_l1072_381d99d455_11, local_t2p_l1073_d3f4cd62d8_12, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_849bb53b9c"
    if not _by_value:
        local_t2p_l1061_5e89641294_0 = local_t2p_l1061_5e89641294_0._value if not local_t2p_l1061_5e89641294_0._state else local_t2p_l1061_5e89641294_0.get()
        local_t2p_l1062_6b4fc901c6_1 = local_t2p_l1062_6b4fc901c6_1._value if not local_t2p_l1062_6b4fc901c6_1._state else local_t2p_l1062_6b4fc901c6_1.get()
        local_t2p_l1063_0832bcb60b_2 = local_t2p_l1063_0832bcb60b_2._value if not local_t2p_l1063_0832bcb60b_2._state else local_t2p_l1063_0832bcb60b_2.get()
        local_t2p_l1064_86bb99a3f7_3 = local_t2p_l1064_86bb99a3f7_3._value if not local_t2p_l1064_86bb99a3f7_3._state else local_t2p_l1064_86bb99a3f7_3.get()
        local_t2p_l1065_b6437e2bdf_4 = local_t2p_l1065_b6437e2bdf_4._value if not local_t2p_l1065_b6437e2bdf_4._state else local_t2p_l1065_b6437e2bdf_4.get()
        local_t2p_l1066_a9cef2f0ee_5 = local_t2p_l1066_a9cef2f0ee_5._value if not local_t2p_l1066_a9cef2f0ee_5._state else local_t2p_l1066_a9cef2f0ee_5.get()
        local_t2p_l1067_c3e4b71e2a_6 = local_t2p_l1067_c3e4b71e2a_6._value if not local_t2p_l1067_c3e4b71e2a_6._state else local_t2p_l1067_c3e4b71e2a_6.get()
        local_t2p_l1068_9c6f4a6a20_7 = local_t2p_l1068_9c6f4a6a20_7._value if not local_t2p_l1068_9c6f4a6a20_7._state else local_t2p_l1068_9c6f4a6a20_7.get()
        local_t2p_l1069_35e641afb9_8 = local_t2p_l1069_35e641afb9_8._value if not local_t2p_l1069_35e641afb9_8._state else local_t2p_l1069_35e641afb9_8.get()
        local_t2p_l1070_222e61ecf2_9 = local_t2p_l1070_222e61ecf2_9._value if not local_t2p_l1070_222e61ecf2_9._state else local_t2p_l1070_222e61ecf2_9.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_849bb53b9c, unit_071eec8ac670, unit_51fda80c043a, unit_5e223c5a54fc, unit_66cd12e18018, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b37e5fdd30c9, unit_cd8f1bf3f4c0, unit_d6ab9f6c6ccb, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_849bb53b9c:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_3 as unit_071eec8ac670
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_c as unit_5e223c5a54fc
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_2 as unit_66cd12e18018
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_f as unit_b37e5fdd30c9
        from pcc_npm_zustand.units.esm import middleware_67fc01ce6f as unit_cd8f1bf3f4c0
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_0 as unit_d6ab9f6c6ccb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_849bb53b9c = True
    try:
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_a", True, True)
        local_t2p_l1074_a84142884e_14 = value_14
        value_16 = local_t2p_l1074_a84142884e_14
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_17, True)
        value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "postRehydrationCallback", False, True)
        local_t2p_l1075_ffeb29e619_19 = value_19
        value_21 = local_t2p_l1067_c3e4b71e2a_6
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_21, True)
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_22, True)
        value_24 = not (value_23)
        value_25 = value_24
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_25,))
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_26, True)
        if value_27:
            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_28
        else:
            pass
        value_29 = False
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_29,))
        local_t2p_l1076_f52cbb6b74_30 = value_30
        value_32 = local_t2p_l1064_86bb99a3f7_3
        value_33 = local_t2p_l1076_f52cbb6b74_30
        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_32, value_33, True)
        value_35 = local_t2p_l1076_f52cbb6b74_30
        value_36 = value_35
        value_37 = value_36
        value_38 = local_t2p_l1065_b6437e2bdf_4
        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38, True)
        local_t2p_l1077_62f6da52b6_39 = value_39
        value_41 = local_t2p_l1077_62f6da52b6_39
        value_42 = "forEach"
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
        value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_41, value_43, True)
        local_t2p_l1078_67d9741ce8_44 = value_44
        value_46 = local_t2p_l1077_62f6da52b6_39
        value_47 = local_t2p_l1078_67d9741ce8_44
        value_48 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_46, value_47, True)
        local_t2p_l1079_9cc8432b89_48 = value_48
        value_50 = local_t2p_l1079_9cc8432b89_48
        value_51 = local_t2p_l1077_62f6da52b6_39
        value_52 = local_t2p_l1078_67d9741ce8_44
        value_53 = local_t2p_l1062_6b4fc901c6_1
        value_54 = _Cell(value_53)
        def value_55(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_5e223c5a54fc.fn____npm_cache_packages_087394cbb9aede56c3_4cb080b929(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_56 = capture0._value if not capture0._state else capture0.get()
                value_57 = _storage._copy_e18b50ad06c684(value_56, True)
                value_58 = _Cell(value_57)
                return value_55(value_58)
            return _Function(unit_5e223c5a54fc.fn____npm_cache_packages_087394cbb9aede56c3_4cb080b929, invoke, clone, state._function_code(unit_5e223c5a54fc.fn____npm_cache_packages_087394cbb9aede56c3_4cb080b929), (state, capture0,))
        value_59 = value_55(value_54)
        value_60 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_59, True)
        value_61 = _Cell(value_60)
        value_62 = _Vector([value_61], 1)
        local_t2p_l1080_1e6d6bb388_62 = _Cell(value_62)
        value_64 = local_t2p_l1080_1e6d6bb388_62
        value_65 = value_64
        value_66 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_50, value_51, value_52, value_65, True)
        value_67 = value_66
        value_68 = local_t2p_l1075_ffeb29e619_19
        value_69 = local_t2p_l1063_0832bcb60b_2
        value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_69, True)
        value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_70, "onRehydrateStorage", True)
        local_t2p_l1081_3a73078b19_71 = value_71
        value_73 = local_t2p_l1074_a84142884e_14
        value_74 = local_t2p_l1081_3a73078b19_71
        value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_73, value_74, True)
        value_76 = local_t2p_l1081_3a73078b19_71
        value_77 = value_76
        value_78 = value_77
        value_79 = _Cell(value_78)
        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_81 = _Cell(value_80)
        value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_79, value_81)
        value_83 = value_82
        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_83,))
        value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_84, True)
        if value_85:
            value_87 = 0.0
            value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_87,))
            value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_90 = value_89
            value_86 = value_90
        else:
            value_91 = local_t2p_l1074_a84142884e_14
            value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_91, True)
            local_t2p_l1082_f5e6d694dc_92 = value_92
            value_94 = local_t2p_l1082_f5e6d694dc_92
            value_95 = "call"
            value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
            value_97 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_94, value_96, True)
            local_t2p_l1083_5432959034_97 = value_97
            value_99 = local_t2p_l1082_f5e6d694dc_92
            value_100 = local_t2p_l1083_5432959034_97
            value_101 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_99, value_100, True)
            local_t2p_l1084_e30b5e190e_101 = value_101
            value_103 = local_t2p_l1084_e30b5e190e_101
            value_104 = local_t2p_l1082_f5e6d694dc_92
            value_105 = local_t2p_l1083_5432959034_97
            value_106 = local_t2p_l1063_0832bcb60b_2
            value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_106, True)
            value_108 = _Cell(value_107)
            value_109 = local_t2p_l1062_6b4fc901c6_1
            value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_111 = _Vector([], 0)
            local_t2p_l1085_1218bcd9c5_111 = _Cell(value_111)
            value_113 = local_t2p_l1085_1218bcd9c5_111
            value_114 = value_113
            value_115 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_109, value_110, value_114, "get", True, True)
            value_116 = _Cell(value_115)
            value_117 = _Vector([value_108, value_116], 2)
            local_t2p_l1086_57a3be4a1d_117 = _Cell(value_117)
            value_119 = local_t2p_l1086_57a3be4a1d_117
            value_120 = value_119
            value_121 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_103, value_104, value_105, value_120, True)
            value_122 = value_121
            value_86 = value_122
        local_t2p_l1087_3316335c97_122 = value_86
        value_124 = local_t2p_l1087_3316335c97_122
        value_125 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_124, True)
        if value_125:
            value_127 = local_t2p_l1087_3316335c97_122
            value_126 = value_127
        else:
            value_128 = 0.0
            value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_128,))
            value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_131 = value_130
            value_126 = value_131
        value_132 = value_126
        value_133 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_68, value_132, True)
        value_134 = state.global____npm_cache_packages_087394cbb9aede56c3_b1a88d6664
        value_134 = value_134._value if not value_134._state else value_134.get()
        value_135 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_134, "toThenable", True)
        value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        def value_137():
            nonlocal local_t2p_l1061_5e89641294_0, local_t2p_l1062_6b4fc901c6_1, local_t2p_l1063_0832bcb60b_2, local_t2p_l1064_86bb99a3f7_3, local_t2p_l1065_b6437e2bdf_4, local_t2p_l1066_a9cef2f0ee_5, local_t2p_l1067_c3e4b71e2a_6, local_t2p_l1068_9c6f4a6a20_7, local_t2p_l1069_35e641afb9_8, local_t2p_l1070_222e61ecf2_9
            value_138 = local_t2p_l1067_c3e4b71e2a_6
            value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_138, True)
            value_140 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_139, "getItem", True)
            local_t2p_l1088_6ec90a5108_140 = value_140
            value_142 = local_t2p_l1088_6ec90a5108_140
            value_143 = "bind"
            value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_143,))
            value_145 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_142, value_144, True)
            local_t2p_l1089_a8052eb324_145 = value_145
            value_147 = local_t2p_l1088_6ec90a5108_140
            value_148 = local_t2p_l1089_a8052eb324_145
            value_149 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_147, value_148, True)
            local_t2p_l1090_04032e6ced_149 = value_149
            value_151 = local_t2p_l1090_04032e6ced_149
            value_152 = local_t2p_l1088_6ec90a5108_140
            value_153 = local_t2p_l1089_a8052eb324_145
            value_154 = local_t2p_l1067_c3e4b71e2a_6
            value_155 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_154, True)
            value_156 = _Cell(value_155)
            value_157 = _Vector([value_156], 1)
            local_t2p_l1091_b2f5ec971b_157 = _Cell(value_157)
            value_159 = local_t2p_l1091_b2f5ec971b_157
            value_160 = value_159
            value_161 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_151, value_152, value_153, value_160, True)
            value_162 = value_161
            return value_162
        value_163 = value_137()
        value_164 = _Cell(value_163)
        value_165 = _Vector([value_164], 1)
        local_t2p_l1092_b1d9b8ff39_165 = _Cell(value_165)
        value_167 = local_t2p_l1092_b1d9b8ff39_165
        value_168 = value_167
        value_169 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_135, value_136, value_168, "toThenable", True, True)
        value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_171 = local_t2p_l1063_0832bcb60b_2
        value_172 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_171, True)
        value_173 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_172, "name", True)
        value_174 = _Cell(value_173)
        value_175 = _Vector([value_174], 1)
        local_t2p_l1093_c475a4fb51_175 = _Cell(value_175)
        value_177 = local_t2p_l1093_c475a4fb51_175
        value_178 = value_177
        value_179 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_169, value_170, value_178, "toThenable(...)", True, True)
        local_t2p_l1094_94c0690383_179 = value_179
        value_181 = local_t2p_l1094_94c0690383_179
        value_182 = "then"
        value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_182,))
        value_184 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_181, value_183, True)
        local_t2p_l1095_baf5403672_184 = value_184
        value_186 = local_t2p_l1094_94c0690383_179
        value_187 = local_t2p_l1095_baf5403672_184
        value_188 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_186, value_187, True)
        local_t2p_l1096_5d05e007d6_188 = value_188
        value_190 = local_t2p_l1096_5d05e007d6_188
        value_191 = local_t2p_l1094_94c0690383_179
        value_192 = local_t2p_l1095_baf5403672_184
        value_193 = local_t2p_l1063_0832bcb60b_2
        value_194 = _Cell(value_193)
        def value_195(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_d6ab9f6c6ccb.fn____npm_cache_packages_087394cbb9aede56c3_203825a052(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_196 = capture0._value if not capture0._state else capture0.get()
                value_197 = _Cell(value_196)
                return value_195(value_197)
            return _Function(unit_d6ab9f6c6ccb.fn____npm_cache_packages_087394cbb9aede56c3_203825a052, invoke, clone, state._function_code(unit_d6ab9f6c6ccb.fn____npm_cache_packages_087394cbb9aede56c3_203825a052), (state, capture0,))
        value_198 = value_195(value_194)
        value_199 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_198, True)
        value_200 = _Cell(value_199)
        value_201 = _Vector([value_200], 1)
        local_t2p_l1097_e0f447ecb2_201 = _Cell(value_201)
        value_203 = local_t2p_l1097_e0f447ecb2_201
        value_204 = value_203
        value_205 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_190, value_191, value_192, value_204, True)
        value_206 = value_205
        local_t2p_l1098_5d247c8d0c_206 = value_206
        value_208 = local_t2p_l1098_5d247c8d0c_206
        value_209 = "then"
        value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_209,))
        value_211 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_208, value_210, True)
        local_t2p_l1099_8ad209721c_211 = value_211
        value_213 = local_t2p_l1098_5d247c8d0c_206
        value_214 = local_t2p_l1099_8ad209721c_211
        value_215 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_213, value_214, True)
        local_t2p_l1100_f951e1fb31_215 = value_215
        value_217 = local_t2p_l1100_f951e1fb31_215
        value_218 = local_t2p_l1098_5d247c8d0c_206
        value_219 = local_t2p_l1099_8ad209721c_211
        value_220 = local_t2p_l1063_0832bcb60b_2
        value_221 = _Cell(value_220)
        def value_222(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_071eec8ac670.fn____npm_cache_packages_087394cbb9aede56c3_0fae22055a(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_223 = capture0._value if not capture0._state else capture0.get()
                value_224 = _Cell(value_223)
                return value_222(value_224)
            return _Function(unit_071eec8ac670.fn____npm_cache_packages_087394cbb9aede56c3_0fae22055a, invoke, clone, state._function_code(unit_071eec8ac670.fn____npm_cache_packages_087394cbb9aede56c3_0fae22055a), (state, capture0,))
        value_225 = value_222(value_221)
        value_226 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_225, True)
        value_227 = _Cell(value_226)
        value_228 = _Vector([value_227], 1)
        local_t2p_l1101_34f40f1705_228 = _Cell(value_228)
        value_230 = local_t2p_l1101_34f40f1705_228
        value_231 = value_230
        value_232 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_217, value_218, value_219, value_231, True)
        value_233 = value_232
        local_t2p_l1102_f3c56e2d52_233 = value_233
        value_235 = local_t2p_l1102_f3c56e2d52_233
        value_236 = "then"
        value_237 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_236,))
        value_238 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_235, value_237, True)
        local_t2p_l1103_a74c1398dc_238 = value_238
        value_240 = local_t2p_l1102_f3c56e2d52_233
        value_241 = local_t2p_l1103_a74c1398dc_238
        value_242 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_240, value_241, True)
        local_t2p_l1104_b2e9ccb814_242 = value_242
        value_244 = local_t2p_l1104_b2e9ccb814_242
        value_245 = local_t2p_l1102_f3c56e2d52_233
        value_246 = local_t2p_l1103_a74c1398dc_238
        value_247 = local_t2p_l1061_5e89641294_0
        value_248 = _Cell(value_247)
        value_249 = local_t2p_l1062_6b4fc901c6_1
        value_250 = _Cell(value_249)
        value_251 = local_t2p_l1063_0832bcb60b_2
        value_252 = _Cell(value_251)
        value_253 = local_t2p_l1068_9c6f4a6a20_7
        value_254 = _Cell(value_253)
        value_255 = local_t2p_l1069_35e641afb9_8
        value_256 = _Cell(value_255)
        value_257 = local_t2p_l1070_222e61ecf2_9
        value_258 = _Cell(value_257)
        def value_259(capture0, capture1, capture2, capture3, capture4, capture5):
            def invoke(argument6, argument7, argument8, argument9):
                return unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_451ba9d104(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7), _Cell(argument8), _Cell(argument9))
            def clone():
                value_260 = capture0._value if not capture0._state else capture0.get()
                value_261 = _storage._copy_e18b50ad06c684(value_260, True)
                value_262 = _Cell(value_261)
                value_263 = capture1._value if not capture1._state else capture1.get()
                value_264 = _storage._copy_e18b50ad06c684(value_263, True)
                value_265 = _Cell(value_264)
                value_266 = capture2._value if not capture2._state else capture2.get()
                value_267 = _Cell(value_266)
                value_268 = capture3._value if not capture3._state else capture3.get()
                value_269 = _Cell(value_268)
                value_270 = capture4._value if not capture4._state else capture4.get()
                value_271 = _Cell(value_270)
                value_272 = capture5._value if not capture5._state else capture5.get()
                value_273 = _Cell(value_272)
                return value_259(value_262, value_265, value_267, value_269, value_271, value_273)
            return _Function(unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_451ba9d104, invoke, clone, state._function_code(unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_451ba9d104), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
        value_274 = value_259(value_248, value_250, value_252, value_254, value_256, value_258)
        value_275 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_274, True)
        value_276 = _Cell(value_275)
        value_277 = _Vector([value_276], 1)
        local_t2p_l1105_9b84fb5548_277 = _Cell(value_277)
        value_279 = local_t2p_l1105_9b84fb5548_277
        value_280 = value_279
        value_281 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_244, value_245, value_246, value_280, True)
        value_282 = value_281
        local_t2p_l1106_9c8d00aa3c_282 = value_282
        value_284 = local_t2p_l1106_9c8d00aa3c_282
        value_285 = "then"
        value_286 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_285,))
        value_287 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_284, value_286, True)
        local_t2p_l1107_9cec19b6df_287 = value_287
        value_289 = local_t2p_l1106_9c8d00aa3c_282
        value_290 = local_t2p_l1107_9cec19b6df_287
        value_291 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_289, value_290, True)
        local_t2p_l1108_afe448de57_291 = value_291
        value_293 = local_t2p_l1108_afe448de57_291
        value_294 = local_t2p_l1106_9c8d00aa3c_282
        value_295 = local_t2p_l1107_9cec19b6df_287
        value_296 = local_t2p_l1064_86bb99a3f7_3
        value_297 = _Cell(value_296)
        value_298 = local_t2p_l1066_a9cef2f0ee_5
        value_299 = _Cell(value_298)
        value_300 = local_t2p_l1070_222e61ecf2_9
        value_301 = _Cell(value_300)
        value_302 = local_t2p_l1075_ffeb29e619_19
        value_303 = _Cell(value_302)
        def value_304(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_436cf39909(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_305 = capture0._value if not capture0._state else capture0.get()
                value_306 = _Cell(value_305)
                value_307 = capture1._value if not capture1._state else capture1.get()
                value_308 = _Cell(value_307)
                value_309 = capture2._value if not capture2._state else capture2.get()
                value_310 = _Cell(value_309)
                value_311 = capture3._value if not capture3._state else capture3.get()
                value_312 = _Cell(value_311)
                return value_304(value_306, value_308, value_310, value_312)
            return _Function(unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_436cf39909, invoke, clone, state._function_code(unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_436cf39909), (state, capture0, capture1, capture2, capture3,))
        value_313 = value_304(value_297, value_299, value_301, value_303)
        value_314 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_313, True)
        value_315 = _Cell(value_314)
        value_316 = _Vector([value_315], 1)
        local_t2p_l1109_d7d3661532_316 = _Cell(value_316)
        value_318 = local_t2p_l1109_d7d3661532_316
        value_319 = value_318
        value_320 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_293, value_294, value_295, value_319, True)
        value_321 = value_320
        local_t2p_l1110_fb1984120f_321 = value_321
        value_323 = local_t2p_l1110_fb1984120f_321
        value_324 = "catch"
        value_325 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_324,))
        value_326 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_323, value_325, True)
        local_t2p_l1111_d7942d751b_326 = value_326
        value_328 = local_t2p_l1110_fb1984120f_321
        value_329 = local_t2p_l1111_d7942d751b_326
        value_330 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_328, value_329, True)
        local_t2p_l1112_37cf3d75dc_330 = value_330
        value_332 = local_t2p_l1112_37cf3d75dc_330
        value_333 = local_t2p_l1110_fb1984120f_321
        value_334 = local_t2p_l1111_d7942d751b_326
        value_335 = local_t2p_l1075_ffeb29e619_19
        value_336 = _Cell(value_335)
        def value_337(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn____npm_cache_packages_087394cbb9aede56c3_8a818f4c13(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_338 = capture0._value if not capture0._state else capture0.get()
                value_339 = _Cell(value_338)
                return value_337(value_339)
            return _Function(fn____npm_cache_packages_087394cbb9aede56c3_8a818f4c13, invoke, clone, state._function_code(fn____npm_cache_packages_087394cbb9aede56c3_8a818f4c13), (state, capture0,))
        value_340 = value_337(value_336)
        value_341 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_340, True)
        value_342 = _Cell(value_341)
        value_343 = _Vector([value_342], 1)
        local_t2p_l1113_b2a2107126_343 = _Cell(value_343)
        value_345 = local_t2p_l1113_b2a2107126_343
        value_346 = value_345
        value_347 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_332, value_333, value_334, value_346, True)
        value_348 = value_347
        return value_348
        value_349 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_349
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_0d4cf21251 = False
def fn____npm_cache_packages_087394cbb9aede56c3_0d4cf21251(state, local_t2p_l1128_a1f5f07b7e_0, local_t2p_l1129_24b8944fa4_1, local_t2p_l1130_1245eab668_2, local_t2p_l1131_ecf8788dfa_3, local_t2p_l1132_4570ac54ee_4, local_t2p_l1133_0ef4a9882e_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_0d4cf21251"
    if not _by_value:
        local_t2p_l1128_a1f5f07b7e_0 = local_t2p_l1128_a1f5f07b7e_0._value if not local_t2p_l1128_a1f5f07b7e_0._state else local_t2p_l1128_a1f5f07b7e_0.get()
        local_t2p_l1129_24b8944fa4_1 = local_t2p_l1129_24b8944fa4_1._value if not local_t2p_l1129_24b8944fa4_1._state else local_t2p_l1129_24b8944fa4_1.get()
        local_t2p_l1133_0ef4a9882e_5 = local_t2p_l1133_0ef4a9882e_5._value if not local_t2p_l1133_0ef4a9882e_5._state else local_t2p_l1133_0ef4a9882e_5.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_0d4cf21251, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_0d4cf21251:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_0d4cf21251 = True
    try:
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1134_0760a10d62_7 = value_7
        value_9 = local_t2p_l1134_0760a10d62_7
        value_10 = local_t2p_l1128_a1f5f07b7e_0
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10, True)
        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_9, value_11, True)
        value_13 = local_t2p_l1134_0760a10d62_7
        value_14 = local_t2p_l1133_0ef4a9882e_5
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_13, value_14, True)
        value_16 = local_t2p_l1134_0760a10d62_7
        value_17 = value_16
        local_t2p_l1135_2adecf0759_17 = value_17
        value_19 = local_t2p_l1128_a1f5f07b7e_0
        value_20 = local_t2p_l1135_2adecf0759_17
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_19, value_20, True)
        value_22 = local_t2p_l1135_2adecf0759_17
        value_23 = value_22
        value_24 = value_23
        value_25 = local_t2p_l1133_0ef4a9882e_5
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "getStorage", True)
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_26, True)
        if value_27:
            value_28 = local_t2p_l1133_0ef4a9882e_5
            local_t2p_l1136_47c7ec5d96_28 = value_28
            value_30 = local_t2p_l1136_47c7ec5d96_28
            value_31 = "getStorage"
            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
            value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_30, value_32, True)
            local_t2p_l1137_12b0df9f81_33 = value_33
            value_35 = local_t2p_l1136_47c7ec5d96_28
            value_36 = local_t2p_l1137_12b0df9f81_33
            value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_35, value_36, True)
            local_t2p_l1138_803c20f5a9_37 = value_37
            value_39 = local_t2p_l1138_803c20f5a9_37
            value_40 = local_t2p_l1136_47c7ec5d96_28
            value_41 = local_t2p_l1137_12b0df9f81_33
            value_42 = _Vector([], 0)
            local_t2p_l1139_adc0719576_42 = _Cell(value_42)
            value_44 = local_t2p_l1139_adc0719576_42
            value_45 = value_44
            value_46 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_39, value_40, value_41, value_45, True)
            value_47 = value_46
            local_t2p_l1140_d1dba124eb_47 = value_47
            value_49 = local_t2p_l1129_24b8944fa4_1
            value_50 = local_t2p_l1140_d1dba124eb_47
            value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_49, value_50, True)
            value_52 = local_t2p_l1140_d1dba124eb_47
            value_53 = value_52
            value_54 = value_53
        else:
            pass
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_55
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_f255acdbdc = False
def fn____npm_cache_packages_087394cbb9aede56c3_f255acdbdc(state, local_t2p_l1349_ff749b0420_0, local_t2p_l1350_ddfdc68450_1, local_t2p_l1351_23c3010850_2, local_t2p_l1352_e7558644dc_3, local_t2p_l1353_bd557e7b70_4, local_t2p_l1354_a2d2b0bb8e_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_f255acdbdc"
    if not _by_value:
        local_t2p_l1349_ff749b0420_0 = local_t2p_l1349_ff749b0420_0._value if not local_t2p_l1349_ff749b0420_0._state else local_t2p_l1349_ff749b0420_0.get()
        local_t2p_l1350_ddfdc68450_1 = local_t2p_l1350_ddfdc68450_1._value if not local_t2p_l1350_ddfdc68450_1._state else local_t2p_l1350_ddfdc68450_1.get()
        local_t2p_l1351_23c3010850_2 = local_t2p_l1351_23c3010850_2._value if not local_t2p_l1351_23c3010850_2._state else local_t2p_l1351_23c3010850_2.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_f255acdbdc, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_f255acdbdc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_f255acdbdc = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "state", False, True)
        local_t2p_l1355_cc238665f7_7 = value_7
        value_9 = local_t2p_l1355_cc238665f7_7
        value_10 = local_t2p_l1350_ddfdc68450_1
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10, True)
        local_t2p_l1356_f950d85c5f_11 = value_11
        value_13 = local_t2p_l1356_f950d85c5f_11
        value_14 = "partialize"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_13, value_15, True)
        local_t2p_l1357_64ca0be185_16 = value_16
        value_18 = local_t2p_l1356_f950d85c5f_11
        value_19 = local_t2p_l1357_64ca0be185_16
        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_18, value_19, True)
        local_t2p_l1358_38189c236d_20 = value_20
        value_22 = local_t2p_l1358_38189c236d_20
        value_23 = local_t2p_l1356_f950d85c5f_11
        value_24 = local_t2p_l1357_64ca0be185_16
        value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1359_dba9e304f4_25 = value_25
        value_27 = local_t2p_l1359_dba9e304f4_25
        value_28 = local_t2p_l1349_ff749b0420_0
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_30 = _Vector([], 0)
        local_t2p_l1360_d60e91241d_30 = _Cell(value_30)
        value_32 = local_t2p_l1360_d60e91241d_30
        value_33 = value_32
        value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_28, value_29, value_33, "get", True, True)
        value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_27, value_34, True)
        value_36 = local_t2p_l1359_dba9e304f4_25
        value_37 = value_36
        value_38 = _Cell(value_37)
        value_39 = _Vector([value_38], 1)
        local_t2p_l1361_81e2d0bbaa_39 = _Cell(value_39)
        value_41 = local_t2p_l1361_81e2d0bbaa_39
        value_42 = value_41
        value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_22, value_23, value_24, value_42, True)
        value_44 = value_43
        value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_44, True)
        value_46 = local_t2p_l1351_23c3010850_2
        value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46, True)
        local_t2p_l1362_19ec6714a5_47 = value_47
        value_49 = local_t2p_l1362_19ec6714a5_47
        value_50 = "setItem"
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
        value_52 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_49, value_51, True)
        local_t2p_l1363_a1cdd80621_52 = value_52
        value_54 = local_t2p_l1362_19ec6714a5_47
        value_55 = local_t2p_l1363_a1cdd80621_52
        value_56 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_54, value_55, True)
        local_t2p_l1364_02d590daf2_56 = value_56
        value_58 = local_t2p_l1364_02d590daf2_56
        value_59 = local_t2p_l1362_19ec6714a5_47
        value_60 = local_t2p_l1363_a1cdd80621_52
        value_61 = local_t2p_l1350_ddfdc68450_1
        value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_61, True)
        value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_62, "name", True)
        value_64 = _Cell(value_63)
        value_65 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1365_b7974e2deb_65 = value_65
        value_67 = local_t2p_l1365_b7974e2deb_65
        value_68 = local_t2p_l1355_cc238665f7_7
        value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_68, True)
        value_70 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_67, "state", value_69, True)
        value_71 = local_t2p_l1365_b7974e2deb_65
        value_72 = local_t2p_l1350_ddfdc68450_1
        value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72, True)
        value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_73, "version", True)
        value_75 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_71, "version", value_74, True)
        value_76 = local_t2p_l1365_b7974e2deb_65
        value_77 = value_76
        value_78 = _Cell(value_77)
        value_79 = _Vector([value_64, value_78], 2)
        local_t2p_l1366_2ccc6e7158_79 = _Cell(value_79)
        value_81 = local_t2p_l1366_2ccc6e7158_79
        value_82 = value_81
        value_83 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_58, value_59, value_60, value_82, True)
        value_84 = value_83
        return value_84
        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_85
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_0aedc94989 = False
def fn____npm_cache_packages_087394cbb9aede56c3_0aedc94989(state, local_t2p_l1527_b5c3df7bb0_0, local_t2p_l1528_573427bb05_1, local_t2p_l1529_2cdfe32e2a_2, local_t2p_l1530_bff00b1b89_3, local_t2p_l1531_b5bcb4915c_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_0aedc94989"
    if not _by_value:
        local_t2p_l1527_b5c3df7bb0_0 = local_t2p_l1527_b5c3df7bb0_0._value if not local_t2p_l1527_b5c3df7bb0_0._state else local_t2p_l1527_b5c3df7bb0_0.get()
        local_t2p_l1531_b5bcb4915c_4 = local_t2p_l1531_b5bcb4915c_4._value if not local_t2p_l1531_b5bcb4915c_4._state else local_t2p_l1531_b5bcb4915c_4.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_0aedc94989, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_0aedc94989:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_0aedc94989 = True
    try:
        value_6 = local_t2p_l1527_b5c3df7bb0_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        value_8 = _Cell(value_7)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_10 = _Cell(value_9)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_8, value_10)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13, True)
        if value_14:
            value_16 = 0.0
            value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_16,))
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_19 = value_18
            value_15 = value_19
        else:
            value_20 = local_t2p_l1527_b5c3df7bb0_0
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20, True)
            value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_23 = 0.0
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_23,))
            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_26 = value_25
            value_27 = _Cell(value_26)
            value_28 = local_t2p_l1531_b5bcb4915c_4
            value_29 = _Cell(value_28)
            value_30 = _Vector([value_27, value_29], 2)
            local_t2p_l1532_3de3f6f628_30 = _Cell(value_30)
            value_32 = local_t2p_l1532_3de3f6f628_30
            value_33 = value_32
            value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_21, value_22, value_33, "postRehydrationCallback", True, True)
            value_15 = value_34
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_35
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_d205a76fc0 = False
def fn____npm_cache_packages_087394cbb9aede56c3_d205a76fc0(state, local_t2p_l1618_0b7ee226e5_0, local_t2p_l1619_815cffc3c1_1, local_t2p_l1620_77574b5ffb_2, local_t2p_l1621_5eca5aa561_3, local_t2p_l1622_fa4d1e5576_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_d205a76fc0"
    if not _by_value:
        local_t2p_l1618_0b7ee226e5_0 = local_t2p_l1618_0b7ee226e5_0._value if not local_t2p_l1618_0b7ee226e5_0._state else local_t2p_l1618_0b7ee226e5_0.get()
        local_t2p_l1619_815cffc3c1_1 = local_t2p_l1619_815cffc3c1_1._value if not local_t2p_l1619_815cffc3c1_1._state else local_t2p_l1619_815cffc3c1_1.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_d205a76fc0, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_d205a76fc0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_d205a76fc0 = True
    try:
        value_6 = local_t2p_l1619_815cffc3c1_1
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        value_8 = _Cell(value_7)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_10 = _Cell(value_9)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_8, value_10)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13, True)
        if value_14:
            value_16 = 0.0
            value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_16,))
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_19 = value_18
            value_15 = value_19
        else:
            value_20 = local_t2p_l1619_815cffc3c1_1
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20, True)
            local_t2p_l1623_8aa01d5e3c_21 = value_21
            value_23 = local_t2p_l1623_8aa01d5e3c_21
            value_24 = "removeItem"
            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
            value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_23, value_25, True)
            local_t2p_l1624_6b6b94acf3_26 = value_26
            value_28 = local_t2p_l1623_8aa01d5e3c_21
            value_29 = local_t2p_l1624_6b6b94acf3_26
            value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_28, value_29, True)
            local_t2p_l1625_475a7b3033_30 = value_30
            value_32 = local_t2p_l1625_475a7b3033_30
            value_33 = local_t2p_l1623_8aa01d5e3c_21
            value_34 = local_t2p_l1624_6b6b94acf3_26
            value_35 = local_t2p_l1618_0b7ee226e5_0
            value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_35, True)
            value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "name", True)
            value_38 = _Cell(value_37)
            value_39 = _Vector([value_38], 1)
            local_t2p_l1626_4b7331ba58_39 = _Cell(value_39)
            value_41 = local_t2p_l1626_4b7331ba58_39
            value_42 = value_41
            value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_32, value_33, value_34, value_42, True)
            value_44 = value_43
            value_15 = value_44
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_45
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_85f09b3d01 = False
def fn____npm_cache_packages_087394cbb9aede56c3_85f09b3d01(state, local_t2p_l1714_0656b8ade9_0, local_t2p_l1715_87f095d5a5_1, local_t2p_l1716_01c8f5e0f8_2, local_t2p_l1717_aa343da678_3, local_t2p_l1718_b778939fb9_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_85f09b3d01"
    if not _by_value:
        local_t2p_l1714_0656b8ade9_0 = local_t2p_l1714_0656b8ade9_0._value if not local_t2p_l1714_0656b8ade9_0._state else local_t2p_l1714_0656b8ade9_0.get()
        local_t2p_l1715_87f095d5a5_1 = local_t2p_l1715_87f095d5a5_1._value if not local_t2p_l1715_87f095d5a5_1._state else local_t2p_l1715_87f095d5a5_1.get()
        local_t2p_l1716_01c8f5e0f8_2 = local_t2p_l1716_01c8f5e0f8_2._value if not local_t2p_l1716_01c8f5e0f8_2._state else local_t2p_l1716_01c8f5e0f8_2.get()
        local_t2p_l1718_b778939fb9_4 = local_t2p_l1718_b778939fb9_4._value if not local_t2p_l1718_b778939fb9_4._state else local_t2p_l1718_b778939fb9_4.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_85f09b3d01, unit_51fda80c043a, unit_958813c7e5b7
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_85f09b3d01:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_e as unit_958813c7e5b7
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_85f09b3d01 = True
    try:
        value_6 = local_t2p_l1714_0656b8ade9_0
        value_7 = local_t2p_l1718_b778939fb9_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1715_87f095d5a5_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1716_01c8f5e0f8_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1718_b778939fb9_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_c76005e545(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_222211751e = False
def fn____npm_cache_packages_087394cbb9aede56c3_222211751e(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_222211751e"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_222211751e, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_222211751e:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_222211751e = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "persistImpl", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_06c5194a1a = False
def fn____npm_cache_packages_087394cbb9aede56c3_06c5194a1a(state) -> None:
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_06c5194a1a"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_06c5194a1a, unit_176a4f69985d
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_06c5194a1a:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_1 as unit_176a4f69985d
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_06c5194a1a = True
    try:
        value_1 = unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_354ae0f3cc(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
