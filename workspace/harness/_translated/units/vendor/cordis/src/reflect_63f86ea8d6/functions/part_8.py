# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_reflect_ts_locate_7473_f934700934 = False
def fn_vendor_cordis_src_reflect_ts_locate_7473_f934700934(state, local_t2p_l53_5fc9cb59f5_0, local_t2p_l54_0591951947_1, local_t2p_l55_88de113ff7_2, local_t2p_l56_3eec12e389_3, local_t2p_l57_b6d032597d_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_locate_7473_f934700934"
    if not _by_value:
        local_t2p_l56_3eec12e389_3 = local_t2p_l56_3eec12e389_3._value if not local_t2p_l56_3eec12e389_3._state else local_t2p_l56_3eec12e389_3.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_locate_7473_f934700934, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_locate_7473_f934700934:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_locate_7473_f934700934 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
        local_t2p_l58_6c79e4146d_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "table", True, True)
        local_t2p_l59_1390630493_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "fiber", True, True)
        local_t2p_l60_9f8a8b22eb_10 = value_10
        value_12 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_12 = value_12._value if not value_12._state else value_12.get()
        value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_12, "normalizeServiceName", "normalizeServiceName", True)
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_15 = local_t2p_l57_b6d032597d_4._value if not local_t2p_l57_b6d032597d_4._state else local_t2p_l57_b6d032597d_4.get()
        value_16 = _Cell(value_15)
        value_17 = _Vector([value_16], 1)
        local_t2p_l61_2f58a2b6a6_17 = _Cell(value_17)
        value_19 = local_t2p_l61_2f58a2b6a6_17
        value_20 = value_19
        value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_13, value_14, value_20, "normalizeServiceName", True, True)
        local_t2p_l62_b3013a9588_21 = value_21
        value_23 = local_t2p_l62_b3013a9588_21
        local_t2p_l57_b6d032597d_4._value = value_23
        local_t2p_l57_b6d032597d_4._state = 0
        value_24 = local_t2p_l62_b3013a9588_21
        value_25 = value_24
        value_26 = value_25
        value_27 = local_t2p_l58_6c79e4146d_6
        value_28 = local_t2p_l56_3eec12e389_3
        value_29 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_29 = value_29._value if not value_29._state else value_29.get()
        value_30 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_29, "symbols", "symbols", True)
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, "isolate", True)
        value_32 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_28, value_31, True)
        value_33 = local_t2p_l57_b6d032597d_4._value if not local_t2p_l57_b6d032597d_4._state else local_t2p_l57_b6d032597d_4.get()
        value_34 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_32, value_33, True)
        value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_27, value_34, True)
        value_36 = local_t2p_l59_1390630493_8
        value_37 = local_t2p_l56_3eec12e389_3
        value_38 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_38 = value_38._value if not value_38._state else value_38.get()
        value_39 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_38, "symbols", "symbols", True)
        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, "isolate", True)
        value_41 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_37, value_40, True)
        value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_36, value_41, True)
        value_43 = local_t2p_l60_9f8a8b22eb_10
        value_44 = local_t2p_l56_3eec12e389_3
        value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_44, "fiber", True)
        value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_43, value_45, True)
        while True:
            value_47 = True
            value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_47,))
            value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_48, True)
            value_50 = value_49
            if not value_50:
                break
            try:
                value_51 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "impl", True, True)
                local_t2p_l63_db453540ac_51 = value_51
                value_53 = local_t2p_l63_db453540ac_51
                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_53, value_54, True)
                value_56 = local_t2p_l60_9f8a8b22eb_10
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56, True)
                value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_57, "provisions", True)
                value_59 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_58, True)
                local_t2p_l64_adcd6ff785_59 = value_59
                value_61 = local_t2p_l64_adcd6ff785_59
                value_62 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_61, 0.0, True)
                local_t2p_l65_f9c133897b_62 = value_62
                value_64 = None
                try:
                    try:
                        def value_66():
                            nonlocal local_t2p_l56_3eec12e389_3, local_t2p_l65_f9c133897b_62
                            while True:
                                value_67 = local_t2p_l65_f9c133897b_62
                                value_68 = value_67 >= 0.0
                                value_69 = value_68
                                if not value_69:
                                    break
                                try:
                                    value_70 = local_t2p_l64_adcd6ff785_59
                                    value_71 = local_t2p_l65_f9c133897b_62
                                    value_72 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_70, value_71, True)
                                    local_t2p_l66_5e235f308e_72 = value_72
                                    value_74 = local_t2p_l66_5e235f308e_72
                                    value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_74, "name", True)
                                    value_76 = local_t2p_l57_b6d032597d_4._value if not local_t2p_l57_b6d032597d_4._state else local_t2p_l57_b6d032597d_4.get()
                                    value_77 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_75, value_76, True)
                                    value_78 = value_77
                                    value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_78,))
                                    local_t2p_l67_c324e1f797_79 = value_79
                                    value_81 = local_t2p_l67_c324e1f797_79
                                    value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_81, True)
                                    if value_82:
                                        value_84 = local_t2p_l66_5e235f308e_72
                                        value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_84, "ctx", True)
                                        value_86 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
                                        value_86 = value_86._value if not value_86._state else value_86.get()
                                        value_87 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_86, "symbols", "symbols", True)
                                        value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_87, "isolate", True)
                                        value_89 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_85, value_88, True)
                                        value_90 = local_t2p_l57_b6d032597d_4._value if not local_t2p_l57_b6d032597d_4._state else local_t2p_l57_b6d032597d_4.get()
                                        value_91 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_89, value_90, True)
                                        value_92 = local_t2p_l58_6c79e4146d_6
                                        value_93 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_92, True)
                                        value_94 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_91, value_93, True)
                                        value_95 = value_94
                                        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_95,))
                                        value_83 = value_96
                                    else:
                                        value_97 = local_t2p_l67_c324e1f797_79
                                        value_83 = value_97
                                    value_98 = value_83
                                    value_99 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_98, True)
                                    if value_99:
                                        value_100 = local_t2p_l66_5e235f308e_72
                                        local_t2p_l68_7c1e8a52bd_100 = value_100
                                        value_102 = local_t2p_l63_db453540ac_51
                                        value_103 = local_t2p_l68_7c1e8a52bd_100
                                        value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_102, value_103, True)
                                        value_105 = local_t2p_l68_7c1e8a52bd_100
                                        value_106 = value_105
                                        value_107 = value_106
                                    else:
                                        pass
                                except _Continue:
                                    pass
                                except _Break:
                                    break
                                try:
                                    value_108 = local_t2p_l64_adcd6ff785_59
                                    value_109 = local_t2p_l65_f9c133897b_62
                                    value_110 = value_109 + 1.0
                                    value_111 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_108, value_110, True)
                                    local_t2p_l65_f9c133897b_62 = value_111
                                except _Continue:
                                    continue
                                except _Break:
                                    break
                        value_66()
                    except _Thrown as value_65:
                        if value_65.type_key == "_exception_e18b50ad06c684":
                            local_t2p_l69_b7c6e616fa_111 = _Cell(value_65.value)
                            value_113 = None
                            try:
                                try:
                                    def value_115():
                                        nonlocal local_t2p_l56_3eec12e389_3, local_t2p_l65_f9c133897b_62
                                        value_116 = local_t2p_l64_adcd6ff785_59
                                        value_117 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_116, True)
                                    value_115()
                                except _Thrown as value_114:
                                    if value_114.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l70_df915044d4_117 = _Cell(value_114.value)
                                    else:
                                        raise
                            except BaseException as value_114:
                                value_113 = value_114
                            if not isinstance(value_113, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_113):
                                        pass
                                except BaseException as value_114:
                                    value_113 = value_114
                            if value_113 is not None:
                                raise value_113
                            value_119 = local_t2p_l69_b7c6e616fa_111._value if not local_t2p_l69_b7c6e616fa_111._state else local_t2p_l69_b7c6e616fa_111.get()
                            raise _Thrown("_exception_e18b50ad06c684", value_119, True)
                        else:
                            raise
                except BaseException as value_65:
                    value_64 = value_65
                if not isinstance(value_64, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_64):
                            def value_120():
                                nonlocal local_t2p_l56_3eec12e389_3, local_t2p_l65_f9c133897b_62
                                value_121 = local_t2p_l64_adcd6ff785_59
                                value_122 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_121, True)
                            value_120()
                    except BaseException as value_65:
                        value_64 = value_65
                if value_64 is not None:
                    raise value_64
                value_123 = local_t2p_l63_db453540ac_51
                value_124 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_123, True)
                value_125 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_124, True)
                if value_125:
                    def value_126():
                        nonlocal local_t2p_l56_3eec12e389_3
                        value_127 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        local_t2p_l71_410ee583b3_127 = value_127
                        value_129 = local_t2p_l71_410ee583b3_127
                        value_130 = local_t2p_l63_db453540ac_51
                        value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_130, True)
                        value_132 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_129, "impl", value_131, True)
                        value_133 = local_t2p_l71_410ee583b3_127
                        value_134 = value_133
                        return value_134
                    value_135 = value_126()
                    raise _Return(value_135)
                else:
                    pass
                while True:
                    value_136 = local_t2p_l59_1390630493_8
                    value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_136, True)
                    value_138 = local_t2p_l60_9f8a8b22eb_10
                    value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_138, True)
                    value_140 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_139, "ctx", True)
                    value_141 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
                    value_141 = value_141._value if not value_141._state else value_141.get()
                    value_142 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_141, "symbols", "symbols", True)
                    value_143 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_142, "isolate", True)
                    value_144 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_140, value_143, True)
                    value_145 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_137, value_144, True)
                    value_146 = not (value_145)
                    value_147 = value_146
                    value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_147,))
                    value_149 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_148, True)
                    value_150 = value_149
                    if not value_150:
                        break
                    try:
                        def value_151():
                            nonlocal local_t2p_l56_3eec12e389_3
                            value_152 = local_t2p_l59_1390630493_8
                            value_153 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_152, True)
                            value_154 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_153, True)
                            value_155 = not (value_154)
                            value_156 = value_155
                            value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_156,))
                            local_t2p_l72_8a8b358134_157 = value_157
                            value_159 = local_t2p_l72_8a8b358134_157
                            value_160 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_159, True)
                            if value_160:
                                value_162 = local_t2p_l72_8a8b358134_157
                                value_161 = value_162
                            else:
                                value_163 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                                local_t2p_l73_0c46b7f83c_163 = value_163
                                value_165 = local_t2p_l73_0c46b7f83c_163
                                value_166 = "hasOwn"
                                value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_166,))
                                value_168 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_165, value_167, True)
                                local_t2p_l74_dfd2936577_168 = value_168
                                value_170 = local_t2p_l73_0c46b7f83c_163
                                value_171 = local_t2p_l74_dfd2936577_168
                                value_172 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_170, value_171, True)
                                local_t2p_l75_8904cfc5f1_172 = value_172
                                value_174 = local_t2p_l75_8904cfc5f1_172
                                value_175 = local_t2p_l73_0c46b7f83c_163
                                value_176 = local_t2p_l74_dfd2936577_168
                                value_177 = local_t2p_l59_1390630493_8
                                value_178 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_177, True)
                                value_179 = _Cell(value_178)
                                value_180 = local_t2p_l57_b6d032597d_4._value if not local_t2p_l57_b6d032597d_4._state else local_t2p_l57_b6d032597d_4.get()
                                value_181 = _Cell(value_180)
                                value_182 = _Vector([value_179, value_181], 2)
                                local_t2p_l76_7abea40ec6_182 = _Cell(value_182)
                                value_184 = local_t2p_l76_7abea40ec6_182
                                value_185 = value_184
                                value_186 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_174, value_175, value_176, value_185, True)
                                value_187 = value_186
                                value_161 = value_187
                            value_188 = value_161
                            value_189 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_188, True)
                            if value_189:
                                value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                raise _Return(value_190)
                            else:
                                pass
                            value_191 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                            local_t2p_l77_93acd82ba8_191 = value_191
                            value_193 = local_t2p_l77_93acd82ba8_191
                            value_194 = "getPrototypeOf"
                            value_195 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_194,))
                            value_196 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_193, value_195, True)
                            local_t2p_l78_74f2c69a00_196 = value_196
                            value_198 = local_t2p_l77_93acd82ba8_191
                            value_199 = local_t2p_l78_74f2c69a00_196
                            value_200 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_198, value_199, True)
                            local_t2p_l79_e582939d8a_200 = value_200
                            value_202 = local_t2p_l79_e582939d8a_200
                            value_203 = local_t2p_l77_93acd82ba8_191
                            value_204 = local_t2p_l78_74f2c69a00_196
                            value_205 = local_t2p_l59_1390630493_8
                            value_206 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_205, True)
                            value_207 = _Cell(value_206)
                            value_208 = _Vector([value_207], 1)
                            local_t2p_l80_57d75c6e32_208 = _Cell(value_208)
                            value_210 = local_t2p_l80_57d75c6e32_208
                            value_211 = value_210
                            value_212 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_202, value_203, value_204, value_211, True)
                            value_213 = value_212
                            local_t2p_l81_ac80d6242e_213 = value_213
                            value_215 = local_t2p_l59_1390630493_8
                            value_216 = local_t2p_l81_ac80d6242e_213
                            value_217 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_215, value_216, True)
                            value_218 = local_t2p_l81_ac80d6242e_213
                            value_219 = value_218
                            value_220 = value_219
                        value_151()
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
                def value_221():
                    nonlocal local_t2p_l56_3eec12e389_3
                    value_222 = local_t2p_l60_9f8a8b22eb_10
                    value_223 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_222, True)
                    value_224 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_223, "committed", True)
                    local_t2p_l82_620cd159b2_224 = value_224
                    value_226 = local_t2p_l82_620cd159b2_224
                    value_227 = value_226.tag
                    value_228 = value_227 == 0
                    value_229 = value_228
                    if not value_228:
                        value_230 = local_t2p_l82_620cd159b2_224
                        value_231 = value_230.tag
                        value_232 = value_231 == 1
                        value_229 = value_232
                    if value_229:
                        value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_233 = value_234
                    else:
                        value_235 = local_t2p_l82_620cd159b2_224
                        value_236 = local_t2p_l57_b6d032597d_4._value if not local_t2p_l57_b6d032597d_4._state else local_t2p_l57_b6d032597d_4.get()
                        value_237 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_235, value_236, True)
                        value_233 = value_237
                    value_238 = value_233
                    return value_238
                value_239 = value_221()
                local_t2p_l83_8862fa430a_239 = value_239
                value_241 = local_t2p_l63_db453540ac_51
                value_242 = local_t2p_l83_8862fa430a_239
                value_243 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_241, value_242, True)
                value_244 = local_t2p_l83_8862fa430a_239
                value_245 = value_244
                value_246 = value_245
                value_247 = local_t2p_l63_db453540ac_51
                value_248 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_247, True)
                local_t2p_l84_b80febd6a6_248 = value_248
                value_250 = local_t2p_l84_b80febd6a6_248
                value_251 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_250, True)
                if value_251:
                    value_253 = local_t2p_l84_b80febd6a6_248
                    value_252 = value_253
                else:
                    value_254 = local_t2p_l60_9f8a8b22eb_10
                    value_255 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_254, True)
                    value_256 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_255, "inject", True)
                    value_257 = local_t2p_l57_b6d032597d_4._value if not local_t2p_l57_b6d032597d_4._state else local_t2p_l57_b6d032597d_4.get()
                    value_258 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_256, value_257, True)
                    value_259 = value_258
                    value_260 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_259,))
                    value_252 = value_260
                value_261 = value_252
                value_262 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_261, True)
                if value_262:
                    def value_263():
                        nonlocal local_t2p_l56_3eec12e389_3
                        value_264 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        local_t2p_l85_d19e62c43f_264 = value_264
                        value_266 = local_t2p_l85_d19e62c43f_264
                        value_267 = local_t2p_l60_9f8a8b22eb_10
                        value_268 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_267, True)
                        value_269 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_266, "fiber", value_268, True)
                        value_270 = local_t2p_l85_d19e62c43f_264
                        value_271 = local_t2p_l63_db453540ac_51
                        value_272 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_271, True)
                        value_273 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_270, "impl", value_272, True)
                        value_274 = local_t2p_l85_d19e62c43f_264
                        value_275 = value_274
                        return value_275
                    value_276 = value_263()
                    raise _Return(value_276)
                else:
                    pass
                value_277 = local_t2p_l60_9f8a8b22eb_10
                value_278 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_277, True)
                value_279 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_278, "runtime", True)
                value_280 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_279, True)
                value_281 = not (value_280)
                value_282 = value_281
                value_283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_282,))
                value_284 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_283, True)
                if value_284:
                    value_285 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    raise _Return(value_285)
                else:
                    pass
                value_286 = local_t2p_l60_9f8a8b22eb_10
                value_287 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_286, True)
                value_288 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_287, "parent", True)
                value_289 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_288, "fiber", True)
                local_t2p_l86_e42fdd540d_289 = value_289
                value_291 = local_t2p_l60_9f8a8b22eb_10
                value_292 = local_t2p_l86_e42fdd540d_289
                value_293 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_291, value_292, True)
                value_294 = local_t2p_l86_e42fdd540d_289
                value_295 = value_294
                value_296 = value_295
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
        value_297 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_297)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_method__d2f2695081 = False
