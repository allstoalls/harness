# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_utils_ts_t2p_fn_4901___ef68ab5c68 = False
def fn_vendor_cordis_src_utils_ts_t2p_fn_4901___ef68ab5c68(state, local_t2p_l500_93817ce5d7_0, local_t2p_l501_1fb8749e80_1, local_t2p_l502_99e128b1e4_2, local_t2p_l503_ed16e6bea3_3, local_t2p_l504_6040cb87d3_4, local_t2p_l505_c54c4e8bce_5, local_t2p_l506_edb8dfdf9f_6, local_t2p_l507_974132fc1e_7, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_fn_4901___ef68ab5c68"
    if not _by_value:
        local_t2p_l500_93817ce5d7_0 = local_t2p_l500_93817ce5d7_0._value if not local_t2p_l500_93817ce5d7_0._state else local_t2p_l500_93817ce5d7_0.get()
        local_t2p_l504_6040cb87d3_4 = local_t2p_l504_6040cb87d3_4._value if not local_t2p_l504_6040cb87d3_4._state else local_t2p_l504_6040cb87d3_4.get()
        local_t2p_l505_c54c4e8bce_5 = local_t2p_l505_c54c4e8bce_5._value if not local_t2p_l505_c54c4e8bce_5._state else local_t2p_l505_c54c4e8bce_5.get()
        local_t2p_l506_edb8dfdf9f_6 = local_t2p_l506_edb8dfdf9f_6._value if not local_t2p_l506_edb8dfdf9f_6._state else local_t2p_l506_edb8dfdf9f_6.get()
        local_t2p_l507_974132fc1e_7 = local_t2p_l507_974132fc1e_7._value if not local_t2p_l507_974132fc1e_7._state else local_t2p_l507_974132fc1e_7.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_4901___ef68ab5c68, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_4901___ef68ab5c68:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_4901___ef68ab5c68 = True
    try:
        value_9 = local_t2p_l500_93817ce5d7_0
        value_10 = local_t2p_l505_c54c4e8bce_5
        value_11 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_9, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        local_t2p_l508_c00033ee7a_13 = value_13
        value_15 = local_t2p_l508_c00033ee7a_13
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15, True)
        if value_16:
            value_18 = local_t2p_l505_c54c4e8bce_5
            value_19 = "constructor"
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
            value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_18, value_20, True)
            value_22 = not (value_21)
            value_23 = value_22
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
            value_17 = value_24
        else:
            value_25 = local_t2p_l508_c00033ee7a_13
            value_17 = value_25
        value_26 = value_17
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_26, True)
        if value_27:
            value_28 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
            local_t2p_l509_30ff9f5cf5_28 = value_28
            value_30 = local_t2p_l509_30ff9f5cf5_28
            value_31 = "set"
            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
            value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_30, value_32, True)
            local_t2p_l510_f728cb540b_33 = value_33
            value_35 = local_t2p_l509_30ff9f5cf5_28
            value_36 = local_t2p_l510_f728cb540b_33
            value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_35, value_36, True)
            local_t2p_l511_fda375da5f_37 = value_37
            value_39 = local_t2p_l511_fda375da5f_37
            value_40 = local_t2p_l509_30ff9f5cf5_28
            value_41 = local_t2p_l510_f728cb540b_33
            value_42 = local_t2p_l500_93817ce5d7_0
            value_43 = _Cell(value_42)
            value_44 = local_t2p_l505_c54c4e8bce_5
            value_45 = _Cell(value_44)
            value_46 = local_t2p_l506_edb8dfdf9f_6
            value_47 = _Cell(value_46)
            value_48 = local_t2p_l507_974132fc1e_7
            value_49 = _Cell(value_48)
            value_50 = _Vector([value_43, value_45, value_47, value_49], 4)
            local_t2p_l512_06d1e42187_50 = _Cell(value_50)
            value_52 = local_t2p_l512_06d1e42187_50
            value_53 = value_52
            value_54 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_39, value_40, value_41, value_53, True)
            value_55 = value_54
            return value_55
        else:
            pass
        value_56 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l513_e75f8ec5d5_56 = value_56
        value_58 = local_t2p_l513_e75f8ec5d5_56
        value_59 = "set"
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
        value_61 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_58, value_60, True)
        local_t2p_l514_a1b60fd3d9_61 = value_61
        value_63 = local_t2p_l513_e75f8ec5d5_56
        value_64 = local_t2p_l514_a1b60fd3d9_61
        value_65 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_63, value_64, True)
        local_t2p_l515_5a7553e71f_65 = value_65
        value_67 = local_t2p_l515_5a7553e71f_65
        value_68 = local_t2p_l513_e75f8ec5d5_56
        value_69 = local_t2p_l514_a1b60fd3d9_61
        value_70 = local_t2p_l504_6040cb87d3_4
        value_71 = _Cell(value_70)
        value_72 = local_t2p_l505_c54c4e8bce_5
        value_73 = _Cell(value_72)
        value_74 = local_t2p_l506_edb8dfdf9f_6
        value_75 = _Cell(value_74)
        value_76 = local_t2p_l507_974132fc1e_7
        value_77 = _Cell(value_76)
        value_78 = _Vector([value_71, value_73, value_75, value_77], 4)
        local_t2p_l516_ae30b01bc5_78 = _Cell(value_78)
        value_80 = local_t2p_l516_ae30b01bc5_78
        value_81 = value_80
        value_82 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_67, value_68, value_69, value_81, True)
        value_83 = value_82
        return value_83
        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_84
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_fn_8053___4d87bfa3de = False
def fn_vendor_cordis_src_utils_ts_t2p_fn_8053___4d87bfa3de(state, local_t2p_l624_a8286437f2_0, local_t2p_l625_0c37b66775_1, local_t2p_l626_61cc1c48af_2, local_t2p_l627_ec02110cf1_3, local_t2p_l628_7e537a3793_4, local_t2p_l629_84820646ce_5, local_t2p_l630_3cf3c6f06c_6, local_t2p_l631_a651988f89_7, local_t2p_l632_8be0073996_8, local_t2p_l633_e0a42c7c9f_9, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_fn_8053___4d87bfa3de"
    if not _by_value:
        local_t2p_l624_a8286437f2_0 = local_t2p_l624_a8286437f2_0._value if not local_t2p_l624_a8286437f2_0._state else local_t2p_l624_a8286437f2_0.get()
        local_t2p_l625_0c37b66775_1 = local_t2p_l625_0c37b66775_1._value if not local_t2p_l625_0c37b66775_1._state else local_t2p_l625_0c37b66775_1.get()
        local_t2p_l626_61cc1c48af_2 = local_t2p_l626_61cc1c48af_2._value if not local_t2p_l626_61cc1c48af_2._state else local_t2p_l626_61cc1c48af_2.get()
        local_t2p_l630_3cf3c6f06c_6 = local_t2p_l630_3cf3c6f06c_6._value if not local_t2p_l630_3cf3c6f06c_6._state else local_t2p_l630_3cf3c6f06c_6.get()
        local_t2p_l631_a651988f89_7 = local_t2p_l631_a651988f89_7._value if not local_t2p_l631_a651988f89_7._state else local_t2p_l631_a651988f89_7.get()
        local_t2p_l632_8be0073996_8 = local_t2p_l632_8be0073996_8._value if not local_t2p_l632_8be0073996_8._state else local_t2p_l632_8be0073996_8.get()
        local_t2p_l633_e0a42c7c9f_9 = local_t2p_l633_e0a42c7c9f_9._value if not local_t2p_l633_e0a42c7c9f_9._state else local_t2p_l633_e0a42c7c9f_9.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_8053___4d87bfa3de, unit_2f7f16dcf2c4, unit_309c3ac679f3, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5b13a77dc822, unit_5b26a7a07153, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_8053___4d87bfa3de:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_b as unit_2f7f16dcf2c4
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_4 as unit_309c3ac679f3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_c as unit_5b26a7a07153
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_8053___4d87bfa3de = True
    try:
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "associated", False, True)
        local_t2p_l634_a026369f9e_11 = value_11
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "shadow", False, True)
        local_t2p_l635_82f0ee5a18_13 = value_13
        value_15 = local_t2p_l631_a651988f89_7
        value_16 = state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a
        value_16 = value_16._value if not value_16._state else value_16.get()
        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_16, "symbols", True)
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, "original", True)
        value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_15, value_18, True)
        value_20 = value_19
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_21, True)
        if value_22:
            value_23 = False
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
            return value_24
        else:
            pass
        value_25 = local_t2p_l631_a651988f89_7
        value_26 = state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_26, "symbols", True)
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, "caller", True)
        value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_25, value_28, True)
        value_30 = value_29
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_30,))
        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_31, True)
        if value_32:
            value_33 = False
            value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_33,))
            return value_34
        else:
            pass
        value_35 = local_t2p_l631_a651988f89_7
        value_36 = local_t2p_l625_0c37b66775_1
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "property", True)
        value_38 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_35, value_37, True)
        value_39 = value_38
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_39,))
        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_40, True)
        if value_41:
            value_42 = False
            value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_42,))
            return value_43
        else:
            pass
        value_44 = local_t2p_l631_a651988f89_7
        value_45 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_44, True)
        value_46 = value_45
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
        value_48 = "symbol"
        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
        value_50 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_47, value_49, True)
        value_51 = value_50
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_51,))
        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_52, True)
        if value_53:
            value_54 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
            local_t2p_l636_6650c94c34_54 = value_54
            value_56 = local_t2p_l636_6650c94c34_54
            value_57 = "set"
            value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
            value_59 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_56, value_58, True)
            local_t2p_l637_47b830c661_59 = value_59
            value_61 = local_t2p_l636_6650c94c34_54
            value_62 = local_t2p_l637_47b830c661_59
            value_63 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_61, value_62, True)
            local_t2p_l638_6444e06f1d_63 = value_63
            value_65 = local_t2p_l638_6444e06f1d_63
            value_66 = local_t2p_l636_6650c94c34_54
            value_67 = local_t2p_l637_47b830c661_59
            value_68 = local_t2p_l630_3cf3c6f06c_6
            value_69 = _Cell(value_68)
            value_70 = local_t2p_l631_a651988f89_7
            value_71 = _Cell(value_70)
            value_72 = local_t2p_l632_8be0073996_8
            value_73 = _Cell(value_72)
            value_74 = local_t2p_l633_e0a42c7c9f_9
            value_75 = _Cell(value_74)
            value_76 = _Vector([value_69, value_71, value_73, value_75], 4)
            local_t2p_l639_d53044111a_76 = _Cell(value_76)
            value_78 = local_t2p_l639_d53044111a_76
            value_79 = value_78
            value_80 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_65, value_66, value_67, value_79, True)
            value_81 = value_80
            return value_81
        else:
            pass
        value_82 = local_t2p_l634_a026369f9e_11
        value_83 = local_t2p_l625_0c37b66775_1
        value_84 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_83, "associate", True)
        local_t2p_l640_85f8367caa_84 = value_84
        value_86 = local_t2p_l640_85f8367caa_84
        value_87 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_86, True)
        if value_87:
            def value_89():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_vend_7452ad9f0c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_89()
                return _Function(unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_vend_7452ad9f0c, invoke, clone, state._function_code(unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_vend_7452ad9f0c), (state, ))
            value_90 = value_89()
            value_91 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_utils_ts:11505", "normalizeServiceName", 1.0, "", True, True, value_90, True)
            value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_93 = ""
            value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
            value_95 = local_t2p_l625_0c37b66775_1
            value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_95, "associate", True)
            value_97 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_96, True)
            value_98 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_94, value_97, True)
            value_99 = ":"
            value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_99,))
            value_101 = local_t2p_l631_a651988f89_7
            value_102 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_101, True)
            value_103 = ""
            value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_103,))
            value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_102, value_104, True)
            value_106 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_100, value_105, True)
            value_107 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_98, value_106, True)
            value_108 = _Cell(value_107)
            value_109 = _Vector([value_108], 1)
            local_t2p_l641_85da2fe7a1_109 = _Cell(value_109)
            value_111 = local_t2p_l641_85da2fe7a1_109
            value_112 = value_111
            value_113 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_91, value_92, value_112, "normalizeServiceName", True, True)
            value_88 = value_113
        else:
            value_114 = local_t2p_l640_85f8367caa_84
            value_88 = value_114
        value_115 = value_88
        value_116 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_82, value_115, True)
        value_117 = local_t2p_l634_a026369f9e_11
        value_118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_117, True)
        local_t2p_l642_998f1173c8_118 = value_118
        value_120 = local_t2p_l642_998f1173c8_118
        value_121 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_120, True)
        if value_121:
            value_123 = local_t2p_l626_61cc1c48af_2
            value_124 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_123, True)
            value_125 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_124, "reflect", True)
            value_126 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_125, "props", True)
            value_127 = local_t2p_l634_a026369f9e_11
            value_128 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_127, True)
            value_129 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_126, value_128, True)
            value_122 = value_129
        else:
            value_130 = local_t2p_l642_998f1173c8_118
            value_122 = value_130
        value_131 = value_122
        value_132 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_131, True)
        if value_132:
            value_133 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
            local_t2p_l643_9b82357b6d_133 = value_133
            value_135 = local_t2p_l643_9b82357b6d_133
            value_136 = "set"
            value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_136,))
            value_138 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_135, value_137, True)
            local_t2p_l644_1fb6468999_138 = value_138
            value_140 = local_t2p_l643_9b82357b6d_133
            value_141 = local_t2p_l644_1fb6468999_138
            value_142 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_140, value_141, True)
            local_t2p_l645_e74e9d1d11_142 = value_142
            value_144 = local_t2p_l645_e74e9d1d11_142
            value_145 = local_t2p_l643_9b82357b6d_133
            value_146 = local_t2p_l644_1fb6468999_138
            value_147 = local_t2p_l624_a8286437f2_0
            value_148 = _Cell(value_147)
            value_149 = local_t2p_l634_a026369f9e_11
            value_150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_149, True)
            value_151 = _Cell(value_150)
            value_152 = local_t2p_l632_8be0073996_8
            value_153 = _Cell(value_152)
            def value_154():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_d536abc193(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_154()
                return _Function(unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_d536abc193, invoke, clone, state._function_code(unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_d536abc193), (state, ))
            value_155 = value_154()
            value_156 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_utils_ts:5118", "withProp", 3.0, "", True, True, value_155, True)
            value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_158 = local_t2p_l624_a8286437f2_0
            value_159 = _Cell(value_158)
            value_160 = state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a
            value_160 = value_160._value if not value_160._state else value_160.get()
            value_161 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_160, "symbols", True)
            value_162 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_161, "receiver", True)
            value_163 = _Cell(value_162)
            value_164 = local_t2p_l633_e0a42c7c9f_9
            value_165 = _Cell(value_164)
            value_166 = _Vector([value_159, value_163, value_165], 3)
            local_t2p_l646_9f9576e58c_166 = _Cell(value_166)
            value_168 = local_t2p_l646_9f9576e58c_166
            value_169 = value_168
            value_170 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_156, value_157, value_169, "withProp", True, True)
            value_171 = _Cell(value_170)
            value_172 = _Vector([value_148, value_151, value_153, value_171], 4)
            local_t2p_l647_f7fab69391_172 = _Cell(value_172)
            value_174 = local_t2p_l647_f7fab69391_172
            value_175 = value_174
            value_176 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_144, value_145, value_146, value_175, True)
            value_177 = value_176
            return value_177
        else:
            pass
        value_178 = local_t2p_l635_82f0ee5a18_13
        def value_179():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_179()
            return _Function(unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536, invoke, clone, state._function_code(unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536), (state, ))
        value_180 = value_179()
        value_181 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_utils_ts:5305", "createShadow", 4.0, "", True, True, value_180, True)
        value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_183 = local_t2p_l626_61cc1c48af_2
        value_184 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_183, True)
        value_185 = _Cell(value_184)
        value_186 = local_t2p_l630_3cf3c6f06c_6
        value_187 = _Cell(value_186)
        value_188 = local_t2p_l625_0c37b66775_1
        value_189 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_188, "property", True)
        value_190 = _Cell(value_189)
        value_191 = local_t2p_l633_e0a42c7c9f_9
        value_192 = _Cell(value_191)
        value_193 = _Vector([value_185, value_187, value_190, value_192], 4)
        local_t2p_l648_ad779565a6_193 = _Cell(value_193)
        value_195 = local_t2p_l648_ad779565a6_193
        value_196 = value_195
        value_197 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_181, value_182, value_196, "createShadow", True, True)
        value_198 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_178, value_197, True)
        value_199 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l649_05842a0753_199 = value_199
        value_201 = local_t2p_l649_05842a0753_199
        value_202 = "set"
        value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_202,))
        value_204 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_201, value_203, True)
        local_t2p_l650_18d74559bc_204 = value_204
        value_206 = local_t2p_l649_05842a0753_199
        value_207 = local_t2p_l650_18d74559bc_204
        value_208 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_206, value_207, True)
        local_t2p_l651_34cfb1359f_208 = value_208
        value_210 = local_t2p_l651_34cfb1359f_208
        value_211 = local_t2p_l649_05842a0753_199
        value_212 = local_t2p_l650_18d74559bc_204
        value_213 = local_t2p_l630_3cf3c6f06c_6
        value_214 = _Cell(value_213)
        value_215 = local_t2p_l631_a651988f89_7
        value_216 = _Cell(value_215)
        value_217 = local_t2p_l632_8be0073996_8
        value_218 = _Cell(value_217)
        value_219 = local_t2p_l635_82f0ee5a18_13
        value_220 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_219, True)
        value_221 = _Cell(value_220)
        value_222 = _Vector([value_214, value_216, value_218, value_221], 4)
        local_t2p_l652_5894f26a25_222 = _Cell(value_222)
        value_224 = local_t2p_l652_5894f26a25_222
        value_225 = value_224
        value_226 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_210, value_211, value_212, value_225, True)
        value_227 = value_226
        return value_227
        value_228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_228
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts__initializati_f51578e048 = False
def fn_vendor_cordis_src_utils_ts__initializati_f51578e048(state) -> None:
    "Generated function: fn_vendor_cordis_src_utils_ts__initializati_f51578e048"
    global _linked_fn_vendor_cordis_src_utils_ts__initializati_f51578e048, unit_5b13a77dc822, unit_5f1acd6a945c, unit_6411b0b63bec, unit_647b88bc90c4, unit_80b983c76c91, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts__initializati_f51578e048:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_f as unit_6411b0b63bec
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_e as unit_647b88bc90c4
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_7 as unit_80b983c76c91
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts__initializati_f51578e048 = True
    try:
        value_1 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_80b983c76c91.fn_vendor_cordis_src_utils_ts_t2p_module_de_d533be645d(state)
            def clone():
                return value_2()
            return _Function(unit_80b983c76c91.fn_vendor_cordis_src_utils_ts_t2p_module_de_d533be645d, invoke, clone, state._function_code(unit_80b983c76c91.fn_vendor_cordis_src_utils_ts_t2p_module_de_d533be645d), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return unit_6411b0b63bec.fn_vendor_cordis_src_utils_ts_t2p_module_bo_301c657816(state)
            def clone():
                return value_4()
            return _Function(unit_6411b0b63bec.fn_vendor_cordis_src_utils_ts_t2p_module_bo_301c657816, invoke, clone, state._function_code(unit_6411b0b63bec.fn_vendor_cordis_src_utils_ts_t2p_module_bo_301c657816), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return unit_647b88bc90c4.fn_vendor_cordis_src_utils_ts_t2p_module_ex_6479615cfd(state)
            def clone():
                return value_8()
            return _Function(unit_647b88bc90c4.fn_vendor_cordis_src_utils_ts_t2p_module_ex_6479615cfd, invoke, clone, state._function_code(unit_647b88bc90c4.fn_vendor_cordis_src_utils_ts_t2p_module_ex_6479615cfd), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return unit_80b983c76c91.fn_vendor_cordis_src_utils_ts_t2p_module_im_97d1a71ab1(state)
            def clone():
                return value_10()
            return _Function(unit_80b983c76c91.fn_vendor_cordis_src_utils_ts_t2p_module_im_97d1a71ab1, invoke, clone, state._function_code(unit_80b983c76c91.fn_vendor_cordis_src_utils_ts_t2p_module_im_97d1a71ab1), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        value_13 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_13, "vendor/cordis/src/utils.ts", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_module_re_e1e400bdca = False
def fn_vendor_cordis_src_utils_ts_t2p_module_re_e1e400bdca(state):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_module_re_e1e400bdca"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_module_re_e1e400bdca, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_module_re_e1e400bdca:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_t2p_module_re_e1e400bdca = True
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value
