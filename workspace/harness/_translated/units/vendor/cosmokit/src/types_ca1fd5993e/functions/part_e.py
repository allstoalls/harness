# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cosmokit_src_types_ts_is_312____b2b342fed4 = False
def fn_vendor_cosmokit_src_types_ts_is_312____b2b342fed4(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_is_312____b2b342fed4"
    if not _by_value:
        local_t2p_l2_2f5406a576_1 = local_t2p_l2_2f5406a576_1._value if not local_t2p_l2_2f5406a576_1._state else local_t2p_l2_2f5406a576_1.get()
        local_t2p_l4_683efe3e44_3 = local_t2p_l4_683efe3e44_3._value if not local_t2p_l4_683efe3e44_3._state else local_t2p_l4_683efe3e44_3.get()
        local_t2p_l5_b0cb50bf84_4 = local_t2p_l5_b0cb50bf84_4._value if not local_t2p_l5_b0cb50bf84_4._state else local_t2p_l5_b0cb50bf84_4.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_is_312____b2b342fed4, unit_3d0c4d3b503e, unit_51791948b70b, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e6a74994bc62, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_types_ts_is_312____b2b342fed4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_b as unit_51791948b70b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import arguments_676cb3286c as unit_e6a74994bc62
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_types_ts_is_312____b2b342fed4 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "arguments", True, True)
        local_t2p_l6_67104717c4_6 = value_6
        value_8 = local_t2p_l6_67104717c4_6
        value_9 = local_t2p_l2_2f5406a576_1
        value_10 = _Vector([], 0)
        local_t2p_l7_cf2c831fd4_10 = _Cell(value_10)
        value_12 = local_t2p_l7_cf2c831fd4_10
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_15 = unit_e6a74994bc62.fn_t2p_rt_arguments_ts_jsArgumentsNew_423___80573e0885(state, value_9, value_13, True, value_14, True)
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_15, True)
        value_17 = local_t2p_l6_67104717c4_6
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_17, "arguments", True)
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "length", True)
        value_20 = 1.0
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_20,))
        value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_19, value_21, True)
        value_23 = value_22
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_24, True)
        if value_25:
            value_26 = local_t2p_l4_683efe3e44_3
            value_27 = _Cell(value_26)
            def value_28(capture0):
                def invoke(argument1, argument2, argument3, argument4):
                    return unit_51791948b70b.fn_vendor_cosmokit_src_types_ts_t2p_call_78_245a4edf91(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                def clone():
                    value_29 = capture0._value if not capture0._state else capture0.get()
                    value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                    value_31 = _Cell(value_30)
                    return value_28(value_31)
                return _Function(unit_51791948b70b.fn_vendor_cosmokit_src_types_ts_t2p_call_78_245a4edf91, invoke, clone, state._function_code(unit_51791948b70b.fn_vendor_cosmokit_src_types_ts_t2p_call_78_245a4edf91), (state, capture0,))
            value_32 = value_28(value_27)
            value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_32, True)
            return value_33
        else:
            pass
        value_34 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "globalThis", True, True)
        value_35 = local_t2p_l4_683efe3e44_3
        value_36 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_34, value_35, True)
        value_37 = value_36
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_37,))
        local_t2p_l8_73d7c64049_38 = value_38
        value_40 = local_t2p_l8_73d7c64049_38
        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_40, True)
        if value_41:
            value_43 = local_t2p_l5_b0cb50bf84_4
            value_44 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "globalThis", True, True)
            value_45 = local_t2p_l4_683efe3e44_3
            value_46 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_44, value_45, True)
            value_47 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf(state, value_43, value_46, True)
            value_48 = value_47
            value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_48,))
            value_42 = value_49
        else:
            value_50 = local_t2p_l8_73d7c64049_38
            value_42 = value_50
        value_51 = value_42
        local_t2p_l9_48b1474cb7_51 = value_51
        value_53 = local_t2p_l9_48b1474cb7_51
        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_53, True)
        if value_54:
            value_56 = local_t2p_l9_48b1474cb7_51
            value_55 = value_56
        else:
            value_57 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
            value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_57, "prototype", True)
            value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_58, "toString", True)
            local_t2p_l10_bfb1783f2d_59 = value_59
            value_61 = local_t2p_l10_bfb1783f2d_59
            value_62 = "call"
            value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
            value_64 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_61, value_63, True)
            local_t2p_l11_3de17e38ad_64 = value_64
            value_66 = local_t2p_l10_bfb1783f2d_59
            value_67 = local_t2p_l11_3de17e38ad_64
            value_68 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_66, value_67, True)
            local_t2p_l12_ce5cecb714_68 = value_68
            value_70 = local_t2p_l12_ce5cecb714_68
            value_71 = local_t2p_l10_bfb1783f2d_59
            value_72 = local_t2p_l11_3de17e38ad_64
            value_73 = local_t2p_l5_b0cb50bf84_4
            value_74 = _Cell(value_73)
            value_75 = _Vector([value_74], 1)
            local_t2p_l13_7c5e0b83ce_75 = _Cell(value_75)
            value_77 = local_t2p_l13_7c5e0b83ce_75
            value_78 = value_77
            value_79 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_70, value_71, value_72, value_78, True)
            value_80 = value_79
            local_t2p_l14_1e0578a88a_80 = value_80
            value_82 = local_t2p_l14_1e0578a88a_80
            value_83 = "slice"
            value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
            value_85 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_82, value_84, True)
            local_t2p_l15_c11a0aeb31_85 = value_85
            value_87 = local_t2p_l14_1e0578a88a_80
            value_88 = local_t2p_l15_c11a0aeb31_85
            value_89 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_87, value_88, True)
            local_t2p_l16_0ee134e0ea_89 = value_89
            value_91 = local_t2p_l16_0ee134e0ea_89
            value_92 = local_t2p_l14_1e0578a88a_80
            value_93 = local_t2p_l15_c11a0aeb31_85
            value_94 = 8.0
            value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_94,))
            value_96 = _Cell(value_95)
            value_97 = 1.0
            value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_97,))
            value_99 = unit_de618a50001c.fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5(state, value_98, True)
            value_100 = _Cell(value_99)
            value_101 = _Vector([value_96, value_100], 2)
            local_t2p_l17_abcbcd630c_101 = _Cell(value_101)
            value_103 = local_t2p_l17_abcbcd630c_101
            value_104 = value_103
            value_105 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_91, value_92, value_93, value_104, True)
            value_106 = value_105
            value_107 = local_t2p_l4_683efe3e44_3
            value_108 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_106, value_107, True)
            value_109 = value_108
            value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_109,))
            value_55 = value_110
        value_111 = value_55
        return value_111
        value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_112
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_module__e239929b54 = False
def fn_vendor_cosmokit_src_types_ts_t2p_module__e239929b54(state):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_module__e239929b54"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_module__e239929b54, unit_05653589da61, unit_51791948b70b, unit_5f1acd6a945c, unit_5f3557233179, unit_609d2319c44d, unit_963808828b0a, unit_a0e25d4f9ffb, unit_e7971e324c9e
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_module__e239929b54:
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_8 as unit_05653589da61
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_b as unit_51791948b70b
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_9 as unit_5f3557233179
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_7 as unit_609d2319c44d
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_1 as unit_963808828b0a
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_0 as unit_a0e25d4f9ffb
        from harness._translated.units.vendor.cosmokit.src import types_ca1fd5993e as unit_e7971e324c9e
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_module__e239929b54 = True
    try:
        value_1 = state.global_vendor_cosmokit_src_types_ts_t2p_module__99ef1c9c91
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_export__0f2cf203d1(state)
            def clone():
                return value_2()
            return _Function(unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_export__0f2cf203d1, invoke, clone, state._function_code(unit_5f3557233179.fn_vendor_cosmokit_src_types_ts_t2p_export__0f2cf203d1), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "is", value_1, "is_312", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = state.global_vendor_cosmokit_src_types_ts_t2p_module__99ef1c9c91
        value_6 = value_6._value if not value_6._state else value_6.get()
        def value_7():
            def invoke():
                return unit_963808828b0a.fn_vendor_cosmokit_src_types_ts_t2p_export__6a00e96c54(state)
            def clone():
                return value_7()
            return _Function(unit_963808828b0a.fn_vendor_cosmokit_src_types_ts_t2p_export__6a00e96c54, invoke, clone, state._function_code(unit_963808828b0a.fn_vendor_cosmokit_src_types_ts_t2p_export__6a00e96c54), (state, ))
        value_8 = value_7()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "Binary", value_6, "Binary_1319", value_8, True)
        value_10 = _Cell(value_9)
        value_11 = state.global_vendor_cosmokit_src_types_ts_t2p_module__99ef1c9c91
        value_11 = value_11._value if not value_11._state else value_11.get()
        def value_12():
            def invoke():
                return unit_a0e25d4f9ffb.fn_vendor_cosmokit_src_types_ts_t2p_export__2184023f41(state)
            def clone():
                return value_12()
            return _Function(unit_a0e25d4f9ffb.fn_vendor_cosmokit_src_types_ts_t2p_export__2184023f41, invoke, clone, state._function_code(unit_a0e25d4f9ffb.fn_vendor_cosmokit_src_types_ts_t2p_export__2184023f41), (state, ))
        value_13 = value_12()
        value_14 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "base64ToArrayBuffer", value_11, "base64ToArrayBuffer_3186", value_13, True)
        value_15 = _Cell(value_14)
        value_16 = state.global_vendor_cosmokit_src_types_ts_t2p_module__99ef1c9c91
        value_16 = value_16._value if not value_16._state else value_16.get()
        def value_17():
            def invoke():
                return unit_a0e25d4f9ffb.fn_vendor_cosmokit_src_types_ts_t2p_export__20e884206a(state)
            def clone():
                return value_17()
            return _Function(unit_a0e25d4f9ffb.fn_vendor_cosmokit_src_types_ts_t2p_export__20e884206a, invoke, clone, state._function_code(unit_a0e25d4f9ffb.fn_vendor_cosmokit_src_types_ts_t2p_export__20e884206a), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "arrayBufferToBase64", value_16, "arrayBufferToBase64_3276", value_18, True)
        value_20 = _Cell(value_19)
        value_21 = state.global_vendor_cosmokit_src_types_ts_t2p_module__99ef1c9c91
        value_21 = value_21._value if not value_21._state else value_21.get()
        def value_22():
            def invoke():
                return unit_05653589da61.fn_vendor_cosmokit_src_types_ts_t2p_export__053aeb08a6(state)
            def clone():
                return value_22()
            return _Function(unit_05653589da61.fn_vendor_cosmokit_src_types_ts_t2p_export__053aeb08a6, invoke, clone, state._function_code(unit_05653589da61.fn_vendor_cosmokit_src_types_ts_t2p_export__053aeb08a6), (state, ))
        value_23 = value_22()
        value_24 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "hexToArrayBuffer", value_21, "hexToArrayBuffer_3372", value_23, True)
        value_25 = _Cell(value_24)
        value_26 = state.global_vendor_cosmokit_src_types_ts_t2p_module__99ef1c9c91
        value_26 = value_26._value if not value_26._state else value_26.get()
        def value_27():
            def invoke():
                return unit_51791948b70b.fn_vendor_cosmokit_src_types_ts_t2p_export__ee4fba1424(state)
            def clone():
                return value_27()
            return _Function(unit_51791948b70b.fn_vendor_cosmokit_src_types_ts_t2p_export__ee4fba1424, invoke, clone, state._function_code(unit_51791948b70b.fn_vendor_cosmokit_src_types_ts_t2p_export__ee4fba1424), (state, ))
        value_28 = value_27()
        value_29 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "arrayBufferToHex", value_26, "arrayBufferToHex_3453", value_28, True)
        value_30 = _Cell(value_29)
        value_31 = state.global_vendor_cosmokit_src_types_ts_t2p_module__99ef1c9c91
        value_31 = value_31._value if not value_31._state else value_31.get()
        def value_32():
            def invoke():
                return unit_51791948b70b.fn_vendor_cosmokit_src_types_ts_t2p_export__b79de6926b(state)
            def clone():
                return value_32()
            return _Function(unit_51791948b70b.fn_vendor_cosmokit_src_types_ts_t2p_export__b79de6926b, invoke, clone, state._function_code(unit_51791948b70b.fn_vendor_cosmokit_src_types_ts_t2p_export__b79de6926b), (state, ))
        value_33 = value_32()
        value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "clone", value_31, "clone_3574", value_33, True)
        value_35 = _Cell(value_34)
        value_36 = state.global_vendor_cosmokit_src_types_ts_t2p_module__99ef1c9c91
        value_36 = value_36._value if not value_36._state else value_36.get()
        def value_37():
            def invoke():
                return unit_609d2319c44d.fn_vendor_cosmokit_src_types_ts_t2p_export__817a422821(state)
            def clone():
                return value_37()
            return _Function(unit_609d2319c44d.fn_vendor_cosmokit_src_types_ts_t2p_export__817a422821, invoke, clone, state._function_code(unit_609d2319c44d.fn_vendor_cosmokit_src_types_ts_t2p_export__817a422821), (state, ))
        value_38 = value_37()
        value_39 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "deepEqual", value_36, "deepEqual_5314", value_38, True)
        value_40 = _Cell(value_39)
        value_41 = _Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40], 8)
        local_t2p_l141_870182163f_41 = _Cell(value_41)
        value_43 = local_t2p_l141_870182163f_41
        return value_43
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_call_15_48acd1528b = False
def fn_vendor_cosmokit_src_types_ts_t2p_call_15_48acd1528b(state, local_t2p_l179_3f91bb9e57_0, local_t2p_l180_1b5db7117d_1, local_t2p_l181_d33c509333_2, local_t2p_l182_cadb927072_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_call_15_48acd1528b"
    if not _by_value:
        local_t2p_l179_3f91bb9e57_0 = local_t2p_l179_3f91bb9e57_0._value if not local_t2p_l179_3f91bb9e57_0._state else local_t2p_l179_3f91bb9e57_0.get()
        local_t2p_l180_1b5db7117d_1 = local_t2p_l180_1b5db7117d_1._value if not local_t2p_l180_1b5db7117d_1._state else local_t2p_l180_1b5db7117d_1.get()
        local_t2p_l181_d33c509333_2 = local_t2p_l181_d33c509333_2._value if not local_t2p_l181_d33c509333_2._state else local_t2p_l181_d33c509333_2.get()
        local_t2p_l182_cadb927072_3 = local_t2p_l182_cadb927072_3._value if not local_t2p_l182_cadb927072_3._state else local_t2p_l182_cadb927072_3.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_15_48acd1528b, unit_51fda80c043a, unit_f182af95c2a4
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_15_48acd1528b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_3 as unit_f182af95c2a4
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_15_48acd1528b = True
    try:
        value_5 = local_t2p_l182_cadb927072_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l179_3f91bb9e57_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l180_1b5db7117d_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l181_d33c509333_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l182_cadb927072_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_f182af95c2a4.fn_vendor_cosmokit_src_types_ts_t2p_fn_1514_4e15a057d6(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_2265_15dddfa97b = False
def fn_vendor_cosmokit_src_types_ts_t2p_fn_2265_15dddfa97b(state, local_t2p_l229_5aaa784563_0, local_t2p_l230_8e22a7c75d_1, local_t2p_l231_a364d5672e_2, local_t2p_l232_30d45adcf1_3, local_t2p_l233_e0ea624ee3_4, local_t2p_l234_99f8724dff_5, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_fn_2265_15dddfa97b"
    if not _by_value:
        local_t2p_l229_5aaa784563_0 = local_t2p_l229_5aaa784563_0._value if not local_t2p_l229_5aaa784563_0._state else local_t2p_l229_5aaa784563_0.get()
        local_t2p_l234_99f8724dff_5 = local_t2p_l234_99f8724dff_5._value if not local_t2p_l234_99f8724dff_5._state else local_t2p_l234_99f8724dff_5.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_2265_15dddfa97b, unit_51fda80c043a, unit_609d2319c44d, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_2265_15dddfa97b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_7 as unit_609d2319c44d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_2265_15dddfa97b = True
    try:
        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, "Buffer", True, True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = "undefined"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_9, value_11, True)
        value_13 = not (value_12)
        value_14 = value_13
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15, True)
        if value_16:
            value_17 = local_t2p_l229_5aaa784563_0
            value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17, True)
            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_20 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Buffer", True, True)
            local_t2p_l235_26c22d455c_20 = value_20
            value_22 = local_t2p_l235_26c22d455c_20
            value_23 = "from"
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
            value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_22, value_24, True)
            local_t2p_l236_fe30b3e5b5_25 = value_25
            value_27 = local_t2p_l235_26c22d455c_20
            value_28 = local_t2p_l236_fe30b3e5b5_25
            value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_27, value_28, True)
            local_t2p_l237_c486ecb3d7_29 = value_29
            value_31 = local_t2p_l237_c486ecb3d7_29
            value_32 = local_t2p_l235_26c22d455c_20
            value_33 = local_t2p_l236_fe30b3e5b5_25
            value_34 = local_t2p_l234_99f8724dff_5
            value_35 = _Cell(value_34)
            value_36 = "base64"
            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
            value_38 = _Cell(value_37)
            value_39 = _Vector([value_35, value_38], 2)
            local_t2p_l238_82cc8a8f4f_39 = _Cell(value_39)
            value_41 = local_t2p_l238_82cc8a8f4f_39
            value_42 = value_41
            value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_31, value_32, value_33, value_42, True)
            value_44 = value_43
            value_45 = _Cell(value_44)
            value_46 = _Vector([value_45], 1)
            local_t2p_l239_4a1fc9c484_46 = _Cell(value_46)
            value_48 = local_t2p_l239_4a1fc9c484_46
            value_49 = value_48
            value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_18, value_19, value_49, "fromSource", True, True)
            return value_50
        else:
            pass
        value_51 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Uint8Array", True, True)
        local_t2p_l240_b2de68daa3_51 = value_51
        value_53 = local_t2p_l240_b2de68daa3_51
        value_54 = "from"
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
        value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_53, value_55, True)
        local_t2p_l241_ea025e53d8_56 = value_56
        value_58 = local_t2p_l240_b2de68daa3_51
        value_59 = local_t2p_l241_ea025e53d8_56
        value_60 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_58, value_59, True)
        local_t2p_l242_b6edf2537f_60 = value_60
        value_62 = local_t2p_l242_b6edf2537f_60
        value_63 = local_t2p_l240_b2de68daa3_51
        value_64 = local_t2p_l241_ea025e53d8_56
        value_65 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "atob", True, True)
        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_67 = local_t2p_l234_99f8724dff_5
        value_68 = _Cell(value_67)
        value_69 = _Vector([value_68], 1)
        local_t2p_l243_ca8ea9adc4_69 = _Cell(value_69)
        value_71 = local_t2p_l243_ca8ea9adc4_69
        value_72 = value_71
        value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_65, value_66, value_72, "atob", True, True)
        value_74 = _Cell(value_73)
        def value_75():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_609d2319c44d.fn_vendor_cosmokit_src_types_ts_t2p_call_24_b23099e680(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_75()
            return _Function(unit_609d2319c44d.fn_vendor_cosmokit_src_types_ts_t2p_call_24_b23099e680, invoke, clone, state._function_code(unit_609d2319c44d.fn_vendor_cosmokit_src_types_ts_t2p_call_24_b23099e680), (state, ))
        value_76 = value_75()
        value_77 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_76, True)
        value_78 = _Cell(value_77)
        value_79 = _Vector([value_74, value_78], 2)
        local_t2p_l244_a1c0e986e2_79 = _Cell(value_79)
        value_81 = local_t2p_l244_a1c0e986e2_79
        value_82 = value_81
        value_83 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_62, value_63, value_64, value_82, True)
        value_84 = value_83
        return value_84
        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_85
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_call_62_89cf763076 = False
def fn_vendor_cosmokit_src_types_ts_t2p_call_62_89cf763076(state, local_t2p_l411_d1da75cbbd_0, local_t2p_l412_d6f2a82f83_1, local_t2p_l413_db0194291d_2, local_t2p_l414_2e85eb511f_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_call_62_89cf763076"
    if not _by_value:
        local_t2p_l411_d1da75cbbd_0 = local_t2p_l411_d1da75cbbd_0._value if not local_t2p_l411_d1da75cbbd_0._state else local_t2p_l411_d1da75cbbd_0.get()
        local_t2p_l412_d6f2a82f83_1 = local_t2p_l412_d6f2a82f83_1._value if not local_t2p_l412_d6f2a82f83_1._state else local_t2p_l412_d6f2a82f83_1.get()
        local_t2p_l414_2e85eb511f_3 = local_t2p_l414_2e85eb511f_3._value if not local_t2p_l414_2e85eb511f_3._state else local_t2p_l414_2e85eb511f_3.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_62_89cf763076, unit_51fda80c043a, unit_963808828b0a
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_62_89cf763076:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_1 as unit_963808828b0a
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_62_89cf763076 = True
    try:
        value_5 = local_t2p_l414_2e85eb511f_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l411_d1da75cbbd_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l412_d6f2a82f83_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l414_2e85eb511f_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l414_2e85eb511f_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_963808828b0a.fn_vendor_cosmokit_src_types_ts_t2p_fn_6288_491654c63b(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_call_64_230209142a = False
def fn_vendor_cosmokit_src_types_ts_t2p_call_64_230209142a(state, local_t2p_l437_889804e607_0, local_t2p_l438_aa2616c465_1, local_t2p_l439_3c123da189_2, local_t2p_l440_8d797c0d3a_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_call_64_230209142a"
    if not _by_value:
        local_t2p_l437_889804e607_0 = local_t2p_l437_889804e607_0._value if not local_t2p_l437_889804e607_0._state else local_t2p_l437_889804e607_0.get()
        local_t2p_l438_aa2616c465_1 = local_t2p_l438_aa2616c465_1._value if not local_t2p_l438_aa2616c465_1._state else local_t2p_l438_aa2616c465_1.get()
        local_t2p_l440_8d797c0d3a_3 = local_t2p_l440_8d797c0d3a_3._value if not local_t2p_l440_8d797c0d3a_3._state else local_t2p_l440_8d797c0d3a_3.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_64_230209142a, unit_51fda80c043a, unit_9ea9b0295fab
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_64_230209142a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_f as unit_9ea9b0295fab
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_64_230209142a = True
    try:
        value_5 = local_t2p_l440_8d797c0d3a_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l437_889804e607_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l438_aa2616c465_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l440_8d797c0d3a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l440_8d797c0d3a_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_9ea9b0295fab.fn_vendor_cosmokit_src_types_ts_t2p_fn_6440_6b19e2e3c9(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_module__8ae9ed9419 = False
def fn_vendor_cosmokit_src_types_ts_t2p_module__8ae9ed9419(state):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_module__8ae9ed9419"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_module__8ae9ed9419, unit_e7971e324c9e
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_module__8ae9ed9419:
        from harness._translated.units.vendor.cosmokit.src import types_ca1fd5993e as unit_e7971e324c9e
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_module__8ae9ed9419 = True
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_types_ts_t2p_module__99ef1c9c91
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cosmokit_src_types_ts_base64ToArr_1cf5f95298 = False
def fn_vendor_cosmokit_src_types_ts_base64ToArr_1cf5f95298(state):
    "Generated function: fn_vendor_cosmokit_src_types_ts_base64ToArr_1cf5f95298"
    global _linked_fn_vendor_cosmokit_src_types_ts_base64ToArr_1cf5f95298, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_types_ts_base64ToArr_1cf5f95298:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_types_ts_base64ToArr_1cf5f95298 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "base64ToArrayBuffer", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
