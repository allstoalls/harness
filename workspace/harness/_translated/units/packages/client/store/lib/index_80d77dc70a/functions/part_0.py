# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_store_lib_index_js_mapsE_14c2dfe797 = False
def fn_packages_client_store_lib_index_js_mapsE_14c2dfe797(state, local_t2p_l53_5fc9cb59f5_0, local_t2p_l54_0591951947_1, local_t2p_l55_88de113ff7_2, local_t2p_l56_3eec12e389_3, local_t2p_l57_b6d032597d_4, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_mapsE_14c2dfe797"
    if not _by_value:
        local_t2p_l56_3eec12e389_3 = local_t2p_l56_3eec12e389_3._value if not local_t2p_l56_3eec12e389_3._state else local_t2p_l56_3eec12e389_3.get()
        local_t2p_l57_b6d032597d_4 = local_t2p_l57_b6d032597d_4._value if not local_t2p_l57_b6d032597d_4._state else local_t2p_l57_b6d032597d_4.get()
    global _linked_fn_packages_client_store_lib_index_js_mapsE_14c2dfe797, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn_packages_client_store_lib_index_js_mapsE_14c2dfe797:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_packages_client_store_lib_index_js_mapsE_14c2dfe797 = True
    try:
        value_6 = local_t2p_l56_3eec12e389_3
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "size", True)
        value_8 = local_t2p_l57_b6d032597d_4
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "size", True)
        value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_7, value_9, True)
        value_11 = not (value_10)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13, True)
        if value_14:
            value_15 = False
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
            raise _Return(value_16)
        else:
            pass
        value_17 = local_t2p_l56_3eec12e389_3
        value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_17, True)
        local_t2p_l58_6c79e4146d_18 = value_18
        value_20 = local_t2p_l58_6c79e4146d_18
        value_21 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_20, 0.0, True)
        local_t2p_l59_1390630493_21 = value_21
        value_23 = None
        try:
            try:
                while True:
                    value_25 = local_t2p_l59_1390630493_21
                    value_26 = value_25 >= 0.0
                    value_27 = value_26
                    if not value_27:
                        break
                    try:
                        def value_28():
                            nonlocal local_t2p_l56_3eec12e389_3, local_t2p_l57_b6d032597d_4, local_t2p_l59_1390630493_21
                            value_29 = local_t2p_l58_6c79e4146d_18
                            value_30 = local_t2p_l59_1390630493_21
                            value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_29, value_30, True)
                            value_32 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_31, True)
                            local_t2p_l60_9f8a8b22eb_32 = value_32
                            local_t2p_l61_2f58a2b6a6_33 = _Cell(None, False)
                            value_35 = None
                            try:
                                try:
                                    value_37 = local_t2p_l60_9f8a8b22eb_32
                                    value_38 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_37, 0.0, True)
                                    local_t2p_l61_2f58a2b6a6_33._value = value_38
                                    local_t2p_l61_2f58a2b6a6_33._state = 0
                                except _Thrown as value_36:
                                    if value_36.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l62_b3013a9588_38 = _Cell(value_36.value)
                                        value_40 = None
                                        try:
                                            try:
                                                def value_42():
                                                    nonlocal local_t2p_l56_3eec12e389_3, local_t2p_l57_b6d032597d_4, local_t2p_l59_1390630493_21
                                                    value_43 = None
                                                    try:
                                                        try:
                                                            value_45 = local_t2p_l60_9f8a8b22eb_32
                                                            value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_45, True)
                                                        except _Thrown as value_44:
                                                            if value_44.type_key == "_exception_e18b50ad06c684":
                                                                local_t2p_l63_db453540ac_46 = _Cell(value_44.value)
                                                            else:
                                                                raise
                                                    except BaseException as value_44:
                                                        value_43 = value_44
                                                    if not isinstance(value_43, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_43):
                                                                pass
                                                        except BaseException as value_44:
                                                            value_43 = value_44
                                                    if value_43 is not None:
                                                        raise value_43
                                                value_42()
                                            except _Thrown as value_41:
                                                if value_41.type_key == "_exception_e18b50ad06c684":
                                                    local_t2p_l64_adcd6ff785_47 = _Cell(value_41.value)
                                                else:
                                                    raise
                                        except BaseException as value_41:
                                            value_40 = value_41
                                        if not isinstance(value_40, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_40):
                                                    pass
                                            except BaseException as value_41:
                                                value_40 = value_41
                                        if value_40 is not None:
                                            raise value_40
                                        value_49 = local_t2p_l62_b3013a9588_38._value if not local_t2p_l62_b3013a9588_38._state else local_t2p_l62_b3013a9588_38.get()
                                        raise _Thrown("_exception_e18b50ad06c684", value_49, True)
                                    else:
                                        raise
                            except BaseException as value_36:
                                value_35 = value_36
                            if not isinstance(value_35, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_35):
                                        pass
                                except BaseException as value_36:
                                    value_35 = value_36
                            if value_35 is not None:
                                raise value_35
                            value_50 = local_t2p_l61_2f58a2b6a6_33._value if not local_t2p_l61_2f58a2b6a6_33._state else local_t2p_l61_2f58a2b6a6_33.get()
                            value_51 = value_50
                            local_t2p_l65_f9c133897b_51 = value_51
                            local_t2p_l66_5e235f308e_52 = _Cell(None, False)
                            value_54 = None
                            try:
                                try:
                                    value_56 = local_t2p_l60_9f8a8b22eb_32
                                    value_57 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_56, 1.0, True)
                                    local_t2p_l66_5e235f308e_52._value = value_57
                                    local_t2p_l66_5e235f308e_52._state = 0
                                except _Thrown as value_55:
                                    if value_55.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l67_c324e1f797_57 = _Cell(value_55.value)
                                        value_59 = None
                                        try:
                                            try:
                                                def value_61():
                                                    nonlocal local_t2p_l56_3eec12e389_3, local_t2p_l57_b6d032597d_4, local_t2p_l59_1390630493_21
                                                    value_62 = None
                                                    try:
                                                        try:
                                                            value_64 = local_t2p_l60_9f8a8b22eb_32
                                                            value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_64, True)
                                                        except _Thrown as value_63:
                                                            if value_63.type_key == "_exception_e18b50ad06c684":
                                                                local_t2p_l68_7c1e8a52bd_65 = _Cell(value_63.value)
                                                            else:
                                                                raise
                                                    except BaseException as value_63:
                                                        value_62 = value_63
                                                    if not isinstance(value_62, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_62):
                                                                pass
                                                        except BaseException as value_63:
                                                            value_62 = value_63
                                                    if value_62 is not None:
                                                        raise value_62
                                                value_61()
                                            except _Thrown as value_60:
                                                if value_60.type_key == "_exception_e18b50ad06c684":
                                                    local_t2p_l69_b7c6e616fa_66 = _Cell(value_60.value)
                                                else:
                                                    raise
                                        except BaseException as value_60:
                                            value_59 = value_60
                                        if not isinstance(value_59, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_59):
                                                    pass
                                            except BaseException as value_60:
                                                value_59 = value_60
                                        if value_59 is not None:
                                            raise value_59
                                        value_68 = local_t2p_l67_c324e1f797_57._value if not local_t2p_l67_c324e1f797_57._state else local_t2p_l67_c324e1f797_57.get()
                                        raise _Thrown("_exception_e18b50ad06c684", value_68, True)
                                    else:
                                        raise
                            except BaseException as value_55:
                                value_54 = value_55
                            if not isinstance(value_54, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_54):
                                        pass
                                except BaseException as value_55:
                                    value_54 = value_55
                            if value_54 is not None:
                                raise value_54
                            value_69 = local_t2p_l66_5e235f308e_52._value if not local_t2p_l66_5e235f308e_52._state else local_t2p_l66_5e235f308e_52.get()
                            value_70 = value_69
                            local_t2p_l70_df915044d4_70 = value_70
                            value_72 = local_t2p_l60_9f8a8b22eb_32
                            value_73 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_72, 2.0, True)
                            value_74 = local_t2p_l57_b6d032597d_4
                            local_t2p_l71_410ee583b3_74 = value_74
                            value_76 = local_t2p_l71_410ee583b3_74
                            value_77 = "has"
                            value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
                            value_79 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_76, value_78, True)
                            local_t2p_l72_8a8b358134_79 = value_79
                            value_81 = local_t2p_l71_410ee583b3_74
                            value_82 = local_t2p_l72_8a8b358134_79
                            value_83 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_81, value_82, True)
                            local_t2p_l73_0c46b7f83c_83 = value_83
                            value_85 = local_t2p_l73_0c46b7f83c_83
                            value_86 = local_t2p_l71_410ee583b3_74
                            value_87 = local_t2p_l72_8a8b358134_79
                            value_88 = local_t2p_l65_f9c133897b_51
                            value_89 = _Cell(value_88)
                            value_90 = _Vector([value_89], 1)
                            local_t2p_l74_dfd2936577_90 = _Cell(value_90)
                            value_92 = local_t2p_l74_dfd2936577_90
                            value_93 = value_92
                            value_94 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_85, value_86, value_87, value_93, True)
                            value_95 = value_94
                            value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_95, True)
                            value_97 = not (value_96)
                            value_98 = value_97
                            value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_98,))
                            local_t2p_l75_8904cfc5f1_99 = value_99
                            value_101 = local_t2p_l75_8904cfc5f1_99
                            value_102 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_101, True)
                            if value_102:
                                value_104 = local_t2p_l75_8904cfc5f1_99
                                value_103 = value_104
                            else:
                                value_105 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                                local_t2p_l76_7abea40ec6_105 = value_105
                                value_107 = local_t2p_l76_7abea40ec6_105
                                value_108 = "is"
                                value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_108,))
                                value_110 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_107, value_109, True)
                                local_t2p_l77_93acd82ba8_110 = value_110
                                value_112 = local_t2p_l76_7abea40ec6_105
                                value_113 = local_t2p_l77_93acd82ba8_110
                                value_114 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_112, value_113, True)
                                local_t2p_l78_74f2c69a00_114 = value_114
                                value_116 = local_t2p_l78_74f2c69a00_114
                                value_117 = local_t2p_l76_7abea40ec6_105
                                value_118 = local_t2p_l77_93acd82ba8_110
                                value_119 = local_t2p_l70_df915044d4_70
                                value_120 = _Cell(value_119)
                                value_121 = local_t2p_l57_b6d032597d_4
                                local_t2p_l79_e582939d8a_121 = value_121
                                value_123 = local_t2p_l79_e582939d8a_121
                                value_124 = "get"
                                value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_124,))
                                value_126 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_123, value_125, True)
                                local_t2p_l80_57d75c6e32_126 = value_126
                                value_128 = local_t2p_l79_e582939d8a_121
                                value_129 = local_t2p_l80_57d75c6e32_126
                                value_130 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_128, value_129, True)
                                local_t2p_l81_ac80d6242e_130 = value_130
                                value_132 = local_t2p_l81_ac80d6242e_130
                                value_133 = local_t2p_l79_e582939d8a_121
                                value_134 = local_t2p_l80_57d75c6e32_126
                                value_135 = local_t2p_l65_f9c133897b_51
                                value_136 = _Cell(value_135)
                                value_137 = _Vector([value_136], 1)
                                local_t2p_l82_620cd159b2_137 = _Cell(value_137)
                                value_139 = local_t2p_l82_620cd159b2_137
                                value_140 = value_139
                                value_141 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_132, value_133, value_134, value_140, True)
                                value_142 = value_141
                                value_143 = _Cell(value_142)
                                value_144 = _Vector([value_120, value_143], 2)
                                local_t2p_l83_8862fa430a_144 = _Cell(value_144)
                                value_146 = local_t2p_l83_8862fa430a_144
                                value_147 = value_146
                                value_148 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_116, value_117, value_118, value_147, True)
                                value_149 = value_148
                                value_150 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_149, True)
                                value_151 = not (value_150)
                                value_152 = value_151
                                value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_152,))
                                value_103 = value_153
                            value_154 = value_103
                            value_155 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_154, True)
                            if value_155:
                                value_156 = False
                                value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_156,))
                                raise _Return(value_157)
                            else:
                                pass
                        value_28()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_158():
                            nonlocal local_t2p_l56_3eec12e389_3, local_t2p_l57_b6d032597d_4, local_t2p_l59_1390630493_21
                            value_159 = local_t2p_l58_6c79e4146d_18
                            value_160 = local_t2p_l59_1390630493_21
                            value_161 = value_160 + 1.0
                            value_162 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_159, value_161, True)
                            local_t2p_l59_1390630493_21 = value_162
                        value_158()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_24:
                if value_24.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l84_b80febd6a6_162 = _Cell(value_24.value)
                    value_164 = None
                    try:
                        try:
                            def value_166():
                                nonlocal local_t2p_l56_3eec12e389_3, local_t2p_l57_b6d032597d_4, local_t2p_l59_1390630493_21
                                value_167 = local_t2p_l58_6c79e4146d_18
                                value_168 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_167, True)
                            value_166()
                        except _Thrown as value_165:
                            if value_165.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l85_d19e62c43f_168 = _Cell(value_165.value)
                            else:
                                raise
                    except BaseException as value_165:
                        value_164 = value_165
                    if not isinstance(value_164, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_164):
                                pass
                        except BaseException as value_165:
                            value_164 = value_165
                    if value_164 is not None:
                        raise value_164
                    value_170 = local_t2p_l84_b80febd6a6_162._value if not local_t2p_l84_b80febd6a6_162._state else local_t2p_l84_b80febd6a6_162.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_170, True)
                else:
                    raise
        except BaseException as value_24:
            value_23 = value_24
        if not isinstance(value_23, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_23):
                    value_171 = local_t2p_l58_6c79e4146d_18
                    value_172 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_171, True)
            except BaseException as value_24:
                value_23 = value_24
        if value_23 is not None:
            raise value_23
        value_173 = True
        value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_173,))
        raise _Return(value_174)
        value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_175)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_01394b5731 = False
