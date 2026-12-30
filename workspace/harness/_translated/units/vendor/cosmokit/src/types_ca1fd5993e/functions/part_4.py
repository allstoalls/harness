# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_2728_95e70147f4 = False
def fn_vendor_cosmokit_src_types_ts_t2p_fn_2728_95e70147f4(state, local_t2p_l296_e9b6d1fa5b_0, local_t2p_l297_2848b409cc_1, local_t2p_l298_485020c907_2, local_t2p_l299_75376850f1_3, local_t2p_l300_5837fcac6d_4, local_t2p_l301_ffbfeb1fe0_5, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_fn_2728_95e70147f4"
    if not _by_value:
        local_t2p_l296_e9b6d1fa5b_0 = local_t2p_l296_e9b6d1fa5b_0._value if not local_t2p_l296_e9b6d1fa5b_0._state else local_t2p_l296_e9b6d1fa5b_0.get()
        local_t2p_l301_ffbfeb1fe0_5 = local_t2p_l301_ffbfeb1fe0_5._value if not local_t2p_l301_ffbfeb1fe0_5._state else local_t2p_l301_ffbfeb1fe0_5.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_2728_95e70147f4, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_2728_95e70147f4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_2728_95e70147f4 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "hex", False, True)
        local_t2p_l302_10e8864d93_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "buffer", False, True)
        local_t2p_l303_3e82642130_9 = value_9
        value_11 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, "Buffer", True, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = "undefined"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_13, value_15, True)
        value_17 = not (value_16)
        value_18 = value_17
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_19, True)
        if value_20:
            value_21 = local_t2p_l296_e9b6d1fa5b_0
            value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_21, True)
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_24 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Buffer", True, True)
            local_t2p_l304_f7bf752b09_24 = value_24
            value_26 = local_t2p_l304_f7bf752b09_24
            value_27 = "from"
            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
            value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_26, value_28, True)
            local_t2p_l305_b60955803d_29 = value_29
            value_31 = local_t2p_l304_f7bf752b09_24
            value_32 = local_t2p_l305_b60955803d_29
            value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_31, value_32, True)
            local_t2p_l306_e215249c92_33 = value_33
            value_35 = local_t2p_l306_e215249c92_33
            value_36 = local_t2p_l304_f7bf752b09_24
            value_37 = local_t2p_l305_b60955803d_29
            value_38 = local_t2p_l301_ffbfeb1fe0_5
            value_39 = _Cell(value_38)
            value_40 = "hex"
            value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
            value_42 = _Cell(value_41)
            value_43 = _Vector([value_39, value_42], 2)
            local_t2p_l307_165bfd6498_43 = _Cell(value_43)
            value_45 = local_t2p_l307_165bfd6498_43
            value_46 = value_45
            value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_35, value_36, value_37, value_46, True)
            value_48 = value_47
            value_49 = _Cell(value_48)
            value_50 = _Vector([value_49], 1)
            local_t2p_l308_3e54626ab3_50 = _Cell(value_50)
            value_52 = local_t2p_l308_3e54626ab3_50
            value_53 = value_52
            value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_22, value_23, value_53, "fromSource", True, True)
            return value_54
        else:
            pass
        value_55 = local_t2p_l302_10e8864d93_7
        value_56 = local_t2p_l301_ffbfeb1fe0_5
        value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_56, "length", True)
        value_58 = 2.0
        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_58,))
        value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsRemainder_370981____7ca9cbac00(state, value_57, value_59, True)
        value_61 = 0.0
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_61,))
        value_63 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_60, value_62, True)
        value_64 = value_63
        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_64,))
        value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_65, True)
        if value_66:
            value_68 = local_t2p_l301_ffbfeb1fe0_5
            value_67 = value_68
        else:
            value_69 = local_t2p_l301_ffbfeb1fe0_5
            local_t2p_l309_1a90556cb8_69 = value_69
            value_71 = local_t2p_l309_1a90556cb8_69
            value_72 = "slice"
            value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
            value_74 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_71, value_73, True)
            local_t2p_l310_3975a271aa_74 = value_74
            value_76 = local_t2p_l309_1a90556cb8_69
            value_77 = local_t2p_l310_3975a271aa_74
            value_78 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_76, value_77, True)
            local_t2p_l311_53ad2dc0e0_78 = value_78
            value_80 = local_t2p_l311_53ad2dc0e0_78
            value_81 = local_t2p_l309_1a90556cb8_69
            value_82 = local_t2p_l310_3975a271aa_74
            value_83 = 0.0
            value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_83,))
            value_85 = _Cell(value_84)
            value_86 = local_t2p_l301_ffbfeb1fe0_5
            value_87 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_86, "length", True)
            value_88 = 1.0
            value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_88,))
            value_90 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_87, value_89, True)
            value_91 = _Cell(value_90)
            value_92 = _Vector([value_85, value_91], 2)
            local_t2p_l312_ab6f8b126c_92 = _Cell(value_92)
            value_94 = local_t2p_l312_ab6f8b126c_92
            value_95 = value_94
            value_96 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_80, value_81, value_82, value_95, True)
            value_97 = value_96
            value_67 = value_97
        value_98 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_55, value_67, True)
        value_99 = local_t2p_l303_3e82642130_9
        value_100 = _Vector([], 0)
        local_t2p_l313_f74b5ddcdd_100 = _Cell(value_100)
        value_102 = local_t2p_l313_f74b5ddcdd_100
        value_103 = value_102
        value_104 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_103, True)
        value_105 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_99, value_104, True)
        value_106 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "i", True, True)
        local_t2p_l314_1c638b37ab_106 = _Cell(value_106)
        value_108 = local_t2p_l314_1c638b37ab_106._value if not local_t2p_l314_1c638b37ab_106._state else local_t2p_l314_1c638b37ab_106.get()
        value_109 = 0.0
        value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_109,))
        value_111 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_108, value_110, True)
        value_112 = local_t2p_l314_1c638b37ab_106._value if not local_t2p_l314_1c638b37ab_106._state else local_t2p_l314_1c638b37ab_106.get()
        value_113 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_112, True)
        local_t2p_l314_1c638b37ab_106._value = value_113
        local_t2p_l314_1c638b37ab_106._state = 0
        while True:
            value_114 = local_t2p_l314_1c638b37ab_106._value if not local_t2p_l314_1c638b37ab_106._state else local_t2p_l314_1c638b37ab_106.get()
            value_115 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_114, True)
            value_116 = local_t2p_l302_10e8864d93_7
            value_117 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_116, True)
            value_118 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_117, "length", True)
            value_119 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_115, value_118, "Lt", True)
            value_120 = value_119
            value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_120,))
            value_122 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_121, True)
            value_123 = value_122
            if not value_123:
                break
            try:
                value_124 = local_t2p_l303_3e82642130_9
                value_125 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_124, True)
                local_t2p_l315_124c45f2b1_125 = value_125
                value_127 = local_t2p_l315_124c45f2b1_125
                value_128 = "push"
                value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_128,))
                value_130 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_127, value_129, True)
                local_t2p_l316_152145f1e3_130 = value_130
                value_132 = local_t2p_l315_124c45f2b1_125
                value_133 = local_t2p_l316_152145f1e3_130
                value_134 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_132, value_133, True)
                local_t2p_l317_421895d534_134 = value_134
                value_136 = local_t2p_l317_421895d534_134
                value_137 = local_t2p_l315_124c45f2b1_125
                value_138 = local_t2p_l316_152145f1e3_130
                value_139 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "parseInt", True, True)
                value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_141 = ""
                value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_141,))
                value_143 = local_t2p_l302_10e8864d93_7
                value_144 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_143, True)
                value_145 = local_t2p_l314_1c638b37ab_106._value if not local_t2p_l314_1c638b37ab_106._state else local_t2p_l314_1c638b37ab_106.get()
                value_146 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_145, True)
                value_147 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_144, value_146, True)
                value_148 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_147, True)
                value_149 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_142, value_148, True)
                value_150 = ""
                value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_150,))
                value_152 = local_t2p_l302_10e8864d93_7
                value_153 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_152, True)
                value_154 = local_t2p_l314_1c638b37ab_106._value if not local_t2p_l314_1c638b37ab_106._state else local_t2p_l314_1c638b37ab_106.get()
                value_155 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_154, True)
                value_156 = 1.0
                value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_156,))
                value_158 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_155, value_157, True)
                value_159 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_153, value_158, True)
                value_160 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_159, True)
                value_161 = ""
                value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_161,))
                value_163 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_160, value_162, True)
                value_164 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_151, value_163, True)
                value_165 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_149, value_164, True)
                value_166 = _Cell(value_165)
                value_167 = 16.0
                value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_167,))
                value_169 = _Cell(value_168)
                value_170 = _Vector([value_166, value_169], 2)
                local_t2p_l318_9016ab678c_170 = _Cell(value_170)
                value_172 = local_t2p_l318_9016ab678c_170
                value_173 = value_172
                value_174 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_139, value_140, value_173, "parseInt", True, True)
                value_175 = _Cell(value_174)
                value_176 = _Vector([value_175], 1)
                local_t2p_l319_55f9447d0a_176 = _Cell(value_176)
                value_178 = local_t2p_l319_55f9447d0a_176
                value_179 = value_178
                value_180 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_136, value_137, value_138, value_179, True)
                value_181 = value_180
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_182 = local_t2p_l314_1c638b37ab_106._value if not local_t2p_l314_1c638b37ab_106._state else local_t2p_l314_1c638b37ab_106.get()
                value_183 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_182, True)
                local_t2p_l314_1c638b37ab_106._value = value_183
                local_t2p_l314_1c638b37ab_106._state = 0
                value_184 = local_t2p_l314_1c638b37ab_106._value if not local_t2p_l314_1c638b37ab_106._state else local_t2p_l314_1c638b37ab_106.get()
                value_185 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_184, "i", True)
                local_t2p_l320_011cf9de93_185 = value_185
                value_187 = local_t2p_l320_011cf9de93_185
                value_188 = 2.0
                value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_188,))
                value_190 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_187, value_189, True)
                local_t2p_l321_fbd27d887b_190 = value_190
                value_192 = local_t2p_l314_1c638b37ab_106._value if not local_t2p_l314_1c638b37ab_106._state else local_t2p_l314_1c638b37ab_106.get()
                value_193 = local_t2p_l321_fbd27d887b_190
                value_194 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_192, value_193, True)
                value_195 = local_t2p_l321_fbd27d887b_190
                value_196 = value_195
                value_197 = value_196
                value_198 = value_197
            except _Continue:
                continue
            except _Break:
                break
        value_199 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Uint8Array", True, True)
        local_t2p_l322_de35ee4485_199 = value_199
        value_201 = local_t2p_l322_de35ee4485_199
        value_202 = "from"
        value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_202,))
        value_204 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_201, value_203, True)
        local_t2p_l323_ed570822ba_204 = value_204
        value_206 = local_t2p_l322_de35ee4485_199
        value_207 = local_t2p_l323_ed570822ba_204
        value_208 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_206, value_207, True)
        local_t2p_l324_b4cf9a5979_208 = value_208
        value_210 = local_t2p_l324_b4cf9a5979_208
        value_211 = local_t2p_l322_de35ee4485_199
        value_212 = local_t2p_l323_ed570822ba_204
        value_213 = local_t2p_l303_3e82642130_9
        value_214 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_213, True)
        value_215 = _Cell(value_214)
        value_216 = _Vector([value_215], 1)
        local_t2p_l325_70cef00322_216 = _Cell(value_216)
        value_218 = local_t2p_l325_70cef00322_216
        value_219 = value_218
        value_220 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_210, value_211, value_212, value_219, True)
        value_221 = value_220
        value_222 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_221, "buffer", True)
        return value_222
        value_223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_223
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_call_57_3657e40769 = False
def fn_vendor_cosmokit_src_types_ts_t2p_call_57_3657e40769(state, local_t2p_l368_362cc58a57_0, local_t2p_l369_94f30f14f9_1, local_t2p_l370_2b87c65c33_2, local_t2p_l371_6ecd3c440e_3, local_t2p_l372_e9c71ca793_4, local_t2p_l373_fd1ef3ff75_5, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_call_57_3657e40769"
    if not _by_value:
        local_t2p_l368_362cc58a57_0 = local_t2p_l368_362cc58a57_0._value if not local_t2p_l368_362cc58a57_0._state else local_t2p_l368_362cc58a57_0.get()
        local_t2p_l369_94f30f14f9_1 = local_t2p_l369_94f30f14f9_1._value if not local_t2p_l369_94f30f14f9_1._state else local_t2p_l369_94f30f14f9_1.get()
        local_t2p_l370_2b87c65c33_2 = local_t2p_l370_2b87c65c33_2._value if not local_t2p_l370_2b87c65c33_2._state else local_t2p_l370_2b87c65c33_2.get()
        local_t2p_l371_6ecd3c440e_3 = local_t2p_l371_6ecd3c440e_3._value if not local_t2p_l371_6ecd3c440e_3._state else local_t2p_l371_6ecd3c440e_3.get()
        local_t2p_l372_e9c71ca793_4 = local_t2p_l372_e9c71ca793_4._value if not local_t2p_l372_e9c71ca793_4._state else local_t2p_l372_e9c71ca793_4.get()
        local_t2p_l373_fd1ef3ff75_5 = local_t2p_l373_fd1ef3ff75_5._value if not local_t2p_l373_fd1ef3ff75_5._state else local_t2p_l373_fd1ef3ff75_5.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_57_3657e40769, unit_0d6800c00f43, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_57_3657e40769:
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_5 as unit_0d6800c00f43
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_57_3657e40769 = True
    try:
        value_7 = local_t2p_l368_362cc58a57_0
        value_8 = local_t2p_l369_94f30f14f9_1
        value_9 = local_t2p_l373_fd1ef3ff75_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l370_2b87c65c33_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l371_6ecd3c440e_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l372_e9c71ca793_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l373_fd1ef3ff75_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = local_t2p_l373_fd1ef3ff75_5
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 1.0, True)
        value_21 = unit_0d6800c00f43.fn_vendor_cosmokit_src_types_ts_t2p_fn_5748_971e474242(state, value_7, value_8, value_10, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_call_ve_c0f5cd17f5 = False
def fn_vendor_cosmokit_src_types_ts_t2p_call_ve_c0f5cd17f5(state, local_t2p_l537_b6bbef3564_0, local_t2p_l538_5b7157ca52_1, local_t2p_l539_8d81df9e6d_2, local_t2p_l540_bee0969299_3, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_call_ve_c0f5cd17f5"
    if not _by_value:
        local_t2p_l537_b6bbef3564_0 = local_t2p_l537_b6bbef3564_0._value if not local_t2p_l537_b6bbef3564_0._state else local_t2p_l537_b6bbef3564_0.get()
        local_t2p_l538_5b7157ca52_1 = local_t2p_l538_5b7157ca52_1._value if not local_t2p_l538_5b7157ca52_1._state else local_t2p_l538_5b7157ca52_1.get()
        local_t2p_l540_bee0969299_3 = local_t2p_l540_bee0969299_3._value if not local_t2p_l540_bee0969299_3._state else local_t2p_l540_bee0969299_3.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_ve_c0f5cd17f5, unit_435a03445ff2, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_ve_c0f5cd17f5:
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_d as unit_435a03445ff2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_ve_c0f5cd17f5 = True
    try:
        value_5 = local_t2p_l538_5b7157ca52_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l540_bee0969299_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l537_b6bbef3564_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l540_bee0969299_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l540_bee0969299_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l540_bee0969299_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_435a03445ff2.fn_vendor_cosmokit_src_types_ts_deepEqual_5_4735166f09(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value