def fn_vendor_cordis_src_reflect_ts_t2p_method__d2f2695081(state, local_t2p_l105_94afa48e74_0, local_t2p_l106_ce297db04e_1, local_t2p_l107_4e12ac27c8_2, local_t2p_l108_d9cd7b3475_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_method__d2f2695081"
    if not _by_value:
        local_t2p_l106_ce297db04e_1 = local_t2p_l106_ce297db04e_1._value if not local_t2p_l106_ce297db04e_1._state else local_t2p_l106_ce297db04e_1.get()
        local_t2p_l107_4e12ac27c8_2 = local_t2p_l107_4e12ac27c8_2._value if not local_t2p_l107_4e12ac27c8_2._state else local_t2p_l107_4e12ac27c8_2.get()
        local_t2p_l108_d9cd7b3475_3 = local_t2p_l108_d9cd7b3475_3._value if not local_t2p_l108_d9cd7b3475_3._state else local_t2p_l108_d9cd7b3475_3.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__d2f2695081, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_abed5a0c2429, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__d2f2695081:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_5 as unit_abed5a0c2429
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__d2f2695081 = True
    try:
        value_5 = local_t2p_l108_d9cd7b3475_3
        value_6 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_6, "symbols", "symbols", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "original", True)
        value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_5, value_8, True)
        value_10 = value_9
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_11, True)
        if value_12:
            value_13 = local_t2p_l107_4e12ac27c8_2
            return value_13
        else:
            pass
        def value_14():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_14()
            return _Function(unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501, invoke, clone, state._function_code(unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501), (state, ))
        value_15 = value_14()
        value_16 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_reflect_ts:4118", "isSpecialProperty", 1.0, "", True, True, value_15, True)
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_18 = local_t2p_l108_d9cd7b3475_3
        value_19 = _Cell(value_18)
        value_20 = _Vector([value_19], 1)
        local_t2p_l109_9cb708f1bd_20 = _Cell(value_20)
        value_22 = local_t2p_l109_9cb708f1bd_20
        value_23 = value_22
        value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_16, value_17, value_23, "isSpecialProperty", True, True)
        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_24, True)
        if value_25:
            value_26 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
            local_t2p_l110_ea352cdc7a_26 = value_26
            value_28 = local_t2p_l110_ea352cdc7a_26
            value_29 = "get"
            value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
            value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_28, value_30, True)
            local_t2p_l111_90fcc95819_31 = value_31
            value_33 = local_t2p_l110_ea352cdc7a_26
            value_34 = local_t2p_l111_90fcc95819_31
            value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_33, value_34, True)
            local_t2p_l112_d2555c70f0_35 = value_35
            value_37 = local_t2p_l112_d2555c70f0_35
            value_38 = local_t2p_l110_ea352cdc7a_26
            value_39 = local_t2p_l111_90fcc95819_31
            value_40 = local_t2p_l107_4e12ac27c8_2
            value_41 = _Cell(value_40)
            value_42 = local_t2p_l108_d9cd7b3475_3
            value_43 = _Cell(value_42)
            value_44 = _Vector([value_41, value_43], 2)
            local_t2p_l113_2af19f2002_44 = _Cell(value_44)
            value_46 = local_t2p_l113_2af19f2002_44
            value_47 = value_46
            value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_37, value_38, value_39, value_47, True)
            value_49 = value_48
            return value_49
        else:
            pass
        value_50 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l114_c1b047f1d0_50 = value_50
        value_52 = local_t2p_l114_c1b047f1d0_50
        value_53 = "get"
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
        value_55 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_52, value_54, True)
        local_t2p_l115_7d3eede67d_55 = value_55
        value_57 = local_t2p_l114_c1b047f1d0_50
        value_58 = local_t2p_l115_7d3eede67d_55
        value_59 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_57, value_58, True)
        local_t2p_l116_1b5eaeac14_59 = value_59
        value_61 = local_t2p_l116_1b5eaeac14_59
        value_62 = local_t2p_l114_c1b047f1d0_50
        value_63 = local_t2p_l115_7d3eede67d_55
        value_64 = local_t2p_l106_ce297db04e_1
        value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_64, "ctx", True)
        value_66 = _Cell(value_65)
        value_67 = local_t2p_l106_ce297db04e_1
        value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_67, "prefix", True)
        value_69 = local_t2p_l108_d9cd7b3475_3
        value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_68, value_69, True)
        value_71 = _Cell(value_70)
        value_72 = _Vector([value_66, value_71], 2)
        local_t2p_l117_eddef7ff3e_72 = _Cell(value_72)
        value_74 = local_t2p_l117_eddef7ff3e_72
        value_75 = value_74
        value_76 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_61, value_62, value_63, value_75, True)
        value_77 = value_76
        return value_77
        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_78
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_45_f522da3a7f = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_45_f522da3a7f(state, local_t2p_l118_0f6ac37989_0, local_t2p_l119_ee62bc8e3f_1, local_t2p_l120_83e9545801_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_45_f522da3a7f"
    if not _by_value:
        local_t2p_l118_0f6ac37989_0 = local_t2p_l118_0f6ac37989_0._value if not local_t2p_l118_0f6ac37989_0._state else local_t2p_l118_0f6ac37989_0.get()
        local_t2p_l119_ee62bc8e3f_1 = local_t2p_l119_ee62bc8e3f_1._value if not local_t2p_l119_ee62bc8e3f_1._state else local_t2p_l119_ee62bc8e3f_1.get()
        local_t2p_l120_83e9545801_2 = local_t2p_l120_83e9545801_2._value if not local_t2p_l120_83e9545801_2._state else local_t2p_l120_83e9545801_2.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_45_f522da3a7f, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_45_f522da3a7f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_45_f522da3a7f = True
    try:
        value_4 = local_t2p_l118_0f6ac37989_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l119_ee62bc8e3f_1
        value_7 = local_t2p_l120_83e9545801_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = local_t2p_l120_83e9545801_2
        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, 1.0, True)
        value_11 = fn_vendor_cordis_src_reflect_ts_t2p_method__d2f2695081(state, value_5, value_6, value_8, value_10, True)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_49_4b511d5c39 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_49_4b511d5c39(state, local_t2p_l147_f90dc91665_0, local_t2p_l148_6d4368a803_1, local_t2p_l149_a3697c3e83_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_49_4b511d5c39"
    if not _by_value:
        local_t2p_l147_f90dc91665_0 = local_t2p_l147_f90dc91665_0._value if not local_t2p_l147_f90dc91665_0._state else local_t2p_l147_f90dc91665_0.get()
        local_t2p_l148_6d4368a803_1 = local_t2p_l148_6d4368a803_1._value if not local_t2p_l148_6d4368a803_1._state else local_t2p_l148_6d4368a803_1.get()
        local_t2p_l149_a3697c3e83_2 = local_t2p_l149_a3697c3e83_2._value if not local_t2p_l149_a3697c3e83_2._state else local_t2p_l149_a3697c3e83_2.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_49_4b511d5c39, unit_238e0cd6cc14, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_49_4b511d5c39:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_e as unit_238e0cd6cc14
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_49_4b511d5c39 = True
    try:
        value_4 = local_t2p_l147_f90dc91665_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l148_6d4368a803_1
        value_7 = local_t2p_l149_a3697c3e83_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = local_t2p_l149_a3697c3e83_2
        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_9, 1.0, True)
        value_11 = unit_238e0cd6cc14.fn_vendor_cordis_src_reflect_ts_t2p_method__c84e9d6efb(state, value_5, value_6, value_8, value_10, True)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_13_4224c041da = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_13_4224c041da(state, local_t2p_l504_6040cb87d3_0, local_t2p_l505_c54c4e8bce_1, local_t2p_l506_edb8dfdf9f_2, local_t2p_l507_974132fc1e_3, local_t2p_l508_c00033ee7a_4, local_t2p_l509_30ff9f5cf5_5, local_t2p_l510_f728cb540b_6, local_t2p_l511_fda375da5f_7, local_t2p_l512_06d1e42187_8, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_13_4224c041da"
    if not _by_value:
        local_t2p_l504_6040cb87d3_0 = local_t2p_l504_6040cb87d3_0._value if not local_t2p_l504_6040cb87d3_0._state else local_t2p_l504_6040cb87d3_0.get()
        local_t2p_l505_c54c4e8bce_1 = local_t2p_l505_c54c4e8bce_1._value if not local_t2p_l505_c54c4e8bce_1._state else local_t2p_l505_c54c4e8bce_1.get()
        local_t2p_l506_edb8dfdf9f_2 = local_t2p_l506_edb8dfdf9f_2._value if not local_t2p_l506_edb8dfdf9f_2._state else local_t2p_l506_edb8dfdf9f_2.get()
        local_t2p_l507_974132fc1e_3 = local_t2p_l507_974132fc1e_3._value if not local_t2p_l507_974132fc1e_3._state else local_t2p_l507_974132fc1e_3.get()
        local_t2p_l508_c00033ee7a_4 = local_t2p_l508_c00033ee7a_4._value if not local_t2p_l508_c00033ee7a_4._state else local_t2p_l508_c00033ee7a_4.get()
        local_t2p_l509_30ff9f5cf5_5 = local_t2p_l509_30ff9f5cf5_5._value if not local_t2p_l509_30ff9f5cf5_5._state else local_t2p_l509_30ff9f5cf5_5.get()
        local_t2p_l510_f728cb540b_6 = local_t2p_l510_f728cb540b_6._value if not local_t2p_l510_f728cb540b_6._state else local_t2p_l510_f728cb540b_6.get()
        local_t2p_l512_06d1e42187_8 = local_t2p_l512_06d1e42187_8._value if not local_t2p_l512_06d1e42187_8._state else local_t2p_l512_06d1e42187_8.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_13_4224c041da, unit_633a2436f9b6
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_13_4224c041da:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_b as unit_633a2436f9b6
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_13_4224c041da = True
    try:
        value_10 = local_t2p_l504_6040cb87d3_0
        value_11 = local_t2p_l505_c54c4e8bce_1
        value_12 = local_t2p_l506_edb8dfdf9f_2
        value_13 = local_t2p_l507_974132fc1e_3
        value_14 = local_t2p_l508_c00033ee7a_4
        value_15 = local_t2p_l512_06d1e42187_8
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l509_30ff9f5cf5_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l510_f728cb540b_6
        value_20 = _Cell(value_19)
        value_21 = unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_fn_1362_04548a0c8d(state, value_10, value_11, value_12, value_13, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_method__ac88a55dfe = False
def fn_vendor_cordis_src_reflect_ts_t2p_method__ac88a55dfe(state, local_t2p_l513_e75f8ec5d5_0, local_t2p_l514_a1b60fd3d9_1, local_t2p_l515_5a7553e71f_2, local_t2p_l516_ae30b01bc5_3, local_t2p_l517_0d317d136f_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_method__ac88a55dfe"
    if not _by_value:
        local_t2p_l513_e75f8ec5d5_0 = local_t2p_l513_e75f8ec5d5_0._value if not local_t2p_l513_e75f8ec5d5_0._state else local_t2p_l513_e75f8ec5d5_0.get()
        local_t2p_l514_a1b60fd3d9_1 = local_t2p_l514_a1b60fd3d9_1._value if not local_t2p_l514_a1b60fd3d9_1._state else local_t2p_l514_a1b60fd3d9_1.get()
        local_t2p_l516_ae30b01bc5_3 = local_t2p_l516_ae30b01bc5_3._value if not local_t2p_l516_ae30b01bc5_3._state else local_t2p_l516_ae30b01bc5_3.get()
        local_t2p_l517_0d317d136f_4 = local_t2p_l517_0d317d136f_4._value if not local_t2p_l517_0d317d136f_4._state else local_t2p_l517_0d317d136f_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__ac88a55dfe, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__ac88a55dfe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__ac88a55dfe = True
    try:
        value_6 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_6, "normalizeServiceName", "normalizeServiceName", True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l515_5a7553e71f_2._value if not local_t2p_l515_5a7553e71f_2._state else local_t2p_l515_5a7553e71f_2.get()
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_10], 1)
        local_t2p_l518_0660c091ee_11 = _Cell(value_11)
        value_13 = local_t2p_l518_0660c091ee_11
        value_14 = value_13
        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_14, "normalizeServiceName", True, True)
        local_t2p_l519_8cffd8b1b1_15 = value_15
        value_17 = local_t2p_l519_8cffd8b1b1_15
        local_t2p_l515_5a7553e71f_2._value = value_17
        local_t2p_l515_5a7553e71f_2._state = 0
        value_18 = local_t2p_l519_8cffd8b1b1_15
        value_19 = value_18
        value_20 = value_19
        value_21 = local_t2p_l514_a1b60fd3d9_1
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "ctx", True)
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "fiber", True)
        local_t2p_l520_24a0ed1c81_23 = value_23
        value_25 = local_t2p_l520_24a0ed1c81_23
        value_26 = "effect"
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
        value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_25, value_27, True)
        local_t2p_l521_fb7dbd9e24_28 = value_28
        value_30 = local_t2p_l520_24a0ed1c81_23
        value_31 = local_t2p_l521_fb7dbd9e24_28
        value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_30, value_31, True)
        local_t2p_l522_60f1e343f3_32 = value_32
        value_34 = local_t2p_l522_60f1e343f3_32
        value_35 = local_t2p_l520_24a0ed1c81_23
        value_36 = local_t2p_l521_fb7dbd9e24_28
        value_37 = local_t2p_l513_e75f8ec5d5_0
        value_38 = _Cell(value_37)
        value_39 = local_t2p_l514_a1b60fd3d9_1
        value_40 = _Cell(value_39)
        value_41 = local_t2p_l515_5a7553e71f_2
        value_42 = _Cell(value_41)
        value_43 = local_t2p_l516_ae30b01bc5_3
        value_44 = _Cell(value_43)
        value_45 = local_t2p_l517_0d317d136f_4
        value_46 = _Cell(value_45)
        def value_47(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5, argument6, argument7, argument8):
                return fn_vendor_cordis_src_reflect_ts_t2p_call_13_4224c041da(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
            def clone():
                value_48 = capture0._value if not capture0._state else capture0.get()
                value_49 = _Cell(value_48)
                value_50 = capture1._value if not capture1._state else capture1.get()
                value_51 = _storage._copy_e18b50ad06c684(value_50, True)
                value_52 = _Cell(value_51)
                value_53 = capture2._value if not capture2._state else capture2.get()
                value_54 = _Cell(value_53)
                value_55 = capture3._value if not capture3._state else capture3.get()
                value_56 = _storage._copy_e18b50ad06c684(value_55, True)
                value_57 = _Cell(value_56)
                value_58 = capture4._value if not capture4._state else capture4.get()
                value_59 = _storage._copy_e18b50ad06c684(value_58, True)
                value_60 = _Cell(value_59)
                return value_47(value_49, value_52, value_54, value_57, value_60)
            return _Function(fn_vendor_cordis_src_reflect_ts_t2p_call_13_4224c041da, invoke, clone, state._function_code(fn_vendor_cordis_src_reflect_ts_t2p_call_13_4224c041da), (state, capture0, capture1, capture2, capture3, capture4,))
        value_61 = value_47(value_38, value_40, value_42, value_44, value_46)
        value_62 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_61, True)
        value_63 = _Cell(value_62)
        value_64 = "ctx.provide("
        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
        value_66 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
        local_t2p_l523_dc52ff6926_66 = value_66
        value_68 = local_t2p_l523_dc52ff6926_66
        value_69 = "stringify"
        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
        value_71 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_68, value_70, True)
        local_t2p_l524_fe15ee999e_71 = value_71
        value_73 = local_t2p_l523_dc52ff6926_66
        value_74 = local_t2p_l524_fe15ee999e_71
        value_75 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_73, value_74, True)
        local_t2p_l525_a3d70e171d_75 = value_75
        value_77 = local_t2p_l525_a3d70e171d_75
        value_78 = local_t2p_l523_dc52ff6926_66
        value_79 = local_t2p_l524_fe15ee999e_71
        value_80 = local_t2p_l515_5a7553e71f_2._value if not local_t2p_l515_5a7553e71f_2._state else local_t2p_l515_5a7553e71f_2.get()
        value_81 = _Cell(value_80)
        value_82 = _Vector([value_81], 1)
        local_t2p_l526_573d1a5220_82 = _Cell(value_82)
        value_84 = local_t2p_l526_573d1a5220_82
        value_85 = value_84
        value_86 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_77, value_78, value_79, value_85, True)
        value_87 = value_86
        value_88 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_87, True)
        value_89 = ")"
        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
        value_91 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_88, value_90, True)
        value_92 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_65, value_91, True)
        value_93 = _Cell(value_92)
        value_94 = _Vector([value_63, value_93], 2)
        local_t2p_l527_e0c5459c24_94 = _Cell(value_94)
        value_96 = local_t2p_l527_e0c5459c24_94
        value_97 = value_96
        value_98 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_34, value_35, value_36, value_97, True)
        value_99 = value_98
        return value_99
        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_100
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_863c5cf279 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_16_863c5cf279(state, local_t2p_l631_a651988f89_0, local_t2p_l632_8be0073996_1, local_t2p_l633_e0a42c7c9f_2, local_t2p_l634_a026369f9e_3, local_t2p_l635_82f0ee5a18_4, local_t2p_l636_6650c94c34_5, local_t2p_l637_47b830c661_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_16_863c5cf279"
    if not _by_value:
        local_t2p_l631_a651988f89_0 = local_t2p_l631_a651988f89_0._value if not local_t2p_l631_a651988f89_0._state else local_t2p_l631_a651988f89_0.get()
        local_t2p_l632_8be0073996_1 = local_t2p_l632_8be0073996_1._value if not local_t2p_l632_8be0073996_1._state else local_t2p_l632_8be0073996_1.get()
        local_t2p_l633_e0a42c7c9f_2 = local_t2p_l633_e0a42c7c9f_2._value if not local_t2p_l633_e0a42c7c9f_2._state else local_t2p_l633_e0a42c7c9f_2.get()
        local_t2p_l634_a026369f9e_3 = local_t2p_l634_a026369f9e_3._value if not local_t2p_l634_a026369f9e_3._state else local_t2p_l634_a026369f9e_3.get()
        local_t2p_l635_82f0ee5a18_4 = local_t2p_l635_82f0ee5a18_4._value if not local_t2p_l635_82f0ee5a18_4._state else local_t2p_l635_82f0ee5a18_4.get()
        local_t2p_l637_47b830c661_6 = local_t2p_l637_47b830c661_6._value if not local_t2p_l637_47b830c661_6._state else local_t2p_l637_47b830c661_6.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_863c5cf279, unit_e52c2eb7c37a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_863c5cf279:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_3 as unit_e52c2eb7c37a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_863c5cf279 = True
    try:
        value_8 = local_t2p_l631_a651988f89_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l632_8be0073996_1
        value_11 = local_t2p_l633_e0a42c7c9f_2
        value_12 = local_t2p_l637_47b830c661_6
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l634_a026369f9e_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l635_82f0ee5a18_4
        value_17 = _Cell(value_16)
        value_18 = unit_e52c2eb7c37a.fn_vendor_cordis_src_reflect_ts_t2p_fn_1692_3789df4694(state, value_9, value_10, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1734_4a889a3026 = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_1734_4a889a3026(state, local_t2p_l675_4094721b58_0, local_t2p_l676_0cbaeab165_1, local_t2p_l677_94601467aa_2, local_t2p_l678_6c87c6a3ff_3, local_t2p_l679_59386d15de_4, local_t2p_l680_60d4bff0cf_5, local_t2p_l681_68a5fc9c41_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_1734_4a889a3026"
    if not _by_value:
        local_t2p_l676_0cbaeab165_1 = local_t2p_l676_0cbaeab165_1._value if not local_t2p_l676_0cbaeab165_1._state else local_t2p_l676_0cbaeab165_1.get()
        local_t2p_l677_94601467aa_2 = local_t2p_l677_94601467aa_2._value if not local_t2p_l677_94601467aa_2._state else local_t2p_l677_94601467aa_2.get()
        local_t2p_l681_68a5fc9c41_6 = local_t2p_l681_68a5fc9c41_6._value if not local_t2p_l681_68a5fc9c41_6._state else local_t2p_l681_68a5fc9c41_6.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1734_4a889a3026, unit_73e301235121, unit_9cf40e83cb9a, unit_a28d0c353178, unit_b692c8740207, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1734_4a889a3026:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src import reflect_63f86ea8d6 as unit_b692c8740207
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1734_4a889a3026 = True
    try:
        value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Proxy", True, True)
        value_9 = local_t2p_l676_0cbaeab165_1
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9, True)
        value_11 = _Cell(value_10)
        value_12 = state.global_vendor_cordis_src_reflect_ts_NamespaceHa_b9c0c29c43
        value_12 = value_12._value if not value_12._state else value_12.get()
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_12, "NamespaceHandler", True)
        value_14 = local_t2p_l681_68a5fc9c41_6
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l677_94601467aa_2
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16, True)
        value_18 = _Cell(value_17)
        value_19 = _Vector([value_15, value_18], 2)
        local_t2p_l682_ba80ab6d2f_19 = _Cell(value_19)
        value_21 = local_t2p_l682_ba80ab6d2f_19
        value_22 = value_21
        value_23 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_13, value_22, True)
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_11, value_24], 2)
        local_t2p_l683_80b808841d_25 = _Cell(value_25)
        value_27 = local_t2p_l683_80b808841d_25
        value_28 = value_27
        value_29 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_8, value_28, True)
        return value_29
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_30
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_54d00451e6 = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_54d00451e6(state, local_t2p_l876_47a0f54ff9_0, local_t2p_l877_419d30831f_1, local_t2p_l878_8a378dbd45_2, local_t2p_l879_00509f165a_3, local_t2p_l880_52670afae0_4, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_54d00451e6"
    if not _by_value:
        local_t2p_l876_47a0f54ff9_0 = local_t2p_l876_47a0f54ff9_0._value if not local_t2p_l876_47a0f54ff9_0._state else local_t2p_l876_47a0f54ff9_0.get()
        local_t2p_l877_419d30831f_1 = local_t2p_l877_419d30831f_1._value if not local_t2p_l877_419d30831f_1._state else local_t2p_l877_419d30831f_1.get()
        local_t2p_l878_8a378dbd45_2 = local_t2p_l878_8a378dbd45_2._value if not local_t2p_l878_8a378dbd45_2._state else local_t2p_l878_8a378dbd45_2.get()
        local_t2p_l879_00509f165a_3 = local_t2p_l879_00509f165a_3._value if not local_t2p_l879_00509f165a_3._state else local_t2p_l879_00509f165a_3.get()
        local_t2p_l880_52670afae0_4 = local_t2p_l880_52670afae0_4._value if not local_t2p_l880_52670afae0_4._state else local_t2p_l880_52670afae0_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_54d00451e6, unit_a28d0c353178, unit_eadacdd80e84
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_54d00451e6:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_a as unit_eadacdd80e84
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_54d00451e6 = True
    try:
        value_6 = local_t2p_l880_52670afae0_4
        value_7 = local_t2p_l880_52670afae0_4
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7, True)
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_6, "entries_17914", value_8, True)
        value_10 = local_t2p_l880_52670afae0_4
        value_11 = local_t2p_l876_47a0f54ff9_0
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l877_419d30831f_1
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l878_8a378dbd45_2
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l879_00509f165a_3
        value_18 = _Cell(value_17)
        def value_19(capture0, capture1, capture2, capture3):
            def invoke(argument4):
                return unit_eadacdd80e84.fn_vendor_cordis_src_reflect_ts_t2p_generat_6528072db3(state, capture0, capture1, capture2, capture3, _Cell(argument4))
            def clone():
                value_20 = capture0._value if not capture0._state else capture0.get()
                value_21 = _storage._copy_e18b50ad06c684(value_20, True)
                value_22 = _Cell(value_21)
                value_23 = capture1._value if not capture1._state else capture1.get()
                value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                value_25 = _Cell(value_24)
                value_26 = capture2._value if not capture2._state else capture2.get()
                value_27 = _Cell(value_26)
                value_28 = capture3._value if not capture3._state else capture3.get()
                value_29 = _Cell(value_28)
                return value_19(value_22, value_25, value_27, value_29)
            return _Function(unit_eadacdd80e84.fn_vendor_cordis_src_reflect_ts_t2p_generat_6528072db3, invoke, clone, state._function_code(unit_eadacdd80e84.fn_vendor_cordis_src_reflect_ts_t2p_generat_6528072db3), (state, capture0, capture1, capture2, capture3,))
        value_30 = value_19(value_12, value_14, value_16, value_18)
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_30, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_19_301f6c9fe8 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_19_301f6c9fe8(state, local_t2p_l1029_2426763fb3_0, local_t2p_l1030_27ce635381_1, local_t2p_l1031_6529ea265b_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_19_301f6c9fe8"
    if not _by_value:
        local_t2p_l1029_2426763fb3_0 = local_t2p_l1029_2426763fb3_0._value if not local_t2p_l1029_2426763fb3_0._state else local_t2p_l1029_2426763fb3_0.get()
        local_t2p_l1030_27ce635381_1 = local_t2p_l1030_27ce635381_1._value if not local_t2p_l1030_27ce635381_1._state else local_t2p_l1030_27ce635381_1.get()
        local_t2p_l1031_6529ea265b_2 = local_t2p_l1031_6529ea265b_2._value if not local_t2p_l1031_6529ea265b_2._state else local_t2p_l1031_6529ea265b_2.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_19_301f6c9fe8, unit_51fda80c043a, unit_e52c2eb7c37a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_19_301f6c9fe8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_3 as unit_e52c2eb7c37a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_19_301f6c9fe8 = True
    try:
        value_4 = local_t2p_l1029_2426763fb3_0
        value_5 = local_t2p_l1030_27ce635381_1
        value_6 = local_t2p_l1031_6529ea265b_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = unit_e52c2eb7c37a.fn_vendor_cordis_src_reflect_ts_t2p_method__9b6d29ed7b(state, value_4, value_5, value_7, True)
        return value_8
        return None
    except _Return as returned:
        return returned.value
