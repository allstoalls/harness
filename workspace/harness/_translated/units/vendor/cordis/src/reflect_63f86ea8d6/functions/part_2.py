# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_reflect_ts_isSpecialPr_2cc7020516 = False
def fn_vendor_cordis_src_reflect_ts_isSpecialPr_2cc7020516(state, local_t2p_l35_b2aa569bbd_0, local_t2p_l36_817f2a98e4_1, local_t2p_l37_91a9f6584d_2, local_t2p_l38_1ba6fabe56_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_isSpecialPr_2cc7020516"
    if not _by_value:
        local_t2p_l38_1ba6fabe56_3 = local_t2p_l38_1ba6fabe56_3._value if not local_t2p_l38_1ba6fabe56_3._state else local_t2p_l38_1ba6fabe56_3.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_isSpecialPr_2cc7020516, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b692c8740207, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_isSpecialPr_2cc7020516:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.cordis.src import reflect_63f86ea8d6 as unit_b692c8740207
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_isSpecialPr_2cc7020516 = True
    try:
        value_5 = local_t2p_l38_1ba6fabe56_3
        value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_5, True)
        value_7 = value_6
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = "symbol"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        local_t2p_l39_f5e4bdac94_13 = _Cell(value_13)
        while True:
            value_15 = True
            if not value_15:
                break
            try:
                value_16 = local_t2p_l39_f5e4bdac94_13._value if not local_t2p_l39_f5e4bdac94_13._state else local_t2p_l39_f5e4bdac94_13.get()
                value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
                value_18 = not (value_17)
                if value_18:
                    value_19 = state.global_vendor_cordis_src_reflect_ts_RESERVED_WO_67076d79f3
                    value_19 = value_19._value if not value_19._state else value_19.get()
                    value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_19, "RESERVED_WORDS", True)
                    local_t2p_l40_8779ef86a9_20 = value_20
                    value_22 = local_t2p_l40_8779ef86a9_20
                    value_23 = "includes"
                    value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
                    value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_22, value_24, True)
                    local_t2p_l41_2e65edf862_25 = value_25
                    value_27 = local_t2p_l40_8779ef86a9_20
                    value_28 = local_t2p_l41_2e65edf862_25
                    value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_27, value_28, True)
                    local_t2p_l42_cf6373f4d7_29 = value_29
                    value_31 = local_t2p_l42_cf6373f4d7_29
                    value_32 = local_t2p_l40_8779ef86a9_20
                    value_33 = local_t2p_l41_2e65edf862_25
                    value_34 = local_t2p_l38_1ba6fabe56_3
                    value_35 = _Cell(value_34)
                    value_36 = _Vector([value_35], 1)
                    local_t2p_l43_afdf41e8b9_36 = _Cell(value_36)
                    value_38 = local_t2p_l43_afdf41e8b9_36
                    value_39 = value_38
                    value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_31, value_32, value_33, value_39, True)
                    value_41 = value_40
                    local_t2p_l39_f5e4bdac94_13._value = value_41
                    local_t2p_l39_f5e4bdac94_13._state = 0
                else:
                    raise _Break()
                value_42 = local_t2p_l39_f5e4bdac94_13._value if not local_t2p_l39_f5e4bdac94_13._state else local_t2p_l39_f5e4bdac94_13.get()
                value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_42, True)
                value_44 = not (value_43)
                if value_44:
                    value_45 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "parseInt", True, True)
                    value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_47 = local_t2p_l38_1ba6fabe56_3
                    value_48 = _Cell(value_47)
                    value_49 = _Vector([value_48], 1)
                    local_t2p_l44_98e87f3811_49 = _Cell(value_49)
                    value_51 = local_t2p_l44_98e87f3811_49
                    value_52 = value_51
                    value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_45, value_46, value_52, "parseInt", True, True)
                    local_t2p_l45_43479e4ff3_53 = value_53
                    value_55 = local_t2p_l45_43479e4ff3_53
                    value_56 = "toString"
                    value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
                    value_58 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_55, value_57, True)
                    local_t2p_l46_1d7e83e9bb_58 = value_58
                    value_60 = local_t2p_l45_43479e4ff3_53
                    value_61 = local_t2p_l46_1d7e83e9bb_58
                    value_62 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_60, value_61, True)
                    local_t2p_l47_e24738c294_62 = value_62
                    value_64 = local_t2p_l47_e24738c294_62
                    value_65 = local_t2p_l45_43479e4ff3_53
                    value_66 = local_t2p_l46_1d7e83e9bb_58
                    value_67 = _Vector([], 0)
                    local_t2p_l48_6e13c3f6c3_67 = _Cell(value_67)
                    value_69 = local_t2p_l48_6e13c3f6c3_67
                    value_70 = value_69
                    value_71 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_64, value_65, value_66, value_70, True)
                    value_72 = value_71
                    value_73 = local_t2p_l38_1ba6fabe56_3
                    value_74 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_72, value_73, True)
                    value_75 = value_74
                    value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_75,))
                    local_t2p_l39_f5e4bdac94_13._value = value_76
                    local_t2p_l39_f5e4bdac94_13._state = 0
                else:
                    raise _Break()
                value_77 = local_t2p_l39_f5e4bdac94_13._value if not local_t2p_l39_f5e4bdac94_13._state else local_t2p_l39_f5e4bdac94_13.get()
                value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_77, True)
                value_79 = not (value_78)
                if value_79:
                    value_80 = local_t2p_l38_1ba6fabe56_3
                    local_t2p_l49_dfa465f779_80 = value_80
                    value_82 = local_t2p_l49_dfa465f779_80
                    value_83 = "startsWith"
                    value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
                    value_85 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_82, value_84, True)
                    local_t2p_l50_a93244f920_85 = value_85
                    value_87 = local_t2p_l49_dfa465f779_80
                    value_88 = local_t2p_l50_a93244f920_85
                    value_89 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_87, value_88, True)
                    local_t2p_l51_495981ac44_89 = value_89
                    value_91 = local_t2p_l51_495981ac44_89
                    value_92 = local_t2p_l49_dfa465f779_80
                    value_93 = local_t2p_l50_a93244f920_85
                    value_94 = "_"
                    value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
                    value_96 = _Cell(value_95)
                    value_97 = _Vector([value_96], 1)
                    local_t2p_l52_4223434bf1_97 = _Cell(value_97)
                    value_99 = local_t2p_l52_4223434bf1_97
                    value_100 = value_99
                    value_101 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_91, value_92, value_93, value_100, True)
                    value_102 = value_101
                    local_t2p_l39_f5e4bdac94_13._value = value_102
                    local_t2p_l39_f5e4bdac94_13._state = 0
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
        value_103 = local_t2p_l39_f5e4bdac94_13._value if not local_t2p_l39_f5e4bdac94_13._state else local_t2p_l39_f5e4bdac94_13.get()
        value_104 = value_103
        return value_104
        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_105
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_ve_3db376bd3c = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_ve_3db376bd3c(state, local_t2p_l159_6525af1b89_0, local_t2p_l160_dba3228c45_1, local_t2p_l161_56399994a4_2, local_t2p_l162_8080691cd2_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_ve_3db376bd3c"
    if not _by_value:
        local_t2p_l159_6525af1b89_0 = local_t2p_l159_6525af1b89_0._value if not local_t2p_l159_6525af1b89_0._state else local_t2p_l159_6525af1b89_0.get()
        local_t2p_l160_dba3228c45_1 = local_t2p_l160_dba3228c45_1._value if not local_t2p_l160_dba3228c45_1._state else local_t2p_l160_dba3228c45_1.get()
        local_t2p_l162_8080691cd2_3 = local_t2p_l162_8080691cd2_3._value if not local_t2p_l162_8080691cd2_3._state else local_t2p_l162_8080691cd2_3.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_ve_3db376bd3c, unit_1e10c5c55ee0, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_ve_3db376bd3c:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_9 as unit_1e10c5c55ee0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_ve_3db376bd3c = True
    try:
        value_5 = local_t2p_l160_dba3228c45_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l162_8080691cd2_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l159_6525af1b89_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l162_8080691cd2_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_1e10c5c55ee0.fn_vendor_cordis_src_reflect_ts_createAcces_0e56cd7028(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_86_46f19980e2 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_86_46f19980e2(state, local_t2p_l237_c486ecb3d7_0, local_t2p_l238_82cc8a8f4f_1, local_t2p_l239_4a1fc9c484_2, local_t2p_l240_b2de68daa3_3, local_t2p_l241_ea025e53d8_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_86_46f19980e2"
    if not _by_value:
        local_t2p_l237_c486ecb3d7_0 = local_t2p_l237_c486ecb3d7_0._value if not local_t2p_l237_c486ecb3d7_0._state else local_t2p_l237_c486ecb3d7_0.get()
        local_t2p_l238_82cc8a8f4f_1 = local_t2p_l238_82cc8a8f4f_1._value if not local_t2p_l238_82cc8a8f4f_1._state else local_t2p_l238_82cc8a8f4f_1.get()
        local_t2p_l239_4a1fc9c484_2 = local_t2p_l239_4a1fc9c484_2._value if not local_t2p_l239_4a1fc9c484_2._state else local_t2p_l239_4a1fc9c484_2.get()
        local_t2p_l241_ea025e53d8_4 = local_t2p_l241_ea025e53d8_4._value if not local_t2p_l241_ea025e53d8_4._state else local_t2p_l241_ea025e53d8_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_86_46f19980e2, unit_51fda80c043a, unit_af5f5a333bcf
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_86_46f19980e2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_c as unit_af5f5a333bcf
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_86_46f19980e2 = True
    try:
        value_6 = local_t2p_l237_c486ecb3d7_0
        value_7 = local_t2p_l241_ea025e53d8_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l238_82cc8a8f4f_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l239_4a1fc9c484_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l241_ea025e53d8_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = local_t2p_l241_ea025e53d8_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
        value_17 = local_t2p_l241_ea025e53d8_4
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 2.0, True)
        value_19 = unit_af5f5a333bcf.fn_vendor_cordis_src_reflect_ts_t2p_fn_8631_e28de7ec21(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_10_1d779a4006 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_10_1d779a4006(state, local_t2p_l254_9eb1c5a67d_0, local_t2p_l255_f3b5395029_1, local_t2p_l256_f6bd75e590_2, local_t2p_l257_5f50f1db47_3, local_t2p_l258_e93f55970c_4, local_t2p_l259_a965fa378c_5, local_t2p_l260_14554628c3_6, local_t2p_l261_2cf8e99793_7, local_t2p_l262_1a84a42345_8, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_10_1d779a4006"
    if not _by_value:
        local_t2p_l254_9eb1c5a67d_0 = local_t2p_l254_9eb1c5a67d_0._value if not local_t2p_l254_9eb1c5a67d_0._state else local_t2p_l254_9eb1c5a67d_0.get()
        local_t2p_l255_f3b5395029_1 = local_t2p_l255_f3b5395029_1._value if not local_t2p_l255_f3b5395029_1._state else local_t2p_l255_f3b5395029_1.get()
        local_t2p_l256_f6bd75e590_2 = local_t2p_l256_f6bd75e590_2._value if not local_t2p_l256_f6bd75e590_2._state else local_t2p_l256_f6bd75e590_2.get()
        local_t2p_l257_5f50f1db47_3 = local_t2p_l257_5f50f1db47_3._value if not local_t2p_l257_5f50f1db47_3._state else local_t2p_l257_5f50f1db47_3.get()
        local_t2p_l258_e93f55970c_4 = local_t2p_l258_e93f55970c_4._value if not local_t2p_l258_e93f55970c_4._state else local_t2p_l258_e93f55970c_4.get()
        local_t2p_l259_a965fa378c_5 = local_t2p_l259_a965fa378c_5._value if not local_t2p_l259_a965fa378c_5._state else local_t2p_l259_a965fa378c_5.get()
        local_t2p_l260_14554628c3_6 = local_t2p_l260_14554628c3_6._value if not local_t2p_l260_14554628c3_6._state else local_t2p_l260_14554628c3_6.get()
        local_t2p_l262_1a84a42345_8 = local_t2p_l262_1a84a42345_8._value if not local_t2p_l262_1a84a42345_8._state else local_t2p_l262_1a84a42345_8.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_10_1d779a4006, unit_621a3ceec29a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_10_1d779a4006:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_0 as unit_621a3ceec29a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_10_1d779a4006 = True
    try:
        value_10 = local_t2p_l254_9eb1c5a67d_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l255_f3b5395029_1
        value_13 = local_t2p_l256_f6bd75e590_2
        value_14 = local_t2p_l257_5f50f1db47_3
        value_15 = local_t2p_l258_e93f55970c_4
        value_16 = local_t2p_l262_1a84a42345_8
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l259_a965fa378c_5
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l260_14554628c3_6
        value_21 = _Cell(value_20)
        value_22 = unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_fn_1059_c0214a527b(state, value_11, value_12, value_13, value_14, value_15, value_17, value_19, value_21, True)
        return value_22
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_5a4488d372 = False
def fn_vendor_cordis_src_reflect_ts_t2p_async_1_5a4488d372(state, local_t2p_l418_86f5d81ddc_0, local_t2p_l419_2e543eb58d_1, local_t2p_l420_2323411c5e_2, local_t2p_l421_8683cd7679_3, local_t2p_l422_e0d8907585_4, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_async_1_5a4488d372"
    if not _by_value:
        local_t2p_l418_86f5d81ddc_0 = local_t2p_l418_86f5d81ddc_0._value if not local_t2p_l418_86f5d81ddc_0._state else local_t2p_l418_86f5d81ddc_0.get()
        local_t2p_l419_2e543eb58d_1 = local_t2p_l419_2e543eb58d_1._value if not local_t2p_l419_2e543eb58d_1._state else local_t2p_l419_2e543eb58d_1.get()
        local_t2p_l420_2323411c5e_2 = local_t2p_l420_2323411c5e_2._value if not local_t2p_l420_2323411c5e_2._state else local_t2p_l420_2323411c5e_2.get()
        local_t2p_l421_8683cd7679_3 = local_t2p_l421_8683cd7679_3._value if not local_t2p_l421_8683cd7679_3._state else local_t2p_l421_8683cd7679_3.get()
        local_t2p_l422_e0d8907585_4 = local_t2p_l422_e0d8907585_4._value if not local_t2p_l422_e0d8907585_4._state else local_t2p_l422_e0d8907585_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_5a4488d372, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_af5f5a333bcf, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_5a4488d372:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_c as unit_af5f5a333bcf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_5a4488d372 = True
    try:
        value_6 = local_t2p_l422_e0d8907585_4
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6, True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "ctx", True)
        local_t2p_l423_fc274b76e1_8 = value_8
        value_10 = local_t2p_l423_fc274b76e1_8
        value_11 = "isolate"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l424_7b20a309d4_13 = value_13
        value_15 = local_t2p_l423_fc274b76e1_8
        value_16 = local_t2p_l424_7b20a309d4_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l425_ecf64a3b95_17 = value_17
        value_19 = local_t2p_l425_ecf64a3b95_17
        value_20 = local_t2p_l423_fc274b76e1_8
        value_21 = local_t2p_l424_7b20a309d4_13
        value_22 = local_t2p_l419_2e543eb58d_1
        if value_22 is None:
            raise PortableFault(1, None)
        value_23 = value_22._value if not value_22._state else value_22.get()
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l420_2323411c5e_2
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25, True)
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_26, "isolate", True)
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_24, value_28], 2)
        local_t2p_l426_7af04a8f4d_29 = _Cell(value_29)
        value_31 = local_t2p_l426_7af04a8f4d_29
        value_32 = value_31
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_32, True)
        value_34 = value_33
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, "reflect", True)
        local_t2p_l427_7597dba74e_35 = value_35
        value_37 = local_t2p_l427_7597dba74e_35
        value_38 = "notify"
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
        value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_37, value_39, True)
        local_t2p_l428_bb839307d8_40 = value_40
        value_42 = local_t2p_l427_7597dba74e_35
        value_43 = local_t2p_l428_bb839307d8_40
        value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_42, value_43, True)
        local_t2p_l429_566fb868c4_44 = value_44
        value_46 = local_t2p_l429_566fb868c4_44
        value_47 = local_t2p_l427_7597dba74e_35
        value_48 = local_t2p_l428_bb839307d8_40
        value_49 = local_t2p_l419_2e543eb58d_1
        if value_49 is None:
            raise PortableFault(1, None)
        value_50 = value_49._value if not value_49._state else value_49.get()
        value_51 = _Cell(value_50)
        value_52 = _Vector([value_51], 1)
        local_t2p_l430_688a88d892_52 = _Cell(value_52)
        value_54 = local_t2p_l430_688a88d892_52
        value_55 = value_54
        value_56 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_55, True)
        value_57 = _Cell(value_56)
        value_58 = _Vector([value_57], 1)
        local_t2p_l431_a3c7a6ae7b_58 = _Cell(value_58)
        value_60 = local_t2p_l431_a3c7a6ae7b_58
        value_61 = value_60
        value_62 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_46, value_47, value_48, value_61, True)
        value_63 = value_62
        value_64 = local_t2p_l422_e0d8907585_4
        value_65 = local_t2p_l418_86f5d81ddc_0
        value_66 = _Cell(value_65)
        value_67 = local_t2p_l419_2e543eb58d_1
        value_68 = _Cell(value_67)
        value_69 = local_t2p_l420_2323411c5e_2
        value_70 = _Cell(value_69)
        value_71 = local_t2p_l421_8683cd7679_3
        value_72 = _Cell(value_71)
        def value_73(capture0, capture1, capture2, capture3):
            def invoke(argument4):
                return unit_af5f5a333bcf.fn_vendor_cordis_src_reflect_ts_t2p_async_1_8c57920eaf(state, capture0, capture1, capture2, capture3, _Cell(argument4))
            def clone():
                value_74 = capture0._value if not capture0._state else capture0.get()
                value_75 = _storage._copy_e18b50ad06c684(value_74, True)
                value_76 = _Cell(value_75)
                value_77 = capture1._value if not capture1._state else capture1.get()
                value_78 = _Cell(value_77)
                value_79 = capture2._value if not capture2._state else capture2.get()
                value_80 = _Cell(value_79)
                value_81 = capture3._value if not capture3._state else capture3.get()
                value_82 = _Cell(value_81)
                return value_73(value_76, value_78, value_80, value_82)
            return _Function(unit_af5f5a333bcf.fn_vendor_cordis_src_reflect_ts_t2p_async_1_8c57920eaf, invoke, clone, state._function_code(unit_af5f5a333bcf.fn_vendor_cordis_src_reflect_ts_t2p_async_1_8c57920eaf), (state, capture0, capture1, capture2, capture3,))
        value_83 = value_73(value_66, value_68, value_70, value_72)
        value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_64, value_83, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_15_a271e4e4c4 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_15_a271e4e4c4(state, local_t2p_l622_45ac3b43a3_0, local_t2p_l623_9ee99d117b_1, local_t2p_l624_a8286437f2_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_15_a271e4e4c4"
    if not _by_value:
        local_t2p_l622_45ac3b43a3_0 = local_t2p_l622_45ac3b43a3_0._value if not local_t2p_l622_45ac3b43a3_0._state else local_t2p_l622_45ac3b43a3_0.get()
        local_t2p_l623_9ee99d117b_1 = local_t2p_l623_9ee99d117b_1._value if not local_t2p_l623_9ee99d117b_1._state else local_t2p_l623_9ee99d117b_1.get()
        local_t2p_l624_a8286437f2_2 = local_t2p_l624_a8286437f2_2._value if not local_t2p_l624_a8286437f2_2._state else local_t2p_l624_a8286437f2_2.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_15_a271e4e4c4, unit_0318d9b8e7b9, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_15_a271e4e4c4:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_1 as unit_0318d9b8e7b9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_15_a271e4e4c4 = True
    try:
        value_4 = local_t2p_l622_45ac3b43a3_0
        value_5 = local_t2p_l623_9ee99d117b_1
        value_6 = local_t2p_l624_a8286437f2_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l624_a8286437f2_2
        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, 1.0, True)
        value_11 = unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_method__eebac56f27(state, value_4, value_5, value_8, value_10, True)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_1e92fa5d77 = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_1e92fa5d77(state, local_t2p_l717_52e2ccf3b4_0, local_t2p_l718_7619bdef54_1, local_t2p_l719_923b901014_2, local_t2p_l720_5eb1284116_3, local_t2p_l721_7cc20d5e03_4, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_1e92fa5d77"
    if not _by_value:
        local_t2p_l717_52e2ccf3b4_0 = local_t2p_l717_52e2ccf3b4_0._value if not local_t2p_l717_52e2ccf3b4_0._state else local_t2p_l717_52e2ccf3b4_0.get()
        local_t2p_l718_7619bdef54_1 = local_t2p_l718_7619bdef54_1._value if not local_t2p_l718_7619bdef54_1._state else local_t2p_l718_7619bdef54_1.get()
        local_t2p_l719_923b901014_2 = local_t2p_l719_923b901014_2._value if not local_t2p_l719_923b901014_2._state else local_t2p_l719_923b901014_2.get()
        local_t2p_l720_5eb1284116_3 = local_t2p_l720_5eb1284116_3._value if not local_t2p_l720_5eb1284116_3._state else local_t2p_l720_5eb1284116_3.get()
        local_t2p_l721_7cc20d5e03_4 = local_t2p_l721_7cc20d5e03_4._value if not local_t2p_l721_7cc20d5e03_4._state else local_t2p_l721_7cc20d5e03_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_1e92fa5d77, unit_a28d0c353178, unit_bfeebae9a157
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_1e92fa5d77:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_4 as unit_bfeebae9a157
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_1e92fa5d77 = True
    try:
        value_6 = local_t2p_l721_7cc20d5e03_4
        value_7 = local_t2p_l721_7cc20d5e03_4
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7, True)
        value_9 = local_t2p_l717_52e2ccf3b4_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l718_7619bdef54_1
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l719_923b901014_2
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l720_5eb1284116_3
        value_16 = _Cell(value_15)
        def value_17(capture0, capture1, capture2, capture3):
            def invoke(argument4):
                return unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_generat_a28989c88a(state, capture0, capture1, capture2, capture3, _Cell(argument4))
            def clone():
                value_18 = capture0._value if not capture0._state else capture0.get()
                value_19 = _storage._copy_e18b50ad06c684(value_18, True)
                value_20 = _Cell(value_19)
                value_21 = capture1._value if not capture1._state else capture1.get()
                value_22 = _storage._copy_e18b50ad06c684(value_21, True)
                value_23 = _Cell(value_22)
                value_24 = capture2._value if not capture2._state else capture2.get()
                value_25 = _Cell(value_24)
                value_26 = capture3._value if not capture3._state else capture3.get()
                value_27 = _Cell(value_26)
                return value_17(value_20, value_23, value_25, value_27)
            return _Function(unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_generat_a28989c88a, invoke, clone, state._function_code(unit_bfeebae9a157.fn_vendor_cordis_src_reflect_ts_t2p_generat_a28989c88a), (state, capture0, capture1, capture2, capture3,))
        value_28 = value_17(value_10, value_12, value_14, value_16)
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPause_4614____a2da50e18f(state, value_6, value_8, value_28, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_18_9e43799469 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_18_9e43799469(state, local_t2p_l865_9958778c42_0, local_t2p_l866_cb98f1d38d_1, local_t2p_l867_d5f4830ac0_2, local_t2p_l868_2819ecb2dc_3, local_t2p_l869_068c6b426f_4, local_t2p_l870_1c97df3b8c_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_18_9e43799469"
    if not _by_value:
        local_t2p_l865_9958778c42_0 = local_t2p_l865_9958778c42_0._value if not local_t2p_l865_9958778c42_0._state else local_t2p_l865_9958778c42_0.get()
        local_t2p_l866_cb98f1d38d_1 = local_t2p_l866_cb98f1d38d_1._value if not local_t2p_l866_cb98f1d38d_1._state else local_t2p_l866_cb98f1d38d_1.get()
        local_t2p_l867_d5f4830ac0_2 = local_t2p_l867_d5f4830ac0_2._value if not local_t2p_l867_d5f4830ac0_2._state else local_t2p_l867_d5f4830ac0_2.get()
        local_t2p_l868_2819ecb2dc_3 = local_t2p_l868_2819ecb2dc_3._value if not local_t2p_l868_2819ecb2dc_3._state else local_t2p_l868_2819ecb2dc_3.get()
        local_t2p_l870_1c97df3b8c_5 = local_t2p_l870_1c97df3b8c_5._value if not local_t2p_l870_1c97df3b8c_5._state else local_t2p_l870_1c97df3b8c_5.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_18_9e43799469, unit_486a33170457, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_18_9e43799469:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_6 as unit_486a33170457
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_18_9e43799469 = True
    try:
        value_7 = local_t2p_l865_9958778c42_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l866_cb98f1d38d_1
        value_10 = local_t2p_l870_1c97df3b8c_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l867_d5f4830ac0_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l868_2819ecb2dc_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l870_1c97df3b8c_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = local_t2p_l870_1c97df3b8c_5
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 1.0, True)
        value_20 = _Cell(value_19)
        value_21 = unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_fn_1802_929d68fccc(state, value_8, value_9, value_11, value_13, value_15, value_17, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_NamespaceHa_dc60a34193 = False
def fn_vendor_cordis_src_reflect_ts_NamespaceHa_dc60a34193(state):
    "Generated function: fn_vendor_cordis_src_reflect_ts_NamespaceHa_dc60a34193"
    global _linked_fn_vendor_cordis_src_reflect_ts_NamespaceHa_dc60a34193, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_NamespaceHa_dc60a34193:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_NamespaceHa_dc60a34193 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "NamespaceHandler", True, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
