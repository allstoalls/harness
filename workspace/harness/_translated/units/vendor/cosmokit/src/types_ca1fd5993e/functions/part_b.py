# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cosmokit_src_types_ts_t2p_call_78_245a4edf91 = False
def fn_vendor_cosmokit_src_types_ts_t2p_call_78_245a4edf91(state, local_t2p_l153_32630c5be0_0, local_t2p_l154_d6377fcd0c_1, local_t2p_l155_a896252f35_2, local_t2p_l156_cfe87aebb9_3, local_t2p_l157_50fb04dc1b_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_call_78_245a4edf91"
    if not _by_value:
        local_t2p_l153_32630c5be0_0 = local_t2p_l153_32630c5be0_0._value if not local_t2p_l153_32630c5be0_0._state else local_t2p_l153_32630c5be0_0.get()
        local_t2p_l154_d6377fcd0c_1 = local_t2p_l154_d6377fcd0c_1._value if not local_t2p_l154_d6377fcd0c_1._state else local_t2p_l154_d6377fcd0c_1.get()
        local_t2p_l155_a896252f35_2 = local_t2p_l155_a896252f35_2._value if not local_t2p_l155_a896252f35_2._state else local_t2p_l155_a896252f35_2.get()
        local_t2p_l157_50fb04dc1b_4 = local_t2p_l157_50fb04dc1b_4._value if not local_t2p_l157_50fb04dc1b_4._state else local_t2p_l157_50fb04dc1b_4.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_78_245a4edf91, unit_51fda80c043a, unit_f182af95c2a4
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_78_245a4edf91:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_3 as unit_f182af95c2a4
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_78_245a4edf91 = True
    try:
        value_6 = local_t2p_l153_32630c5be0_0
        value_7 = local_t2p_l157_50fb04dc1b_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l154_d6377fcd0c_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l155_a896252f35_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l157_50fb04dc1b_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_f182af95c2a4.fn_vendor_cosmokit_src_types_ts_t2p_fn_789__5d80c7324e(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_call_24_4a1b079f32 = False
def fn_vendor_cosmokit_src_types_ts_t2p_call_24_4a1b079f32(state, local_t2p_l291_5809a249c8_0, local_t2p_l292_88a9b18506_1, local_t2p_l293_f687b2b006_2, local_t2p_l294_45012bf809_3, local_t2p_l295_2000fa4f39_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_call_24_4a1b079f32"
    if not _by_value:
        local_t2p_l291_5809a249c8_0 = local_t2p_l291_5809a249c8_0._value if not local_t2p_l291_5809a249c8_0._state else local_t2p_l291_5809a249c8_0.get()
        local_t2p_l292_88a9b18506_1 = local_t2p_l292_88a9b18506_1._value if not local_t2p_l292_88a9b18506_1._state else local_t2p_l292_88a9b18506_1.get()
        local_t2p_l293_f687b2b006_2 = local_t2p_l293_f687b2b006_2._value if not local_t2p_l293_f687b2b006_2._state else local_t2p_l293_f687b2b006_2.get()
        local_t2p_l294_45012bf809_3 = local_t2p_l294_45012bf809_3._value if not local_t2p_l294_45012bf809_3._state else local_t2p_l294_45012bf809_3.get()
        local_t2p_l295_2000fa4f39_4 = local_t2p_l295_2000fa4f39_4._value if not local_t2p_l295_2000fa4f39_4._state else local_t2p_l295_2000fa4f39_4.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_24_4a1b079f32, unit_0d6800c00f43, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_24_4a1b079f32:
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_5 as unit_0d6800c00f43
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_24_4a1b079f32 = True
    try:
        value_6 = local_t2p_l291_5809a249c8_0
        value_7 = local_t2p_l295_2000fa4f39_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l292_88a9b18506_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l293_f687b2b006_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l294_45012bf809_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l295_2000fa4f39_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = _Cell(value_16)
        value_18 = unit_0d6800c00f43.fn_vendor_cosmokit_src_types_ts_t2p_fn_2468_9be333a03d(state, value_6, value_8, value_10, value_12, value_14, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_5409_2d287c041b = False
def fn_vendor_cosmokit_src_types_ts_t2p_fn_5409_2d287c041b(state, local_t2p_l473_c953517ffb_0, local_t2p_l474_1c07885d0b_1, local_t2p_l475_7e914a0058_2, local_t2p_l476_ffeb3cef7b_3, local_t2p_l477_c38470c0d3_4, local_t2p_l478_ae37251f97_5, local_t2p_l479_05409d6a8c_6, local_t2p_l480_3616a0eccc_7, local_t2p_l481_b96326ab50_8, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_fn_5409_2d287c041b"
    if not _by_value:
        local_t2p_l473_c953517ffb_0 = local_t2p_l473_c953517ffb_0._value if not local_t2p_l473_c953517ffb_0._state else local_t2p_l473_c953517ffb_0.get()
        local_t2p_l474_1c07885d0b_1 = local_t2p_l474_1c07885d0b_1._value if not local_t2p_l474_1c07885d0b_1._state else local_t2p_l474_1c07885d0b_1.get()
        local_t2p_l475_7e914a0058_2 = local_t2p_l475_7e914a0058_2._value if not local_t2p_l475_7e914a0058_2._state else local_t2p_l475_7e914a0058_2.get()
        local_t2p_l480_3616a0eccc_7 = local_t2p_l480_3616a0eccc_7._value if not local_t2p_l480_3616a0eccc_7._state else local_t2p_l480_3616a0eccc_7.get()
        local_t2p_l481_b96326ab50_8 = local_t2p_l481_b96326ab50_8._value if not local_t2p_l481_b96326ab50_8._state else local_t2p_l481_b96326ab50_8.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_5409_2d287c041b, unit_232313f05355, unit_51fda80c043a, unit_5d9771473774, unit_5f1acd6a945c, unit_5f3557233179, unit_609d2319c44d, unit_63eca28218a2, unit_73e301235121, unit_7b3fe7ddb961, unit_7ea42d348ed7, unit_968afcee9ac7, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a0e25d4f9ffb, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b4e99c0a77c5, unit_c5fed1039dd5, unit_cf49a410868e, unit_d79bc5f7d0bd, unit_dbeee1d3e2c3, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_5409_2d287c041b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cosmokit.src import volatile_8d75acbcf9 as unit_5d9771473774
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_9 as unit_5f3557233179
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_7 as unit_609d2319c44d
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_4 as unit_63eca28218a2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_c as unit_7ea42d348ed7
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_2 as unit_968afcee9ac7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_0 as unit_a0e25d4f9ffb
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_6 as unit_b4e99c0a77c5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_e as unit_cf49a410868e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cosmokit.src import misc_908289ddfb as unit_dbeee1d3e2c3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_5409_2d287c041b = True
    try:
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "check", True, True)
        local_t2p_l482_951451dd01_10 = value_10
        value_12 = local_t2p_l482_951451dd01_10
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_13, True)
        value_15 = local_t2p_l482_951451dd01_10
        value_16 = local_t2p_l480_3616a0eccc_7
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l481_b96326ab50_8
        value_19 = _Cell(value_18)
        def value_20(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_63eca28218a2.fn_vendor_cosmokit_src_types_ts_t2p_call_57_3657e40769(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_21 = capture0._value if not capture0._state else capture0.get()
                value_22 = _storage._copy_e18b50ad06c684(value_21, True)
                value_23 = _Cell(value_22)
                value_24 = capture1._value if not capture1._state else capture1.get()
                value_25 = _storage._copy_e18b50ad06c684(value_24, True)
                value_26 = _Cell(value_25)
                return value_20(value_23, value_26)
            return _Function(unit_63eca28218a2.fn_vendor_cosmokit_src_types_ts_t2p_call_57_3657e40769, invoke, clone, state._function_code(unit_63eca28218a2.fn_vendor_cosmokit_src_types_ts_t2p_call_57_3657e40769), (state, capture0, capture1,))
        value_27 = value_20(value_17, value_19)
        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "check", 2.0, "", True, True, value_27, True)
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_15, value_28, True)
        value_30 = local_t2p_l480_3616a0eccc_7
        value_31 = local_t2p_l481_b96326ab50_8
        value_32 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_30, value_31, True)
        value_33 = value_32
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_33,))
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_34, True)
        if value_35:
            value_36 = True
            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_36,))
            raise _Return(value_37)
        else:
            pass
        value_38 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137
        value_38 = value_38._value if not value_38._state else value_38.get()
        value_39 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_38, "isVolatile", "isVolatile", True)
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_41 = local_t2p_l480_3616a0eccc_7
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_42], 1)
        local_t2p_l483_22f2ebc3d5_43 = _Cell(value_43)
        value_45 = local_t2p_l483_22f2ebc3d5_43
        value_46 = value_45
        value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_39, value_40, value_46, "isVolatile", True, True)
        local_t2p_l484_6f79ce13b2_47 = value_47
        value_49 = local_t2p_l484_6f79ce13b2_47
        value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_49, True)
        if value_50:
            value_52 = local_t2p_l484_6f79ce13b2_47
            value_51 = value_52
        else:
            value_53 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137
            value_53 = value_53._value if not value_53._state else value_53.get()
            value_54 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_53, "isVolatile", "isVolatile", True)
            value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_56 = local_t2p_l481_b96326ab50_8
            value_57 = _Cell(value_56)
            value_58 = _Vector([value_57], 1)
            local_t2p_l485_5c45851d91_58 = _Cell(value_58)
            value_60 = local_t2p_l485_5c45851d91_58
            value_61 = value_60
            value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_54, value_55, value_61, "isVolatile", True, True)
            value_51 = value_62
        value_63 = value_51
        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_63, True)
        if value_64:
            value_65 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137
            value_65 = value_65._value if not value_65._state else value_65.get()
            value_66 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_65, "isVolatile", "isVolatile", True)
            value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_68 = local_t2p_l480_3616a0eccc_7
            value_69 = _Cell(value_68)
            value_70 = _Vector([value_69], 1)
            local_t2p_l486_cac44bebe9_70 = _Cell(value_70)
            value_72 = local_t2p_l486_cac44bebe9_70
            value_73 = value_72
            value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_66, value_67, value_73, "isVolatile", True, True)
            local_t2p_l487_b0a398fc1c_74 = value_74
            value_76 = local_t2p_l487_b0a398fc1c_74
            value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_76, True)
            if value_77:
                value_79 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137
                value_79 = value_79._value if not value_79._state else value_79.get()
                value_80 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_79, "isVolatile", "isVolatile", True)
                value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_82 = local_t2p_l481_b96326ab50_8
                value_83 = _Cell(value_82)
                value_84 = _Vector([value_83], 1)
                local_t2p_l488_78b76163f2_84 = _Cell(value_84)
                value_86 = local_t2p_l488_78b76163f2_84
                value_87 = value_86
                value_88 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_80, value_81, value_87, "isVolatile", True, True)
                value_78 = value_88
            else:
                value_89 = local_t2p_l487_b0a398fc1c_74
                value_78 = value_89
            value_90 = value_78
            raise _Return(value_90)
        else:
            pass
        value_91 = local_t2p_l473_c953517ffb_0
        value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_91, True)
        value_93 = not (value_92)
        value_94 = value_93
        value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_94,))
        local_t2p_l489_42336b02b8_95 = _Cell(value_95)
        while True:
            value_97 = True
            if not value_97:
                break
            try:
                value_98 = local_t2p_l489_42336b02b8_95._value if not local_t2p_l489_42336b02b8_95._state else local_t2p_l489_42336b02b8_95.get()
                value_99 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_98, True)
                if value_99:
                    def value_100():
                        nonlocal local_t2p_l473_c953517ffb_0, local_t2p_l474_1c07885d0b_1, local_t2p_l475_7e914a0058_2, local_t2p_l480_3616a0eccc_7, local_t2p_l481_b96326ab50_8
                        value_101 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062
                        value_101 = value_101._value if not value_101._state else value_101.get()
                        value_102 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_101, "isNullable", "isNullable", True)
                        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_104 = local_t2p_l480_3616a0eccc_7
                        value_105 = _Cell(value_104)
                        value_106 = _Vector([value_105], 1)
                        local_t2p_l490_58e23165ad_106 = _Cell(value_106)
                        value_108 = local_t2p_l490_58e23165ad_106
                        value_109 = value_108
                        value_110 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_102, value_103, value_109, "isNullable", True, True)
                        local_t2p_l489_42336b02b8_95._value = value_110
                        local_t2p_l489_42336b02b8_95._state = 0
                    value_100()
                else:
                    def value_111():
                        nonlocal local_t2p_l473_c953517ffb_0, local_t2p_l474_1c07885d0b_1, local_t2p_l475_7e914a0058_2, local_t2p_l480_3616a0eccc_7, local_t2p_l481_b96326ab50_8
                        raise _Break()
                    value_111()
                value_112 = local_t2p_l489_42336b02b8_95._value if not local_t2p_l489_42336b02b8_95._state else local_t2p_l489_42336b02b8_95.get()
                value_113 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_112, True)
                if value_113:
                    def value_114():
                        nonlocal local_t2p_l473_c953517ffb_0, local_t2p_l474_1c07885d0b_1, local_t2p_l475_7e914a0058_2, local_t2p_l480_3616a0eccc_7, local_t2p_l481_b96326ab50_8
                        value_115 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062
                        value_115 = value_115._value if not value_115._state else value_115.get()
                        value_116 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_115, "isNullable", "isNullable", True)
                        value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_118 = local_t2p_l481_b96326ab50_8
                        value_119 = _Cell(value_118)
                        value_120 = _Vector([value_119], 1)
                        local_t2p_l491_126243e8fb_120 = _Cell(value_120)
                        value_122 = local_t2p_l491_126243e8fb_120
                        value_123 = value_122
                        value_124 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_116, value_117, value_123, "isNullable", True, True)
                        local_t2p_l489_42336b02b8_95._value = value_124
                        local_t2p_l489_42336b02b8_95._state = 0
                    value_114()
                else:
                    def value_125():
                        nonlocal local_t2p_l473_c953517ffb_0, local_t2p_l474_1c07885d0b_1, local_t2p_l475_7e914a0058_2, local_t2p_l480_3616a0eccc_7, local_t2p_l481_b96326ab50_8
                        raise _Break()
                    value_125()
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
        value_126 = local_t2p_l489_42336b02b8_95._value if not local_t2p_l489_42336b02b8_95._state else local_t2p_l489_42336b02b8_95.get()
        value_127 = value_126
        value_128 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_127, True)
        if value_128:
            value_129 = True
            value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_129,))
            raise _Return(value_130)
        else:
            pass
        value_131 = local_t2p_l480_3616a0eccc_7
        value_132 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_131, True)
        value_133 = value_132
        value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_133,))
        value_135 = local_t2p_l481_b96326ab50_8
        value_136 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_135, True)
        value_137 = value_136
        value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_137,))
        value_139 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_134, value_138, True)
        value_140 = not (value_139)
        value_141 = value_140
        value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_141,))
        local_t2p_l492_e3178678e3_142 = _Cell(value_142)
        while True:
            value_144 = True
            if not value_144:
                break
            try:
                value_145 = local_t2p_l492_e3178678e3_142._value if not local_t2p_l492_e3178678e3_142._state else local_t2p_l492_e3178678e3_142.get()
                value_146 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_145, True)
                value_147 = not (value_146)
                if value_147:
                    def value_148():
                        nonlocal local_t2p_l473_c953517ffb_0, local_t2p_l474_1c07885d0b_1, local_t2p_l475_7e914a0058_2, local_t2p_l480_3616a0eccc_7, local_t2p_l481_b96326ab50_8
                        value_149 = local_t2p_l480_3616a0eccc_7
                        value_150 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_149, True)
                        value_151 = value_150
                        value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_151,))
                        value_153 = "object"
                        value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
                        value_155 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_152, value_154, True)
                        value_156 = not (value_155)
                        value_157 = value_156
                        value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_157,))
                        local_t2p_l492_e3178678e3_142._value = value_158
                        local_t2p_l492_e3178678e3_142._state = 0
                    value_148()
                else:
                    def value_159():
                        nonlocal local_t2p_l473_c953517ffb_0, local_t2p_l474_1c07885d0b_1, local_t2p_l475_7e914a0058_2, local_t2p_l480_3616a0eccc_7, local_t2p_l481_b96326ab50_8
                        raise _Break()
                    value_159()
                value_160 = local_t2p_l492_e3178678e3_142._value if not local_t2p_l492_e3178678e3_142._state else local_t2p_l492_e3178678e3_142.get()
                value_161 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_160, True)
                value_162 = not (value_161)
                if value_162:
                    def value_163():
                        nonlocal local_t2p_l473_c953517ffb_0, local_t2p_l474_1c07885d0b_1, local_t2p_l475_7e914a0058_2, local_t2p_l480_3616a0eccc_7, local_t2p_l481_b96326ab50_8
                        value_164 = local_t2p_l480_3616a0eccc_7
                        value_165 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_164, True)
                        value_166 = not (value_165)
                        value_167 = value_166
                        value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_167,))
                        local_t2p_l492_e3178678e3_142._value = value_168
                        local_t2p_l492_e3178678e3_142._state = 0
                    value_163()
                else:
                    def value_169():
                        nonlocal local_t2p_l473_c953517ffb_0, local_t2p_l474_1c07885d0b_1, local_t2p_l475_7e914a0058_2, local_t2p_l480_3616a0eccc_7, local_t2p_l481_b96326ab50_8
                        raise _Break()
                    value_169()
                value_170 = local_t2p_l492_e3178678e3_142._value if not local_t2p_l492_e3178678e3_142._state else local_t2p_l492_e3178678e3_142.get()
                value_171 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_170, True)
                value_172 = not (value_171)
                if value_172:
                    def value_173():
                        nonlocal local_t2p_l473_c953517ffb_0, local_t2p_l474_1c07885d0b_1, local_t2p_l475_7e914a0058_2, local_t2p_l480_3616a0eccc_7, local_t2p_l481_b96326ab50_8
                        value_174 = local_t2p_l481_b96326ab50_8
                        value_175 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_174, True)
                        value_176 = not (value_175)
                        value_177 = value_176
                        value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_177,))
                        local_t2p_l492_e3178678e3_142._value = value_178
                        local_t2p_l492_e3178678e3_142._state = 0
                    value_173()
                else:
                    def value_179():
                        nonlocal local_t2p_l473_c953517ffb_0, local_t2p_l474_1c07885d0b_1, local_t2p_l475_7e914a0058_2, local_t2p_l480_3616a0eccc_7, local_t2p_l481_b96326ab50_8
                        raise _Break()
                    value_179()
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
        value_180 = local_t2p_l492_e3178678e3_142._value if not local_t2p_l492_e3178678e3_142._state else local_t2p_l492_e3178678e3_142.get()
        value_181 = value_180
        value_182 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_181, True)
        if value_182:
            value_183 = False
            value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_183,))
            raise _Return(value_184)
        else:
            pass
        value_185 = local_t2p_l474_1c07885d0b_1
        value_186 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_185, True)
        local_t2p_l493_fa8f39ed4f_186 = value_186
        value_188 = local_t2p_l493_fa8f39ed4f_186
        value_189 = "has"
        value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_189,))
        value_191 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_188, value_190, True)
        local_t2p_l494_ab787e6efb_191 = value_191
        value_193 = local_t2p_l493_fa8f39ed4f_186
        value_194 = local_t2p_l494_ab787e6efb_191
        value_195 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_193, value_194, True)
        local_t2p_l495_67f356c5ec_195 = value_195
        value_197 = local_t2p_l495_67f356c5ec_195
        value_198 = local_t2p_l493_fa8f39ed4f_186
        value_199 = local_t2p_l494_ab787e6efb_191
        value_200 = local_t2p_l480_3616a0eccc_7
        value_201 = _Cell(value_200)
        value_202 = _Vector([value_201], 1)
        local_t2p_l496_5b2a6fdfe1_202 = _Cell(value_202)
        value_204 = local_t2p_l496_5b2a6fdfe1_202
        value_205 = value_204
        value_206 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_197, value_198, value_199, value_205, True)
        value_207 = value_206
        value_208 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_207, True)
        if value_208:
            value_209 = False
            value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_209,))
            raise _Return(value_210)
        else:
            pass
        value_211 = local_t2p_l474_1c07885d0b_1
        value_212 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_211, True)
        local_t2p_l497_ae6655a79d_212 = value_212
        value_214 = local_t2p_l497_ae6655a79d_212
        value_215 = "add"
        value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_215,))
        value_217 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_214, value_216, True)
        local_t2p_l498_469f77a78e_217 = value_217
        value_219 = local_t2p_l497_ae6655a79d_212
        value_220 = local_t2p_l498_469f77a78e_217
        value_221 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_219, value_220, True)
        local_t2p_l499_e1383f4d52_221 = value_221
        value_223 = local_t2p_l499_e1383f4d52_221
        value_224 = local_t2p_l497_ae6655a79d_212
        value_225 = local_t2p_l498_469f77a78e_217
        value_226 = local_t2p_l480_3616a0eccc_7
        value_227 = _Cell(value_226)
        value_228 = _Vector([value_227], 1)
        local_t2p_l500_93817ce5d7_228 = _Cell(value_228)
        value_230 = local_t2p_l500_93817ce5d7_228
        value_231 = value_230
        value_232 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_223, value_224, value_225, value_231, True)
        value_233 = value_232
        value_234 = None
        try:
            try:
                value_236 = local_t2p_l482_951451dd01_10
                value_237 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_236, True)
                value_238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_239 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
                value_240 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_239, "isArray", True)
                value_241 = _Cell(value_240)
                value_242 = local_t2p_l475_7e914a0058_2
                value_243 = _Cell(value_242)
                def value_244(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_968afcee9ac7.fn_vendor_cosmokit_src_types_ts_t2p_call_59_82d29585e4(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_245 = capture0._value if not capture0._state else capture0.get()
                        value_246 = _Cell(value_245)
                        return value_244(value_246)
                    return _Function(unit_968afcee9ac7.fn_vendor_cosmokit_src_types_ts_t2p_call_59_82d29585e4, invoke, clone, state._function_code(unit_968afcee9ac7.fn_vendor_cosmokit_src_types_ts_t2p_call_59_82d29585e4), (state, capture0,))
                value_247 = value_244(value_243)
                value_248 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "", False, True, value_247, True)
                value_249 = _Cell(value_248)
                value_250 = _Vector([value_241, value_249], 2)
                local_t2p_l501_1fb8749e80_250 = _Cell(value_250)
                value_252 = local_t2p_l501_1fb8749e80_250
                value_253 = value_252
                value_254 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_237, value_238, value_253, "check", True, True)
                local_t2p_l502_99e128b1e4_254 = _Cell(value_254)
                while True:
                    value_256 = True
                    if not value_256:
                        break
                    try:
                        def value_257():
                            nonlocal local_t2p_l473_c953517ffb_0, local_t2p_l474_1c07885d0b_1, local_t2p_l475_7e914a0058_2, local_t2p_l480_3616a0eccc_7, local_t2p_l481_b96326ab50_8
                            value_258 = local_t2p_l502_99e128b1e4_254._value if not local_t2p_l502_99e128b1e4_254._state else local_t2p_l502_99e128b1e4_254.get()
                            value_259 = value_258.tag
                            value_260 = value_259 == 0
                            value_261 = value_260
                            if not value_260:
                                value_262 = local_t2p_l502_99e128b1e4_254._value if not local_t2p_l502_99e128b1e4_254._state else local_t2p_l502_99e128b1e4_254.get()
                                value_263 = value_262.tag
                                value_264 = value_263 == 1
                                value_261 = value_264
                            if value_261:
                                value_265 = local_t2p_l482_951451dd01_10
                                value_266 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_265, True)
                                value_267 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                def value_268():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_268()
                                    return _Function(unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7, invoke, clone, state._function_code(unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7), (state, ))
                                value_269 = value_268()
                                value_270 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_types_ts:312", "is", 2.0, "", True, True, value_269, True)
                                value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_272 = "Date"
                                value_273 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_272,))
                                value_274 = _Cell(value_273)
                                value_275 = _Vector([value_274], 1)
                                local_t2p_l503_ed16e6bea3_275 = _Cell(value_275)
                                value_277 = local_t2p_l503_ed16e6bea3_275
                                value_278 = value_277
                                value_279 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_270, value_271, value_278, "is", True, True)
                                value_280 = _Cell(value_279)
                                def value_281():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_609d2319c44d.fn_vendor_cosmokit_src_types_ts_t2p_call_62_4b8864508e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_281()
                                    return _Function(unit_609d2319c44d.fn_vendor_cosmokit_src_types_ts_t2p_call_62_4b8864508e, invoke, clone, state._function_code(unit_609d2319c44d.fn_vendor_cosmokit_src_types_ts_t2p_call_62_4b8864508e), (state, ))
                                value_282 = value_281()
                                value_283 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "", False, True, value_282, True)
                                value_284 = _Cell(value_283)
                                value_285 = _Vector([value_280, value_284], 2)
                                local_t2p_l504_6040cb87d3_285 = _Cell(value_285)
                                value_287 = local_t2p_l504_6040cb87d3_285
                                value_288 = value_287
                                value_289 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_266, value_267, value_288, "check", True, True)
                                local_t2p_l502_99e128b1e4_254._value = value_289
                                local_t2p_l502_99e128b1e4_254._state = 0
                            else:
                                raise _Break()
                            value_290 = local_t2p_l502_99e128b1e4_254._value if not local_t2p_l502_99e128b1e4_254._state else local_t2p_l502_99e128b1e4_254.get()
                            value_291 = value_290.tag
                            value_292 = value_291 == 0
                            value_293 = value_292
                            if not value_292:
                                value_294 = local_t2p_l502_99e128b1e4_254._value if not local_t2p_l502_99e128b1e4_254._state else local_t2p_l502_99e128b1e4_254.get()
                                value_295 = value_294.tag
                                value_296 = value_295 == 1
                                value_293 = value_296
                            if value_293:
                                value_297 = local_t2p_l482_951451dd01_10
                                value_298 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_297, True)
                                value_299 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                def value_300():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_300()
                                    return _Function(unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7, invoke, clone, state._function_code(unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7), (state, ))
                                value_301 = value_300()
                                value_302 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_types_ts:312", "is", 2.0, "", True, True, value_301, True)
                                value_303 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_304 = "URL"
                                value_305 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_304,))
                                value_306 = _Cell(value_305)
                                value_307 = _Vector([value_306], 1)
                                local_t2p_l505_c54c4e8bce_307 = _Cell(value_307)
                                value_309 = local_t2p_l505_c54c4e8bce_307
                                value_310 = value_309
                                value_311 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_302, value_303, value_310, "is", True, True)
                                value_312 = _Cell(value_311)
                                def value_313():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_cf49a410868e.fn_vendor_cosmokit_src_types_ts_t2p_call_62_89cf763076(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_313()
                                    return _Function(unit_cf49a410868e.fn_vendor_cosmokit_src_types_ts_t2p_call_62_89cf763076, invoke, clone, state._function_code(unit_cf49a410868e.fn_vendor_cosmokit_src_types_ts_t2p_call_62_89cf763076), (state, ))
                                value_314 = value_313()
                                value_315 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "", False, True, value_314, True)
                                value_316 = _Cell(value_315)
                                value_317 = _Vector([value_312, value_316], 2)
                                local_t2p_l506_edb8dfdf9f_317 = _Cell(value_317)
                                value_319 = local_t2p_l506_edb8dfdf9f_317
                                value_320 = value_319
                                value_321 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_298, value_299, value_320, "check", True, True)
                                local_t2p_l502_99e128b1e4_254._value = value_321
                                local_t2p_l502_99e128b1e4_254._state = 0
                            else:
                                raise _Break()
                            value_322 = local_t2p_l502_99e128b1e4_254._value if not local_t2p_l502_99e128b1e4_254._state else local_t2p_l502_99e128b1e4_254.get()
                            value_323 = value_322.tag
                            value_324 = value_323 == 0
                            value_325 = value_324
                            if not value_324:
                                value_326 = local_t2p_l502_99e128b1e4_254._value if not local_t2p_l502_99e128b1e4_254._state else local_t2p_l502_99e128b1e4_254.get()
                                value_327 = value_326.tag
                                value_328 = value_327 == 1
                                value_325 = value_328
                            if value_325:
                                value_329 = local_t2p_l482_951451dd01_10
                                value_330 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_329, True)
                                value_331 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                def value_332():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_332()
                                    return _Function(unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7, invoke, clone, state._function_code(unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_53c5528bf7), (state, ))
                                value_333 = value_332()
                                value_334 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_types_ts:312", "is", 2.0, "", True, True, value_333, True)
                                value_335 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_336 = "RegExp"
                                value_337 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_336,))
                                value_338 = _Cell(value_337)
                                value_339 = _Vector([value_338], 1)
                                local_t2p_l507_974132fc1e_339 = _Cell(value_339)
                                value_341 = local_t2p_l507_974132fc1e_339
                                value_342 = value_341
                                value_343 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_334, value_335, value_342, "is", True, True)
                                value_344 = _Cell(value_343)
                                def value_345():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_7ea42d348ed7.fn_vendor_cosmokit_src_types_ts_t2p_call_63_7a21b9e746(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_345()
                                    return _Function(unit_7ea42d348ed7.fn_vendor_cosmokit_src_types_ts_t2p_call_63_7a21b9e746, invoke, clone, state._function_code(unit_7ea42d348ed7.fn_vendor_cosmokit_src_types_ts_t2p_call_63_7a21b9e746), (state, ))
                                value_346 = value_345()
                                value_347 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "", False, True, value_346, True)
                                value_348 = _Cell(value_347)
                                value_349 = _Vector([value_344, value_348], 2)
                                local_t2p_l508_c00033ee7a_349 = _Cell(value_349)
                                value_351 = local_t2p_l508_c00033ee7a_349
                                value_352 = value_351
                                value_353 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_330, value_331, value_352, "check", True, True)
                                local_t2p_l502_99e128b1e4_254._value = value_353
                                local_t2p_l502_99e128b1e4_254._state = 0
                            else:
                                raise _Break()
                            value_354 = local_t2p_l502_99e128b1e4_254._value if not local_t2p_l502_99e128b1e4_254._state else local_t2p_l502_99e128b1e4_254.get()
                            value_355 = value_354.tag
                            value_356 = value_355 == 0
                            value_357 = value_356
                            if not value_356:
                                value_358 = local_t2p_l502_99e128b1e4_254._value if not local_t2p_l502_99e128b1e4_254._state else local_t2p_l502_99e128b1e4_254.get()
                                value_359 = value_358.tag
                                value_360 = value_359 == 1
                                value_357 = value_360
                            if value_357:
                                value_361 = local_t2p_l482_951451dd01_10
                                value_362 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_361, True)
                                value_363 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                def value_364():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_a0e25d4f9ffb.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_4825cc9771(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_364()
                                    return _Function(unit_a0e25d4f9ffb.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_4825cc9771, invoke, clone, state._function_code(unit_a0e25d4f9ffb.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_4825cc9771), (state, ))
                                value_365 = value_364()
                                value_366 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_types_ts:974", "isArrayBufferLike", 1.0, "", True, True, value_365, True)
                                value_367 = _Cell(value_366)
                                def value_368():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_cf49a410868e.fn_vendor_cosmokit_src_types_ts_t2p_call_64_230209142a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_368()
                                    return _Function(unit_cf49a410868e.fn_vendor_cosmokit_src_types_ts_t2p_call_64_230209142a, invoke, clone, state._function_code(unit_cf49a410868e.fn_vendor_cosmokit_src_types_ts_t2p_call_64_230209142a), (state, ))
                                value_369 = value_368()
                                value_370 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "", False, True, value_369, True)
                                value_371 = _Cell(value_370)
                                value_372 = _Vector([value_367, value_371], 2)
                                local_t2p_l509_30ff9f5cf5_372 = _Cell(value_372)
                                value_374 = local_t2p_l509_30ff9f5cf5_372
                                value_375 = value_374
                                value_376 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_362, value_363, value_375, "check", True, True)
                                local_t2p_l502_99e128b1e4_254._value = value_376
                                local_t2p_l502_99e128b1e4_254._state = 0
                            else:
                                raise _Break()
                            value_377 = local_t2p_l502_99e128b1e4_254._value if not local_t2p_l502_99e128b1e4_254._state else local_t2p_l502_99e128b1e4_254.get()
                            value_378 = value_377.tag
                            value_379 = value_378 == 0
                            value_380 = value_379
                            if not value_379:
                                value_381 = local_t2p_l502_99e128b1e4_254._value if not local_t2p_l502_99e128b1e4_254._state else local_t2p_l502_99e128b1e4_254.get()
                                value_382 = value_381.tag
                                value_383 = value_382 == 1
                                value_380 = value_383
                            if value_380:
                                value_384 = local_t2p_l473_c953517ffb_0
                                value_385 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_384, True)
                                value_386 = not (value_385)
                                value_387 = value_386
                                value_388 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_387,))
                                local_t2p_l510_f728cb540b_388 = value_388
                                value_390 = local_t2p_l510_f728cb540b_388
                                value_391 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_390, True)
                                if value_391:
                                    value_393 = local_t2p_l510_f728cb540b_388
                                    value_392 = value_393
                                else:
                                    value_394 = local_t2p_l480_3616a0eccc_7
                                    value_395 = _Cell(value_394)
                                    value_396 = local_t2p_l481_b96326ab50_8
                                    value_397 = _Cell(value_396)
                                    value_398 = _Vector([value_395, value_397], 2)
                                    local_t2p_l511_fda375da5f_398 = _Cell(value_398)
                                    value_400 = local_t2p_l511_fda375da5f_398
                                    value_401 = value_400
                                    value_402 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_401, True)
                                    local_t2p_l512_06d1e42187_402 = value_402
                                    value_404 = local_t2p_l512_06d1e42187_402
                                    value_405 = "every"
                                    value_406 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_405,))
                                    value_407 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_404, value_406, True)
                                    local_t2p_l513_e75f8ec5d5_407 = value_407
                                    value_409 = local_t2p_l512_06d1e42187_402
                                    value_410 = local_t2p_l513_e75f8ec5d5_407
                                    value_411 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_409, value_410, True)
                                    local_t2p_l514_a1b60fd3d9_411 = value_411
                                    value_413 = local_t2p_l514_a1b60fd3d9_411
                                    value_414 = local_t2p_l512_06d1e42187_402
                                    value_415 = local_t2p_l513_e75f8ec5d5_407
                                    def value_416():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_7ea42d348ed7.fn_vendor_cosmokit_src_types_ts_t2p_call_67_1f809da32d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_416()
                                        return _Function(unit_7ea42d348ed7.fn_vendor_cosmokit_src_types_ts_t2p_call_67_1f809da32d, invoke, clone, state._function_code(unit_7ea42d348ed7.fn_vendor_cosmokit_src_types_ts_t2p_call_67_1f809da32d), (state, ))
                                    value_417 = value_416()
                                    value_418 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_417, True)
                                    value_419 = _Cell(value_418)
                                    value_420 = _Vector([value_419], 1)
                                    local_t2p_l515_5a7553e71f_420 = _Cell(value_420)
                                    value_422 = local_t2p_l515_5a7553e71f_420
                                    value_423 = value_422
                                    value_424 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_413, value_414, value_415, value_423, True)
                                    value_425 = value_424
                                    value_392 = value_425
                                value_426 = value_392
                                local_t2p_l516_ae30b01bc5_426 = value_426
                                value_428 = local_t2p_l516_ae30b01bc5_426
                                value_429 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_428, True)
                                if value_429:
                                    value_431 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                                    local_t2p_l517_0d317d136f_431 = value_431
                                    value_433 = local_t2p_l517_0d317d136f_431
                                    value_434 = "keys"
                                    value_435 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_434,))
                                    value_436 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_433, value_435, True)
                                    local_t2p_l518_0660c091ee_436 = value_436
                                    value_438 = local_t2p_l517_0d317d136f_431
                                    value_439 = local_t2p_l518_0660c091ee_436
                                    value_440 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_438, value_439, True)
                                    local_t2p_l519_8cffd8b1b1_440 = value_440
                                    value_442 = local_t2p_l519_8cffd8b1b1_440
                                    value_443 = local_t2p_l517_0d317d136f_431
                                    value_444 = local_t2p_l518_0660c091ee_436
                                    def value_445():
                                        nonlocal local_t2p_l473_c953517ffb_0, local_t2p_l474_1c07885d0b_1, local_t2p_l475_7e914a0058_2, local_t2p_l480_3616a0eccc_7, local_t2p_l481_b96326ab50_8
                                        value_446 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                        local_t2p_l520_24a0ed1c81_446 = value_446
                                        value_448 = local_t2p_l520_24a0ed1c81_446
                                        value_449 = local_t2p_l480_3616a0eccc_7
                                        value_450 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_448, value_449, True)
                                        value_451 = local_t2p_l520_24a0ed1c81_446
                                        value_452 = local_t2p_l481_b96326ab50_8
                                        value_453 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_451, value_452, True)
                                        value_454 = local_t2p_l520_24a0ed1c81_446
                                        value_455 = value_454
                                        return value_455
                                    value_456 = value_445()
                                    value_457 = _Cell(value_456)
                                    value_458 = _Vector([value_457], 1)
                                    local_t2p_l521_fb7dbd9e24_458 = _Cell(value_458)
                                    value_460 = local_t2p_l521_fb7dbd9e24_458
                                    value_461 = value_460
                                    value_462 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_442, value_443, value_444, value_461, True)
                                    value_463 = value_462
                                    local_t2p_l522_60f1e343f3_463 = value_463
                                    value_465 = local_t2p_l522_60f1e343f3_463
                                    value_466 = "every"
                                    value_467 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_466,))
                                    value_468 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_465, value_467, True)
                                    local_t2p_l523_dc52ff6926_468 = value_468
                                    value_470 = local_t2p_l522_60f1e343f3_463
                                    value_471 = local_t2p_l523_dc52ff6926_468
                                    value_472 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_470, value_471, True)
                                    local_t2p_l524_fe15ee999e_472 = value_472
                                    value_474 = local_t2p_l524_fe15ee999e_472
                                    value_475 = local_t2p_l522_60f1e343f3_463
                                    value_476 = local_t2p_l523_dc52ff6926_468
                                    value_477 = local_t2p_l475_7e914a0058_2
                                    value_478 = _Cell(value_477)
                                    value_479 = local_t2p_l480_3616a0eccc_7
                                    value_480 = _Cell(value_479)
                                    value_481 = local_t2p_l481_b96326ab50_8
                                    value_482 = _Cell(value_481)
                                    def value_483(capture0, capture1, capture2):
                                        def invoke(argument3, argument4, argument5, argument6):
                                            return unit_b4e99c0a77c5.fn_vendor_cosmokit_src_types_ts_t2p_call_69_93caeb0eaf(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                        def clone():
                                            value_484 = capture0._value if not capture0._state else capture0.get()
                                            value_485 = _Cell(value_484)
                                            value_486 = capture1._value if not capture1._state else capture1.get()
                                            value_487 = _storage._copy_e18b50ad06c684(value_486, True)
                                            value_488 = _Cell(value_487)
                                            value_489 = capture2._value if not capture2._state else capture2.get()
                                            value_490 = _storage._copy_e18b50ad06c684(value_489, True)
                                            value_491 = _Cell(value_490)
                                            return value_483(value_485, value_488, value_491)
                                        return _Function(unit_b4e99c0a77c5.fn_vendor_cosmokit_src_types_ts_t2p_call_69_93caeb0eaf, invoke, clone, state._function_code(unit_b4e99c0a77c5.fn_vendor_cosmokit_src_types_ts_t2p_call_69_93caeb0eaf), (state, capture0, capture1, capture2,))
                                    value_492 = value_483(value_478, value_480, value_482)
                                    value_493 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_492, True)
                                    value_494 = _Cell(value_493)
                                    value_495 = _Vector([value_494], 1)
                                    local_t2p_l525_a3d70e171d_495 = _Cell(value_495)
                                    value_497 = local_t2p_l525_a3d70e171d_495
                                    value_498 = value_497
                                    value_499 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_474, value_475, value_476, value_498, True)
                                    value_500 = value_499
                                    value_430 = value_500
                                else:
                                    value_501 = local_t2p_l516_ae30b01bc5_426
                                    value_430 = value_501
                                value_502 = value_430
                                local_t2p_l502_99e128b1e4_254._value = value_502
                                local_t2p_l502_99e128b1e4_254._state = 0
                            else:
                                raise _Break()
                            raise _Break()
                        value_257()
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
                value_503 = local_t2p_l502_99e128b1e4_254._value if not local_t2p_l502_99e128b1e4_254._state else local_t2p_l502_99e128b1e4_254.get()
                value_504 = value_503
                raise _Return(value_504)
            except _Thrown as value_235:
                raise
        except BaseException as value_235:
            value_234 = value_235
        if not isinstance(value_234, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_234):
                    value_505 = local_t2p_l474_1c07885d0b_1
                    value_506 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_505, True)
                    local_t2p_l526_573d1a5220_506 = value_506
                    value_508 = local_t2p_l526_573d1a5220_506
                    value_509 = "delete"
                    value_510 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_509,))
                    value_511 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_508, value_510, True)
                    local_t2p_l527_e0c5459c24_511 = value_511
                    value_513 = local_t2p_l526_573d1a5220_506
                    value_514 = local_t2p_l527_e0c5459c24_511
                    value_515 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_513, value_514, True)
                    local_t2p_l528_c499f3437c_515 = value_515
                    value_517 = local_t2p_l528_c499f3437c_515
                    value_518 = local_t2p_l526_573d1a5220_506
                    value_519 = local_t2p_l527_e0c5459c24_511
                    value_520 = local_t2p_l480_3616a0eccc_7
                    value_521 = _Cell(value_520)
                    value_522 = _Vector([value_521], 1)
                    local_t2p_l529_e1ecbfe862_522 = _Cell(value_522)
                    value_524 = local_t2p_l529_e1ecbfe862_522
                    value_525 = value_524
                    value_526 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_517, value_518, value_519, value_525, True)
                    value_527 = value_526
            except BaseException as value_235:
                value_234 = value_235
        if value_234 is not None:
            raise value_234
        value_528 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_528)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_export__ee4fba1424 = False
