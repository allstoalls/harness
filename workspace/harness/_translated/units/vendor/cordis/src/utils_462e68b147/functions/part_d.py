# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_utils_ts_composeError__cdb0d5eba0 = False
def fn_vendor_cordis_src_utils_ts_composeError__cdb0d5eba0(state, local_t2p_l230_8e22a7c75d_0, local_t2p_l231_a364d5672e_1, local_t2p_l232_30d45adcf1_2, local_t2p_l233_e0ea624ee3_3, local_t2p_l234_99f8724dff_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_composeError__cdb0d5eba0"
    if not _by_value:
        local_t2p_l233_e0ea624ee3_3 = local_t2p_l233_e0ea624ee3_3._value if not local_t2p_l233_e0ea624ee3_3._state else local_t2p_l233_e0ea624ee3_3.get()
        local_t2p_l234_99f8724dff_4 = local_t2p_l234_99f8724dff_4._value if not local_t2p_l234_99f8724dff_4._state else local_t2p_l234_99f8724dff_4.get()
    global _linked_fn_vendor_cordis_src_utils_ts_composeError__cdb0d5eba0, unit_232313f05355, unit_51fda80c043a, unit_5b26a7a07153, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d0abf5c1cfe2, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_composeError__cdb0d5eba0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_c as unit_5b26a7a07153
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_9 as unit_d0abf5c1cfe2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_composeError__cdb0d5eba0 = True
    try:
        value_6 = local_t2p_l234_99f8724dff_4
        local_t2p_l235_26c22d455c_6 = value_6
        value_8 = local_t2p_l235_26c22d455c_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = _storage._equal_e18b50ad06c684(value_8, value_9)
        if value_10:
            def value_12():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_d0abf5c1cfe2.fn_vendor_cordis_src_utils_ts_t2p_call_vend_e5feb6f5b8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_12()
                return _Function(unit_d0abf5c1cfe2.fn_vendor_cordis_src_utils_ts_t2p_call_vend_e5feb6f5b8, invoke, clone, state._function_code(unit_d0abf5c1cfe2.fn_vendor_cordis_src_utils_ts_t2p_call_vend_e5feb6f5b8), (state, ))
            value_13 = value_12()
            value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_utils_ts:11094", "buildOuterStack", 0.0, "", True, True, value_13, True)
            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_16 = _Vector([], 0)
            local_t2p_l236_fe30b3e5b5_16 = _Cell(value_16)
            value_18 = local_t2p_l236_fe30b3e5b5_16
            value_19 = value_18
            value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_14, value_15, value_19, "buildOuterStack", True, True)
            value_11 = value_20
        else:
            value_21 = local_t2p_l235_26c22d455c_6
            value_11 = value_21
        value_22 = value_11
        local_t2p_l237_c486ecb3d7_22 = value_22
        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "info", False, True)
        local_t2p_l238_82cc8a8f4f_24 = value_24
        value_26 = local_t2p_l238_82cc8a8f4f_24
        value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l239_4a1fc9c484_27 = value_27
        value_29 = local_t2p_l239_4a1fc9c484_27
        value_30 = 1.0
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_29, "offset", value_31, True)
        value_33 = local_t2p_l239_4a1fc9c484_27
        value_34 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
        value_35 = _Vector([], 0)
        local_t2p_l240_b2de68daa3_35 = _Cell(value_35)
        value_37 = local_t2p_l240_b2de68daa3_35
        value_38 = value_37
        value_39 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_34, value_38, True)
        value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_33, "error", value_39, True)
        value_41 = local_t2p_l239_4a1fc9c484_27
        value_42 = value_41
        value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_42, True)
        value_44 = None
        try:
            try:
                value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
                local_t2p_l241_ea025e53d8_46 = value_46
                value_48 = local_t2p_l241_ea025e53d8_46
                value_49 = local_t2p_l233_e0ea624ee3_3
                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_51 = local_t2p_l238_82cc8a8f4f_24
                value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51, True)
                value_53 = _Cell(value_52)
                value_54 = _Vector([value_53], 1)
                local_t2p_l242_b6edf2537f_54 = _Cell(value_54)
                value_56 = local_t2p_l242_b6edf2537f_54
                value_57 = value_56
                value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_49, value_50, value_57, "callback", True, True)
                value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_48, value_58, True)
                def value_60():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_vend_a4ca9fa58d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_60()
                    return _Function(unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_vend_a4ca9fa58d, invoke, clone, state._function_code(unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_vend_a4ca9fa58d), (state, ))
                value_61 = value_60()
                value_62 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_utils_ts:3682", "isObject", 1.0, "", True, True, value_61, True)
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                def value_64():
                    nonlocal local_t2p_l233_e0ea624ee3_3, local_t2p_l234_99f8724dff_4
                    value_65 = local_t2p_l241_ea025e53d8_46
                    value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_65, True)
                    value_67 = _Cell(value_66)
                    value_68 = _Vector([value_67], 1)
                    local_t2p_l243_ca8ea9adc4_68 = _Cell(value_68)
                    value_70 = local_t2p_l243_ca8ea9adc4_68
                    value_71 = value_70
                    return value_71
                value_72 = value_64()
                value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_62, value_63, value_72, "isObject", True, True)
                local_t2p_l244_a1c0e986e2_73 = value_73
                value_75 = local_t2p_l244_a1c0e986e2_73
                value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_75, True)
                if value_76:
                    value_78 = local_t2p_l241_ea025e53d8_46
                    value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_78, True)
                    value_80 = "then"
                    value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_80,))
                    value_82 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_79, value_81, True)
                    value_83 = value_82
                    value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_83,))
                    value_77 = value_84
                else:
                    value_85 = local_t2p_l244_a1c0e986e2_73
                    value_77 = value_85
                value_86 = value_77
                value_87 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_86, True)
                if value_87:
                    def value_88():
                        nonlocal local_t2p_l233_e0ea624ee3_3, local_t2p_l234_99f8724dff_4
                        value_89 = local_t2p_l241_ea025e53d8_46
                        value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_89, True)
                        local_t2p_l245_2dbae27358_90 = value_90
                        value_92 = local_t2p_l245_2dbae27358_90
                        value_93 = "then"
                        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
                        value_95 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_92, value_94, True)
                        local_t2p_l246_0cb76d6b74_95 = value_95
                        value_97 = local_t2p_l245_2dbae27358_90
                        value_98 = local_t2p_l246_0cb76d6b74_95
                        value_99 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_97, value_98, True)
                        local_t2p_l247_8ba40fafca_99 = value_99
                        value_101 = local_t2p_l247_8ba40fafca_99
                        value_102 = local_t2p_l245_2dbae27358_90
                        value_103 = local_t2p_l246_0cb76d6b74_95
                        value_104 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
                        value_105 = _Cell(value_104)
                        value_106 = local_t2p_l237_c486ecb3d7_22
                        value_107 = _Cell(value_106)
                        value_108 = local_t2p_l238_82cc8a8f4f_24
                        value_109 = _Cell(value_108)
                        def value_110(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return fn_vendor_cordis_src_utils_ts_t2p_call_1083_aa2ad1e896(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_111 = capture0._value if not capture0._state else capture0.get()
                                value_112 = _storage._copy_e18b50ad06c684(value_111, True)
                                value_113 = _Cell(value_112)
                                value_114 = capture1._value if not capture1._state else capture1.get()
                                value_115 = _Cell(value_114)
                                return value_110(value_113, value_115)
                            return _Function(fn_vendor_cordis_src_utils_ts_t2p_call_1083_aa2ad1e896, invoke, clone, state._function_code(fn_vendor_cordis_src_utils_ts_t2p_call_1083_aa2ad1e896), (state, capture0, capture1,))
                        value_116 = value_110(value_107, value_109)
                        value_117 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_116, True)
                        value_118 = _Cell(value_117)
                        value_119 = _Vector([value_105, value_118], 2)
                        local_t2p_l248_babe08786a_119 = _Cell(value_119)
                        value_121 = local_t2p_l248_babe08786a_119
                        value_122 = value_121
                        value_123 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_101, value_102, value_103, value_122, True)
                        value_124 = value_123
                        return value_124
                    value_125 = value_88()
                    raise _Return(value_125)
                else:
                    value_126 = local_t2p_l241_ea025e53d8_46
                    value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_126, True)
                    raise _Return(value_127)
            except _Thrown as value_45:
                if value_45.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l249_fdaedc4341_127 = _Cell(value_45.value)
                    def value_129():
                        def invoke(argument0, argument1, argument2, argument3):
                            return fn_vendor_cordis_src_utils_ts_t2p_call_vend_94c76dc568(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_129()
                        return _Function(fn_vendor_cordis_src_utils_ts_t2p_call_vend_94c76dc568, invoke, clone, state._function_code(fn_vendor_cordis_src_utils_ts_t2p_call_vend_94c76dc568), (state, ))
                    value_130 = value_129()
                    value_131 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_utils_ts:9660", "handleError", 3.0, "", True, True, value_130, True)
                    value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_133 = local_t2p_l238_82cc8a8f4f_24
                    value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_133, True)
                    value_135 = _Cell(value_134)
                    value_136 = local_t2p_l249_fdaedc4341_127._value if not local_t2p_l249_fdaedc4341_127._state else local_t2p_l249_fdaedc4341_127.get()
                    value_137 = _Cell(value_136)
                    value_138 = local_t2p_l237_c486ecb3d7_22
                    value_139 = _Cell(value_138)
                    value_140 = _Vector([value_135, value_137, value_139], 3)
                    local_t2p_l250_56655f14ae_140 = _Cell(value_140)
                    value_142 = local_t2p_l250_56655f14ae_140
                    value_143 = value_142
                    value_144 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_131, value_132, value_143, "handleError", True, True)
                else:
                    raise
        except BaseException as value_45:
            value_44 = value_45
        if not isinstance(value_44, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_44):
                    pass
            except BaseException as value_45:
                value_44 = value_45
        if value_44 is not None:
            raise value_44
        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_145)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_method_41_a452a6df78 = False