def fn_packages_client_store_lib_index_js_t2p_c_01394b5731(state, local_t2p_l171_a234491217_0, local_t2p_l172_329f1406cf_1, local_t2p_l173_06567c6827_2, local_t2p_l174_40543aba3e_3, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_01394b5731"
    if not _by_value:
        local_t2p_l171_a234491217_0 = local_t2p_l171_a234491217_0._value if not local_t2p_l171_a234491217_0._state else local_t2p_l171_a234491217_0.get()
        local_t2p_l172_329f1406cf_1 = local_t2p_l172_329f1406cf_1._value if not local_t2p_l172_329f1406cf_1._state else local_t2p_l172_329f1406cf_1.get()
        local_t2p_l174_40543aba3e_3 = local_t2p_l174_40543aba3e_3._value if not local_t2p_l174_40543aba3e_3._state else local_t2p_l174_40543aba3e_3.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_01394b5731, unit_51fda80c043a
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_01394b5731:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_store_lib_index_js_t2p_c_01394b5731 = True
    try:
        value_5 = local_t2p_l172_329f1406cf_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l174_40543aba3e_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l171_a234491217_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l174_40543aba3e_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l174_40543aba3e_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = fn_packages_client_store_lib_index_js_mapsE_14c2dfe797(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_a73e1ec1fc = False
def fn_packages_client_store_lib_index_js_t2p_c_a73e1ec1fc(state, local_t2p_l315_124c45f2b1_0, local_t2p_l316_152145f1e3_1, local_t2p_l317_421895d534_2, local_t2p_l318_9016ab678c_3, local_t2p_l319_55f9447d0a_4, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_a73e1ec1fc"
    if not _by_value:
        local_t2p_l315_124c45f2b1_0 = local_t2p_l315_124c45f2b1_0._value if not local_t2p_l315_124c45f2b1_0._state else local_t2p_l315_124c45f2b1_0.get()
        local_t2p_l316_152145f1e3_1 = local_t2p_l316_152145f1e3_1._value if not local_t2p_l316_152145f1e3_1._state else local_t2p_l316_152145f1e3_1.get()
        local_t2p_l317_421895d534_2 = local_t2p_l317_421895d534_2._value if not local_t2p_l317_421895d534_2._state else local_t2p_l317_421895d534_2.get()
        local_t2p_l319_55f9447d0a_4 = local_t2p_l319_55f9447d0a_4._value if not local_t2p_l319_55f9447d0a_4._state else local_t2p_l319_55f9447d0a_4.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_a73e1ec1fc, unit_530bf66cb1b8
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_a73e1ec1fc:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_c as unit_530bf66cb1b8
        _linked_fn_packages_client_store_lib_index_js_t2p_c_a73e1ec1fc = True
    try:
        value_6 = local_t2p_l315_124c45f2b1_0
        value_7 = local_t2p_l319_55f9447d0a_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l316_152145f1e3_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l317_421895d534_2
        value_12 = _Cell(value_11)
        value_13 = unit_530bf66cb1b8.fn_packages_client_store_lib_index_js_t2p_f_f79cdbb98a(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_f6c8de40b8 = False
def fn_packages_client_store_lib_index_js_t2p_c_f6c8de40b8(state, local_t2p_l379_bc5cb47596_0, local_t2p_l380_2a14d53fa9_1, local_t2p_l381_1f63369ed3_2, local_t2p_l382_eec980ca0d_3, local_t2p_l383_c3ad26a57c_4, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_f6c8de40b8"
    if not _by_value:
        local_t2p_l379_bc5cb47596_0 = local_t2p_l379_bc5cb47596_0._value if not local_t2p_l379_bc5cb47596_0._state else local_t2p_l379_bc5cb47596_0.get()
        local_t2p_l380_2a14d53fa9_1 = local_t2p_l380_2a14d53fa9_1._value if not local_t2p_l380_2a14d53fa9_1._state else local_t2p_l380_2a14d53fa9_1.get()
        local_t2p_l381_1f63369ed3_2 = local_t2p_l381_1f63369ed3_2._value if not local_t2p_l381_1f63369ed3_2._state else local_t2p_l381_1f63369ed3_2.get()
        local_t2p_l383_c3ad26a57c_4 = local_t2p_l383_c3ad26a57c_4._value if not local_t2p_l383_c3ad26a57c_4._state else local_t2p_l383_c3ad26a57c_4.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_f6c8de40b8, unit_51fda80c043a, unit_f6e44bf2cef1
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_f6c8de40b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_8 as unit_f6e44bf2cef1
        _linked_fn_packages_client_store_lib_index_js_t2p_c_f6c8de40b8 = True
    try:
        value_6 = local_t2p_l379_bc5cb47596_0
        value_7 = local_t2p_l383_c3ad26a57c_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l380_2a14d53fa9_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l381_1f63369ed3_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l383_c3ad26a57c_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_f6e44bf2cef1.fn_packages_client_store_lib_index_js_t2p_f_9a50e26be6(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value