def fn_vendor_cosmokit_src_types_ts_t2p_export__ee4fba1424(state):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_export__ee4fba1424"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__ee4fba1424, unit_e7971e324c9e
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__ee4fba1424:
        from harness._translated.units.vendor.cosmokit.src import types_ca1fd5993e as unit_e7971e324c9e
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__ee4fba1424 = True
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_types_ts_arrayBuffer_96d78f8535
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cosmokit_src_types_ts_t2p_export__b79de6926b = False
def fn_vendor_cosmokit_src_types_ts_t2p_export__b79de6926b(state):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_export__b79de6926b"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__b79de6926b, unit_0d6800c00f43, unit_73e301235121
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__b79de6926b:
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_5 as unit_0d6800c00f43
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__b79de6926b = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_0d6800c00f43.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_30b86622a6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_0d6800c00f43.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_30b86622a6, invoke, clone, state._function_code(unit_0d6800c00f43.fn_vendor_cosmokit_src_types_ts_t2p_call_ve_30b86622a6), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cosmokit_src_types_ts:3574", "clone", 1.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_arrayBuffer_98d1072747 = False
def fn_vendor_cosmokit_src_types_ts_arrayBuffer_98d1072747(state):
    "Generated function: fn_vendor_cosmokit_src_types_ts_arrayBuffer_98d1072747"
    global _linked_fn_vendor_cosmokit_src_types_ts_arrayBuffer_98d1072747, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_types_ts_arrayBuffer_98d1072747:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_types_ts_arrayBuffer_98d1072747 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "arrayBufferToBase64", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
