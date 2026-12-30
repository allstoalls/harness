# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_utils_ts_joinPrototype_b811287ddd = False
def fn_vendor_cordis_src_utils_ts_joinPrototype_b811287ddd(state, local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, local_t2p_l8_73d7c64049_2, local_t2p_l9_48b1474cb7_3, local_t2p_l10_bfb1783f2d_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_joinPrototype_b811287ddd"
    if not _by_value:
        local_t2p_l9_48b1474cb7_3 = local_t2p_l9_48b1474cb7_3._value if not local_t2p_l9_48b1474cb7_3._state else local_t2p_l9_48b1474cb7_3.get()
        local_t2p_l10_bfb1783f2d_4 = local_t2p_l10_bfb1783f2d_4._value if not local_t2p_l10_bfb1783f2d_4._state else local_t2p_l10_bfb1783f2d_4.get()
    global _linked_fn_vendor_cordis_src_utils_ts_joinPrototype_b811287ddd, unit_0173f15dd311, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_joinPrototype_b811287ddd:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_3 as unit_0173f15dd311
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
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_joinPrototype_b811287ddd = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
        local_t2p_l11_3de17e38ad_6 = value_6
        value_8 = local_t2p_l9_48b1474cb7_3
        value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "prototype", True)
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13, True)
        if value_14:
            value_15 = local_t2p_l10_bfb1783f2d_4
            raise _Return(value_15)
        else:
            pass
        value_16 = local_t2p_l11_3de17e38ad_6
        value_17 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l12_ce5cecb714_17 = value_17
        value_19 = local_t2p_l12_ce5cecb714_17
        value_20 = "create"
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_19, value_21, True)
        local_t2p_l13_7c5e0b83ce_22 = value_22
        value_24 = local_t2p_l12_ce5cecb714_17
        value_25 = local_t2p_l13_7c5e0b83ce_22
        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_24, value_25, True)
        local_t2p_l14_1e0578a88a_26 = value_26
        value_28 = local_t2p_l14_1e0578a88a_26
        value_29 = local_t2p_l12_ce5cecb714_17
        value_30 = local_t2p_l13_7c5e0b83ce_22
        def value_31():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_0173f15dd311.fn_vendor_cordis_src_utils_ts_t2p_call_vend_3fb6d88e85(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_31()
            return _Function(unit_0173f15dd311.fn_vendor_cordis_src_utils_ts_t2p_call_vend_3fb6d88e85, invoke, clone, state._function_code(unit_0173f15dd311.fn_vendor_cordis_src_utils_ts_t2p_call_vend_3fb6d88e85), (state, ))
        value_32 = value_31()
        value_33 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_utils_ts:3281", "joinPrototype", 2.0, "", True, True, value_32, True)
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_35 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l15_c11a0aeb31_35 = value_35
        value_37 = local_t2p_l15_c11a0aeb31_35
        value_38 = "getPrototypeOf"
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
        value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_37, value_39, True)
        local_t2p_l16_0ee134e0ea_40 = value_40
        value_42 = local_t2p_l15_c11a0aeb31_35
        value_43 = local_t2p_l16_0ee134e0ea_40
        value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_42, value_43, True)
        local_t2p_l17_abcbcd630c_44 = value_44
        value_46 = local_t2p_l17_abcbcd630c_44
        value_47 = local_t2p_l15_c11a0aeb31_35
        value_48 = local_t2p_l16_0ee134e0ea_40
        def value_49():
            nonlocal local_t2p_l10_bfb1783f2d_4, local_t2p_l9_48b1474cb7_3
            value_50 = local_t2p_l9_48b1474cb7_3
            value_51 = _Cell(value_50)
            value_52 = _Vector([value_51], 1)
            local_t2p_l18_8601e4b9fd_52 = _Cell(value_52)
            value_54 = local_t2p_l18_8601e4b9fd_52
            value_55 = value_54
            return value_55
        value_56 = value_49()
        value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_46, value_47, value_48, value_56, True)
        value_58 = value_57
        value_59 = _Cell(value_58)
        value_60 = local_t2p_l10_bfb1783f2d_4
        value_61 = _Cell(value_60)
        value_62 = _Vector([value_59, value_61], 2)
        local_t2p_l19_4c1a73dcb3_62 = _Cell(value_62)
        value_64 = local_t2p_l19_4c1a73dcb3_62
        value_65 = value_64
        value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_33, value_34, value_65, "joinPrototype", True, True)
        value_67 = _Cell(value_66)
        value_68 = _Vector([value_67], 1)
        local_t2p_l20_414de710bd_68 = _Cell(value_68)
        value_70 = local_t2p_l20_414de710bd_68
        value_71 = value_70
        value_72 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_28, value_29, value_30, value_71, True)
        value_73 = value_72
        value_74 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_73, True)
        value_75 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l21_5df930dc86_75 = value_75
        value_77 = local_t2p_l21_5df930dc86_75
        value_78 = "ownKeys"
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
        value_80 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_77, value_79, True)
        local_t2p_l22_ac72df1520_80 = value_80
        value_82 = local_t2p_l21_5df930dc86_75
        value_83 = local_t2p_l22_ac72df1520_80
        value_84 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_82, value_83, True)
        local_t2p_l23_70c7383ef8_84 = value_84
        value_86 = local_t2p_l23_70c7383ef8_84
        value_87 = local_t2p_l21_5df930dc86_75
        value_88 = local_t2p_l22_ac72df1520_80
        value_89 = local_t2p_l9_48b1474cb7_3
        value_90 = _Cell(value_89)
        value_91 = _Vector([value_90], 1)
        local_t2p_l24_80c640f929_91 = _Cell(value_91)
        value_93 = local_t2p_l24_80c640f929_91
        value_94 = value_93
        value_95 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_86, value_87, value_88, value_94, True)
        value_96 = value_95
        value_97 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_96, True)
        local_t2p_l25_e68f9c066f_97 = value_97
        value_99 = local_t2p_l25_e68f9c066f_97
        value_100 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_99, 0.0, True)
        local_t2p_l26_3953cfda15_100 = value_100
        value_102 = None
        try:
            try:
                while True:
                    value_104 = local_t2p_l26_3953cfda15_100
                    value_105 = value_104 >= 0.0
                    value_106 = value_105
                    if not value_106:
                        break
                    try:
                        def value_107():
                            nonlocal local_t2p_l10_bfb1783f2d_4, local_t2p_l26_3953cfda15_100, local_t2p_l9_48b1474cb7_3
                            value_108 = local_t2p_l25_e68f9c066f_97
                            value_109 = local_t2p_l26_3953cfda15_100
                            value_110 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_108, value_109, True)
                            local_t2p_l27_bbe1d21ecf_110 = value_110
                            value_112 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                            local_t2p_l28_fa5f01525c_112 = value_112
                            value_114 = local_t2p_l28_fa5f01525c_112
                            value_115 = "defineProperty"
                            value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_115,))
                            value_117 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_114, value_116, True)
                            local_t2p_l29_4c5d1997b2_117 = value_117
                            value_119 = local_t2p_l28_fa5f01525c_112
                            value_120 = local_t2p_l29_4c5d1997b2_117
                            value_121 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_119, value_120, True)
                            local_t2p_l30_f4b3324412_121 = value_121
                            value_123 = local_t2p_l30_f4b3324412_121
                            value_124 = local_t2p_l28_fa5f01525c_112
                            value_125 = local_t2p_l29_4c5d1997b2_117
                            value_126 = local_t2p_l11_3de17e38ad_6
                            value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_126, True)
                            value_128 = _Cell(value_127)
                            value_129 = local_t2p_l27_bbe1d21ecf_110
                            value_130 = _Cell(value_129)
                            value_131 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                            local_t2p_l31_c45a39a612_131 = value_131
                            value_133 = local_t2p_l31_c45a39a612_131
                            value_134 = "getOwnPropertyDescriptor"
                            value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_134,))
                            value_136 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_133, value_135, True)
                            local_t2p_l32_adacdc6612_136 = value_136
                            value_138 = local_t2p_l31_c45a39a612_131
                            value_139 = local_t2p_l32_adacdc6612_136
                            value_140 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_138, value_139, True)
                            local_t2p_l33_2273933e52_140 = value_140
                            value_142 = local_t2p_l33_2273933e52_140
                            value_143 = local_t2p_l31_c45a39a612_131
                            value_144 = local_t2p_l32_adacdc6612_136
                            value_145 = local_t2p_l9_48b1474cb7_3
                            value_146 = _Cell(value_145)
                            value_147 = local_t2p_l27_bbe1d21ecf_110
                            value_148 = _Cell(value_147)
                            value_149 = _Vector([value_146, value_148], 2)
                            local_t2p_l34_ff37ecc8ca_149 = _Cell(value_149)
                            value_151 = local_t2p_l34_ff37ecc8ca_149
                            value_152 = value_151
                            value_153 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_142, value_143, value_144, value_152, True)
                            value_154 = value_153
                            value_155 = _Cell(value_154)
                            value_156 = _Vector([value_128, value_130, value_155], 3)
                            local_t2p_l35_b2aa569bbd_156 = _Cell(value_156)
                            value_158 = local_t2p_l35_b2aa569bbd_156
                            value_159 = value_158
                            value_160 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_123, value_124, value_125, value_159, True)
                            value_161 = value_160
                        value_107()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_162():
                            nonlocal local_t2p_l10_bfb1783f2d_4, local_t2p_l26_3953cfda15_100, local_t2p_l9_48b1474cb7_3
                            value_163 = local_t2p_l25_e68f9c066f_97
                            value_164 = local_t2p_l26_3953cfda15_100
                            value_165 = value_164 + 1.0
                            value_166 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_163, value_165, True)
                            local_t2p_l26_3953cfda15_100 = value_166
                        value_162()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_103:
                if value_103.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l36_817f2a98e4_166 = _Cell(value_103.value)
                    value_168 = None
                    try:
                        try:
                            def value_170():
                                nonlocal local_t2p_l10_bfb1783f2d_4, local_t2p_l26_3953cfda15_100, local_t2p_l9_48b1474cb7_3
                                value_171 = local_t2p_l25_e68f9c066f_97
                                value_172 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_171, True)
                            value_170()
                        except _Thrown as value_169:
                            if value_169.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l37_91a9f6584d_172 = _Cell(value_169.value)
                            else:
                                raise
                    except BaseException as value_169:
                        value_168 = value_169
                    if not isinstance(value_168, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_168):
                                pass
                        except BaseException as value_169:
                            value_168 = value_169
                    if value_168 is not None:
                        raise value_168
                    value_174 = local_t2p_l36_817f2a98e4_166._value if not local_t2p_l36_817f2a98e4_166._state else local_t2p_l36_817f2a98e4_166.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_174, True)
                else:
                    raise
        except BaseException as value_103:
            value_102 = value_103
        if not isinstance(value_102, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_102):
                    value_175 = local_t2p_l25_e68f9c066f_97
                    value_176 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_175, True)
            except BaseException as value_103:
                value_102 = value_103
        if value_102 is not None:
            raise value_102
        value_177 = local_t2p_l11_3de17e38ad_6
        value_178 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_177, True)
        raise _Return(value_178)
        value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_179)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_createTraceab_b8562b8bb3 = False
