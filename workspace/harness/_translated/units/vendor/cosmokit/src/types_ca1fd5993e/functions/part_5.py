# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_2468_9be333a03d = False
def fn_vendor_cosmokit_src_types_ts_t2p_fn_2468_9be333a03d(state, local_t2p_l266_fee92970db_0, local_t2p_l267_652bd99482_1, local_t2p_l268_7121389634_2, local_t2p_l269_2fffba3d24_3, local_t2p_l270_e75ef8568a_4, local_t2p_l271_bf8de92c10_5, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_fn_2468_9be333a03d"
    if not _by_value:
        local_t2p_l266_fee92970db_0 = local_t2p_l266_fee92970db_0._value if not local_t2p_l266_fee92970db_0._state else local_t2p_l266_fee92970db_0.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_2468_9be333a03d, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f182af95c2a4
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_2468_9be333a03d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_3 as unit_f182af95c2a4
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_2468_9be333a03d = True
    try:
        value_7 = local_t2p_l266_fee92970db_0
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7, True)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = local_t2p_l271_bf8de92c10_5._value if not local_t2p_l271_bf8de92c10_5._state else local_t2p_l271_bf8de92c10_5.get()
        value_11 = _Cell(value_10)
        value_12 = _Vector([value_11], 1)
        local_t2p_l272_de3e04135b_12 = _Cell(value_12)
        value_14 = local_t2p_l272_de3e04135b_12
        value_15 = value_14
        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_9, value_15, "fromSource", True, True)
        local_t2p_l273_599ca134c8_16 = value_16
        value_18 = local_t2p_l273_599ca134c8_16
        local_t2p_l271_bf8de92c10_5._value = value_18
        local_t2p_l271_bf8de92c10_5._state = 0
        value_19 = local_t2p_l273_599ca134c8_16
        value_20 = value_19
        value_21 = value_20
        value_22 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, "Buffer", True, True)
        value_23 = value_22
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = "undefined"
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
        value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_24, value_26, True)
        value_28 = not (value_27)
        value_29 = value_28
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_29,))
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_30, True)
        if value_31:
            value_32 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Buffer", True, True)
            local_t2p_l274_814c01004e_32 = value_32
            value_34 = local_t2p_l274_814c01004e_32
            value_35 = "from"
            value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
            value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_34, value_36, True)
            local_t2p_l275_13f950b6f8_37 = value_37
            value_39 = local_t2p_l274_814c01004e_32
            value_40 = local_t2p_l275_13f950b6f8_37
            value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_39, value_40, True)
            local_t2p_l276_55f02fefb6_41 = value_41
            value_43 = local_t2p_l276_55f02fefb6_41
            value_44 = local_t2p_l274_814c01004e_32
            value_45 = local_t2p_l275_13f950b6f8_37
            value_46 = local_t2p_l271_bf8de92c10_5._value if not local_t2p_l271_bf8de92c10_5._state else local_t2p_l271_bf8de92c10_5.get()
            value_47 = _Cell(value_46)
            value_48 = _Vector([value_47], 1)
            local_t2p_l277_0aa4415d08_48 = _Cell(value_48)
            value_50 = local_t2p_l277_0aa4415d08_48
            value_51 = value_50
            value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_43, value_44, value_45, value_51, True)
            value_53 = value_52
            local_t2p_l278_ed361bf816_53 = value_53
            value_55 = local_t2p_l278_ed361bf816_53
            value_56 = "toString"
            value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
            value_58 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_55, value_57, True)
            local_t2p_l279_6d31a1df08_58 = value_58
            value_60 = local_t2p_l278_ed361bf816_53
            value_61 = local_t2p_l279_6d31a1df08_58
            value_62 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_60, value_61, True)
            local_t2p_l280_ccb2842d97_62 = value_62
            value_64 = local_t2p_l280_ccb2842d97_62
            value_65 = local_t2p_l278_ed361bf816_53
            value_66 = local_t2p_l279_6d31a1df08_58
            value_67 = "hex"
            value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
            value_69 = _Cell(value_68)
            value_70 = _Vector([value_69], 1)
            local_t2p_l281_864fd093f5_70 = _Cell(value_70)
            value_72 = local_t2p_l281_864fd093f5_70
            value_73 = value_72
            value_74 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_64, value_65, value_66, value_73, True)
            value_75 = value_74
            return value_75
        else:
            pass
        value_76 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
        local_t2p_l282_eccd916f33_76 = value_76
        value_78 = local_t2p_l282_eccd916f33_76
        value_79 = "from"
        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
        value_81 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_78, value_80, True)
        local_t2p_l283_a60f7df81f_81 = value_81
        value_83 = local_t2p_l282_eccd916f33_76
        value_84 = local_t2p_l283_a60f7df81f_81
        value_85 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_83, value_84, True)
        local_t2p_l284_dfa7d30a39_85 = value_85
        value_87 = local_t2p_l284_dfa7d30a39_85
        value_88 = local_t2p_l282_eccd916f33_76
        value_89 = local_t2p_l283_a60f7df81f_81
        value_90 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Uint8Array", True, True)
        value_91 = local_t2p_l271_bf8de92c10_5._value if not local_t2p_l271_bf8de92c10_5._state else local_t2p_l271_bf8de92c10_5.get()
        value_92 = _Cell(value_91)
        value_93 = _Vector([value_92], 1)
        local_t2p_l285_2425caa580_93 = _Cell(value_93)
        value_95 = local_t2p_l285_2425caa580_93
        value_96 = value_95
        value_97 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_90, value_96, True)
        value_98 = _Cell(value_97)
        def value_99():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_f182af95c2a4.fn_vendor_cosmokit_src_types_ts_t2p_call_26_d7cc6688b6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_99()
            return _Function(unit_f182af95c2a4.fn_vendor_cosmokit_src_types_ts_t2p_call_26_d7cc6688b6, invoke, clone, state._function_code(unit_f182af95c2a4.fn_vendor_cosmokit_src_types_ts_t2p_call_26_d7cc6688b6), (state, ))
        value_100 = value_99()
        value_101 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_100, True)
        value_102 = _Cell(value_101)
        value_103 = _Vector([value_98, value_102], 2)
        local_t2p_l286_8dc26dbca8_103 = _Cell(value_103)
        value_105 = local_t2p_l286_8dc26dbca8_103
        value_106 = value_105
        value_107 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_87, value_88, value_89, value_106, True)
        value_108 = value_107
        local_t2p_l287_01dde00aec_108 = value_108
        value_110 = local_t2p_l287_01dde00aec_108
        value_111 = "join"
        value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
        value_113 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_110, value_112, True)
        local_t2p_l288_8122bdc4d3_113 = value_113
        value_115 = local_t2p_l287_01dde00aec_108
        value_116 = local_t2p_l288_8122bdc4d3_113
        value_117 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_115, value_116, True)
        local_t2p_l289_4cb4af9464_117 = value_117
        value_119 = local_t2p_l289_4cb4af9464_117
        value_120 = local_t2p_l287_01dde00aec_108
        value_121 = local_t2p_l288_8122bdc4d3_113
        value_122 = ""
        value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_122,))
        value_124 = _Cell(value_123)
        value_125 = _Vector([value_124], 1)
        local_t2p_l290_3751000242_125 = _Cell(value_125)
        value_127 = local_t2p_l290_3751000242_125
        value_128 = value_127
        value_129 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_119, value_120, value_121, value_128, True)
        value_130 = value_129
        return value_130
        value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_131
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_call_ve_30b86622a6 = False
def fn_vendor_cosmokit_src_types_ts_t2p_call_ve_30b86622a6(state, local_t2p_l331_04a0b96ad3_0, local_t2p_l332_2e8e5cea2c_1, local_t2p_l333_c4a0bbdee7_2, local_t2p_l334_b526001ead_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_call_ve_30b86622a6"
    if not _by_value:
        local_t2p_l331_04a0b96ad3_0 = local_t2p_l331_04a0b96ad3_0._value if not local_t2p_l331_04a0b96ad3_0._state else local_t2p_l331_04a0b96ad3_0.get()
        local_t2p_l332_2e8e5cea2c_1 = local_t2p_l332_2e8e5cea2c_1._value if not local_t2p_l332_2e8e5cea2c_1._state else local_t2p_l332_2e8e5cea2c_1.get()
        local_t2p_l334_b526001ead_3 = local_t2p_l334_b526001ead_3._value if not local_t2p_l334_b526001ead_3._state else local_t2p_l334_b526001ead_3.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_ve_30b86622a6, unit_51fda80c043a, unit_b4e99c0a77c5
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_ve_30b86622a6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_6 as unit_b4e99c0a77c5
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_ve_30b86622a6 = True
    try:
        value_5 = local_t2p_l332_2e8e5cea2c_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l334_b526001ead_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l331_04a0b96ad3_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l334_b526001ead_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l334_b526001ead_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_b4e99c0a77c5.fn_vendor_cosmokit_src_types_ts_clone_3574__65f30297c2(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_5748_971e474242 = False
def fn_vendor_cosmokit_src_types_ts_t2p_fn_5748_971e474242(state, local_t2p_l356_bd67c8ae33_0, local_t2p_l357_942e417ea2_1, local_t2p_l358_0a0b7adb78_2, local_t2p_l359_4d42653e51_3, local_t2p_l360_0fb3d2e78f_4, local_t2p_l361_5f6d7b4964_5, local_t2p_l362_879b73cb89_6, local_t2p_l363_609a962c3d_7, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_fn_5748_971e474242"
    if not _by_value:
        local_t2p_l356_bd67c8ae33_0 = local_t2p_l356_bd67c8ae33_0._value if not local_t2p_l356_bd67c8ae33_0._state else local_t2p_l356_bd67c8ae33_0.get()
        local_t2p_l357_942e417ea2_1 = local_t2p_l357_942e417ea2_1._value if not local_t2p_l357_942e417ea2_1._state else local_t2p_l357_942e417ea2_1.get()
        local_t2p_l362_879b73cb89_6 = local_t2p_l362_879b73cb89_6._value if not local_t2p_l362_879b73cb89_6._state else local_t2p_l362_879b73cb89_6.get()
        local_t2p_l363_609a962c3d_7 = local_t2p_l363_609a962c3d_7._value if not local_t2p_l363_609a962c3d_7._state else local_t2p_l363_609a962c3d_7.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_5748_971e474242, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_5748_971e474242:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_5748_971e474242 = True
    try:
        value_9 = local_t2p_l362_879b73cb89_6
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = local_t2p_l356_bd67c8ae33_0
        value_12 = _Cell(value_11)
        value_13 = _Vector([value_12], 1)
        local_t2p_l364_986e6144f4_13 = _Cell(value_13)
        value_15 = local_t2p_l364_986e6144f4_13
        value_16 = value_15
        value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_16, "test", True, True)
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_17, True)
        if value_18:
            value_20 = local_t2p_l362_879b73cb89_6
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_22 = local_t2p_l357_942e417ea2_1
            value_23 = _Cell(value_22)
            value_24 = _Vector([value_23], 1)
            local_t2p_l365_dc11485d25_24 = _Cell(value_24)
            value_26 = local_t2p_l365_dc11485d25_24
            value_27 = value_26
            value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_20, value_21, value_27, "test", True, True)
            value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_28, True)
            if value_29:
                value_31 = local_t2p_l363_609a962c3d_7
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_33 = local_t2p_l356_bd67c8ae33_0
                value_34 = _Cell(value_33)
                value_35 = local_t2p_l357_942e417ea2_1
                value_36 = _Cell(value_35)
                value_37 = _Vector([value_34, value_36], 2)
                local_t2p_l366_a68c10f84e_37 = _Cell(value_37)
                value_39 = local_t2p_l366_a68c10f84e_37
                value_40 = value_39
                value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_31, value_32, value_40, "then", True, True)
                value_30 = value_41
            else:
                value_42 = False
                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_42,))
                value_30 = value_43
            value_19 = value_30
        else:
            value_44 = local_t2p_l362_879b73cb89_6
            value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_46 = local_t2p_l357_942e417ea2_1
            value_47 = _Cell(value_46)
            value_48 = _Vector([value_47], 1)
            local_t2p_l367_14d9630820_48 = _Cell(value_48)
            value_50 = local_t2p_l367_14d9630820_48
            value_51 = value_50
            value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_44, value_45, value_51, "test", True, True)
            value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_52, True)
            if value_53:
                value_55 = False
                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_55,))
                value_54 = value_56
            else:
                value_57 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
                value_54 = value_57
            value_19 = value_54
        return value_19
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_58
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_5979_99057fd141 = False
def fn_vendor_cosmokit_src_types_ts_t2p_fn_5979_99057fd141(state, local_t2p_l374_9ec5c4477e_0, local_t2p_l375_d66d67585e_1, local_t2p_l376_fb16f85676_2, local_t2p_l377_3c3776ac74_3, local_t2p_l378_4cbf8bf8ea_4, local_t2p_l379_bc5cb47596_5, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_fn_5979_99057fd141"
    if not _by_value:
        local_t2p_l374_9ec5c4477e_0 = local_t2p_l374_9ec5c4477e_0._value if not local_t2p_l374_9ec5c4477e_0._state else local_t2p_l374_9ec5c4477e_0.get()
        local_t2p_l378_4cbf8bf8ea_4 = local_t2p_l378_4cbf8bf8ea_4._value if not local_t2p_l378_4cbf8bf8ea_4._state else local_t2p_l378_4cbf8bf8ea_4.get()
        local_t2p_l379_bc5cb47596_5 = local_t2p_l379_bc5cb47596_5._value if not local_t2p_l379_bc5cb47596_5._state else local_t2p_l379_bc5cb47596_5.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_5979_99057fd141, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_5979_99057fd141:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_5979_99057fd141 = True
    try:
        value_7 = local_t2p_l378_4cbf8bf8ea_4
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "length", True)
        value_9 = local_t2p_l379_bc5cb47596_5
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "length", True)
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_10, True)
        value_12 = not (value_11)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
        if value_15:
            value_16 = False
            value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
            return value_17
        else:
            pass
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "index", True, True)
        local_t2p_l380_2a14d53fa9_18 = _Cell(value_18)
        value_20 = local_t2p_l380_2a14d53fa9_18._value if not local_t2p_l380_2a14d53fa9_18._state else local_t2p_l380_2a14d53fa9_18.get()
        value_21 = 0.0
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_21,))
        value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_20, value_22, True)
        value_24 = local_t2p_l380_2a14d53fa9_18._value if not local_t2p_l380_2a14d53fa9_18._state else local_t2p_l380_2a14d53fa9_18.get()
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_24, True)
        local_t2p_l380_2a14d53fa9_18._value = value_25
        local_t2p_l380_2a14d53fa9_18._state = 0
        while True:
            value_26 = local_t2p_l380_2a14d53fa9_18._value if not local_t2p_l380_2a14d53fa9_18._state else local_t2p_l380_2a14d53fa9_18.get()
            value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_26, True)
            value_28 = local_t2p_l378_4cbf8bf8ea_4
            value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, "length", True)
            value_30 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_27, value_29, "Lt", True)
            value_31 = value_30
            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
            value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_32, True)
            value_34 = value_33
            if not value_34:
                break
            try:
                value_35 = local_t2p_l374_9ec5c4477e_0
                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_35, True)
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_38 = local_t2p_l378_4cbf8bf8ea_4
                value_39 = local_t2p_l380_2a14d53fa9_18._value if not local_t2p_l380_2a14d53fa9_18._state else local_t2p_l380_2a14d53fa9_18.get()
                value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_39, True)
                value_41 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_38, value_40, True)
                value_42 = _Cell(value_41)
                value_43 = local_t2p_l379_bc5cb47596_5
                value_44 = local_t2p_l380_2a14d53fa9_18._value if not local_t2p_l380_2a14d53fa9_18._state else local_t2p_l380_2a14d53fa9_18.get()
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44, True)
                value_46 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_43, value_45, True)
                value_47 = _Cell(value_46)
                value_48 = _Vector([value_42, value_47], 2)
                local_t2p_l381_1f63369ed3_48 = _Cell(value_48)
                value_50 = local_t2p_l381_1f63369ed3_48
                value_51 = value_50
                value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_36, value_37, value_51, "compare", True, True)
                value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_52, True)
                value_54 = not (value_53)
                value_55 = value_54
                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_55,))
                value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_56, True)
                if value_57:
                    value_58 = False
                    value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_58,))
                    return value_59
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_60 = local_t2p_l380_2a14d53fa9_18._value if not local_t2p_l380_2a14d53fa9_18._state else local_t2p_l380_2a14d53fa9_18.get()
                value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_60, True)
                local_t2p_l380_2a14d53fa9_18._value = value_61
                local_t2p_l380_2a14d53fa9_18._state = 0
                value_62 = local_t2p_l380_2a14d53fa9_18._value if not local_t2p_l380_2a14d53fa9_18._state else local_t2p_l380_2a14d53fa9_18.get()
                value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_62, "index", True)
                value_64 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_63, True)
                local_t2p_l382_eec980ca0d_64 = value_64
                value_66 = local_t2p_l382_eec980ca0d_64
                value_67 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_66, 1.0, True)
                local_t2p_l383_c3ad26a57c_67 = value_67
                value_69 = local_t2p_l380_2a14d53fa9_18._value if not local_t2p_l380_2a14d53fa9_18._state else local_t2p_l380_2a14d53fa9_18.get()
                value_70 = local_t2p_l383_c3ad26a57c_67
                value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_69, value_70, True)
                value_72 = local_t2p_l382_eec980ca0d_64
                value_73 = value_72
            except _Continue:
                continue
            except _Break:
                break
        value_74 = True
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_74,))
        return value_75
        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_76
        return None
    except _Return as returned:
        return returned.value
