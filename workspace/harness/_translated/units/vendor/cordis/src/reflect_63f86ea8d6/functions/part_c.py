# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_8631_e28de7ec21 = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_8631_e28de7ec21(state, local_t2p_l194_cfeac37c04_0, local_t2p_l195_c327a541d6_1, local_t2p_l196_c7afb23433_2, local_t2p_l197_205f8a75d2_3, local_t2p_l198_da5bf2b888_4, local_t2p_l199_7c77063e68_5, local_t2p_l200_41909c15b8_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_8631_e28de7ec21"
    if not _by_value:
        local_t2p_l194_cfeac37c04_0 = local_t2p_l194_cfeac37c04_0._value if not local_t2p_l194_cfeac37c04_0._state else local_t2p_l194_cfeac37c04_0.get()
        local_t2p_l198_da5bf2b888_4 = local_t2p_l198_da5bf2b888_4._value if not local_t2p_l198_da5bf2b888_4._state else local_t2p_l198_da5bf2b888_4.get()
        local_t2p_l199_7c77063e68_5 = local_t2p_l199_7c77063e68_5._value if not local_t2p_l199_7c77063e68_5._state else local_t2p_l199_7c77063e68_5.get()
        local_t2p_l200_41909c15b8_6 = local_t2p_l200_41909c15b8_6._value if not local_t2p_l200_41909c15b8_6._state else local_t2p_l200_41909c15b8_6.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_8631_e28de7ec21, unit_17c2fe8cd71e, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_621a3ceec29a, unit_633a2436f9b6, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_abed5a0c2429, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_8631_e28de7ec21:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_2 as unit_17c2fe8cd71e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_0 as unit_621a3ceec29a
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_b as unit_633a2436f9b6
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
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_8631_e28de7ec21 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "name", False, True)
        local_t2p_l201_6cec617665_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "error", False, True)
        local_t2p_l202_29620d5fd4_10 = value_10
        def value_12():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_12()
            return _Function(unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501, invoke, clone, state._function_code(unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501), (state, ))
        value_13 = value_12()
        value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_reflect_ts:4118", "isSpecialProperty", 1.0, "", True, True, value_13, True)
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_16 = local_t2p_l199_7c77063e68_5
        value_17 = _Cell(value_16)
        value_18 = _Vector([value_17], 1)
        local_t2p_l203_4e0e49947a_18 = _Cell(value_18)
        value_20 = local_t2p_l203_4e0e49947a_18
        value_21 = value_20
        value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_14, value_15, value_21, "isSpecialProperty", True, True)
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_22, True)
        if value_23:
            value_24 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
            local_t2p_l204_5d2babe075_24 = value_24
            value_26 = local_t2p_l204_5d2babe075_24
            value_27 = "get"
            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
            value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_26, value_28, True)
            local_t2p_l205_1523613f66_29 = value_29
            value_31 = local_t2p_l204_5d2babe075_24
            value_32 = local_t2p_l205_1523613f66_29
            value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_31, value_32, True)
            local_t2p_l206_5d7f623191_33 = value_33
            value_35 = local_t2p_l206_5d7f623191_33
            value_36 = local_t2p_l204_5d2babe075_24
            value_37 = local_t2p_l205_1523613f66_29
            value_38 = local_t2p_l198_da5bf2b888_4
            value_39 = _Cell(value_38)
            value_40 = local_t2p_l199_7c77063e68_5
            value_41 = _Cell(value_40)
            value_42 = local_t2p_l200_41909c15b8_6
            value_43 = _Cell(value_42)
            value_44 = _Vector([value_39, value_41, value_43], 3)
            local_t2p_l207_f203ca8f52_44 = _Cell(value_44)
            value_46 = local_t2p_l207_f203ca8f52_44
            value_47 = value_46
            value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_35, value_36, value_37, value_47, True)
            value_49 = value_48
            raise _Return(value_49)
        else:
            pass
        value_50 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l208_22c452a454_50 = value_50
        value_52 = local_t2p_l208_22c452a454_50
        value_53 = "has"
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
        value_55 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_52, value_54, True)
        local_t2p_l209_724b6680cc_55 = value_55
        value_57 = local_t2p_l208_22c452a454_50
        value_58 = local_t2p_l209_724b6680cc_55
        value_59 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_57, value_58, True)
        local_t2p_l210_0f00f135c2_59 = value_59
        value_61 = local_t2p_l210_0f00f135c2_59
        value_62 = local_t2p_l208_22c452a454_50
        value_63 = local_t2p_l209_724b6680cc_55
        value_64 = local_t2p_l198_da5bf2b888_4
        value_65 = _Cell(value_64)
        value_66 = local_t2p_l199_7c77063e68_5
        value_67 = _Cell(value_66)
        value_68 = _Vector([value_65, value_67], 2)
        local_t2p_l211_804722c2e7_68 = _Cell(value_68)
        value_70 = local_t2p_l211_804722c2e7_68
        value_71 = value_70
        value_72 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_61, value_62, value_63, value_71, True)
        value_73 = value_72
        value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_73, True)
        if value_74:
            value_75 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
            value_75 = value_75._value if not value_75._state else value_75.get()
            value_76 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_75, "getTraceable", "getTraceable", True)
            value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_78 = local_t2p_l200_41909c15b8_6
            value_79 = _Cell(value_78)
            value_80 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
            local_t2p_l212_c44a312e45_80 = value_80
            value_82 = local_t2p_l212_c44a312e45_80
            value_83 = "get"
            value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
            value_85 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_82, value_84, True)
            local_t2p_l213_82c75efeee_85 = value_85
            value_87 = local_t2p_l212_c44a312e45_80
            value_88 = local_t2p_l213_82c75efeee_85
            value_89 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_87, value_88, True)
            local_t2p_l214_0cab2ba1c0_89 = value_89
            value_91 = local_t2p_l214_0cab2ba1c0_89
            value_92 = local_t2p_l212_c44a312e45_80
            value_93 = local_t2p_l213_82c75efeee_85
            value_94 = local_t2p_l198_da5bf2b888_4
            value_95 = _Cell(value_94)
            value_96 = local_t2p_l199_7c77063e68_5
            value_97 = _Cell(value_96)
            value_98 = local_t2p_l200_41909c15b8_6
            value_99 = _Cell(value_98)
            value_100 = _Vector([value_95, value_97, value_99], 3)
            local_t2p_l215_d22d0faa12_100 = _Cell(value_100)
            value_102 = local_t2p_l215_d22d0faa12_100
            value_103 = value_102
            value_104 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_91, value_92, value_93, value_103, True)
            value_105 = value_104
            value_106 = _Cell(value_105)
            value_107 = _Vector([value_79, value_106], 2)
            local_t2p_l216_8c17a7d239_107 = _Cell(value_107)
            value_109 = local_t2p_l216_8c17a7d239_107
            value_110 = value_109
            value_111 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_76, value_77, value_110, "getTraceable", True, True)
            raise _Return(value_111)
        else:
            pass
        value_112 = local_t2p_l201_6cec617665_8
        value_113 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_113 = value_113._value if not value_113._state else value_113.get()
        value_114 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_113, "normalizeServiceName", "normalizeServiceName", True)
        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_116 = local_t2p_l199_7c77063e68_5
        value_117 = _Cell(value_116)
        value_118 = _Vector([value_117], 1)
        local_t2p_l217_b4ca42f6f8_118 = _Cell(value_118)
        value_120 = local_t2p_l217_b4ca42f6f8_118
        value_121 = value_120
        value_122 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_114, value_115, value_121, "normalizeServiceName", True, True)
        value_123 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_112, value_122, True)
        value_124 = local_t2p_l202_29620d5fd4_10
        def value_125():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_3db376bd3c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_125()
            return _Function(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_3db376bd3c, invoke, clone, state._function_code(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_3db376bd3c), (state, ))
        value_126 = value_125()
        value_127 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_reflect_ts:3809", "createAccessError", 1.0, "", True, True, value_126, True)
        value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_129 = "cannot get property \""
        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_129,))
        value_131 = local_t2p_l201_6cec617665_8
        value_132 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_131, True)
        value_133 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_132, True)
        value_134 = "\" without inject"
        value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_134,))
        value_136 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_133, value_135, True)
        value_137 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_130, value_136, True)
        value_138 = _Cell(value_137)
        value_139 = _Vector([value_138], 1)
        local_t2p_l218_d0778f7314_139 = _Cell(value_139)
        value_141 = local_t2p_l218_d0778f7314_139
        value_142 = value_141
        value_143 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_127, value_128, value_142, "createAccessError", True, True)
        value_144 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_124, value_143, True)
        value_145 = None
        try:
            try:
                value_147 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "def", False, True)
                local_t2p_l219_02df5149c4_147 = value_147
                value_149 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "defSite", False, True)
                local_t2p_l220_e44eb8cb0e_149 = value_149
                value_151 = local_t2p_l219_02df5149c4_147
                value_152 = local_t2p_l198_da5bf2b888_4
                value_153 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_152, "reflect", True)
                value_154 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_153, "props", True)
                value_155 = local_t2p_l201_6cec617665_8
                value_156 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_155, True)
                value_157 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_154, value_156, True)
                value_158 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_151, value_157, True)
                value_159 = local_t2p_l219_02df5149c4_147
                value_160 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_159, True)
                local_t2p_l221_d6c300ab65_160 = value_160
                value_162 = local_t2p_l221_d6c300ab65_160
                value_163 = value_162.tag
                value_164 = value_163 == 0
                value_165 = value_164
                if not value_164:
                    value_166 = local_t2p_l221_d6c300ab65_160
                    value_167 = value_166.tag
                    value_168 = value_167 == 1
                    value_165 = value_168
                if value_165:
                    value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_169 = value_170
                else:
                    value_171 = local_t2p_l221_d6c300ab65_160
                    value_172 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_171, "type", True)
                    value_169 = value_172
                value_173 = value_169
                value_174 = "accessor"
                value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_174,))
                value_176 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_173, value_175, True)
                value_177 = value_176
                value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_177,))
                value_179 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_178, True)
                if value_179:
                    def value_180():
                        nonlocal local_t2p_l194_cfeac37c04_0, local_t2p_l198_da5bf2b888_4, local_t2p_l199_7c77063e68_5, local_t2p_l200_41909c15b8_6
                        value_181 = local_t2p_l219_02df5149c4_147
                        value_182 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_181, True)
                        value_183 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_182, "get", True)
                        local_t2p_l222_6f0d581dde_183 = value_183
                        value_185 = local_t2p_l222_6f0d581dde_183
                        value_186 = "call"
                        value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_186,))
                        value_188 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_185, value_187, True)
                        local_t2p_l223_5ab93ccfa9_188 = value_188
                        value_190 = local_t2p_l222_6f0d581dde_183
                        value_191 = local_t2p_l223_5ab93ccfa9_188
                        value_192 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_190, value_191, True)
                        local_t2p_l224_cf6aece5de_192 = value_192
                        value_194 = local_t2p_l224_cf6aece5de_192
                        value_195 = local_t2p_l222_6f0d581dde_183
                        value_196 = local_t2p_l223_5ab93ccfa9_188
                        value_197 = local_t2p_l200_41909c15b8_6
                        value_198 = _Cell(value_197)
                        value_199 = local_t2p_l200_41909c15b8_6
                        value_200 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
                        value_200 = value_200._value if not value_200._state else value_200.get()
                        value_201 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_200, "symbols", "symbols", True)
                        value_202 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_201, "receiver", True)
                        value_203 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_199, value_202, True)
                        value_204 = _Cell(value_203)
                        value_205 = local_t2p_l202_29620d5fd4_10
                        value_206 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_205, True)
                        value_207 = _Cell(value_206)
                        value_208 = _Vector([value_198, value_204, value_207], 3)
                        local_t2p_l225_a8efe57cb0_208 = _Cell(value_208)
                        value_210 = local_t2p_l225_a8efe57cb0_208
                        value_211 = value_210
                        value_212 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_194, value_195, value_196, value_211, True)
                        value_213 = value_212
                        return value_213
                    value_214 = value_180()
                    raise _Return(value_214)
                else:
                    pass
                value_215 = local_t2p_l220_e44eb8cb0e_149
                value_216 = local_t2p_l200_41909c15b8_6
                value_217 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
                value_217 = value_217._value if not value_217._state else value_217.get()
                value_218 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_217, "symbols", "symbols", True)
                value_219 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_218, "shadow", True)
                value_220 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_216, value_219, True)
                local_t2p_l226_6c9e9c148d_220 = value_220
                value_222 = local_t2p_l226_6c9e9c148d_220
                value_223 = value_222.tag
                value_224 = value_223 == 0
                value_225 = value_224
                if not value_224:
                    value_226 = local_t2p_l226_6c9e9c148d_220
                    value_227 = value_226.tag
                    value_228 = value_227 == 1
                    value_225 = value_228
                if value_225:
                    value_230 = local_t2p_l200_41909c15b8_6
                    value_229 = value_230
                else:
                    value_231 = local_t2p_l226_6c9e9c148d_220
                    value_229 = value_231
                value_232 = value_229
                value_233 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_215, value_232, True)
                value_234 = local_t2p_l220_e44eb8cb0e_149
                value_235 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_234, True)
                value_236 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_235, "fiber", True)
                value_237 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_236, "runtime", True)
                value_238 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_237, True)
                value_239 = not (value_238)
                value_240 = value_239
                value_241 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_240,))
                value_242 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_241, True)
                if value_242:
                    def value_243():
                        nonlocal local_t2p_l194_cfeac37c04_0, local_t2p_l198_da5bf2b888_4, local_t2p_l199_7c77063e68_5, local_t2p_l200_41909c15b8_6
                        value_244 = local_t2p_l200_41909c15b8_6
                        value_245 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_244, "reflect", True)
                        local_t2p_l227_2d4d13c241_245 = value_245
                        value_247 = local_t2p_l227_2d4d13c241_245
                        value_248 = "get"
                        value_249 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_248,))
                        value_250 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_247, value_249, True)
                        local_t2p_l228_6a7fb1bc94_250 = value_250
                        value_252 = local_t2p_l227_2d4d13c241_245
                        value_253 = local_t2p_l228_6a7fb1bc94_250
                        value_254 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_252, value_253, True)
                        local_t2p_l229_5aaa784563_254 = value_254
                        value_256 = local_t2p_l229_5aaa784563_254
                        value_257 = local_t2p_l227_2d4d13c241_245
                        value_258 = local_t2p_l228_6a7fb1bc94_250
                        value_259 = local_t2p_l201_6cec617665_8
                        value_260 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_259, True)
                        value_261 = _Cell(value_260)
                        value_262 = False
                        value_263 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_262,))
                        value_264 = _Cell(value_263)
                        value_265 = _Vector([value_261, value_264], 2)
                        local_t2p_l230_8e22a7c75d_265 = _Cell(value_265)
                        value_267 = local_t2p_l230_8e22a7c75d_265
                        value_268 = value_267
                        value_269 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_256, value_257, value_258, value_268, True)
                        value_270 = value_269
                        return value_270
                    value_271 = value_243()
                    raise _Return(value_271)
                else:
                    pass
                value_272 = local_t2p_l200_41909c15b8_6
                value_273 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_272, "events", True)
                local_t2p_l231_a364d5672e_273 = value_273
                value_275 = local_t2p_l231_a364d5672e_273
                value_276 = "waterfall"
                value_277 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_276,))
                value_278 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_275, value_277, True)
                local_t2p_l232_30d45adcf1_278 = value_278
                value_280 = local_t2p_l231_a364d5672e_273
                value_281 = local_t2p_l232_30d45adcf1_278
                value_282 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_280, value_281, True)
                local_t2p_l233_e0ea624ee3_282 = value_282
                value_284 = local_t2p_l233_e0ea624ee3_282
                value_285 = local_t2p_l231_a364d5672e_273
                value_286 = local_t2p_l232_30d45adcf1_278
                value_287 = "internal/get"
                value_288 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_287,))
                value_289 = _Cell(value_288)
                value_290 = local_t2p_l200_41909c15b8_6
                value_291 = _Cell(value_290)
                value_292 = local_t2p_l201_6cec617665_8
                value_293 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_292, True)
                value_294 = _Cell(value_293)
                value_295 = local_t2p_l202_29620d5fd4_10
                value_296 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_295, True)
                value_297 = _Cell(value_296)
                value_298 = local_t2p_l194_cfeac37c04_0
                value_299 = _Cell(value_298)
                value_300 = local_t2p_l200_41909c15b8_6
                value_301 = _Cell(value_300)
                value_302 = local_t2p_l201_6cec617665_8
                value_303 = _Cell(value_302)
                value_304 = local_t2p_l202_29620d5fd4_10
                value_305 = _Cell(value_304)
                value_306 = local_t2p_l220_e44eb8cb0e_149
                value_307 = _Cell(value_306)
                def value_308(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5, argument6, argument7, argument8):
                        return unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_94_ca33891774(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                    def clone():
                        value_309 = capture0._value if not capture0._state else capture0.get()
                        value_310 = _Cell(value_309)
                        value_311 = capture1._value if not capture1._state else capture1.get()
                        value_312 = _storage._copy_e18b50ad06c684(value_311, True)
                        value_313 = _Cell(value_312)
                        value_314 = capture2._value if not capture2._state else capture2.get()
                        value_315 = _Cell(value_314)
                        value_316 = capture3._value if not capture3._state else capture3.get()
                        value_317 = _Cell(value_316)
                        value_318 = capture4._value if not capture4._state else capture4.get()
                        value_319 = _Cell(value_318)
                        return value_308(value_310, value_313, value_315, value_317, value_319)
                    return _Function(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_94_ca33891774, invoke, clone, state._function_code(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_94_ca33891774), (state, capture0, capture1, capture2, capture3, capture4,))
                value_320 = value_308(value_299, value_301, value_303, value_305, value_307)
                value_321 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_320, True)
                value_322 = _Cell(value_321)
                value_323 = _Vector([value_289, value_291, value_294, value_297, value_322], 5)
                local_t2p_l234_99f8724dff_323 = _Cell(value_323)
                value_325 = local_t2p_l234_99f8724dff_323
                value_326 = value_325
                value_327 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_284, value_285, value_286, value_326, True)
                value_328 = value_327
                raise _Return(value_328)
            except _Thrown as value_146:
                if value_146.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l235_26c22d455c_328 = _Cell(value_146.value)
                    value_330 = local_t2p_l235_26c22d455c_328._value if not local_t2p_l235_26c22d455c_328._state else local_t2p_l235_26c22d455c_328.get()
                    value_331 = local_t2p_l202_29620d5fd4_10
                    value_332 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_331, True)
                    value_333 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_330, value_332, True)
                    value_334 = value_333
                    value_335 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_334,))
                    value_336 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_335, True)
                    if value_336:
                        def value_338():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_5c0888748b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_338()
                            return _Function(unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_5c0888748b, invoke, clone, state._function_code(unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_5c0888748b), (state, ))
                        value_339 = value_338()
                        value_340 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_reflect_ts:3470", "enhanceAccessError", 1.0, "", True, True, value_339, True)
                        value_341 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        def value_342():
                            nonlocal local_t2p_l194_cfeac37c04_0, local_t2p_l198_da5bf2b888_4, local_t2p_l199_7c77063e68_5, local_t2p_l200_41909c15b8_6
                            value_343 = local_t2p_l235_26c22d455c_328._value if not local_t2p_l235_26c22d455c_328._state else local_t2p_l235_26c22d455c_328.get()
                            value_344 = _Cell(value_343)
                            value_345 = _Vector([value_344], 1)
                            local_t2p_l236_fe30b3e5b5_345 = _Cell(value_345)
                            value_347 = local_t2p_l236_fe30b3e5b5_345
                            value_348 = value_347
                            return value_348
                        value_349 = value_342()
                        value_350 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_340, value_341, value_349, "enhanceAccessError", True, True)
                        value_337 = value_350
                    else:
                        value_351 = local_t2p_l235_26c22d455c_328._value if not local_t2p_l235_26c22d455c_328._state else local_t2p_l235_26c22d455c_328.get()
                        value_337 = value_351
                    raise _Thrown("_exception_e18b50ad06c684", value_337, True)
                else:
                    raise
        except BaseException as value_146:
            value_145 = value_146
        if not isinstance(value_145, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_145):
                    pass
            except BaseException as value_146:
                value_145 = value_146
        if value_145 is not None:
            raise value_145
        value_352 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_352)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_12_5132af6bd0 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_12_5132af6bd0(state, local_t2p_l349_5e2d6d5316_0, local_t2p_l350_8dda48208b_1, local_t2p_l351_b2d5fd1391_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_12_5132af6bd0"
    if not _by_value:
        local_t2p_l349_5e2d6d5316_0 = local_t2p_l349_5e2d6d5316_0._value if not local_t2p_l349_5e2d6d5316_0._state else local_t2p_l349_5e2d6d5316_0.get()
        local_t2p_l350_8dda48208b_1 = local_t2p_l350_8dda48208b_1._value if not local_t2p_l350_8dda48208b_1._state else local_t2p_l350_8dda48208b_1.get()
        local_t2p_l351_b2d5fd1391_2 = local_t2p_l351_b2d5fd1391_2._value if not local_t2p_l351_b2d5fd1391_2._state else local_t2p_l351_b2d5fd1391_2.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_12_5132af6bd0, unit_51fda80c043a, unit_abed5a0c2429
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_12_5132af6bd0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_5 as unit_abed5a0c2429
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_12_5132af6bd0 = True
    try:
        value_4 = local_t2p_l349_5e2d6d5316_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l350_8dda48208b_1
        value_7 = local_t2p_l351_b2d5fd1391_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l351_b2d5fd1391_2
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 1.0, True)
        value_12 = unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_method__1ac6fdf9a5(state, value_5, value_6, value_9, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_8c57920eaf = False
def fn_vendor_cordis_src_reflect_ts_t2p_async_1_8c57920eaf(state, local_t2p_l412_d6f2a82f83_0, local_t2p_l413_db0194291d_1, local_t2p_l414_2e85eb511f_2, local_t2p_l415_301f0c8f2d_3, local_t2p_l416_80449e707c_4, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_async_1_8c57920eaf"
    if not _by_value:
        local_t2p_l412_d6f2a82f83_0 = local_t2p_l412_d6f2a82f83_0._value if not local_t2p_l412_d6f2a82f83_0._state else local_t2p_l412_d6f2a82f83_0.get()
        local_t2p_l413_db0194291d_1 = local_t2p_l413_db0194291d_1._value if not local_t2p_l413_db0194291d_1._state else local_t2p_l413_db0194291d_1.get()
        local_t2p_l414_2e85eb511f_2 = local_t2p_l414_2e85eb511f_2._value if not local_t2p_l414_2e85eb511f_2._state else local_t2p_l414_2e85eb511f_2.get()
        local_t2p_l415_301f0c8f2d_3 = local_t2p_l415_301f0c8f2d_3._value if not local_t2p_l415_301f0c8f2d_3._state else local_t2p_l415_301f0c8f2d_3.get()
        local_t2p_l416_80449e707c_4 = local_t2p_l416_80449e707c_4._value if not local_t2p_l416_80449e707c_4._state else local_t2p_l416_80449e707c_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_8c57920eaf, unit_486a33170457, unit_73e301235121, unit_7e146a847f0c, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_8c57920eaf:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_6 as unit_486a33170457
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_7 as unit_7e146a847f0c
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_8c57920eaf = True
    try:
        value_6 = local_t2p_l416_80449e707c_4
        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
        value_8 = local_t2p_l415_301f0c8f2d_3
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l414_2e85eb511f_2
        value_11 = _Cell(value_10)
        def value_12(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_call_14_1f413d520d(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_13 = capture0._value if not capture0._state else capture0.get()
                value_14 = _Cell(value_13)
                value_15 = capture1._value if not capture1._state else capture1.get()
                value_16 = _Cell(value_15)
                return value_12(value_14, value_16)
            return _Function(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_call_14_1f413d520d, invoke, clone, state._function_code(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_call_14_1f413d520d), (state, capture0, capture1,))
        value_17 = value_12(value_9, value_11)
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_17, True)
        value_19 = _Cell(value_18)
        value_20 = _Vector([value_19], 1)
        local_t2p_l417_d86c330bbb_20 = _Cell(value_20)
        value_22 = local_t2p_l417_d86c330bbb_20
        value_23 = value_22
        value_24 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_7, value_23, True)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_24, True)
        value_26 = local_t2p_l416_80449e707c_4
        value_27 = local_t2p_l412_d6f2a82f83_0
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l413_db0194291d_1
        value_30 = _Cell(value_29)
        value_31 = local_t2p_l414_2e85eb511f_2
        value_32 = _Cell(value_31)
        value_33 = local_t2p_l415_301f0c8f2d_3
        value_34 = _Cell(value_33)
        def value_35(capture0, capture1, capture2, capture3):
            def invoke(argument4):
                return unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_async_1_69f3fbf8ad(state, capture0, capture1, capture2, capture3, _Cell(argument4))
            def clone():
                value_36 = capture0._value if not capture0._state else capture0.get()
                value_37 = _storage._copy_e18b50ad06c684(value_36, True)
                value_38 = _Cell(value_37)
                value_39 = capture1._value if not capture1._state else capture1.get()
                value_40 = _Cell(value_39)
                value_41 = capture2._value if not capture2._state else capture2.get()
                value_42 = _Cell(value_41)
                value_43 = capture3._value if not capture3._state else capture3.get()
                value_44 = _Cell(value_43)
                return value_35(value_38, value_40, value_42, value_44)
            return _Function(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_async_1_69f3fbf8ad, invoke, clone, state._function_code(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_async_1_69f3fbf8ad), (state, capture0, capture1, capture2, capture3,))
        value_45 = value_35(value_28, value_30, value_32, value_34)
        value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_26, value_45, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_abe52e9065 = False
def fn_vendor_cordis_src_reflect_ts_t2p_async_1_abe52e9065(state, local_t2p_l437_889804e607_0, local_t2p_l438_aa2616c465_1, local_t2p_l439_3c123da189_2, local_t2p_l440_8d797c0d3a_3, local_t2p_l441_8510a59661_4, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_async_1_abe52e9065"
    if not _by_value:
        local_t2p_l437_889804e607_0 = local_t2p_l437_889804e607_0._value if not local_t2p_l437_889804e607_0._state else local_t2p_l437_889804e607_0.get()
        local_t2p_l438_aa2616c465_1 = local_t2p_l438_aa2616c465_1._value if not local_t2p_l438_aa2616c465_1._state else local_t2p_l438_aa2616c465_1.get()
        local_t2p_l439_3c123da189_2 = local_t2p_l439_3c123da189_2._value if not local_t2p_l439_3c123da189_2._state else local_t2p_l439_3c123da189_2.get()
        local_t2p_l440_8d797c0d3a_3 = local_t2p_l440_8d797c0d3a_3._value if not local_t2p_l440_8d797c0d3a_3._state else local_t2p_l440_8d797c0d3a_3.get()
        local_t2p_l441_8510a59661_4 = local_t2p_l441_8510a59661_4._value if not local_t2p_l441_8510a59661_4._state else local_t2p_l441_8510a59661_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_abe52e9065, unit_0318d9b8e7b9, unit_17c2fe8cd71e, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_abe52e9065:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_1 as unit_0318d9b8e7b9
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_2 as unit_17c2fe8cd71e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_abe52e9065 = True
    try:
        value_6 = local_t2p_l441_8510a59661_4
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_7, True)
        if value_8:
            value_9 = local_t2p_l441_8510a59661_4
            value_10 = local_t2p_l437_889804e607_0
            value_11 = _Cell(value_10)
            value_12 = local_t2p_l438_aa2616c465_1
            value_13 = _Cell(value_12)
            value_14 = local_t2p_l439_3c123da189_2
            value_15 = _Cell(value_14)
            value_16 = local_t2p_l440_8d797c0d3a_3
            value_17 = _Cell(value_16)
            def value_18(capture0, capture1, capture2, capture3):
                def invoke(argument4):
                    return unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_async_1_3c84bdf163(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                def clone():
                    value_19 = capture0._value if not capture0._state else capture0.get()
                    value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                    value_21 = _Cell(value_20)
                    value_22 = capture1._value if not capture1._state else capture1.get()
                    value_23 = _Cell(value_22)
                    value_24 = capture2._value if not capture2._state else capture2.get()
                    value_25 = _Cell(value_24)
                    value_26 = capture3._value if not capture3._state else capture3.get()
                    value_27 = _Cell(value_26)
                    return value_18(value_21, value_23, value_25, value_27)
                return _Function(unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_async_1_3c84bdf163, invoke, clone, state._function_code(unit_0318d9b8e7b9.fn_vendor_cordis_src_reflect_ts_t2p_async_1_3c84bdf163), (state, capture0, capture1, capture2, capture3,))
            value_28 = value_18(value_11, value_13, value_15, value_17)
            value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_28, True)
        else:
            value_30 = local_t2p_l441_8510a59661_4
            value_31 = local_t2p_l437_889804e607_0
            value_32 = _Cell(value_31)
            value_33 = local_t2p_l438_aa2616c465_1
            value_34 = _Cell(value_33)
            value_35 = local_t2p_l439_3c123da189_2
            value_36 = _Cell(value_35)
            value_37 = local_t2p_l440_8d797c0d3a_3
            value_38 = _Cell(value_37)
            def value_39(capture0, capture1, capture2, capture3):
                def invoke(argument4):
                    return unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_async_1_5a4488d372(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                def clone():
                    value_40 = capture0._value if not capture0._state else capture0.get()
                    value_41 = _storage._copy_e18b50ad06c684(value_40, True)
                    value_42 = _Cell(value_41)
                    value_43 = capture1._value if not capture1._state else capture1.get()
                    value_44 = _Cell(value_43)
                    value_45 = capture2._value if not capture2._state else capture2.get()
                    value_46 = _Cell(value_45)
                    value_47 = capture3._value if not capture3._state else capture3.get()
                    value_48 = _Cell(value_47)
                    return value_39(value_42, value_44, value_46, value_48)
                return _Function(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_async_1_5a4488d372, invoke, clone, state._function_code(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_async_1_5a4488d372), (state, capture0, capture1, capture2, capture3,))
            value_49 = value_39(value_32, value_34, value_36, value_38)
            value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_30, value_49, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_async_a_09d7f5f81f = False
def fn_vendor_cordis_src_reflect_ts_t2p_async_a_09d7f5f81f(state, local_t2p_l452_bb5b1c697e_0, local_t2p_l453_89415d9cf4_1, local_t2p_l454_5c168e2a85_2, local_t2p_l455_0676711305_3, local_t2p_l456_b9221b7e47_4, local_t2p_l457_5c93c63624_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_async_a_09d7f5f81f"
    if not _by_value:
        local_t2p_l452_bb5b1c697e_0 = local_t2p_l452_bb5b1c697e_0._value if not local_t2p_l452_bb5b1c697e_0._state else local_t2p_l452_bb5b1c697e_0.get()
        local_t2p_l453_89415d9cf4_1 = local_t2p_l453_89415d9cf4_1._value if not local_t2p_l453_89415d9cf4_1._state else local_t2p_l453_89415d9cf4_1.get()
        local_t2p_l454_5c168e2a85_2 = local_t2p_l454_5c168e2a85_2._value if not local_t2p_l454_5c168e2a85_2._state else local_t2p_l454_5c168e2a85_2.get()
        local_t2p_l455_0676711305_3 = local_t2p_l455_0676711305_3._value if not local_t2p_l455_0676711305_3._state else local_t2p_l455_0676711305_3.get()
        local_t2p_l457_5c93c63624_5 = local_t2p_l457_5c93c63624_5._value if not local_t2p_l457_5c93c63624_5._state else local_t2p_l457_5c93c63624_5.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_a_09d7f5f81f, unit_238e0cd6cc14, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_a_09d7f5f81f:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_e as unit_238e0cd6cc14
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_a_09d7f5f81f = True
    try:
        value_7 = local_t2p_l452_bb5b1c697e_0
        value_8 = local_t2p_l457_5c93c63624_5
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_7, value_8, True)
        local_t2p_l458_738c2d6f83_9 = value_9
        value_11 = None
        try:
            try:
                value_13 = local_t2p_l458_738c2d6f83_9
                value_14 = local_t2p_l452_bb5b1c697e_0
                value_15 = _Cell(value_14)
                value_16 = local_t2p_l453_89415d9cf4_1
                value_17 = _Cell(value_16)
                value_18 = local_t2p_l454_5c168e2a85_2
                value_19 = _Cell(value_18)
                value_20 = local_t2p_l455_0676711305_3
                value_21 = _Cell(value_20)
                def value_22(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_238e0cd6cc14.fn_vendor_cordis_src_reflect_ts_t2p_async_1_6ba3257905(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_23 = capture0._value if not capture0._state else capture0.get()
                        value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                        value_25 = _Cell(value_24)
                        value_26 = capture1._value if not capture1._state else capture1.get()
                        value_27 = _Cell(value_26)
                        value_28 = capture2._value if not capture2._state else capture2.get()
                        value_29 = _Cell(value_28)
                        value_30 = capture3._value if not capture3._state else capture3.get()
                        value_31 = _Cell(value_30)
                        return value_22(value_25, value_27, value_29, value_31)
                    return _Function(unit_238e0cd6cc14.fn_vendor_cordis_src_reflect_ts_t2p_async_1_6ba3257905, invoke, clone, state._function_code(unit_238e0cd6cc14.fn_vendor_cordis_src_reflect_ts_t2p_async_1_6ba3257905), (state, capture0, capture1, capture2, capture3,))
                value_32 = value_22(value_15, value_17, value_19, value_21)
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_13, value_32, True)
                raise _Return(value_33)
            except _Thrown as value_12:
                if value_12.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l459_f025a8fe43_33 = _Cell(value_12.value)
                    value_35 = local_t2p_l458_738c2d6f83_9
                    value_36 = local_t2p_l459_f025a8fe43_33._value if not local_t2p_l459_f025a8fe43_33._state else local_t2p_l459_f025a8fe43_33.get()
                    value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_35, value_36, True)
                    value_38 = local_t2p_l458_738c2d6f83_9
                    value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_38, True)
                    raise _Return(value_39)
                else:
                    raise
        except BaseException as value_12:
            value_11 = value_12
        if not isinstance(value_11, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_11):
                    pass
            except BaseException as value_12:
                value_11 = value_12
        if value_11 is not None:
            raise value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1956_ffe4eacd2c = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_1956_ffe4eacd2c(state, local_t2p_l944_216d3a158f_0, local_t2p_l945_8ae1cd3c16_1, local_t2p_l946_98d75d0a2a_2, local_t2p_l947_dfaeb78d22_3, local_t2p_l948_6a49b6293e_4, local_t2p_l949_8b2ab5495f_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_1956_ffe4eacd2c"
    if not _by_value:
        local_t2p_l945_8ae1cd3c16_1 = local_t2p_l945_8ae1cd3c16_1._value if not local_t2p_l945_8ae1cd3c16_1._state else local_t2p_l945_8ae1cd3c16_1.get()
        local_t2p_l949_8b2ab5495f_5 = local_t2p_l949_8b2ab5495f_5._value if not local_t2p_l949_8b2ab5495f_5._state else local_t2p_l949_8b2ab5495f_5.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1956_ffe4eacd2c, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1956_ffe4eacd2c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1956_ffe4eacd2c = True
    try:
        value_7 = local_t2p_l945_8ae1cd3c16_1
        local_t2p_l950_7de07bd2bf_7 = value_7
        value_9 = local_t2p_l950_7de07bd2bf_7
        value_10 = "trace"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l951_11288e5c97_12 = value_12
        value_14 = local_t2p_l950_7de07bd2bf_7
        value_15 = local_t2p_l951_11288e5c97_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l952_472874aa9d_16 = value_16
        value_18 = local_t2p_l952_472874aa9d_16
        value_19 = local_t2p_l950_7de07bd2bf_7
        value_20 = local_t2p_l951_11288e5c97_12
        value_21 = local_t2p_l949_8b2ab5495f_5
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l953_200146000a_23 = _Cell(value_23)
        value_25 = local_t2p_l953_200146000a_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_26, True)
        value_28 = value_27
        return value_28
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1961_5585c06ecd = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_1961_5585c06ecd(state, local_t2p_l1002_a29de88e82_0, local_t2p_l1003_db9667e87b_1, local_t2p_l1004_c427ada3bf_2, local_t2p_l1005_b9cccd6e93_3, local_t2p_l1006_14395d4aad_4, local_t2p_l1007_cf393ce8a8_5, local_t2p_l1008_bf0a245b94_6, local_t2p_l1009_59750beb02_7, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_1961_5585c06ecd"
    if not _by_value:
        local_t2p_l1002_a29de88e82_0 = local_t2p_l1002_a29de88e82_0._value if not local_t2p_l1002_a29de88e82_0._state else local_t2p_l1002_a29de88e82_0.get()
        local_t2p_l1003_db9667e87b_1 = local_t2p_l1003_db9667e87b_1._value if not local_t2p_l1003_db9667e87b_1._state else local_t2p_l1003_db9667e87b_1.get()
        local_t2p_l1007_cf393ce8a8_5 = local_t2p_l1007_cf393ce8a8_5._value if not local_t2p_l1007_cf393ce8a8_5._state else local_t2p_l1007_cf393ce8a8_5.get()
        local_t2p_l1008_bf0a245b94_6 = local_t2p_l1008_bf0a245b94_6._value if not local_t2p_l1008_bf0a245b94_6._state else local_t2p_l1008_bf0a245b94_6.get()
        local_t2p_l1009_59750beb02_7 = local_t2p_l1009_59750beb02_7._value if not local_t2p_l1009_59750beb02_7._state else local_t2p_l1009_59750beb02_7.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1961_5585c06ecd, unit_51fda80c043a, unit_7b3fe7ddb961, unit_7e146a847f0c, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1961_5585c06ecd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_7 as unit_7e146a847f0c
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1961_5585c06ecd = True
    try:
        value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l1010_9d06159309_9 = value_9
        value_11 = local_t2p_l1010_9d06159309_9
        value_12 = "construct"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l1011_0b8148a55f_14 = value_14
        value_16 = local_t2p_l1010_9d06159309_9
        value_17 = local_t2p_l1011_0b8148a55f_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l1012_d9641f60b9_18 = value_18
        value_20 = local_t2p_l1012_d9641f60b9_18
        value_21 = local_t2p_l1010_9d06159309_9
        value_22 = local_t2p_l1011_0b8148a55f_14
        value_23 = local_t2p_l1007_cf393ce8a8_5
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l1008_bf0a245b94_6
        local_t2p_l1013_78f7c393d1_25 = value_25
        value_27 = local_t2p_l1013_78f7c393d1_25
        value_28 = "map"
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
        value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_27, value_29, True)
        local_t2p_l1014_c613cca9a6_30 = value_30
        value_32 = local_t2p_l1013_78f7c393d1_25
        value_33 = local_t2p_l1014_c613cca9a6_30
        value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_32, value_33, True)
        local_t2p_l1015_0e45ce844a_34 = value_34
        value_36 = local_t2p_l1015_0e45ce844a_34
        value_37 = local_t2p_l1013_78f7c393d1_25
        value_38 = local_t2p_l1014_c613cca9a6_30
        value_39 = local_t2p_l1002_a29de88e82_0
        value_40 = _Cell(value_39)
        value_41 = local_t2p_l1003_db9667e87b_1
        value_42 = _Cell(value_41)
        def value_43(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_call_19_7f6e8d75dc(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_44 = capture0._value if not capture0._state else capture0.get()
                value_45 = _Cell(value_44)
                value_46 = capture1._value if not capture1._state else capture1.get()
                value_47 = _storage._copy_e18b50ad06c684(value_46, True)
                value_48 = _Cell(value_47)
                return value_43(value_45, value_48)
            return _Function(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_call_19_7f6e8d75dc, invoke, clone, state._function_code(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_call_19_7f6e8d75dc), (state, capture0, capture1,))
        value_49 = value_43(value_40, value_42)
        value_50 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_49, True)
        value_51 = _Cell(value_50)
        value_52 = _Vector([value_51], 1)
        local_t2p_l1016_c31e294762_52 = _Cell(value_52)
        value_54 = local_t2p_l1016_c31e294762_52
        value_55 = value_54
        value_56 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_36, value_37, value_38, value_55, True)
        value_57 = value_56
        value_58 = _Cell(value_57)
        value_59 = local_t2p_l1009_59750beb02_7
        value_60 = _Cell(value_59)
        value_61 = _Vector([value_24, value_58, value_60], 3)
        local_t2p_l1017_9476119c8e_61 = _Cell(value_61)
        value_63 = local_t2p_l1017_9476119c8e_61
        value_64 = value_63
        value_65 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_64, True)
        value_66 = value_65
        return value_66
        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_67
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_19_a6c1a308bb = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_19_a6c1a308bb(state, local_t2p_l1018_14cb2ba68c_0, local_t2p_l1019_ac9ed1027f_1, local_t2p_l1020_1030a3f7bd_2, local_t2p_l1021_4bcb4f8976_3, local_t2p_l1022_a0269abee9_4, local_t2p_l1023_c295018892_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_19_a6c1a308bb"
    if not _by_value:
        local_t2p_l1018_14cb2ba68c_0 = local_t2p_l1018_14cb2ba68c_0._value if not local_t2p_l1018_14cb2ba68c_0._state else local_t2p_l1018_14cb2ba68c_0.get()
        local_t2p_l1019_ac9ed1027f_1 = local_t2p_l1019_ac9ed1027f_1._value if not local_t2p_l1019_ac9ed1027f_1._state else local_t2p_l1019_ac9ed1027f_1.get()
        local_t2p_l1020_1030a3f7bd_2 = local_t2p_l1020_1030a3f7bd_2._value if not local_t2p_l1020_1030a3f7bd_2._state else local_t2p_l1020_1030a3f7bd_2.get()
        local_t2p_l1021_4bcb4f8976_3 = local_t2p_l1021_4bcb4f8976_3._value if not local_t2p_l1021_4bcb4f8976_3._state else local_t2p_l1021_4bcb4f8976_3.get()
        local_t2p_l1023_c295018892_5 = local_t2p_l1023_c295018892_5._value if not local_t2p_l1023_c295018892_5._state else local_t2p_l1023_c295018892_5.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_19_a6c1a308bb, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_19_a6c1a308bb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_19_a6c1a308bb = True
    try:
        value_7 = local_t2p_l1018_14cb2ba68c_0
        value_8 = local_t2p_l1019_ac9ed1027f_1
        value_9 = local_t2p_l1023_c295018892_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1020_1030a3f7bd_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1021_4bcb4f8976_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1023_c295018892_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l1023_c295018892_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = local_t2p_l1023_c295018892_5
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 2.0, True)
        value_21 = fn_vendor_cordis_src_reflect_ts_t2p_fn_1961_5585c06ecd(state, value_7, value_8, value_10, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value
