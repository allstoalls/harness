# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_isolate_ts_norm_60cf86ac68 = False
def fn_vendor_loader_src_config_isolate_ts_norm_60cf86ac68(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_norm_60cf86ac68"
    if not _by_value:
        local_t2p_l4_683efe3e44_3 = local_t2p_l4_683efe3e44_3._value if not local_t2p_l4_683efe3e44_3._state else local_t2p_l4_683efe3e44_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_norm_60cf86ac68, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_8708833b1cd3, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_isolate_ts_norm_60cf86ac68:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_isolate_ts_norm_60cf86ac68 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
        local_t2p_l5_b0cb50bf84_5 = value_5
        value_7 = local_t2p_l4_683efe3e44_3
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_7, True)
        value_9 = not (value_8)
        value_10 = value_9
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_11, True)
        if value_12:
            value_13 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
            raise _Return(value_13)
        else:
            pass
        value_14 = local_t2p_l5_b0cb50bf84_5
        value_15 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l6_67104717c4_15 = value_15
        value_17 = local_t2p_l6_67104717c4_15
        value_18 = "create"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_17, value_19, True)
        local_t2p_l7_cf2c831fd4_20 = value_20
        value_22 = local_t2p_l6_67104717c4_15
        value_23 = local_t2p_l7_cf2c831fd4_20
        value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_22, value_23, True)
        local_t2p_l8_73d7c64049_24 = value_24
        value_26 = local_t2p_l8_73d7c64049_24
        value_27 = local_t2p_l6_67104717c4_15
        value_28 = local_t2p_l7_cf2c831fd4_20
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_30 = _Cell(value_29)
        value_31 = _Vector([value_30], 1)
        local_t2p_l9_48b1474cb7_31 = _Cell(value_31)
        value_33 = local_t2p_l9_48b1474cb7_31
        value_34 = value_33
        value_35 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_26, value_27, value_28, value_34, True)
        value_36 = value_35
        value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_36, True)
        value_38 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l10_bfb1783f2d_38 = value_38
        value_40 = local_t2p_l10_bfb1783f2d_38
        value_41 = "entries"
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
        value_43 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_40, value_42, True)
        local_t2p_l11_3de17e38ad_43 = value_43
        value_45 = local_t2p_l10_bfb1783f2d_38
        value_46 = local_t2p_l11_3de17e38ad_43
        value_47 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_45, value_46, True)
        local_t2p_l12_ce5cecb714_47 = value_47
        value_49 = local_t2p_l12_ce5cecb714_47
        value_50 = local_t2p_l10_bfb1783f2d_38
        value_51 = local_t2p_l11_3de17e38ad_43
        value_52 = local_t2p_l4_683efe3e44_3
        value_53 = _Cell(value_52)
        value_54 = _Vector([value_53], 1)
        local_t2p_l13_7c5e0b83ce_54 = _Cell(value_54)
        value_56 = local_t2p_l13_7c5e0b83ce_54
        value_57 = value_56
        value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_49, value_50, value_51, value_57, True)
        value_59 = value_58
        value_60 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_59, True)
        local_t2p_l14_1e0578a88a_60 = value_60
        value_62 = local_t2p_l14_1e0578a88a_60
        value_63 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_62, 0.0, True)
        local_t2p_l15_c11a0aeb31_63 = value_63
        value_65 = None
        try:
            try:
                while True:
                    value_67 = local_t2p_l15_c11a0aeb31_63
                    value_68 = value_67 >= 0.0
                    value_69 = value_68
                    if not value_69:
                        break
                    try:
                        def value_70():
                            nonlocal local_t2p_l15_c11a0aeb31_63, local_t2p_l4_683efe3e44_3
                            value_71 = local_t2p_l14_1e0578a88a_60
                            value_72 = local_t2p_l15_c11a0aeb31_63
                            value_73 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_71, value_72, True)
                            value_74 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_73, True)
                            local_t2p_l16_0ee134e0ea_74 = value_74
                            local_t2p_l17_abcbcd630c_75 = _Cell(None, False)
                            value_77 = None
                            try:
                                try:
                                    value_79 = local_t2p_l16_0ee134e0ea_74
                                    value_80 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_79, 0.0, True)
                                    value_81 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d(state, value_80, True)
                                    local_t2p_l17_abcbcd630c_75._value = value_81
                                    local_t2p_l17_abcbcd630c_75._state = 0
                                except _Thrown as value_78:
                                    if value_78.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l18_8601e4b9fd_81 = _Cell(value_78.value)
                                        value_83 = None
                                        try:
                                            try:
                                                def value_85():
                                                    nonlocal local_t2p_l15_c11a0aeb31_63, local_t2p_l4_683efe3e44_3
                                                    value_86 = None
                                                    try:
                                                        try:
                                                            value_88 = local_t2p_l16_0ee134e0ea_74
                                                            value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_88, True)
                                                        except _Thrown as value_87:
                                                            if value_87.type_key == "_exception_e18b50ad06c684":
                                                                local_t2p_l19_4c1a73dcb3_89 = _Cell(value_87.value)
                                                            else:
                                                                raise
                                                    except BaseException as value_87:
                                                        value_86 = value_87
                                                    if not isinstance(value_86, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_86):
                                                                pass
                                                        except BaseException as value_87:
                                                            value_86 = value_87
                                                    if value_86 is not None:
                                                        raise value_86
                                                value_85()
                                            except _Thrown as value_84:
                                                if value_84.type_key == "_exception_e18b50ad06c684":
                                                    local_t2p_l20_414de710bd_90 = _Cell(value_84.value)
                                                else:
                                                    raise
                                        except BaseException as value_84:
                                            value_83 = value_84
                                        if not isinstance(value_83, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_83):
                                                    pass
                                            except BaseException as value_84:
                                                value_83 = value_84
                                        if value_83 is not None:
                                            raise value_83
                                        value_92 = local_t2p_l18_8601e4b9fd_81._value if not local_t2p_l18_8601e4b9fd_81._state else local_t2p_l18_8601e4b9fd_81.get()
                                        raise _Thrown("_exception_e18b50ad06c684", value_92, True)
                                    else:
                                        raise
                            except BaseException as value_78:
                                value_77 = value_78
                            if not isinstance(value_77, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_77):
                                        pass
                                except BaseException as value_78:
                                    value_77 = value_78
                            if value_77 is not None:
                                raise value_77
                            value_93 = local_t2p_l17_abcbcd630c_75._value if not local_t2p_l17_abcbcd630c_75._state else local_t2p_l17_abcbcd630c_75.get()
                            value_94 = value_93
                            local_t2p_l21_5df930dc86_94 = value_94
                            local_t2p_l22_ac72df1520_95 = _Cell(None, False)
                            value_97 = None
                            try:
                                try:
                                    value_99 = local_t2p_l16_0ee134e0ea_74
                                    value_100 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_99, 1.0, True)
                                    local_t2p_l22_ac72df1520_95._value = value_100
                                    local_t2p_l22_ac72df1520_95._state = 0
                                except _Thrown as value_98:
                                    if value_98.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l23_70c7383ef8_100 = _Cell(value_98.value)
                                        value_102 = None
                                        try:
                                            try:
                                                def value_104():
                                                    nonlocal local_t2p_l15_c11a0aeb31_63, local_t2p_l21_5df930dc86_94, local_t2p_l4_683efe3e44_3
                                                    value_105 = None
                                                    try:
                                                        try:
                                                            value_107 = local_t2p_l16_0ee134e0ea_74
                                                            value_108 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_107, True)
                                                        except _Thrown as value_106:
                                                            if value_106.type_key == "_exception_e18b50ad06c684":
                                                                local_t2p_l24_80c640f929_108 = _Cell(value_106.value)
                                                            else:
                                                                raise
                                                    except BaseException as value_106:
                                                        value_105 = value_106
                                                    if not isinstance(value_105, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_105):
                                                                pass
                                                        except BaseException as value_106:
                                                            value_105 = value_106
                                                    if value_105 is not None:
                                                        raise value_105
                                                value_104()
                                            except _Thrown as value_103:
                                                if value_103.type_key == "_exception_e18b50ad06c684":
                                                    local_t2p_l25_e68f9c066f_109 = _Cell(value_103.value)
                                                else:
                                                    raise
                                        except BaseException as value_103:
                                            value_102 = value_103
                                        if not isinstance(value_102, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_102):
                                                    pass
                                            except BaseException as value_103:
                                                value_102 = value_103
                                        if value_102 is not None:
                                            raise value_102
                                        value_111 = local_t2p_l23_70c7383ef8_100._value if not local_t2p_l23_70c7383ef8_100._state else local_t2p_l23_70c7383ef8_100.get()
                                        raise _Thrown("_exception_e18b50ad06c684", value_111, True)
                                    else:
                                        raise
                            except BaseException as value_98:
                                value_97 = value_98
                            if not isinstance(value_97, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_97):
                                        pass
                                except BaseException as value_98:
                                    value_97 = value_98
                            if value_97 is not None:
                                raise value_97
                            value_112 = local_t2p_l22_ac72df1520_95._value if not local_t2p_l22_ac72df1520_95._state else local_t2p_l22_ac72df1520_95.get()
                            value_113 = value_112
                            local_t2p_l26_3953cfda15_113 = value_113
                            value_115 = local_t2p_l16_0ee134e0ea_74
                            value_116 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_115, 2.0, True)
                            value_117 = local_t2p_l5_b0cb50bf84_5
                            value_118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_117, True)
                            local_t2p_l27_bbe1d21ecf_118 = value_118
                            value_120 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
                            value_120 = value_120._value if not value_120._state else value_120.get()
                            value_121 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_120, "normalizeServiceName", "normalizeServiceName", True)
                            value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            value_123 = local_t2p_l21_5df930dc86_94
                            value_124 = value_123
                            value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_124,))
                            value_126 = _Cell(value_125)
                            value_127 = _Vector([value_126], 1)
                            local_t2p_l28_fa5f01525c_127 = _Cell(value_127)
                            value_129 = local_t2p_l28_fa5f01525c_127
                            value_130 = value_129
                            value_131 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_121, value_122, value_130, "normalizeServiceName", True, True)
                            local_t2p_l29_4c5d1997b2_131 = value_131
                            value_133 = local_t2p_l26_3953cfda15_113
                            local_t2p_l30_f4b3324412_133 = value_133
                            value_135 = local_t2p_l27_bbe1d21ecf_118
                            value_136 = local_t2p_l29_4c5d1997b2_131
                            value_137 = local_t2p_l30_f4b3324412_133
                            value_138 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_135, value_136, value_137, True, True)
                            value_139 = local_t2p_l30_f4b3324412_133
                            value_140 = value_139
                            value_141 = value_140
                        value_70()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_142():
                            nonlocal local_t2p_l15_c11a0aeb31_63, local_t2p_l4_683efe3e44_3
                            value_143 = local_t2p_l14_1e0578a88a_60
                            value_144 = local_t2p_l15_c11a0aeb31_63
                            value_145 = value_144 + 1.0
                            value_146 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_143, value_145, True)
                            local_t2p_l15_c11a0aeb31_63 = value_146
                        value_142()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_66:
                if value_66.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l31_c45a39a612_146 = _Cell(value_66.value)
                    value_148 = None
                    try:
                        try:
                            def value_150():
                                nonlocal local_t2p_l15_c11a0aeb31_63, local_t2p_l4_683efe3e44_3
                                value_151 = local_t2p_l14_1e0578a88a_60
                                value_152 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_151, True)
                            value_150()
                        except _Thrown as value_149:
                            if value_149.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l32_adacdc6612_152 = _Cell(value_149.value)
                            else:
                                raise
                    except BaseException as value_149:
                        value_148 = value_149
                    if not isinstance(value_148, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_148):
                                pass
                        except BaseException as value_149:
                            value_148 = value_149
                    if value_148 is not None:
                        raise value_148
                    value_154 = local_t2p_l31_c45a39a612_146._value if not local_t2p_l31_c45a39a612_146._state else local_t2p_l31_c45a39a612_146.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_154, True)
                else:
                    raise
        except BaseException as value_66:
            value_65 = value_66
        if not isinstance(value_65, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_65):
                    value_155 = local_t2p_l14_1e0578a88a_60
                    value_156 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_155, True)
            except BaseException as value_66:
                value_65 = value_66
        if value_65 is not None:
            raise value_65
        value_157 = local_t2p_l5_b0cb50bf84_5
        value_158 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_157, True)
        raise _Return(value_158)
        value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_159)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_isol_3e79769969 = False
