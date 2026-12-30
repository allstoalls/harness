# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_9883_eefcf1f693 = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_9883_eefcf1f693(state, local_t2p_l263_8a9df07565_0, local_t2p_l264_f5e4a8caf5_1, local_t2p_l265_b22032509d_2, local_t2p_l266_fee92970db_3, local_t2p_l267_652bd99482_4, local_t2p_l268_7121389634_5, local_t2p_l269_2fffba3d24_6, local_t2p_l270_e75ef8568a_7, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_9883_eefcf1f693"
    if not _by_value:
        local_t2p_l263_8a9df07565_0 = local_t2p_l263_8a9df07565_0._value if not local_t2p_l263_8a9df07565_0._state else local_t2p_l263_8a9df07565_0.get()
        local_t2p_l267_652bd99482_4 = local_t2p_l267_652bd99482_4._value if not local_t2p_l267_652bd99482_4._state else local_t2p_l267_652bd99482_4.get()
        local_t2p_l268_7121389634_5 = local_t2p_l268_7121389634_5._value if not local_t2p_l268_7121389634_5._state else local_t2p_l268_7121389634_5.get()
        local_t2p_l269_2fffba3d24_6 = local_t2p_l269_2fffba3d24_6._value if not local_t2p_l269_2fffba3d24_6._state else local_t2p_l269_2fffba3d24_6.get()
        local_t2p_l270_e75ef8568a_7 = local_t2p_l270_e75ef8568a_7._value if not local_t2p_l270_e75ef8568a_7._state else local_t2p_l270_e75ef8568a_7.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_9883_eefcf1f693, unit_17c2fe8cd71e, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_621a3ceec29a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_abed5a0c2429, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_9883_eefcf1f693:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_2 as unit_17c2fe8cd71e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_0 as unit_621a3ceec29a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_5 as unit_abed5a0c2429
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_9883_eefcf1f693 = True
    try:
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "name", False, True)
        local_t2p_l271_bf8de92c10_9 = value_9
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "error", False, True)
        local_t2p_l272_de3e04135b_11 = value_11
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "def", False, True)
        local_t2p_l273_599ca134c8_13 = value_13
        def value_15():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_15()
            return _Function(unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501, invoke, clone, state._function_code(unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501), (state, ))
        value_16 = value_15()
        value_17 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_reflect_ts:4118", "isSpecialProperty", 1.0, "", True, True, value_16, True)
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_19 = local_t2p_l268_7121389634_5
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_20], 1)
        local_t2p_l274_814c01004e_21 = _Cell(value_21)
        value_23 = local_t2p_l274_814c01004e_21
        value_24 = value_23
        value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_17, value_18, value_24, "isSpecialProperty", True, True)
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_25, True)
        if value_26:
            value_27 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
            local_t2p_l275_13f950b6f8_27 = value_27
            value_29 = local_t2p_l275_13f950b6f8_27
            value_30 = "set"
            value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
            value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
            local_t2p_l276_55f02fefb6_32 = value_32
            value_34 = local_t2p_l275_13f950b6f8_27
            value_35 = local_t2p_l276_55f02fefb6_32
            value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
            local_t2p_l277_0aa4415d08_36 = value_36
            value_38 = local_t2p_l277_0aa4415d08_36
            value_39 = local_t2p_l275_13f950b6f8_27
            value_40 = local_t2p_l276_55f02fefb6_32
            value_41 = local_t2p_l267_652bd99482_4
            value_42 = _Cell(value_41)
            value_43 = local_t2p_l268_7121389634_5
            value_44 = _Cell(value_43)
            value_45 = local_t2p_l269_2fffba3d24_6
            value_46 = _Cell(value_45)
            value_47 = local_t2p_l270_e75ef8568a_7
            value_48 = _Cell(value_47)
            value_49 = _Vector([value_42, value_44, value_46, value_48], 4)
            local_t2p_l278_ed361bf816_49 = _Cell(value_49)
            value_51 = local_t2p_l278_ed361bf816_49
            value_52 = value_51
            value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_52, True)
            value_54 = value_53
            raise _Return(value_54)
        else:
            pass
        value_55 = local_t2p_l271_bf8de92c10_9
        value_56 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_56 = value_56._value if not value_56._state else value_56.get()
        value_57 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_56, "normalizeServiceName", "normalizeServiceName", True)
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_59 = local_t2p_l268_7121389634_5
        value_60 = _Cell(value_59)
        value_61 = _Vector([value_60], 1)
        local_t2p_l279_6d31a1df08_61 = _Cell(value_61)
        value_63 = local_t2p_l279_6d31a1df08_61
        value_64 = value_63
        value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_57, value_58, value_64, "normalizeServiceName", True, True)
        value_66 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_55, value_65, True)
        value_67 = local_t2p_l272_de3e04135b_11
        def value_68():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_3db376bd3c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_68()
            return _Function(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_3db376bd3c, invoke, clone, state._function_code(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_3db376bd3c), (state, ))
        value_69 = value_68()
        value_70 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_reflect_ts:3809", "createAccessError", 1.0, "", True, True, value_69, True)
        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_72 = "cannot set property \""
        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
        value_74 = local_t2p_l271_bf8de92c10_9
        value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_74, True)
        value_76 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_75, True)
        value_77 = "\" without provide"
        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
        value_79 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_76, value_78, True)
        value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_73, value_79, True)
        value_81 = _Cell(value_80)
        value_82 = _Vector([value_81], 1)
        local_t2p_l280_ccb2842d97_82 = _Cell(value_82)
        value_84 = local_t2p_l280_ccb2842d97_82
        value_85 = value_84
        value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_70, value_71, value_85, "createAccessError", True, True)
        value_87 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_67, value_86, True)
        value_88 = local_t2p_l273_599ca134c8_13
        value_89 = local_t2p_l267_652bd99482_4
        value_90 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_89, "reflect", True)
        value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_90, "props", True)
        value_92 = local_t2p_l271_bf8de92c10_9
        value_93 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_92, True)
        value_94 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_91, value_93, True)
        value_95 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_88, value_94, True)
        value_96 = local_t2p_l273_599ca134c8_13
        value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_96, True)
        value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_97, True)
        value_99 = not (value_98)
        value_100 = value_99
        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_100,))
        value_102 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_101, True)
        if value_102:
            value_103 = local_t2p_l270_e75ef8568a_7
            value_104 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_103, "fiber", True)
            value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_104, "runtime", True)
            value_106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_105, True)
            value_107 = not (value_106)
            value_108 = value_107
            value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_108,))
            value_110 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_109, True)
            if value_110:
                value_111 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
                local_t2p_l281_864fd093f5_111 = value_111
                value_113 = local_t2p_l281_864fd093f5_111
                value_114 = "set"
                value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_114,))
                value_116 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_113, value_115, True)
                local_t2p_l282_eccd916f33_116 = value_116
                value_118 = local_t2p_l281_864fd093f5_111
                value_119 = local_t2p_l282_eccd916f33_116
                value_120 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_118, value_119, True)
                local_t2p_l283_a60f7df81f_120 = value_120
                value_122 = local_t2p_l283_a60f7df81f_120
                value_123 = local_t2p_l281_864fd093f5_111
                value_124 = local_t2p_l282_eccd916f33_116
                value_125 = local_t2p_l267_652bd99482_4
                value_126 = _Cell(value_125)
                value_127 = local_t2p_l268_7121389634_5
                value_128 = _Cell(value_127)
                value_129 = local_t2p_l269_2fffba3d24_6
                value_130 = _Cell(value_129)
                value_131 = local_t2p_l270_e75ef8568a_7
                value_132 = _Cell(value_131)
                value_133 = _Vector([value_126, value_128, value_130, value_132], 4)
                local_t2p_l284_dfa7d30a39_133 = _Cell(value_133)
                value_135 = local_t2p_l284_dfa7d30a39_133
                value_136 = value_135
                value_137 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_122, value_123, value_124, value_136, True)
                value_138 = value_137
                raise _Return(value_138)
            else:
                pass
            def value_139():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_5c0888748b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_139()
                return _Function(unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_5c0888748b, invoke, clone, state._function_code(unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_5c0888748b), (state, ))
            value_140 = value_139()
            value_141 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_reflect_ts:3470", "enhanceAccessError", 1.0, "", True, True, value_140, True)
            value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_143 = local_t2p_l272_de3e04135b_11
            value_144 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_143, True)
            value_145 = _Cell(value_144)
            value_146 = _Vector([value_145], 1)
            local_t2p_l285_2425caa580_146 = _Cell(value_146)
            value_148 = local_t2p_l285_2425caa580_146
            value_149 = value_148
            value_150 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_141, value_142, value_149, "enhanceAccessError", True, True)
            raise _Thrown("_exception_e18b50ad06c684", value_150, True)
        else:
            pass
        value_151 = None
        try:
            try:
                value_153 = local_t2p_l273_599ca134c8_13
                value_154 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_153, True)
                value_155 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_154, "type", True)
                value_156 = "accessor"
                value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_156,))
                value_158 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_155, value_157, True)
                value_159 = value_158
                value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_159,))
                value_161 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_160, True)
                if value_161:
                    value_162 = local_t2p_l273_599ca134c8_13
                    value_163 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_162, True)
                    value_164 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_163, "set", True)
                    value_165 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_164, True)
                    value_166 = not (value_165)
                    value_167 = value_166
                    value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_167,))
                    value_169 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_168, True)
                    if value_169:
                        def value_170():
                            nonlocal local_t2p_l263_8a9df07565_0, local_t2p_l267_652bd99482_4, local_t2p_l268_7121389634_5, local_t2p_l269_2fffba3d24_6, local_t2p_l270_e75ef8568a_7
                            value_171 = False
                            value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_171,))
                            raise _Return(value_172)
                        value_170()
                    else:
                        pass
                    value_173 = local_t2p_l273_599ca134c8_13
                    value_174 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_173, True)
                    value_175 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_174, "set", True)
                    local_t2p_l286_8dc26dbca8_175 = value_175
                    value_177 = local_t2p_l286_8dc26dbca8_175
                    value_178 = "call"
                    value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_178,))
                    value_180 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_177, value_179, True)
                    local_t2p_l287_01dde00aec_180 = value_180
                    value_182 = local_t2p_l286_8dc26dbca8_175
                    value_183 = local_t2p_l287_01dde00aec_180
                    value_184 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_182, value_183, True)
                    local_t2p_l288_8122bdc4d3_184 = value_184
                    value_186 = local_t2p_l288_8122bdc4d3_184
                    value_187 = local_t2p_l286_8dc26dbca8_175
                    value_188 = local_t2p_l287_01dde00aec_180
                    def value_189():
                        nonlocal local_t2p_l263_8a9df07565_0, local_t2p_l267_652bd99482_4, local_t2p_l268_7121389634_5, local_t2p_l269_2fffba3d24_6, local_t2p_l270_e75ef8568a_7
                        value_190 = local_t2p_l270_e75ef8568a_7
                        value_191 = _Cell(value_190)
                        value_192 = local_t2p_l269_2fffba3d24_6
                        value_193 = _Cell(value_192)
                        value_194 = local_t2p_l270_e75ef8568a_7
                        value_195 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
                        value_195 = value_195._value if not value_195._state else value_195.get()
                        value_196 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_195, "symbols", "symbols", True)
                        value_197 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_196, "receiver", True)
                        value_198 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_194, value_197, True)
                        value_199 = _Cell(value_198)
                        value_200 = local_t2p_l272_de3e04135b_11
                        value_201 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_200, True)
                        value_202 = _Cell(value_201)
                        value_203 = _Vector([value_191, value_193, value_199, value_202], 4)
                        local_t2p_l289_4cb4af9464_203 = _Cell(value_203)
                        value_205 = local_t2p_l289_4cb4af9464_203
                        value_206 = value_205
                        return value_206
                    value_207 = value_189()
                    value_208 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_186, value_187, value_188, value_207, True)
                    value_209 = value_208
                    raise _Return(value_209)
                else:
                    pass
                value_210 = local_t2p_l270_e75ef8568a_7
                value_211 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_210, "events", True)
                local_t2p_l290_3751000242_211 = value_211
                value_213 = local_t2p_l290_3751000242_211
                value_214 = "waterfall"
                value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_214,))
                value_216 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_213, value_215, True)
                local_t2p_l291_5809a249c8_216 = value_216
                value_218 = local_t2p_l290_3751000242_211
                value_219 = local_t2p_l291_5809a249c8_216
                value_220 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_218, value_219, True)
                local_t2p_l292_88a9b18506_220 = value_220
                value_222 = local_t2p_l292_88a9b18506_220
                value_223 = local_t2p_l290_3751000242_211
                value_224 = local_t2p_l291_5809a249c8_216
                value_225 = "internal/set"
                value_226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_225,))
                value_227 = _Cell(value_226)
                value_228 = local_t2p_l270_e75ef8568a_7
                value_229 = _Cell(value_228)
                value_230 = local_t2p_l271_bf8de92c10_9
                value_231 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_230, True)
                value_232 = _Cell(value_231)
                value_233 = local_t2p_l269_2fffba3d24_6
                value_234 = _Cell(value_233)
                value_235 = local_t2p_l272_de3e04135b_11
                value_236 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_235, True)
                value_237 = _Cell(value_236)
                value_238 = local_t2p_l263_8a9df07565_0
                value_239 = _Cell(value_238)
                value_240 = local_t2p_l269_2fffba3d24_6
                value_241 = _Cell(value_240)
                value_242 = local_t2p_l270_e75ef8568a_7
                value_243 = _Cell(value_242)
                value_244 = local_t2p_l271_bf8de92c10_9
                value_245 = _Cell(value_244)
                value_246 = local_t2p_l272_de3e04135b_11
                value_247 = _Cell(value_246)
                def value_248(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5, argument6, argument7, argument8):
                        return unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_10_1d779a4006(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                    def clone():
                        value_249 = capture0._value if not capture0._state else capture0.get()
                        value_250 = _Cell(value_249)
                        value_251 = capture1._value if not capture1._state else capture1.get()
                        value_252 = _storage._copy_e18b50ad06c684(value_251, True)
                        value_253 = _Cell(value_252)
                        value_254 = capture2._value if not capture2._state else capture2.get()
                        value_255 = _storage._copy_e18b50ad06c684(value_254, True)
                        value_256 = _Cell(value_255)
                        value_257 = capture3._value if not capture3._state else capture3.get()
                        value_258 = _Cell(value_257)
                        value_259 = capture4._value if not capture4._state else capture4.get()
                        value_260 = _Cell(value_259)
                        return value_248(value_250, value_253, value_256, value_258, value_260)
                    return _Function(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_10_1d779a4006, invoke, clone, state._function_code(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_10_1d779a4006), (state, capture0, capture1, capture2, capture3, capture4,))
                value_261 = value_248(value_239, value_241, value_243, value_245, value_247)
                value_262 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_261, True)
                value_263 = _Cell(value_262)
                value_264 = _Vector([value_227, value_229, value_232, value_234, value_237, value_263], 6)
                local_t2p_l293_f687b2b006_264 = _Cell(value_264)
                value_266 = local_t2p_l293_f687b2b006_264
                value_267 = value_266
                value_268 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_222, value_223, value_224, value_267, True)
                value_269 = value_268
                raise _Return(value_269)
            except _Thrown as value_152:
                if value_152.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l294_45012bf809_269 = _Cell(value_152.value)
                    value_271 = local_t2p_l294_45012bf809_269._value if not local_t2p_l294_45012bf809_269._state else local_t2p_l294_45012bf809_269.get()
                    value_272 = local_t2p_l272_de3e04135b_11
                    value_273 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_272, True)
                    value_274 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_271, value_273, True)
                    value_275 = value_274
                    value_276 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_275,))
                    value_277 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_276, True)
                    if value_277:
                        def value_279():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_5c0888748b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_279()
                            return _Function(unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_5c0888748b, invoke, clone, state._function_code(unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_5c0888748b), (state, ))
                        value_280 = value_279()
                        value_281 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_reflect_ts:3470", "enhanceAccessError", 1.0, "", True, True, value_280, True)
                        value_282 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        def value_283():
                            nonlocal local_t2p_l263_8a9df07565_0, local_t2p_l267_652bd99482_4, local_t2p_l268_7121389634_5, local_t2p_l269_2fffba3d24_6, local_t2p_l270_e75ef8568a_7
                            value_284 = local_t2p_l294_45012bf809_269._value if not local_t2p_l294_45012bf809_269._state else local_t2p_l294_45012bf809_269.get()
                            value_285 = _Cell(value_284)
                            value_286 = _Vector([value_285], 1)
                            local_t2p_l295_2000fa4f39_286 = _Cell(value_286)
                            value_288 = local_t2p_l295_2000fa4f39_286
                            value_289 = value_288
                            return value_289
                        value_290 = value_283()
                        value_291 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_281, value_282, value_290, "enhanceAccessError", True, True)
                        value_278 = value_291
                    else:
                        value_292 = local_t2p_l294_45012bf809_269._value if not local_t2p_l294_45012bf809_269._state else local_t2p_l294_45012bf809_269.get()
                        value_278 = value_292
                    raise _Thrown("_exception_e18b50ad06c684", value_278, True)
                else:
                    raise
        except BaseException as value_152:
            value_151 = value_152
        if not isinstance(value_151, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_151):
                    pass
            except BaseException as value_152:
                value_151 = value_152
        if value_151 is not None:
            raise value_151
        value_293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_293)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_10_c2963b2e49 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_10_c2963b2e49(state, local_t2p_l317_421895d534_0, local_t2p_l318_9016ab678c_1, local_t2p_l319_55f9447d0a_2, local_t2p_l320_011cf9de93_3, local_t2p_l321_fbd27d887b_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_10_c2963b2e49"
    if not _by_value:
        local_t2p_l317_421895d534_0 = local_t2p_l317_421895d534_0._value if not local_t2p_l317_421895d534_0._state else local_t2p_l317_421895d534_0.get()
        local_t2p_l318_9016ab678c_1 = local_t2p_l318_9016ab678c_1._value if not local_t2p_l318_9016ab678c_1._state else local_t2p_l318_9016ab678c_1.get()
        local_t2p_l319_55f9447d0a_2 = local_t2p_l319_55f9447d0a_2._value if not local_t2p_l319_55f9447d0a_2._state else local_t2p_l319_55f9447d0a_2.get()
        local_t2p_l321_fbd27d887b_4 = local_t2p_l321_fbd27d887b_4._value if not local_t2p_l321_fbd27d887b_4._state else local_t2p_l321_fbd27d887b_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_10_c2963b2e49, unit_51fda80c043a, unit_7e146a847f0c
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_10_c2963b2e49:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_7 as unit_7e146a847f0c
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_10_c2963b2e49 = True
    try:
        value_6 = local_t2p_l317_421895d534_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l321_fbd27d887b_4
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l318_9016ab678c_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l319_55f9447d0a_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l321_fbd27d887b_4
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = local_t2p_l321_fbd27d887b_4
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 1.0, True)
        value_18 = unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_fn_1076_59c4e6b488(state, value_7, value_9, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_7dd25c590e = False
def fn_vendor_cordis_src_reflect_ts_t2p_async_1_7dd25c590e(state, local_t2p_l369_94f30f14f9_0, local_t2p_l370_2b87c65c33_1, local_t2p_l371_6ecd3c440e_2, local_t2p_l372_e9c71ca793_3, local_t2p_l373_fd1ef3ff75_4, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_async_1_7dd25c590e"
    if not _by_value:
        local_t2p_l373_fd1ef3ff75_4 = local_t2p_l373_fd1ef3ff75_4._value if not local_t2p_l373_fd1ef3ff75_4._state else local_t2p_l373_fd1ef3ff75_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_7dd25c590e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_7dd25c590e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_7dd25c590e = True
    try:
        value_6 = local_t2p_l373_fd1ef3ff75_4
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_6, value_7, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1496_01682f1b5c = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_1496_01682f1b5c(state, local_t2p_l396_9ca710b6bd_0, local_t2p_l397_42544d1d8d_1, local_t2p_l398_6356d2a8f4_2, local_t2p_l399_3667e9a70a_3, local_t2p_l400_502dc902b0_4, local_t2p_l401_708029a851_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_1496_01682f1b5c"
    if not _by_value:
        local_t2p_l397_42544d1d8d_1 = local_t2p_l397_42544d1d8d_1._value if not local_t2p_l397_42544d1d8d_1._state else local_t2p_l397_42544d1d8d_1.get()
        local_t2p_l401_708029a851_5 = local_t2p_l401_708029a851_5._value if not local_t2p_l401_708029a851_5._state else local_t2p_l401_708029a851_5.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1496_01682f1b5c, unit_4d89f1d7a209, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1496_01682f1b5c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1496_01682f1b5c = True
    try:
        value_7 = local_t2p_l397_42544d1d8d_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7, True)
        local_t2p_l402_f15f260e94_8 = value_8
        value_10 = "release"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        local_t2p_l403_6b35d8057f_11 = value_11
        value_13 = local_t2p_l401_708029a851_5
        local_t2p_l404_5f22ac6c13_13 = value_13
        value_15 = local_t2p_l402_f15f260e94_8
        value_16 = local_t2p_l403_6b35d8057f_11
        value_17 = local_t2p_l404_5f22ac6c13_13
        value_18 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_15, value_16, value_17, True, True)
        value_19 = local_t2p_l404_5f22ac6c13_13
        value_20 = value_19
        value_21 = value_20
        value_22 = local_t2p_l397_42544d1d8d_1
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22, True)
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "dependents", True)
        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, "size", True)
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_25, True)
        value_27 = not (value_26)
        value_28 = value_27
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_28,))
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_29, True)
        if value_30:
            value_31 = local_t2p_l401_708029a851_5
            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_33 = _Vector([], 0)
            local_t2p_l405_1e5446f27f_33 = _Cell(value_33)
            value_35 = local_t2p_l405_1e5446f27f_33
            value_36 = value_35
            value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_31, value_32, value_36, "resolve", True, True)
        else:
            pass
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_38
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_14_1f413d520d = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_14_1f413d520d(state, local_t2p_l406_d8306e591d_0, local_t2p_l407_abe4c55afc_1, local_t2p_l408_0278637f05_2, local_t2p_l409_9f61996219_3, local_t2p_l410_988862de5b_4, local_t2p_l411_d1da75cbbd_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_14_1f413d520d"
    if not _by_value:
        local_t2p_l406_d8306e591d_0 = local_t2p_l406_d8306e591d_0._value if not local_t2p_l406_d8306e591d_0._state else local_t2p_l406_d8306e591d_0.get()
        local_t2p_l407_abe4c55afc_1 = local_t2p_l407_abe4c55afc_1._value if not local_t2p_l407_abe4c55afc_1._state else local_t2p_l407_abe4c55afc_1.get()
        local_t2p_l408_0278637f05_2 = local_t2p_l408_0278637f05_2._value if not local_t2p_l408_0278637f05_2._state else local_t2p_l408_0278637f05_2.get()
        local_t2p_l409_9f61996219_3 = local_t2p_l409_9f61996219_3._value if not local_t2p_l409_9f61996219_3._state else local_t2p_l409_9f61996219_3.get()
        local_t2p_l411_d1da75cbbd_5 = local_t2p_l411_d1da75cbbd_5._value if not local_t2p_l411_d1da75cbbd_5._state else local_t2p_l411_d1da75cbbd_5.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_14_1f413d520d, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_14_1f413d520d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_14_1f413d520d = True
    try:
        value_7 = local_t2p_l406_d8306e591d_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l407_abe4c55afc_1
        value_10 = local_t2p_l411_d1da75cbbd_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l408_0278637f05_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l409_9f61996219_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l411_d1da75cbbd_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = fn_vendor_cordis_src_reflect_ts_t2p_fn_1496_01682f1b5c(state, value_8, value_9, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_7c9c7c0e8c = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_16_7c9c7c0e8c(state, local_t2p_l539_8d81df9e6d_0, local_t2p_l540_bee0969299_1, local_t2p_l541_21c83f85b0_2, local_t2p_l542_38d677de85_3, local_t2p_l543_2f6cc98940_4, local_t2p_l544_4bfd037262_5, local_t2p_l545_923cc8f8e1_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_16_7c9c7c0e8c"
    if not _by_value:
        local_t2p_l539_8d81df9e6d_0 = local_t2p_l539_8d81df9e6d_0._value if not local_t2p_l539_8d81df9e6d_0._state else local_t2p_l539_8d81df9e6d_0.get()
        local_t2p_l540_bee0969299_1 = local_t2p_l540_bee0969299_1._value if not local_t2p_l540_bee0969299_1._state else local_t2p_l540_bee0969299_1.get()
        local_t2p_l541_21c83f85b0_2 = local_t2p_l541_21c83f85b0_2._value if not local_t2p_l541_21c83f85b0_2._state else local_t2p_l541_21c83f85b0_2.get()
        local_t2p_l542_38d677de85_3 = local_t2p_l542_38d677de85_3._value if not local_t2p_l542_38d677de85_3._state else local_t2p_l542_38d677de85_3.get()
        local_t2p_l543_2f6cc98940_4 = local_t2p_l543_2f6cc98940_4._value if not local_t2p_l543_2f6cc98940_4._state else local_t2p_l543_2f6cc98940_4.get()
        local_t2p_l545_923cc8f8e1_6 = local_t2p_l545_923cc8f8e1_6._value if not local_t2p_l545_923cc8f8e1_6._state else local_t2p_l545_923cc8f8e1_6.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_7c9c7c0e8c, unit_22cf4059b657, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_7c9c7c0e8c:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_d as unit_22cf4059b657
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_7c9c7c0e8c = True
    try:
        value_8 = local_t2p_l539_8d81df9e6d_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l540_bee0969299_1
        value_11 = local_t2p_l541_21c83f85b0_2
        value_12 = local_t2p_l545_923cc8f8e1_6
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l542_38d677de85_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l543_2f6cc98940_4
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l545_923cc8f8e1_6
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 0.0, True)
        value_20 = unit_22cf4059b657.fn_vendor_cordis_src_reflect_ts_t2p_fn_1617_fcf886e37e(state, value_9, value_10, value_11, value_13, value_15, value_17, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_18_f82a2742d8 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_18_f82a2742d8(state, local_t2p_l746_59fb67cb5d_0, local_t2p_l747_6887dac200_1, local_t2p_l748_c69dc87999_2, local_t2p_l749_43b5bcfde9_3, local_t2p_l750_a99328a5cb_4, local_t2p_l751_0ff01b33b6_5, local_t2p_l752_f592c34038_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_18_f82a2742d8"
    if not _by_value:
        local_t2p_l746_59fb67cb5d_0 = local_t2p_l746_59fb67cb5d_0._value if not local_t2p_l746_59fb67cb5d_0._state else local_t2p_l746_59fb67cb5d_0.get()
        local_t2p_l747_6887dac200_1 = local_t2p_l747_6887dac200_1._value if not local_t2p_l747_6887dac200_1._state else local_t2p_l747_6887dac200_1.get()
        local_t2p_l748_c69dc87999_2 = local_t2p_l748_c69dc87999_2._value if not local_t2p_l748_c69dc87999_2._state else local_t2p_l748_c69dc87999_2.get()
        local_t2p_l749_43b5bcfde9_3 = local_t2p_l749_43b5bcfde9_3._value if not local_t2p_l749_43b5bcfde9_3._state else local_t2p_l749_43b5bcfde9_3.get()
        local_t2p_l750_a99328a5cb_4 = local_t2p_l750_a99328a5cb_4._value if not local_t2p_l750_a99328a5cb_4._state else local_t2p_l750_a99328a5cb_4.get()
        local_t2p_l751_0ff01b33b6_5 = local_t2p_l751_0ff01b33b6_5._value if not local_t2p_l751_0ff01b33b6_5._state else local_t2p_l751_0ff01b33b6_5.get()
        local_t2p_l752_f592c34038_6 = local_t2p_l752_f592c34038_6._value if not local_t2p_l752_f592c34038_6._state else local_t2p_l752_f592c34038_6.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_18_f82a2742d8, unit_51fda80c043a, unit_7e146a847f0c
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_18_f82a2742d8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_7 as unit_7e146a847f0c
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_18_f82a2742d8 = True
    try:
        value_8 = local_t2p_l746_59fb67cb5d_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l747_6887dac200_1
        value_11 = local_t2p_l748_c69dc87999_2
        value_12 = local_t2p_l752_f592c34038_6
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l749_43b5bcfde9_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l750_a99328a5cb_4
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l751_0ff01b33b6_5
        value_19 = local_t2p_l752_f592c34038_6
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = local_t2p_l752_f592c34038_6
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 1.0, True)
        value_23 = unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_fn_1822_fc7ba5c59b(state, value_9, value_10, value_11, value_13, value_15, value_17, value_18, value_20, value_22, True)
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_66336ba438 = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_66336ba438(state, local_t2p_l793_344a959441_0, local_t2p_l794_27b0d47a26_1, local_t2p_l795_04ea3e215e_2, local_t2p_l796_5bc983b448_3, local_t2p_l797_4bfa0013d6_4, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_66336ba438"
    if not _by_value:
        local_t2p_l793_344a959441_0 = local_t2p_l793_344a959441_0._value if not local_t2p_l793_344a959441_0._state else local_t2p_l793_344a959441_0.get()
        local_t2p_l794_27b0d47a26_1 = local_t2p_l794_27b0d47a26_1._value if not local_t2p_l794_27b0d47a26_1._state else local_t2p_l794_27b0d47a26_1.get()
        local_t2p_l795_04ea3e215e_2 = local_t2p_l795_04ea3e215e_2._value if not local_t2p_l795_04ea3e215e_2._state else local_t2p_l795_04ea3e215e_2.get()
        local_t2p_l796_5bc983b448_3 = local_t2p_l796_5bc983b448_3._value if not local_t2p_l796_5bc983b448_3._state else local_t2p_l796_5bc983b448_3.get()
        local_t2p_l797_4bfa0013d6_4 = local_t2p_l797_4bfa0013d6_4._value if not local_t2p_l797_4bfa0013d6_4._state else local_t2p_l797_4bfa0013d6_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_66336ba438, unit_7e146a847f0c, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_66336ba438:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_7 as unit_7e146a847f0c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_66336ba438 = True
    try:
        value_6 = local_t2p_l797_4bfa0013d6_4
        value_7 = local_t2p_l797_4bfa0013d6_4
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7, True)
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_6, "value_18157", value_8, True)
        value_10 = local_t2p_l797_4bfa0013d6_4
        value_11 = local_t2p_l793_344a959441_0
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l794_27b0d47a26_1
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l795_04ea3e215e_2
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l796_5bc983b448_3
        value_18 = _Cell(value_17)
        def value_19(capture0, capture1, capture2, capture3):
            def invoke(argument4):
                return unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_generat_1c0ff9198f(state, capture0, capture1, capture2, capture3, _Cell(argument4))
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
            return _Function(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_generat_1c0ff9198f, invoke, clone, state._function_code(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_generat_1c0ff9198f), (state, capture0, capture1, capture2, capture3,))
        value_30 = value_19(value_12, value_14, value_16, value_18)
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_30, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_8de2148aa9 = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_8de2148aa9(state, local_t2p_l803_d977491218_0, local_t2p_l804_35ac0914a3_1, local_t2p_l805_7b21692dbc_2, local_t2p_l806_16615175a1_3, local_t2p_l807_11a7516021_4, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_8de2148aa9"
    if not _by_value:
        local_t2p_l803_d977491218_0 = local_t2p_l803_d977491218_0._value if not local_t2p_l803_d977491218_0._state else local_t2p_l803_d977491218_0.get()
        local_t2p_l804_35ac0914a3_1 = local_t2p_l804_35ac0914a3_1._value if not local_t2p_l804_35ac0914a3_1._state else local_t2p_l804_35ac0914a3_1.get()
        local_t2p_l805_7b21692dbc_2 = local_t2p_l805_7b21692dbc_2._value if not local_t2p_l805_7b21692dbc_2._state else local_t2p_l805_7b21692dbc_2.get()
        local_t2p_l806_16615175a1_3 = local_t2p_l806_16615175a1_3._value if not local_t2p_l806_16615175a1_3._state else local_t2p_l806_16615175a1_3.get()
        local_t2p_l807_11a7516021_4 = local_t2p_l807_11a7516021_4._value if not local_t2p_l807_11a7516021_4._state else local_t2p_l807_11a7516021_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_8de2148aa9, unit_621a3ceec29a, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_8de2148aa9:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_0 as unit_621a3ceec29a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_8de2148aa9 = True
    try:
        value_6 = local_t2p_l807_11a7516021_4
        value_7 = local_t2p_l807_11a7516021_4
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7, True)
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_6, "key_18152", value_8, True)
        value_10 = local_t2p_l807_11a7516021_4
        value_11 = local_t2p_l803_d977491218_0
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l804_35ac0914a3_1
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l805_7b21692dbc_2
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l806_16615175a1_3
        value_18 = _Cell(value_17)
        def value_19(capture0, capture1, capture2, capture3):
            def invoke(argument4):
                return unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_generat_6384e79ae0(state, capture0, capture1, capture2, capture3, _Cell(argument4))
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
            return _Function(unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_generat_6384e79ae0, invoke, clone, state._function_code(unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_generat_6384e79ae0), (state, capture0, capture1, capture2, capture3,))
        value_30 = value_19(value_12, value_14, value_16, value_18)
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_30, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_da354e29c8 = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_da354e29c8(state, local_t2p_l848_a567c30fd7_0, local_t2p_l849_f06c4e3c00_1, local_t2p_l850_0b696ecda2_2, local_t2p_l851_e0ba5d4a20_3, local_t2p_l852_424eb2d74c_4, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_da354e29c8"
    if not _by_value:
        local_t2p_l848_a567c30fd7_0 = local_t2p_l848_a567c30fd7_0._value if not local_t2p_l848_a567c30fd7_0._state else local_t2p_l848_a567c30fd7_0.get()
        local_t2p_l849_f06c4e3c00_1 = local_t2p_l849_f06c4e3c00_1._value if not local_t2p_l849_f06c4e3c00_1._state else local_t2p_l849_f06c4e3c00_1.get()
        local_t2p_l850_0b696ecda2_2 = local_t2p_l850_0b696ecda2_2._value if not local_t2p_l850_0b696ecda2_2._state else local_t2p_l850_0b696ecda2_2.get()
        local_t2p_l851_e0ba5d4a20_3 = local_t2p_l851_e0ba5d4a20_3._value if not local_t2p_l851_e0ba5d4a20_3._state else local_t2p_l851_e0ba5d4a20_3.get()
        local_t2p_l852_424eb2d74c_4 = local_t2p_l852_424eb2d74c_4._value if not local_t2p_l852_424eb2d74c_4._state else local_t2p_l852_424eb2d74c_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_da354e29c8, unit_a28d0c353178, unit_abed5a0c2429
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_da354e29c8:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_5 as unit_abed5a0c2429
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_da354e29c8 = True
    try:
        value_6 = local_t2p_l852_424eb2d74c_4
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_6, "key_18152", "key", False, True)
        value_8 = local_t2p_l852_424eb2d74c_4
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_8, "value_18157", "value", False, True)
        value_10 = local_t2p_l852_424eb2d74c_4
        value_11 = local_t2p_l848_a567c30fd7_0
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l849_f06c4e3c00_1
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l850_0b696ecda2_2
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l851_e0ba5d4a20_3
        value_18 = _Cell(value_17)
        def value_19(capture0, capture1, capture2, capture3):
            def invoke(argument4):
                return unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_generat_30af10107b(state, capture0, capture1, capture2, capture3, _Cell(argument4))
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
            return _Function(unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_generat_30af10107b, invoke, clone, state._function_code(unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_generat_30af10107b), (state, capture0, capture1, capture2, capture3,))
        value_30 = value_19(value_12, value_14, value_16, value_18)
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_30, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1802_929d68fccc = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_1802_929d68fccc(state, local_t2p_l858_b94bc366e1_0, local_t2p_l859_766004e18a_1, local_t2p_l860_be2c5d7a16_2, local_t2p_l861_4b34706d3a_3, local_t2p_l862_a313879781_4, local_t2p_l863_185c50f04b_5, local_t2p_l864_9b48ecaf9c_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_1802_929d68fccc"
    if not _by_value:
        local_t2p_l859_766004e18a_1 = local_t2p_l859_766004e18a_1._value if not local_t2p_l859_766004e18a_1._state else local_t2p_l859_766004e18a_1.get()
        local_t2p_l863_185c50f04b_5 = local_t2p_l863_185c50f04b_5._value if not local_t2p_l863_185c50f04b_5._state else local_t2p_l863_185c50f04b_5.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1802_929d68fccc, unit_3d0c4d3b503e, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1802_929d68fccc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1802_929d68fccc = True
    try:
        value_8 = local_t2p_l863_185c50f04b_5
        value_9 = local_t2p_l859_766004e18a_1
        value_10 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_8, value_9, True)
        return value_10
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_11
        return None
    except _Return as returned:
        return returned.value