def fn_vendor_cordis_src_utils_ts_t2p_method_41_a452a6df78(state, local_t2p_l385_56d5c46ce1_0, local_t2p_l386_24bcf44e94_1, local_t2p_l387_4172b1a838_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_method_41_a452a6df78"
    if not _by_value:
        local_t2p_l385_56d5c46ce1_0 = local_t2p_l385_56d5c46ce1_0._value if not local_t2p_l385_56d5c46ce1_0._state else local_t2p_l385_56d5c46ce1_0.get()
        local_t2p_l386_24bcf44e94_1 = local_t2p_l386_24bcf44e94_1._value if not local_t2p_l386_24bcf44e94_1._state else local_t2p_l386_24bcf44e94_1.get()
        local_t2p_l387_4172b1a838_2 = local_t2p_l387_4172b1a838_2._value if not local_t2p_l387_4172b1a838_2._state else local_t2p_l387_4172b1a838_2.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_method_41_a452a6df78, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_649f50c0bf97, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_method_41_a452a6df78:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_2 as unit_649f50c0bf97
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_t2p_method_41_a452a6df78 = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "sn", False, True)
        local_t2p_l388_6f31287587_4 = value_4
        value_6 = local_t2p_l388_6f31287587_4
        value_7 = local_t2p_l386_24bcf44e94_1
        local_t2p_l389_3da7494dc8_7 = value_7
        value_9 = "sn"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        local_t2p_l390_a7b6cdc305_10 = value_10
        value_12 = local_t2p_l389_3da7494dc8_7
        value_13 = local_t2p_l390_a7b6cdc305_10
        value_14 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_12, value_13, True)
        value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_14, True)
        local_t2p_l391_0a6d4143c5_15 = value_15
        value_17 = local_t2p_l391_0a6d4143c5_15
        value_18 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_17, 1.0, True)
        local_t2p_l392_0156687b58_18 = value_18
        value_20 = local_t2p_l389_3da7494dc8_7
        value_21 = local_t2p_l390_a7b6cdc305_10
        value_22 = local_t2p_l392_0156687b58_18
        value_23 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_20, value_21, value_22, True, True)
        value_24 = local_t2p_l392_0156687b58_18
        value_25 = value_24
        value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_6, value_25, True)
        value_27 = local_t2p_l386_24bcf44e94_1
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, "map", True)
        local_t2p_l393_684f42a4bb_28 = value_28
        value_30 = local_t2p_l393_684f42a4bb_28
        value_31 = "set"
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
        value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_30, value_32, True)
        local_t2p_l394_ee865972b1_33 = value_33
        value_35 = local_t2p_l393_684f42a4bb_28
        value_36 = local_t2p_l394_ee865972b1_33
        value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_35, value_36, True)
        local_t2p_l395_a63f6b0a08_37 = value_37
        value_39 = local_t2p_l395_a63f6b0a08_37
        value_40 = local_t2p_l393_684f42a4bb_28
        value_41 = local_t2p_l394_ee865972b1_33
        value_42 = local_t2p_l388_6f31287587_4
        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42, True)
        value_44 = _Cell(value_43)
        value_45 = local_t2p_l387_4172b1a838_2
        value_46 = _Cell(value_45)
        value_47 = _Vector([value_44, value_46], 2)
        local_t2p_l396_9ca710b6bd_47 = _Cell(value_47)
        value_49 = local_t2p_l396_9ca710b6bd_47
        value_50 = value_49
        value_51 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_39, value_40, value_41, value_50, True)
        value_52 = value_51
        value_53 = local_t2p_l386_24bcf44e94_1
        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_53, "weak", True)
        local_t2p_l397_42544d1d8d_54 = value_54
        value_56 = local_t2p_l397_42544d1d8d_54
        value_57 = "set"
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
        value_59 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_56, value_58, True)
        local_t2p_l398_6356d2a8f4_59 = value_59
        value_61 = local_t2p_l397_42544d1d8d_54
        value_62 = local_t2p_l398_6356d2a8f4_59
        value_63 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_61, value_62, True)
        local_t2p_l399_3667e9a70a_63 = value_63
        value_65 = local_t2p_l399_3667e9a70a_63
        value_66 = local_t2p_l397_42544d1d8d_54
        value_67 = local_t2p_l398_6356d2a8f4_59
        value_68 = local_t2p_l387_4172b1a838_2
        value_69 = _Cell(value_68)
        value_70 = local_t2p_l388_6f31287587_4
        value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_70, True)
        value_72 = _Cell(value_71)
        value_73 = _Vector([value_69, value_72], 2)
        local_t2p_l400_502dc902b0_73 = _Cell(value_73)
        value_75 = local_t2p_l400_502dc902b0_73
        value_76 = value_75
        value_77 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_65, value_66, value_67, value_76, True)
        value_78 = value_77
        value_79 = local_t2p_l385_56d5c46ce1_0
        value_80 = _Cell(value_79)
        value_81 = local_t2p_l386_24bcf44e94_1
        value_82 = _Cell(value_81)
        value_83 = local_t2p_l388_6f31287587_4
        value_84 = _Cell(value_83)
        def value_85(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_649f50c0bf97.fn_vendor_cordis_src_utils_ts_t2p_call_525__4d8646cc1c(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_86 = capture0._value if not capture0._state else capture0.get()
                value_87 = _Cell(value_86)
                value_88 = capture1._value if not capture1._state else capture1.get()
                value_89 = _storage._copy_e18b50ad06c684(value_88, True)
                value_90 = _Cell(value_89)
                value_91 = capture2._value if not capture2._state else capture2.get()
                value_92 = _Cell(value_91)
                return value_85(value_87, value_90, value_92)
            return _Function(unit_649f50c0bf97.fn_vendor_cordis_src_utils_ts_t2p_call_525__4d8646cc1c, invoke, clone, state._function_code(unit_649f50c0bf97.fn_vendor_cordis_src_utils_ts_t2p_call_525__4d8646cc1c), (state, capture0, capture1, capture2,))
        value_93 = value_85(value_80, value_82, value_84)
        value_94 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_93, True)
        return value_94
        value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_95
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_generator_0f39569866 = False
def fn_vendor_cordis_src_utils_ts_t2p_generator_0f39569866(state, local_t2p_l464_06b95a23fa_0, local_t2p_l465_674f3ec0aa_1, local_t2p_l466_b2a921a891_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_generator_0f39569866"
    if not _by_value:
        local_t2p_l464_06b95a23fa_0 = local_t2p_l464_06b95a23fa_0._value if not local_t2p_l464_06b95a23fa_0._state else local_t2p_l464_06b95a23fa_0.get()
        local_t2p_l465_674f3ec0aa_1 = local_t2p_l465_674f3ec0aa_1._value if not local_t2p_l465_674f3ec0aa_1._state else local_t2p_l465_674f3ec0aa_1.get()
        local_t2p_l466_b2a921a891_2 = local_t2p_l466_b2a921a891_2._value if not local_t2p_l466_b2a921a891_2._state else local_t2p_l466_b2a921a891_2.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_generator_0f39569866, unit_649f50c0bf97, unit_9c1b629d12e9
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_generator_0f39569866:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_2 as unit_649f50c0bf97
        from pcc_js.runtime.units.runtime_source import generator_efec86af95 as unit_9c1b629d12e9
        _linked_fn_vendor_cordis_src_utils_ts_t2p_generator_0f39569866 = True
    try:
        value_4 = local_t2p_l464_06b95a23fa_0
        value_5 = local_t2p_l465_674f3ec0aa_1
        value_6 = local_t2p_l466_b2a921a891_2
        def value_7():
            def invoke(argument0):
                return unit_649f50c0bf97.fn_vendor_cordis_src_utils_ts_t2p_generator_d6daaa1be5(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_649f50c0bf97.fn_vendor_cordis_src_utils_ts_t2p_generator_d6daaa1be5, invoke, clone, state._function_code(unit_649f50c0bf97.fn_vendor_cordis_src_utils_ts_t2p_generator_d6daaa1be5), (state, ))
        value_8 = value_7()
        value_9 = unit_9c1b629d12e9.fn_t2p_rt_generator_ts_jsGeneratorCreate_65_9839b7a450(state, value_4, value_5, value_6, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_bb7b437820 = False
def fn_vendor_cordis_src_utils_ts_t2p_call_vend_bb7b437820(state, local_t2p_l568_4d938ee070_0, local_t2p_l569_e4066fede4_1, local_t2p_l570_031a6232cd_2, local_t2p_l571_1d9b267f7c_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_vend_bb7b437820"
    if not _by_value:
        local_t2p_l568_4d938ee070_0 = local_t2p_l568_4d938ee070_0._value if not local_t2p_l568_4d938ee070_0._state else local_t2p_l568_4d938ee070_0.get()
        local_t2p_l569_e4066fede4_1 = local_t2p_l569_e4066fede4_1._value if not local_t2p_l569_e4066fede4_1._state else local_t2p_l569_e4066fede4_1.get()
        local_t2p_l571_1d9b267f7c_3 = local_t2p_l571_1d9b267f7c_3._value if not local_t2p_l571_1d9b267f7c_3._state else local_t2p_l571_1d9b267f7c_3.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_bb7b437820, unit_0173f15dd311, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_bb7b437820:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_3 as unit_0173f15dd311
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_bb7b437820 = True
    try:
        value_5 = local_t2p_l569_e4066fede4_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l571_1d9b267f7c_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l568_4d938ee070_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l571_1d9b267f7c_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l571_1d9b267f7c_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l571_1d9b267f7c_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l571_1d9b267f7c_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_0173f15dd311.fn_vendor_cordis_src_utils_ts_createShadowM_85934050e6(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_8053_5f1c43207c = False
def fn_vendor_cordis_src_utils_ts_t2p_call_8053_5f1c43207c(state, local_t2p_l653_07b27e793e_0, local_t2p_l654_678a640f03_1, local_t2p_l655_353af15445_2, local_t2p_l656_cd98ff9fb5_3, local_t2p_l657_7d4f4a1a81_4, local_t2p_l658_63d3135f75_5, local_t2p_l659_baca5b472a_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_8053_5f1c43207c"
    if not _by_value:
        local_t2p_l653_07b27e793e_0 = local_t2p_l653_07b27e793e_0._value if not local_t2p_l653_07b27e793e_0._state else local_t2p_l653_07b27e793e_0.get()
        local_t2p_l654_678a640f03_1 = local_t2p_l654_678a640f03_1._value if not local_t2p_l654_678a640f03_1._state else local_t2p_l654_678a640f03_1.get()
        local_t2p_l655_353af15445_2 = local_t2p_l655_353af15445_2._value if not local_t2p_l655_353af15445_2._state else local_t2p_l655_353af15445_2.get()
        local_t2p_l656_cd98ff9fb5_3 = local_t2p_l656_cd98ff9fb5_3._value if not local_t2p_l656_cd98ff9fb5_3._state else local_t2p_l656_cd98ff9fb5_3.get()
        local_t2p_l657_7d4f4a1a81_4 = local_t2p_l657_7d4f4a1a81_4._value if not local_t2p_l657_7d4f4a1a81_4._state else local_t2p_l657_7d4f4a1a81_4.get()
        local_t2p_l659_baca5b472a_6 = local_t2p_l659_baca5b472a_6._value if not local_t2p_l659_baca5b472a_6._state else local_t2p_l659_baca5b472a_6.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_8053_5f1c43207c, unit_51fda80c043a, unit_c3c968ffd7f3
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_8053_5f1c43207c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_1 as unit_c3c968ffd7f3
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_8053_5f1c43207c = True
    try:
        value_8 = local_t2p_l653_07b27e793e_0
        value_9 = local_t2p_l654_678a640f03_1
        value_10 = local_t2p_l655_353af15445_2
        value_11 = local_t2p_l659_baca5b472a_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l656_cd98ff9fb5_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l657_7d4f4a1a81_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l659_baca5b472a_6
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = local_t2p_l659_baca5b472a_6
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 1.0, True)
        value_21 = local_t2p_l659_baca5b472a_6
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 2.0, True)
        value_23 = local_t2p_l659_baca5b472a_6
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, 3.0, True)
        value_25 = unit_c3c968ffd7f3.fn_vendor_cordis_src_utils_ts_t2p_fn_8053___4d87bfa3de(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_24, True)
        return value_25
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_94c76dc568 = False
def fn_vendor_cordis_src_utils_ts_t2p_call_vend_94c76dc568(state, local_t2p_l706_09657225a7_0, local_t2p_l707_808941561b_1, local_t2p_l708_5e30f2c0b4_2, local_t2p_l709_b1faa52625_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_vend_94c76dc568"
    if not _by_value:
        local_t2p_l706_09657225a7_0 = local_t2p_l706_09657225a7_0._value if not local_t2p_l706_09657225a7_0._state else local_t2p_l706_09657225a7_0.get()
        local_t2p_l707_808941561b_1 = local_t2p_l707_808941561b_1._value if not local_t2p_l707_808941561b_1._state else local_t2p_l707_808941561b_1.get()
        local_t2p_l709_b1faa52625_3 = local_t2p_l709_b1faa52625_3._value if not local_t2p_l709_b1faa52625_3._state else local_t2p_l709_b1faa52625_3.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_94c76dc568, unit_51fda80c043a, unit_8280125bd534
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_94c76dc568:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_0 as unit_8280125bd534
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_94c76dc568 = True
    try:
        value_5 = local_t2p_l707_808941561b_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l709_b1faa52625_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l706_09657225a7_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l709_b1faa52625_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l709_b1faa52625_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l709_b1faa52625_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_8280125bd534.fn_vendor_cordis_src_utils_ts_handleError_9_87322016e1(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_1083_aa2ad1e896 = False
def fn_vendor_cordis_src_utils_ts_t2p_call_1083_aa2ad1e896(state, local_t2p_l717_52e2ccf3b4_0, local_t2p_l718_7619bdef54_1, local_t2p_l719_923b901014_2, local_t2p_l720_5eb1284116_3, local_t2p_l721_7cc20d5e03_4, local_t2p_l722_eadf510c11_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_1083_aa2ad1e896"
    if not _by_value:
        local_t2p_l717_52e2ccf3b4_0 = local_t2p_l717_52e2ccf3b4_0._value if not local_t2p_l717_52e2ccf3b4_0._state else local_t2p_l717_52e2ccf3b4_0.get()
        local_t2p_l718_7619bdef54_1 = local_t2p_l718_7619bdef54_1._value if not local_t2p_l718_7619bdef54_1._state else local_t2p_l718_7619bdef54_1.get()
        local_t2p_l719_923b901014_2 = local_t2p_l719_923b901014_2._value if not local_t2p_l719_923b901014_2._state else local_t2p_l719_923b901014_2.get()
        local_t2p_l720_5eb1284116_3 = local_t2p_l720_5eb1284116_3._value if not local_t2p_l720_5eb1284116_3._state else local_t2p_l720_5eb1284116_3.get()
        local_t2p_l722_eadf510c11_5 = local_t2p_l722_eadf510c11_5._value if not local_t2p_l722_eadf510c11_5._state else local_t2p_l722_eadf510c11_5.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_1083_aa2ad1e896, unit_51fda80c043a, unit_8280125bd534
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_1083_aa2ad1e896:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_0 as unit_8280125bd534
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_1083_aa2ad1e896 = True
    try:
        value_7 = local_t2p_l717_52e2ccf3b4_0
        value_8 = local_t2p_l718_7619bdef54_1
        value_9 = local_t2p_l722_eadf510c11_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l719_923b901014_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l720_5eb1284116_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l722_eadf510c11_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_8280125bd534.fn_vendor_cordis_src_utils_ts_t2p_fn_10830__8b55d7a723(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_0f5a8bd1c1 = False
def fn_vendor_cordis_src_utils_ts_t2p_export_ve_0f5a8bd1c1(state):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_export_ve_0f5a8bd1c1"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_0f5a8bd1c1, unit_5b13a77dc822
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_0f5a8bd1c1:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_0f5a8bd1c1 = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_utils_ts_DisposableLis_39fe568ea7
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_218b235a0b = False
def fn_vendor_cordis_src_utils_ts_t2p_export_ve_218b235a0b(state):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_export_ve_218b235a0b"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_218b235a0b, unit_73e301235121, unit_f286ad9b615e
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_218b235a0b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_8 as unit_f286ad9b615e
        _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_218b235a0b = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_f286ad9b615e.fn_vendor_cordis_src_utils_ts_t2p_call_vend_68b18e5e31(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_f286ad9b615e.fn_vendor_cordis_src_utils_ts_t2p_call_vend_68b18e5e31, invoke, clone, state._function_code(unit_f286ad9b615e.fn_vendor_cordis_src_utils_ts_t2p_call_vend_68b18e5e31), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_utils_ts:2661", "isConstructor", 1.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_8014bc52c0 = False
def fn_vendor_cordis_src_utils_ts_t2p_export_ve_8014bc52c0(state):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_export_ve_8014bc52c0"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_8014bc52c0, unit_73e301235121, unit_ada3219970d7
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_8014bc52c0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_a as unit_ada3219970d7
        _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_8014bc52c0 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_ada3219970d7.fn_vendor_cordis_src_utils_ts_t2p_call_vend_e55b7813a0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_ada3219970d7.fn_vendor_cordis_src_utils_ts_t2p_call_vend_e55b7813a0, invoke, clone, state._function_code(unit_ada3219970d7.fn_vendor_cordis_src_utils_ts_t2p_call_vend_e55b7813a0), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_utils_ts:3888", "getPropertyDescriptor", 2.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_AsyncGenerato_8056fd8a88 = False
def fn_vendor_cordis_src_utils_ts_AsyncGenerato_8056fd8a88(state):
    "Generated function: fn_vendor_cordis_src_utils_ts_AsyncGenerato_8056fd8a88"
    global _linked_fn_vendor_cordis_src_utils_ts_AsyncGenerato_8056fd8a88, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_AsyncGenerato_8056fd8a88:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_AsyncGenerato_8056fd8a88 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "AsyncGeneratorFunction", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