def fn_vendor_loader_src_config_isolate_ts_isol_3e79769969(state, local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1, local_t2p_l72_8a8b358134_2, local_t2p_l73_0c46b7f83c_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_isol_3e79769969"
    if not _by_value:
        local_t2p_l73_0c46b7f83c_3 = local_t2p_l73_0c46b7f83c_3._value if not local_t2p_l73_0c46b7f83c_3._state else local_t2p_l73_0c46b7f83c_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_isol_3e79769969, unit_22d61b347086, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_dde71f1f5d0a, unit_ea9546d6fc02, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_isolate_ts_isol_3e79769969:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_f as unit_22d61b347086
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_9 as unit_dde71f1f5d0a
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_0 as unit_ea9546d6fc02
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_isolate_ts_isol_3e79769969 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "access", True, True)
        local_t2p_l74_dfd2936577_5 = value_5
        value_7 = local_t2p_l74_dfd2936577_5
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_8, True)
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "realms", False, True)
        local_t2p_l75_8904cfc5f1_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "delims", False, True)
        local_t2p_l76_7abea40ec6_12 = value_12
        value_14 = local_t2p_l74_dfd2936577_5
        value_15 = local_t2p_l75_8904cfc5f1_10
        value_16 = _Cell(value_15)
        def value_17(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__33f43f03a2(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_18 = capture0._value if not capture0._state else capture0.get()
                value_19 = _Cell(value_18)
                return value_17(value_19)
            return _Function(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__33f43f03a2, invoke, clone, state._function_code(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__33f43f03a2), (state, capture0,))
        value_20 = value_17(value_16)
        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "access", 2.0, "", True, True, value_20, True)
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_14, value_21, True)
        value_23 = local_t2p_l75_8904cfc5f1_10
        value_24 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l77_93acd82ba8_24 = value_24
        value_26 = local_t2p_l77_93acd82ba8_24
        value_27 = "create"
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
        value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_26, value_28, True)
        local_t2p_l78_74f2c69a00_29 = value_29
        value_31 = local_t2p_l77_93acd82ba8_24
        value_32 = local_t2p_l78_74f2c69a00_29
        value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_31, value_32, True)
        local_t2p_l79_e582939d8a_33 = value_33
        value_35 = local_t2p_l79_e582939d8a_33
        value_36 = local_t2p_l77_93acd82ba8_24
        value_37 = local_t2p_l78_74f2c69a00_29
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_39 = _Cell(value_38)
        value_40 = _Vector([value_39], 1)
        local_t2p_l80_57d75c6e32_40 = _Cell(value_40)
        value_42 = local_t2p_l80_57d75c6e32_40
        value_43 = value_42
        value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_35, value_36, value_37, value_43, True)
        value_45 = value_44
        value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_23, value_45, True)
        value_47 = local_t2p_l76_7abea40ec6_12
        value_48 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l81_ac80d6242e_48 = value_48
        value_50 = local_t2p_l81_ac80d6242e_48
        value_51 = "create"
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
        value_53 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_50, value_52, True)
        local_t2p_l82_620cd159b2_53 = value_53
        value_55 = local_t2p_l81_ac80d6242e_48
        value_56 = local_t2p_l82_620cd159b2_53
        value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_55, value_56, True)
        local_t2p_l83_8862fa430a_57 = value_57
        value_59 = local_t2p_l83_8862fa430a_57
        value_60 = local_t2p_l81_ac80d6242e_48
        value_61 = local_t2p_l82_620cd159b2_53
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_63 = _Cell(value_62)
        value_64 = _Vector([value_63], 1)
        local_t2p_l84_b80febd6a6_64 = _Cell(value_64)
        value_66 = local_t2p_l84_b80febd6a6_64
        value_67 = value_66
        value_68 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_59, value_60, value_61, value_67, True)
        value_69 = value_68
        value_70 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_47, value_69, True)
        value_71 = local_t2p_l73_0c46b7f83c_3
        local_t2p_l85_d19e62c43f_71 = value_71
        value_73 = local_t2p_l85_d19e62c43f_71
        value_74 = "on"
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
        value_76 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_73, value_75, True)
        local_t2p_l86_e42fdd540d_76 = value_76
        value_78 = local_t2p_l85_d19e62c43f_71
        value_79 = local_t2p_l86_e42fdd540d_76
        value_80 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_78, value_79, True)
        local_t2p_l87_b8501ed3b0_80 = value_80
        value_82 = local_t2p_l87_b8501ed3b0_80
        value_83 = local_t2p_l85_d19e62c43f_71
        value_84 = local_t2p_l86_e42fdd540d_76
        value_85 = "loader/entry-init"
        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
        value_87 = _Cell(value_86)
        def value_88():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__d1332534f1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_88()
            return _Function(unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__d1332534f1, invoke, clone, state._function_code(unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__d1332534f1), (state, ))
        value_89 = value_88()
        value_90 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_89, True)
        value_91 = _Cell(value_90)
        value_92 = _Vector([value_87, value_91], 2)
        local_t2p_l88_53a4f681e3_92 = _Cell(value_92)
        value_94 = local_t2p_l88_53a4f681e3_92
        value_95 = value_94
        value_96 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_82, value_83, value_84, value_95, True)
        value_97 = value_96
        value_98 = local_t2p_l73_0c46b7f83c_3
        local_t2p_l89_8ab40717a2_98 = value_98
        value_100 = local_t2p_l89_8ab40717a2_98
        value_101 = "on"
        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_101,))
        value_103 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_100, value_102, True)
        local_t2p_l90_7eadb0def4_103 = value_103
        value_105 = local_t2p_l89_8ab40717a2_98
        value_106 = local_t2p_l90_7eadb0def4_103
        value_107 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_105, value_106, True)
        local_t2p_l91_73f9084c56_107 = value_107
        value_109 = local_t2p_l91_73f9084c56_107
        value_110 = local_t2p_l89_8ab40717a2_98
        value_111 = local_t2p_l90_7eadb0def4_103
        value_112 = "loader/patch-context"
        value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_112,))
        value_114 = _Cell(value_113)
        value_115 = local_t2p_l73_0c46b7f83c_3
        value_116 = _Cell(value_115)
        value_117 = local_t2p_l76_7abea40ec6_12
        value_118 = _Cell(value_117)
        value_119 = local_t2p_l74_dfd2936577_5
        value_120 = _Cell(value_119)
        def value_121(capture0, capture1, capture2):
            def invoke(argument3, argument4):
                return unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__321e71f97b(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
            def clone():
                value_122 = capture0._value if not capture0._state else capture0.get()
                value_123 = _storage._copy_e18b50ad06c684(value_122, True)
                value_124 = _Cell(value_123)
                value_125 = capture1._value if not capture1._state else capture1.get()
                value_126 = _Cell(value_125)
                value_127 = capture2._value if not capture2._state else capture2.get()
                value_128 = _Cell(value_127)
                return value_121(value_124, value_126, value_128)
            return _Function(unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__321e71f97b, invoke, clone, state._function_code(unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__321e71f97b), (state, capture0, capture1, capture2,))
        value_129 = value_121(value_116, value_118, value_120)
        value_130 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "", 2.0, value_129, True)
        value_131 = _Cell(value_130)
        value_132 = _Vector([value_114, value_131], 2)
        local_t2p_l92_887e886a3b_132 = _Cell(value_132)
        value_134 = local_t2p_l92_887e886a3b_132
        value_135 = value_134
        value_136 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_109, value_110, value_111, value_135, True)
        value_137 = value_136
        value_138 = local_t2p_l73_0c46b7f83c_3
        local_t2p_l93_bae8f70828_138 = value_138
        value_140 = local_t2p_l93_bae8f70828_138
        value_141 = "on"
        value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_141,))
        value_143 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_140, value_142, True)
        local_t2p_l94_457d2acd90_143 = value_143
        value_145 = local_t2p_l93_bae8f70828_138
        value_146 = local_t2p_l94_457d2acd90_143
        value_147 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_145, value_146, True)
        local_t2p_l95_83189293b8_147 = value_147
        value_149 = local_t2p_l95_83189293b8_147
        value_150 = local_t2p_l93_bae8f70828_138
        value_151 = local_t2p_l94_457d2acd90_143
        value_152 = "loader/partial-dispose"
        value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_152,))
        value_154 = _Cell(value_153)
        value_155 = local_t2p_l73_0c46b7f83c_3
        value_156 = _Cell(value_155)
        value_157 = local_t2p_l75_8904cfc5f1_10
        value_158 = _Cell(value_157)
        def value_159(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__22b2cefb4a(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_160 = capture0._value if not capture0._state else capture0.get()
                value_161 = _storage._copy_e18b50ad06c684(value_160, True)
                value_162 = _Cell(value_161)
                value_163 = capture1._value if not capture1._state else capture1.get()
                value_164 = _Cell(value_163)
                return value_159(value_162, value_164)
            return _Function(unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__22b2cefb4a, invoke, clone, state._function_code(unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__22b2cefb4a), (state, capture0, capture1,))
        value_165 = value_159(value_156, value_158)
        value_166 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 3.0, "", False, True, value_165, True)
        value_167 = _Cell(value_166)
        value_168 = _Vector([value_154, value_167], 2)
        local_t2p_l96_15cb31a92e_168 = _Cell(value_168)
        value_170 = local_t2p_l96_15cb31a92e_168
        value_171 = value_170
        value_172 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_149, value_150, value_151, value_171, True)
        value_173 = value_172
        value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_174
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__c8e70fca6f = False
def fn_vendor_loader_src_config_isolate_ts_t2p__c8e70fca6f(state):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__c8e70fca6f"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__c8e70fca6f, unit_071aeabe392c, unit_22d61b347086, unit_4e9905632483, unit_5f1acd6a945c, unit_6cd9b1975144
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__c8e70fca6f:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_c as unit_071aeabe392c
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_f as unit_22d61b347086
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_4 as unit_4e9905632483
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.loader.src.config import isolate_6513197081 as unit_6cd9b1975144
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__c8e70fca6f = True
    try:
        value_1 = state.global_vendor_loader_src_config_isolate_ts_t2p__31e2430248
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__a0ae4ca3d9(state)
            def clone():
                return value_2()
            return _Function(unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__a0ae4ca3d9, invoke, clone, state._function_code(unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__a0ae4ca3d9), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "Realm", value_1, "Realm_1013", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = state.global_vendor_loader_src_config_isolate_ts_t2p__31e2430248
        value_6 = value_6._value if not value_6._state else value_6.get()
        def value_7():
            def invoke():
                return unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__c208dfeafb(state)
            def clone():
                return value_7()
            return _Function(unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__c208dfeafb, invoke, clone, state._function_code(unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__c208dfeafb), (state, ))
        value_8 = value_7()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "LocalRealm", value_6, "LocalRealm_1487", value_8, True)
        value_10 = _Cell(value_9)
        value_11 = state.global_vendor_loader_src_config_isolate_ts_t2p__31e2430248
        value_11 = value_11._value if not value_11._state else value_11.get()
        def value_12():
            def invoke():
                return unit_071aeabe392c.fn_vendor_loader_src_config_isolate_ts_t2p__9a7d324066(state)
            def clone():
                return value_12()
            return _Function(unit_071aeabe392c.fn_vendor_loader_src_config_isolate_ts_t2p__9a7d324066, invoke, clone, state._function_code(unit_071aeabe392c.fn_vendor_loader_src_config_isolate_ts_t2p__9a7d324066), (state, ))
        value_13 = value_12()
        value_14 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "GlobalRealm", value_11, "GlobalRealm_1717", value_13, True)
        value_15 = _Cell(value_14)
        value_16 = state.global_vendor_loader_src_config_isolate_ts_t2p__31e2430248
        value_16 = value_16._value if not value_16._state else value_16.get()
        def value_17():
            def invoke():
                return unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__95f5ae21eb(state)
            def clone():
                return value_17()
            return _Function(unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__95f5ae21eb, invoke, clone, state._function_code(unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__95f5ae21eb), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "default", value_16, "isolate_1956", value_18, True)
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_5, value_10, value_15, value_20], 4)
        local_t2p_l110_ea352cdc7a_21 = _Cell(value_21)
        value_23 = local_t2p_l110_ea352cdc7a_21
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__c3fe2c12ce = False
def fn_vendor_loader_src_config_isolate_ts_t2p__c3fe2c12ce(state, local_t2p_l406_d8306e591d_0, local_t2p_l407_abe4c55afc_1, local_t2p_l408_0278637f05_2, local_t2p_l409_9f61996219_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__c3fe2c12ce"
    if not _by_value:
        local_t2p_l406_d8306e591d_0 = local_t2p_l406_d8306e591d_0._value if not local_t2p_l406_d8306e591d_0._state else local_t2p_l406_d8306e591d_0.get()
        local_t2p_l407_abe4c55afc_1 = local_t2p_l407_abe4c55afc_1._value if not local_t2p_l407_abe4c55afc_1._state else local_t2p_l407_abe4c55afc_1.get()
        local_t2p_l408_0278637f05_2 = local_t2p_l408_0278637f05_2._value if not local_t2p_l408_0278637f05_2._state else local_t2p_l408_0278637f05_2.get()
        local_t2p_l409_9f61996219_3 = local_t2p_l409_9f61996219_3._value if not local_t2p_l409_9f61996219_3._state else local_t2p_l409_9f61996219_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__c3fe2c12ce, unit_22d61b347086, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__c3fe2c12ce:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_f as unit_22d61b347086
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__c3fe2c12ce = True
    try:
        value_5 = local_t2p_l409_9f61996219_3
        value_6 = local_t2p_l409_9f61996219_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_5, "flag2_4542", value_7, True)
        value_9 = local_t2p_l409_9f61996219_3
        value_10 = local_t2p_l406_d8306e591d_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l407_abe4c55afc_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l408_0278637f05_2
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__08216ff749(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                value_19 = _Cell(value_18)
                value_20 = capture1._value if not capture1._state else capture1.get()
                value_21 = _Cell(value_20)
                value_22 = capture2._value if not capture2._state else capture2.get()
                value_23 = _Cell(value_22)
                return value_16(value_19, value_21, value_23)
            return _Function(unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__08216ff749, invoke, clone, state._function_code(unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__08216ff749), (state, capture0, capture1, capture2,))
        value_24 = value_16(value_11, value_13, value_15)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_24, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__a9eb00bcc4 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__a9eb00bcc4(state, local_t2p_l442_981916214f_0, local_t2p_l443_7cdff1acde_1, local_t2p_l444_0c7325cf67_2, local_t2p_l445_8af2c7bced_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__a9eb00bcc4"
    if not _by_value:
        local_t2p_l445_8af2c7bced_3 = local_t2p_l445_8af2c7bced_3._value if not local_t2p_l445_8af2c7bced_3._state else local_t2p_l445_8af2c7bced_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__a9eb00bcc4, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__a9eb00bcc4:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__a9eb00bcc4 = True
    try:
        value_5 = local_t2p_l445_8af2c7bced_3
        value_6 = local_t2p_l445_8af2c7bced_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, "@t2:async:4516:4548:arrayPattern", True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCloseDestructure__5535d0dcfd(state, value_5, value_7, True)
        value_9 = local_t2p_l445_8af2c7bced_3
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc(state, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__2457b1abde = False
def fn_vendor_loader_src_config_isolate_ts_t2p__2457b1abde(state, local_t2p_l446_a340583acc_0, local_t2p_l447_55e12650b7_1, local_t2p_l448_5962b1b3fa_2, local_t2p_l449_a4336b834a_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__2457b1abde"
    if not _by_value:
        local_t2p_l446_a340583acc_0 = local_t2p_l446_a340583acc_0._value if not local_t2p_l446_a340583acc_0._state else local_t2p_l446_a340583acc_0.get()
        local_t2p_l447_55e12650b7_1 = local_t2p_l447_55e12650b7_1._value if not local_t2p_l447_55e12650b7_1._state else local_t2p_l447_55e12650b7_1.get()
        local_t2p_l448_5962b1b3fa_2 = local_t2p_l448_5962b1b3fa_2._value if not local_t2p_l448_5962b1b3fa_2._state else local_t2p_l448_5962b1b3fa_2.get()
        local_t2p_l449_a4336b834a_3 = local_t2p_l449_a4336b834a_3._value if not local_t2p_l449_a4336b834a_3._state else local_t2p_l449_a4336b834a_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__2457b1abde, unit_22d61b347086, unit_a28d0c353178, unit_de618a50001c
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__2457b1abde:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_f as unit_22d61b347086
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__2457b1abde = True
    try:
        value_5 = local_t2p_l449_a4336b834a_3
        value_6 = local_t2p_l449_a4336b834a_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_7, True)
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_5, "@t2:async:4516:4548:arrayPattern", value_8, True)
        value_10 = local_t2p_l449_a4336b834a_3
        value_11 = local_t2p_l446_a340583acc_0
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l447_55e12650b7_1
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l448_5962b1b3fa_2
        value_16 = _Cell(value_15)
        def value_17(capture0, capture1, capture2):
            def invoke(argument3):
                return fn_vendor_loader_src_config_isolate_ts_t2p__a9eb00bcc4(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_18 = capture0._value if not capture0._state else capture0.get()
                value_19 = _storage._copy_e18b50ad06c684(value_18, True)
                value_20 = _Cell(value_19)
                value_21 = capture1._value if not capture1._state else capture1.get()
                value_22 = _Cell(value_21)
                value_23 = capture2._value if not capture2._state else capture2.get()
                value_24 = _Cell(value_23)
                return value_17(value_20, value_22, value_24)
            return _Function(fn_vendor_loader_src_config_isolate_ts_t2p__a9eb00bcc4, invoke, clone, state._function_code(fn_vendor_loader_src_config_isolate_ts_t2p__a9eb00bcc4), (state, capture0, capture1, capture2,))
        value_25 = value_17(value_12, value_14, value_16)
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushFinally_20355_6e2fc1502b(state, value_10, value_25, True)
        value_27 = local_t2p_l449_a4336b834a_3
        value_28 = local_t2p_l446_a340583acc_0
        value_29 = _Cell(value_28)
        value_30 = local_t2p_l447_55e12650b7_1
        value_31 = _Cell(value_30)
        value_32 = local_t2p_l448_5962b1b3fa_2
        value_33 = _Cell(value_32)
        def value_34(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__7fc08e1ca3(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_35 = capture0._value if not capture0._state else capture0.get()
                value_36 = _storage._copy_e18b50ad06c684(value_35, True)
                value_37 = _Cell(value_36)
                value_38 = capture1._value if not capture1._state else capture1.get()
                value_39 = _Cell(value_38)
                value_40 = capture2._value if not capture2._state else capture2.get()
                value_41 = _Cell(value_40)
                return value_34(value_37, value_39, value_41)
            return _Function(unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__7fc08e1ca3, invoke, clone, state._function_code(unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__7fc08e1ca3), (state, capture0, capture1, capture2,))
        value_42 = value_34(value_29, value_31, value_33)
        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_27, value_42, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__48ac356962 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__48ac356962(state, local_t2p_l538_5b7157ca52_0, local_t2p_l539_8d81df9e6d_1, local_t2p_l540_bee0969299_2, local_t2p_l541_21c83f85b0_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__48ac356962"
    if not _by_value:
        local_t2p_l538_5b7157ca52_0 = local_t2p_l538_5b7157ca52_0._value if not local_t2p_l538_5b7157ca52_0._state else local_t2p_l538_5b7157ca52_0.get()
        local_t2p_l539_8d81df9e6d_1 = local_t2p_l539_8d81df9e6d_1._value if not local_t2p_l539_8d81df9e6d_1._state else local_t2p_l539_8d81df9e6d_1.get()
        local_t2p_l540_bee0969299_2 = local_t2p_l540_bee0969299_2._value if not local_t2p_l540_bee0969299_2._state else local_t2p_l540_bee0969299_2.get()
        local_t2p_l541_21c83f85b0_3 = local_t2p_l541_21c83f85b0_3._value if not local_t2p_l541_21c83f85b0_3._state else local_t2p_l541_21c83f85b0_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__48ac356962, unit_22d61b347086, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__48ac356962:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_f as unit_22d61b347086
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__48ac356962 = True
    try:
        value_5 = local_t2p_l541_21c83f85b0_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "entry_2917", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "ctx", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "logger", True)
        local_t2p_l542_38d677de85_8 = value_8
        value_10 = local_t2p_l542_38d677de85_8
        value_11 = "warn"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l543_2f6cc98940_13 = value_13
        value_15 = local_t2p_l542_38d677de85_8
        value_16 = local_t2p_l543_2f6cc98940_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l544_4bfd037262_17 = value_17
        value_19 = local_t2p_l544_4bfd037262_17
        value_20 = local_t2p_l542_38d677de85_8
        value_21 = local_t2p_l543_2f6cc98940_13
        value_22 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
        value_23 = "expected service "
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = local_t2p_l541_21c83f85b0_3
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_25, "name_3370", True)
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_26, True)
        value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_27, True)
        value_29 = " to be implemented"
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
        value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_28, value_30, True)
        value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_24, value_31, True)
        value_33 = _Cell(value_32)
        value_34 = _Vector([value_33], 1)
        local_t2p_l545_923cc8f8e1_34 = _Cell(value_34)
        value_36 = local_t2p_l545_923cc8f8e1_34
        value_37 = value_36
        value_38 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_22, value_37, True)
        value_39 = _Cell(value_38)
        value_40 = _Vector([value_39], 1)
        local_t2p_l546_a6850d7b55_40 = _Cell(value_40)
        value_42 = local_t2p_l546_a6850d7b55_40
        value_43 = value_42
        value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_43, True)
        value_45 = value_44
        value_46 = local_t2p_l541_21c83f85b0_3
        value_47 = local_t2p_l538_5b7157ca52_0
        value_48 = _Cell(value_47)
        value_49 = local_t2p_l539_8d81df9e6d_1
        value_50 = _Cell(value_49)
        value_51 = local_t2p_l540_bee0969299_2
        value_52 = _Cell(value_51)
        def value_53(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__d49c2363c5(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_54 = capture0._value if not capture0._state else capture0.get()
                value_55 = _storage._copy_e18b50ad06c684(value_54, True)
                value_56 = _Cell(value_55)
                value_57 = capture1._value if not capture1._state else capture1.get()
                value_58 = _Cell(value_57)
                value_59 = capture2._value if not capture2._state else capture2.get()
                value_60 = _Cell(value_59)
                return value_53(value_56, value_58, value_60)
            return _Function(unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__d49c2363c5, invoke, clone, state._function_code(unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__d49c2363c5), (state, capture0, capture1, capture2,))
        value_61 = value_53(value_48, value_50, value_52)
        value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_46, value_61, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__6e979dbba4 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__6e979dbba4(state, local_t2p_l588_bc059e6636_0, local_t2p_l589_4a5b73129b_1, local_t2p_l590_c8a82b8591_2, local_t2p_l591_f4ccb114d8_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__6e979dbba4"
    if not _by_value:
        local_t2p_l588_bc059e6636_0 = local_t2p_l588_bc059e6636_0._value if not local_t2p_l588_bc059e6636_0._state else local_t2p_l588_bc059e6636_0.get()
        local_t2p_l589_4a5b73129b_1 = local_t2p_l589_4a5b73129b_1._value if not local_t2p_l589_4a5b73129b_1._state else local_t2p_l589_4a5b73129b_1.get()
        local_t2p_l590_c8a82b8591_2 = local_t2p_l590_c8a82b8591_2._value if not local_t2p_l590_c8a82b8591_2._state else local_t2p_l590_c8a82b8591_2.get()
        local_t2p_l591_f4ccb114d8_3 = local_t2p_l591_f4ccb114d8_3._value if not local_t2p_l591_f4ccb114d8_3._state else local_t2p_l591_f4ccb114d8_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__6e979dbba4, unit_22d61b347086, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__6e979dbba4:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_f as unit_22d61b347086
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__6e979dbba4 = True
    try:
        value_5 = local_t2p_l591_f4ccb114d8_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_5, "impl_3645", "impl", False, True)
        value_7 = local_t2p_l591_f4ccb114d8_3
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_7, "fiber_3736", "fiber", False, True)
        value_9 = local_t2p_l591_f4ccb114d8_3
        value_10 = local_t2p_l588_bc059e6636_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l589_4a5b73129b_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l590_c8a82b8591_2
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__19949a2d7d(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                value_19 = _Cell(value_18)
                value_20 = capture1._value if not capture1._state else capture1.get()
                value_21 = _Cell(value_20)
                value_22 = capture2._value if not capture2._state else capture2.get()
                value_23 = _Cell(value_22)
                return value_16(value_19, value_21, value_23)
            return _Function(unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__19949a2d7d, invoke, clone, state._function_code(unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__19949a2d7d), (state, capture0, capture1, capture2,))
        value_24 = value_16(value_11, value_13, value_15)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_24, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__98bce1944d = False
def fn_vendor_loader_src_config_isolate_ts_t2p__98bce1944d(state, local_t2p_l658_63d3135f75_0, local_t2p_l659_baca5b472a_1, local_t2p_l660_4f8a1c8e3f_2, local_t2p_l661_e945fede9b_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__98bce1944d"
    if not _by_value:
        local_t2p_l658_63d3135f75_0 = local_t2p_l658_63d3135f75_0._value if not local_t2p_l658_63d3135f75_0._state else local_t2p_l658_63d3135f75_0.get()
        local_t2p_l659_baca5b472a_1 = local_t2p_l659_baca5b472a_1._value if not local_t2p_l659_baca5b472a_1._state else local_t2p_l659_baca5b472a_1.get()
        local_t2p_l660_4f8a1c8e3f_2 = local_t2p_l660_4f8a1c8e3f_2._value if not local_t2p_l660_4f8a1c8e3f_2._state else local_t2p_l660_4f8a1c8e3f_2.get()
        local_t2p_l661_e945fede9b_3 = local_t2p_l661_e945fede9b_3._value if not local_t2p_l661_e945fede9b_3._state else local_t2p_l661_e945fede9b_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__98bce1944d, unit_071aeabe392c, unit_a28d0c353178, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__98bce1944d:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_c as unit_071aeabe392c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__98bce1944d = True
    try:
        value_5 = local_t2p_l661_e945fede9b_3
        value_6 = local_t2p_l661_e945fede9b_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, "@t2:async:3359:4055:forIn", True)
        value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2(state, value_7, True)
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_8, True)
        value_10 = local_t2p_l661_e945fede9b_3
        value_11 = local_t2p_l658_63d3135f75_0
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l659_baca5b472a_1
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l660_4f8a1c8e3f_2
        value_16 = _Cell(value_15)
        def value_17(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_071aeabe392c.fn_vendor_loader_src_config_isolate_ts_t2p__facf2864fc(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_18 = capture0._value if not capture0._state else capture0.get()
                value_19 = _storage._copy_e18b50ad06c684(value_18, True)
                value_20 = _Cell(value_19)
                value_21 = capture1._value if not capture1._state else capture1.get()
                value_22 = _Cell(value_21)
                value_23 = capture2._value if not capture2._state else capture2.get()
                value_24 = _Cell(value_23)
                return value_17(value_20, value_22, value_24)
            return _Function(unit_071aeabe392c.fn_vendor_loader_src_config_isolate_ts_t2p__facf2864fc, invoke, clone, state._function_code(unit_071aeabe392c.fn_vendor_loader_src_config_isolate_ts_t2p__facf2864fc), (state, capture0, capture1, capture2,))
        value_25 = value_17(value_12, value_14, value_16)
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_25, True)
        return None
    except _Return as returned:
        return returned.value