def fn_vendor_cordis_src_utils_ts_createTraceab_b8562b8bb3(state, local_t2p_l126_a538c967b7_0, local_t2p_l127_ca7e0756c7_1, local_t2p_l128_3a025aedb1_2, local_t2p_l129_56603719a4_3, local_t2p_l130_57da4bd172_4, local_t2p_l131_8161343142_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_createTraceab_b8562b8bb3"
    if not _by_value:
        local_t2p_l129_56603719a4_3 = local_t2p_l129_56603719a4_3._value if not local_t2p_l129_56603719a4_3._state else local_t2p_l129_56603719a4_3.get()
        local_t2p_l130_57da4bd172_4 = local_t2p_l130_57da4bd172_4._value if not local_t2p_l130_57da4bd172_4._state else local_t2p_l130_57da4bd172_4.get()
        local_t2p_l131_8161343142_5 = local_t2p_l131_8161343142_5._value if not local_t2p_l131_8161343142_5._state else local_t2p_l131_8161343142_5.get()
    global _linked_fn_vendor_cordis_src_utils_ts_createTraceab_b8562b8bb3, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5b13a77dc822, unit_5b26a7a07153, unit_6411b0b63bec, unit_73e301235121, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e747652a7159, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_createTraceab_b8562b8bb3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_c as unit_5b26a7a07153
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_f as unit_6411b0b63bec
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_d as unit_e747652a7159
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_createTraceab_b8562b8bb3 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "defSite", False, True)
        local_t2p_l132_5f21fb8a24_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "useSite", False, True)
        local_t2p_l133_93c8fd8dd5_9 = value_9
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "proxy", False, True)
        local_t2p_l134_a802cd0be7_11 = value_11
        value_13 = local_t2p_l132_5f21fb8a24_7
        value_14 = local_t2p_l129_56603719a4_3
        value_15 = state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a
        value_15 = value_15._value if not value_15._state else value_15.get()
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_15, "symbols", True)
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "shadow", True)
        value_18 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_14, value_17, True)
        local_t2p_l135_096085a258_18 = value_18
        value_20 = local_t2p_l135_096085a258_18
        value_21 = value_20.tag
        value_22 = value_21 == 0
        value_23 = value_22
        if not value_22:
            value_24 = local_t2p_l135_096085a258_18
            value_25 = value_24.tag
            value_26 = value_25 == 1
            value_23 = value_26
        if value_23:
            value_28 = local_t2p_l129_56603719a4_3
            value_27 = value_28
        else:
            value_29 = local_t2p_l135_096085a258_18
            value_27 = value_29
        value_30 = value_27
        value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_30, True)
        value_32 = local_t2p_l133_93c8fd8dd5_9
        value_33 = local_t2p_l129_56603719a4_3
        value_34 = state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a
        value_34 = value_34._value if not value_34._state else value_34.get()
        value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_34, "symbols", True)
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, "shadow", True)
        value_37 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_33, value_36, True)
        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_37, True)
        if value_38:
            value_40 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
            local_t2p_l136_ae846fa7aa_40 = value_40
            value_42 = local_t2p_l136_ae846fa7aa_40
            value_43 = "getPrototypeOf"
            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
            value_45 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_42, value_44, True)
            local_t2p_l137_81d478ef98_45 = value_45
            value_47 = local_t2p_l136_ae846fa7aa_40
            value_48 = local_t2p_l137_81d478ef98_45
            value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_47, value_48, True)
            local_t2p_l138_ca7e7b6362_49 = value_49
            value_51 = local_t2p_l138_ca7e7b6362_49
            value_52 = local_t2p_l136_ae846fa7aa_40
            value_53 = local_t2p_l137_81d478ef98_45
            value_54 = local_t2p_l129_56603719a4_3
            value_55 = _Cell(value_54)
            value_56 = _Vector([value_55], 1)
            local_t2p_l139_5521bc3a57_56 = _Cell(value_56)
            value_58 = local_t2p_l139_5521bc3a57_56
            value_59 = value_58
            value_60 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_51, value_52, value_53, value_59, True)
            value_61 = value_60
            value_39 = value_61
        else:
            value_62 = local_t2p_l129_56603719a4_3
            value_39 = value_62
        value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_39, True)
        value_64 = local_t2p_l134_a802cd0be7_11
        value_65 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Proxy", True, True)
        value_66 = local_t2p_l130_57da4bd172_4
        value_67 = _Cell(value_66)
        value_68 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l140_e536a2cffc_68 = value_68
        value_70 = local_t2p_l140_e536a2cffc_68
        value_71 = local_t2p_l129_56603719a4_3
        value_72 = _Cell(value_71)
        value_73 = local_t2p_l131_8161343142_5
        value_74 = _Cell(value_73)
        value_75 = local_t2p_l132_5f21fb8a24_7
        value_76 = _Cell(value_75)
        value_77 = local_t2p_l133_93c8fd8dd5_9
        value_78 = _Cell(value_77)
        def value_79(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return unit_6411b0b63bec.fn_vendor_cordis_src_utils_ts_t2p_call_6438_2afa3736a9(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_80 = capture0._value if not capture0._state else capture0.get()
                value_81 = _storage._copy_e18b50ad06c684(value_80, True)
                value_82 = _Cell(value_81)
                value_83 = capture1._value if not capture1._state else capture1.get()
                value_84 = _storage._copy_e18b50ad06c684(value_83, True)
                value_85 = _Cell(value_84)
                value_86 = capture2._value if not capture2._state else capture2.get()
                value_87 = _Cell(value_86)
                value_88 = capture3._value if not capture3._state else capture3.get()
                value_89 = _Cell(value_88)
                return value_79(value_82, value_85, value_87, value_89)
            return _Function(unit_6411b0b63bec.fn_vendor_cordis_src_utils_ts_t2p_call_6438_2afa3736a9, invoke, clone, state._function_code(unit_6411b0b63bec.fn_vendor_cordis_src_utils_ts_t2p_call_6438_2afa3736a9), (state, capture0, capture1, capture2, capture3,))
        value_90 = value_79(value_72, value_74, value_76, value_78)
        value_91 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "get", 3.0, "", False, True, value_90, True)
        value_92 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_70, "get", value_91, True)
        value_93 = local_t2p_l140_e536a2cffc_68
        value_94 = local_t2p_l129_56603719a4_3
        value_95 = _Cell(value_94)
        value_96 = local_t2p_l131_8161343142_5
        value_97 = _Cell(value_96)
        value_98 = local_t2p_l133_93c8fd8dd5_9
        value_99 = _Cell(value_98)
        def value_100(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_call_8053_5f1c43207c(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_101 = capture0._value if not capture0._state else capture0.get()
                value_102 = _storage._copy_e18b50ad06c684(value_101, True)
                value_103 = _Cell(value_102)
                value_104 = capture1._value if not capture1._state else capture1.get()
                value_105 = _storage._copy_e18b50ad06c684(value_104, True)
                value_106 = _Cell(value_105)
                value_107 = capture2._value if not capture2._state else capture2.get()
                value_108 = _Cell(value_107)
                return value_100(value_103, value_106, value_108)
            return _Function(unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_call_8053_5f1c43207c, invoke, clone, state._function_code(unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_call_8053_5f1c43207c), (state, capture0, capture1, capture2,))
        value_109 = value_100(value_95, value_97, value_99)
        value_110 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "set", 4.0, "", False, True, value_109, True)
        value_111 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_93, "set", value_110, True)
        value_112 = local_t2p_l140_e536a2cffc_68
        value_113 = local_t2p_l131_8161343142_5
        value_114 = _Cell(value_113)
        value_115 = local_t2p_l133_93c8fd8dd5_9
        value_116 = _Cell(value_115)
        value_117 = local_t2p_l134_a802cd0be7_11
        value_118 = _Cell(value_117)
        def value_119(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_8755_e153a35111(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_120 = capture0._value if not capture0._state else capture0.get()
                value_121 = _storage._copy_e18b50ad06c684(value_120, True)
                value_122 = _Cell(value_121)
                value_123 = capture1._value if not capture1._state else capture1.get()
                value_124 = _Cell(value_123)
                value_125 = capture2._value if not capture2._state else capture2.get()
                value_126 = _Cell(value_125)
                return value_119(value_122, value_124, value_126)
            return _Function(unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_8755_e153a35111, invoke, clone, state._function_code(unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_8755_e153a35111), (state, capture0, capture1, capture2,))
        value_127 = value_119(value_114, value_116, value_118)
        value_128 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "apply", 3.0, "", False, True, value_127, True)
        value_129 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_112, "apply", value_128, True)
        value_130 = local_t2p_l140_e536a2cffc_68
        value_131 = value_130
        value_132 = _Cell(value_131)
        value_133 = _Vector([value_67, value_132], 2)
        local_t2p_l141_870182163f_133 = _Cell(value_133)
        value_135 = local_t2p_l141_870182163f_133
        value_136 = value_135
        value_137 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_65, value_136, True)
        value_138 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_64, value_137, True)
        value_139 = local_t2p_l134_a802cd0be7_11
        value_140 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_139, True)
        return value_140
        value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_141
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_method_36_0c4fb22f44 = False
def fn_vendor_cordis_src_utils_ts_t2p_method_36_0c4fb22f44(state, local_t2p_l363_609a962c3d_0, local_t2p_l364_986e6144f4_1, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_method_36_0c4fb22f44"
    if not _by_value:
        local_t2p_l364_986e6144f4_1 = local_t2p_l364_986e6144f4_1._value if not local_t2p_l364_986e6144f4_1._state else local_t2p_l364_986e6144f4_1.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_method_36_0c4fb22f44, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_method_36_0c4fb22f44:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_utils_ts_t2p_method_36_0c4fb22f44 = True
    try:
        value_3 = local_t2p_l364_986e6144f4_1
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "map", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "size", True)
        return value_5
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_415__006d401246 = False
def fn_vendor_cordis_src_utils_ts_t2p_call_415__006d401246(state, local_t2p_l401_708029a851_0, local_t2p_l402_f15f260e94_1, local_t2p_l403_6b35d8057f_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_415__006d401246"
    if not _by_value:
        local_t2p_l401_708029a851_0 = local_t2p_l401_708029a851_0._value if not local_t2p_l401_708029a851_0._state else local_t2p_l401_708029a851_0.get()
        local_t2p_l402_f15f260e94_1 = local_t2p_l402_f15f260e94_1._value if not local_t2p_l402_f15f260e94_1._state else local_t2p_l402_f15f260e94_1.get()
        local_t2p_l403_6b35d8057f_2 = local_t2p_l403_6b35d8057f_2._value if not local_t2p_l403_6b35d8057f_2._state else local_t2p_l403_6b35d8057f_2.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_415__006d401246, unit_51fda80c043a, unit_e747652a7159
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_415__006d401246:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_d as unit_e747652a7159
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_415__006d401246 = True
    try:
        value_4 = local_t2p_l401_708029a851_0
        value_5 = local_t2p_l402_f15f260e94_1
        value_6 = local_t2p_l403_6b35d8057f_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_method_41_a452a6df78(state, value_4, value_5, value_7, True)
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_construct_2fee7b0bea = False
def fn_vendor_cordis_src_utils_ts_t2p_construct_2fee7b0bea(state, local_t2p_l458_738c2d6f83_0, local_t2p_l459_f025a8fe43_1, local_t2p_l460_9b507ad7c4_2, local_t2p_l461_2459c399db_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_construct_2fee7b0bea"
    if not _by_value:
        local_t2p_l458_738c2d6f83_0 = local_t2p_l458_738c2d6f83_0._value if not local_t2p_l458_738c2d6f83_0._state else local_t2p_l458_738c2d6f83_0.get()
        local_t2p_l459_f025a8fe43_1 = local_t2p_l459_f025a8fe43_1._value if not local_t2p_l459_f025a8fe43_1._state else local_t2p_l459_f025a8fe43_1.get()
        local_t2p_l461_2459c399db_3 = local_t2p_l461_2459c399db_3._value if not local_t2p_l461_2459c399db_3._state else local_t2p_l461_2459c399db_3.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_construct_2fee7b0bea, unit_b350aa6fa179
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_construct_2fee7b0bea:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_5 as unit_b350aa6fa179
        _linked_fn_vendor_cordis_src_utils_ts_t2p_construct_2fee7b0bea = True
    try:
        value_5 = local_t2p_l458_738c2d6f83_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l459_f025a8fe43_1
        value_8 = local_t2p_l461_2459c399db_3
        value_9 = _Cell(value_8)
        value_10 = unit_b350aa6fa179.fn_vendor_cordis_src_utils_ts_t2p_ctor_227__407d640e0d(state, value_6, value_7, value_9, True)
        return value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_d536abc193 = False
def fn_vendor_cordis_src_utils_ts_t2p_call_vend_d536abc193(state, local_t2p_l530_ba9203539e_0, local_t2p_l531_fc838e851f_1, local_t2p_l532_691e756ac2_2, local_t2p_l533_ecda6dd5e5_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_vend_d536abc193"
    if not _by_value:
        local_t2p_l530_ba9203539e_0 = local_t2p_l530_ba9203539e_0._value if not local_t2p_l530_ba9203539e_0._state else local_t2p_l530_ba9203539e_0.get()
        local_t2p_l531_fc838e851f_1 = local_t2p_l531_fc838e851f_1._value if not local_t2p_l531_fc838e851f_1._state else local_t2p_l531_fc838e851f_1.get()
        local_t2p_l533_ecda6dd5e5_3 = local_t2p_l533_ecda6dd5e5_3._value if not local_t2p_l533_ecda6dd5e5_3._state else local_t2p_l533_ecda6dd5e5_3.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_d536abc193, unit_309c3ac679f3, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_d536abc193:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_4 as unit_309c3ac679f3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_d536abc193 = True
    try:
        value_5 = local_t2p_l531_fc838e851f_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l533_ecda6dd5e5_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l530_ba9203539e_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l533_ecda6dd5e5_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l533_ecda6dd5e5_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l533_ecda6dd5e5_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_withProp_5118_ef74050f25(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_module_re_447c2f3cff = False
def fn_vendor_cordis_src_utils_ts_t2p_module_re_447c2f3cff(state):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_module_re_447c2f3cff"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_module_re_447c2f3cff, unit_5b13a77dc822
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_module_re_447c2f3cff:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        _linked_fn_vendor_cordis_src_utils_ts_t2p_module_re_447c2f3cff = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_3d7c31ec44 = False
def fn_vendor_cordis_src_utils_ts_t2p_export_ve_3d7c31ec44(state):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_export_ve_3d7c31ec44"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_3d7c31ec44, unit_73e301235121, unit_d0abf5c1cfe2
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_3d7c31ec44:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_9 as unit_d0abf5c1cfe2
        _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_3d7c31ec44 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d0abf5c1cfe2.fn_vendor_cordis_src_utils_ts_t2p_call_vend_e5feb6f5b8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_d0abf5c1cfe2.fn_vendor_cordis_src_utils_ts_t2p_call_vend_e5feb6f5b8, invoke, clone, state._function_code(unit_d0abf5c1cfe2.fn_vendor_cordis_src_utils_ts_t2p_call_vend_e5feb6f5b8), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_utils_ts:11094", "buildOuterStack", 0.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_c0b6982db5 = False
def fn_vendor_cordis_src_utils_ts_t2p_export_ve_c0b6982db5(state):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_export_ve_c0b6982db5"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_c0b6982db5, unit_5b26a7a07153, unit_73e301235121
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_c0b6982db5:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_c as unit_5b26a7a07153
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_c0b6982db5 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_vend_7452ad9f0c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_vend_7452ad9f0c, invoke, clone, state._function_code(unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_vend_7452ad9f0c), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_utils_ts:11505", "normalizeServiceName", 1.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value
