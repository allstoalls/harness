# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_49e1480c85 = False
def fn____npm_cache_packages_e149b34141797f1bdf_49e1480c85(state, local_t2p_l179_3f91bb9e57_0, local_t2p_l180_1b5db7117d_1, local_t2p_l181_d33c509333_2, local_t2p_l182_cadb927072_3, local_t2p_l183_c8ce4b4dfb_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_49e1480c85"
    if not _by_value:
        local_t2p_l182_cadb927072_3 = local_t2p_l182_cadb927072_3._value if not local_t2p_l182_cadb927072_3._state else local_t2p_l182_cadb927072_3.get()
        local_t2p_l183_c8ce4b4dfb_4 = local_t2p_l183_c8ce4b4dfb_4._value if not local_t2p_l183_c8ce4b4dfb_4._state else local_t2p_l183_c8ce4b4dfb_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_49e1480c85, unit_32323df03657, unit_3a82fba7b74a, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_49e1480c85:
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_8 as unit_32323df03657
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_1 as unit_3a82fba7b74a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_49e1480c85 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "root", False, True)
        local_t2p_l184_b59a86a168_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "idToSchema", False, True)
        local_t2p_l185_cf50a3ed13_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "makeURI", False, True)
        local_t2p_l186_9ff616a9ae_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "extractToDef", False, True)
        local_t2p_l187_a8ac76b31e_12 = value_12
        value_14 = local_t2p_l184_b59a86a168_6
        value_15 = local_t2p_l182_cadb927072_3
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "seen", True)
        local_t2p_l188_42f5e9db0d_16 = value_16
        value_18 = local_t2p_l188_42f5e9db0d_16
        value_19 = "get"
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_18, value_20, True)
        local_t2p_l189_8a5c294126_21 = value_21
        value_23 = local_t2p_l188_42f5e9db0d_16
        value_24 = local_t2p_l189_8a5c294126_21
        value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_23, value_24, True)
        local_t2p_l190_f685e4f0ec_25 = value_25
        value_27 = local_t2p_l190_f685e4f0ec_25
        value_28 = local_t2p_l188_42f5e9db0d_16
        value_29 = local_t2p_l189_8a5c294126_21
        value_30 = local_t2p_l183_c8ce4b4dfb_4
        value_31 = _Cell(value_30)
        value_32 = _Vector([value_31], 1)
        local_t2p_l191_cb775d94fb_32 = _Cell(value_32)
        value_34 = local_t2p_l191_cb775d94fb_32
        value_35 = value_34
        value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_27, value_28, value_29, value_35, True)
        value_37 = value_36
        value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_37, True)
        value_39 = local_t2p_l184_b59a86a168_6
        value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_39, True)
        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_40, True)
        value_42 = not (value_41)
        value_43 = value_42
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_43,))
        value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_44, True)
        if value_45:
            value_46 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
            value_47 = "Unprocessed schema. This is a bug in Zod."
            value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
            value_49 = _Cell(value_48)
            value_50 = _Vector([value_49], 1)
            local_t2p_l192_b4c235048b_50 = _Cell(value_50)
            value_52 = local_t2p_l192_b4c235048b_50
            value_53 = value_52
            value_54 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_46, value_53, True)
            raise _Thrown("_exception_e18b50ad06c684", value_54, True)
        else:
            pass
        value_55 = local_t2p_l182_cadb927072_3
        value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_55, "external", True)
        local_t2p_l193_447a231ebb_56 = value_56
        value_58 = local_t2p_l193_447a231ebb_56
        value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_58, True)
        if value_59:
            value_61 = local_t2p_l182_cadb927072_3
            value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_61, "sharedDefsExtractedFor", True)
            value_63 = local_t2p_l182_cadb927072_3
            value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_63, "external", True)
            value_65 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_62, value_64, True)
            value_66 = value_65
            value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_66,))
            value_60 = value_67
        else:
            value_68 = local_t2p_l193_447a231ebb_56
            value_60 = value_68
        value_69 = value_60
        value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_69, True)
        if value_70:
            value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            raise _Return(value_71)
        else:
            pass
        value_72 = local_t2p_l185_cf50a3ed13_8
        value_73 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Map", True, True)
        value_74 = _Vector([], 0)
        local_t2p_l194_cfeac37c04_74 = _Cell(value_74)
        value_76 = local_t2p_l194_cfeac37c04_74
        value_77 = value_76
        value_78 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_73, value_77, True)
        value_79 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_72, value_78, True)
        value_80 = local_t2p_l182_cadb927072_3
        value_81 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_80, "seen", True)
        local_t2p_l195_c327a541d6_81 = value_81
        value_83 = local_t2p_l195_c327a541d6_81
        value_84 = "entries"
        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
        value_86 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_83, value_85, True)
        local_t2p_l196_c7afb23433_86 = value_86
        value_88 = local_t2p_l195_c327a541d6_81
        value_89 = local_t2p_l196_c7afb23433_86
        value_90 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_88, value_89, True)
        local_t2p_l197_205f8a75d2_90 = value_90
        value_92 = local_t2p_l197_205f8a75d2_90
        value_93 = local_t2p_l195_c327a541d6_81
        value_94 = local_t2p_l196_c7afb23433_86
        value_95 = _Vector([], 0)
        local_t2p_l198_da5bf2b888_95 = _Cell(value_95)
        value_97 = local_t2p_l198_da5bf2b888_95
        value_98 = value_97
        value_99 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_92, value_93, value_94, value_98, True)
        value_100 = value_99
        value_101 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_100, True)
        local_t2p_l199_7c77063e68_101 = value_101
        value_103 = local_t2p_l199_7c77063e68_101
        value_104 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_103, 0.0, True)
        local_t2p_l200_41909c15b8_104 = value_104
        value_106 = None
        try:
            try:
                while True:
                    value_108 = local_t2p_l200_41909c15b8_104
                    value_109 = value_108 >= 0.0
                    value_110 = value_109
                    if not value_110:
                        break
                    try:
                        def value_111():
                            nonlocal local_t2p_l182_cadb927072_3, local_t2p_l183_c8ce4b4dfb_4, local_t2p_l200_41909c15b8_104
                            value_112 = local_t2p_l199_7c77063e68_101
                            value_113 = local_t2p_l200_41909c15b8_104
                            value_114 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_112, value_113, True)
                            local_t2p_l201_6cec617665_114 = value_114
                            value_116 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "id", False, True)
                            local_t2p_l202_29620d5fd4_116 = value_116
                            value_118 = local_t2p_l202_29620d5fd4_116
                            value_119 = local_t2p_l182_cadb927072_3
                            value_120 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_119, "metadataRegistry", True)
                            local_t2p_l203_4e0e49947a_120 = value_120
                            value_122 = local_t2p_l203_4e0e49947a_120
                            value_123 = "get"
                            value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_123,))
                            value_125 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_122, value_124, True)
                            local_t2p_l204_5d2babe075_125 = value_125
                            value_127 = local_t2p_l203_4e0e49947a_120
                            value_128 = local_t2p_l204_5d2babe075_125
                            value_129 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_127, value_128, True)
                            local_t2p_l205_1523613f66_129 = value_129
                            value_131 = local_t2p_l205_1523613f66_129
                            value_132 = local_t2p_l203_4e0e49947a_120
                            value_133 = local_t2p_l204_5d2babe075_125
                            value_134 = local_t2p_l201_6cec617665_114
                            value_135 = 0.0
                            value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_135,))
                            value_137 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_134, value_136, True)
                            value_138 = _Cell(value_137)
                            value_139 = _Vector([value_138], 1)
                            local_t2p_l206_5d7f623191_139 = _Cell(value_139)
                            value_141 = local_t2p_l206_5d7f623191_139
                            value_142 = value_141
                            value_143 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_131, value_132, value_133, value_142, True)
                            value_144 = value_143
                            local_t2p_l207_f203ca8f52_144 = value_144
                            value_146 = local_t2p_l207_f203ca8f52_144
                            value_147 = value_146.tag
                            value_148 = value_147 == 0
                            value_149 = value_148
                            if not value_148:
                                value_150 = local_t2p_l207_f203ca8f52_144
                                value_151 = value_150.tag
                                value_152 = value_151 == 1
                                value_149 = value_152
                            if value_149:
                                value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_153 = value_154
                            else:
                                value_155 = local_t2p_l207_f203ca8f52_144
                                value_156 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_155, "id", True)
                                value_153 = value_156
                            value_157 = value_153
                            value_158 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_118, value_157, True)
                            value_159 = local_t2p_l202_29620d5fd4_116
                            value_160 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_159, True)
                            value_161 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_160, True)
                            if value_161:
                                value_162 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "existing", False, True)
                                local_t2p_l208_22c452a454_162 = value_162
                                value_164 = local_t2p_l208_22c452a454_162
                                value_165 = local_t2p_l185_cf50a3ed13_8
                                value_166 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_165, True)
                                local_t2p_l209_724b6680cc_166 = value_166
                                value_168 = local_t2p_l209_724b6680cc_166
                                value_169 = "get"
                                value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_169,))
                                value_171 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_168, value_170, True)
                                local_t2p_l210_0f00f135c2_171 = value_171
                                value_173 = local_t2p_l209_724b6680cc_166
                                value_174 = local_t2p_l210_0f00f135c2_171
                                value_175 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_173, value_174, True)
                                local_t2p_l211_804722c2e7_175 = value_175
                                value_177 = local_t2p_l211_804722c2e7_175
                                value_178 = local_t2p_l209_724b6680cc_166
                                value_179 = local_t2p_l210_0f00f135c2_171
                                value_180 = local_t2p_l202_29620d5fd4_116
                                value_181 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_180, True)
                                value_182 = _Cell(value_181)
                                value_183 = _Vector([value_182], 1)
                                local_t2p_l212_c44a312e45_183 = _Cell(value_183)
                                value_185 = local_t2p_l212_c44a312e45_183
                                value_186 = value_185
                                value_187 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_177, value_178, value_179, value_186, True)
                                value_188 = value_187
                                value_189 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_164, value_188, True)
                                value_190 = local_t2p_l208_22c452a454_162
                                value_191 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_190, True)
                                local_t2p_l213_82c75efeee_191 = value_191
                                value_193 = local_t2p_l213_82c75efeee_191
                                value_194 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_193, True)
                                if value_194:
                                    value_196 = local_t2p_l208_22c452a454_162
                                    value_197 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_196, True)
                                    value_198 = local_t2p_l201_6cec617665_114
                                    value_199 = 0.0
                                    value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_199,))
                                    value_201 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_198, value_200, True)
                                    value_202 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_197, value_201, True)
                                    value_203 = not (value_202)
                                    value_204 = value_203
                                    value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_204,))
                                    value_195 = value_205
                                else:
                                    value_206 = local_t2p_l213_82c75efeee_191
                                    value_195 = value_206
                                value_207 = value_195
                                value_208 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_207, True)
                                if value_208:
                                    value_209 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
                                    value_210 = "Duplicate schema id \""
                                    value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_210,))
                                    value_212 = local_t2p_l202_29620d5fd4_116
                                    value_213 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_212, True)
                                    value_214 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_213, True)
                                    value_215 = "\" detected during JSON Schema conversion. Two different schemas cannot share the same id when converted together."
                                    value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_215,))
                                    value_217 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_214, value_216, True)
                                    value_218 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_211, value_217, True)
                                    value_219 = _Cell(value_218)
                                    value_220 = _Vector([value_219], 1)
                                    local_t2p_l214_0cab2ba1c0_220 = _Cell(value_220)
                                    value_222 = local_t2p_l214_0cab2ba1c0_220
                                    value_223 = value_222
                                    value_224 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_209, value_223, True)
                                    raise _Thrown("_exception_e18b50ad06c684", value_224, True)
                                else:
                                    pass
                                value_225 = local_t2p_l185_cf50a3ed13_8
                                value_226 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_225, True)
                                local_t2p_l215_d22d0faa12_226 = value_226
                                value_228 = local_t2p_l215_d22d0faa12_226
                                value_229 = "set"
                                value_230 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_229,))
                                value_231 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_228, value_230, True)
                                local_t2p_l216_8c17a7d239_231 = value_231
                                value_233 = local_t2p_l215_d22d0faa12_226
                                value_234 = local_t2p_l216_8c17a7d239_231
                                value_235 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_233, value_234, True)
                                local_t2p_l217_b4ca42f6f8_235 = value_235
                                value_237 = local_t2p_l217_b4ca42f6f8_235
                                value_238 = local_t2p_l215_d22d0faa12_226
                                value_239 = local_t2p_l216_8c17a7d239_231
                                value_240 = local_t2p_l202_29620d5fd4_116
                                value_241 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_240, True)
                                value_242 = _Cell(value_241)
                                value_243 = local_t2p_l201_6cec617665_114
                                value_244 = 0.0
                                value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_244,))
                                value_246 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_243, value_245, True)
                                value_247 = _Cell(value_246)
                                value_248 = _Vector([value_242, value_247], 2)
                                local_t2p_l218_d0778f7314_248 = _Cell(value_248)
                                value_250 = local_t2p_l218_d0778f7314_248
                                value_251 = value_250
                                value_252 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_237, value_238, value_239, value_251, True)
                                value_253 = value_252
                            else:
                                pass
                        value_111()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_254():
                            nonlocal local_t2p_l182_cadb927072_3, local_t2p_l183_c8ce4b4dfb_4, local_t2p_l200_41909c15b8_104
                            value_255 = local_t2p_l199_7c77063e68_101
                            value_256 = local_t2p_l200_41909c15b8_104
                            value_257 = value_256 + 1.0
                            value_258 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_255, value_257, True)
                            local_t2p_l200_41909c15b8_104 = value_258
                        value_254()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_107:
                if value_107.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l219_02df5149c4_258 = _Cell(value_107.value)
                    value_260 = None
                    try:
                        try:
                            def value_262():
                                nonlocal local_t2p_l182_cadb927072_3, local_t2p_l183_c8ce4b4dfb_4, local_t2p_l200_41909c15b8_104
                                value_263 = local_t2p_l199_7c77063e68_101
                                value_264 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_263, True)
                            value_262()
                        except _Thrown as value_261:
                            if value_261.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l220_e44eb8cb0e_264 = _Cell(value_261.value)
                            else:
                                raise
                    except BaseException as value_261:
                        value_260 = value_261
                    if not isinstance(value_260, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_260):
                                pass
                        except BaseException as value_261:
                            value_260 = value_261
                    if value_260 is not None:
                        raise value_260
                    value_266 = local_t2p_l219_02df5149c4_258._value if not local_t2p_l219_02df5149c4_258._state else local_t2p_l219_02df5149c4_258.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_266, True)
                else:
                    raise
        except BaseException as value_107:
            value_106 = value_107
        if not isinstance(value_106, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_106):
                    value_267 = local_t2p_l199_7c77063e68_101
                    value_268 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_267, True)
            except BaseException as value_107:
                value_106 = value_107
        if value_106 is not None:
            raise value_106
        value_269 = local_t2p_l186_9ff616a9ae_10
        value_270 = local_t2p_l182_cadb927072_3
        value_271 = _Cell(value_270)
        value_272 = local_t2p_l184_b59a86a168_6
        value_273 = _Cell(value_272)
        def value_274(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_938f09747a(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_275 = capture0._value if not capture0._state else capture0.get()
                value_276 = _storage._copy_e18b50ad06c684(value_275, True)
                value_277 = _Cell(value_276)
                value_278 = capture1._value if not capture1._state else capture1.get()
                value_279 = _Cell(value_278)
                return value_274(value_277, value_279)
            return _Function(unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_938f09747a, invoke, clone, state._function_code(unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_938f09747a), (state, capture0, capture1,))
        value_280 = value_274(value_271, value_273)
        value_281 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "makeURI", 1.0, "(entry) => {\n        // comparing the seen objects because sometimes multiple schemas map to the same seen object. e.g. lazy\n        // external is configured\n        const defsSegment = ctx.target === \"draft-2020-12\" ? \"$defs\" : \"definitions\";\n        if (ctx.external) {\n            const externalId = ctx.external.registry.get(entry[0])?.id; // ?? \"__shared\";// `__schema${ctx.counter++}`;\n            // check if schema is in the external registry\n            const uriGenerator = ctx.external.uri ?? ((id) => id);\n            if (externalId) {\n                return { ref: uriGenerator(externalId) };\n            }\n            // otherwise, add to __shared\n            const id = entry[1].defId ?? entry[1].schema.id ?? `schema${ctx.counter++}`;\n            entry[1].defId = id; // set defId so it will be reused if needed\n            return { defId: id, ref: `${uriGenerator(\"__shared\")}#/${defsSegment}/${encodeJSONPointerSegment(id)}` };\n        }\n        const uriPrefix = `#`;\n        const defUriPrefix = `${uriPrefix}/${defsSegment}/`;\n        // an id-less root has nowhere to be extracted to, so it stays inline and self-references as `#`\n        if (entry[1] === root && !entry[1].schema.id) {\n            return { ref: uriPrefix };\n        }\n        // self-contained schema\n        const defId = entry[1].schema.id ?? `__schema${ctx.counter++}`;\n        return { defId, ref: defUriPrefix + encodeJSONPointerSegment(defId) };\n    }", False, True, value_280, True)
        value_282 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_269, value_281, True)
        value_283 = local_t2p_l187_a8ac76b31e_12
        value_284 = local_t2p_l186_9ff616a9ae_10
        value_285 = _Cell(value_284)
        def value_286(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_3a82fba7b74a.fn____npm_cache_packages_e149b34141797f1bdf_b701f33b57(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_287 = capture0._value if not capture0._state else capture0.get()
                value_288 = _Cell(value_287)
                return value_286(value_288)
            return _Function(unit_3a82fba7b74a.fn____npm_cache_packages_e149b34141797f1bdf_b701f33b57, invoke, clone, state._function_code(unit_3a82fba7b74a.fn____npm_cache_packages_e149b34141797f1bdf_b701f33b57), (state, capture0,))
        value_289 = value_286(value_285)
        value_290 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "extractToDef", 1.0, "(entry) => {\n        // if the schema is already a reference, do not extract it\n        if (entry[1].schema.$ref) {\n            return;\n        }\n        const seen = entry[1];\n        const { ref, defId } = makeURI(entry);\n        seen.def = { ...seen.schema };\n        // defId won't be set if the schema is a reference to an external schema or if the schema is the root schema\n        if (defId)\n            seen.defId = defId;\n        // wipe away all properties except $ref\n        const schema = seen.schema;\n        for (const key in schema) {\n            delete schema[key];\n        }\n        schema.$ref = ref;\n    }", False, True, value_289, True)
        value_291 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_283, value_290, True)
        value_292 = local_t2p_l182_cadb927072_3
        value_293 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_292, "cycles", True)
        value_294 = "throw"
        value_295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_294,))
        value_296 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_293, value_295, True)
        value_297 = value_296
        value_298 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_297,))
        value_299 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_298, True)
        if value_299:
            value_300 = local_t2p_l182_cadb927072_3
            value_301 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_300, "seen", True)
            local_t2p_l221_d6c300ab65_301 = value_301
            value_303 = local_t2p_l221_d6c300ab65_301
            value_304 = "entries"
            value_305 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_304,))
            value_306 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_303, value_305, True)
            local_t2p_l222_6f0d581dde_306 = value_306
            value_308 = local_t2p_l221_d6c300ab65_301
            value_309 = local_t2p_l222_6f0d581dde_306
            value_310 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_308, value_309, True)
            local_t2p_l223_5ab93ccfa9_310 = value_310
            value_312 = local_t2p_l223_5ab93ccfa9_310
            value_313 = local_t2p_l221_d6c300ab65_301
            value_314 = local_t2p_l222_6f0d581dde_306
            value_315 = _Vector([], 0)
            local_t2p_l224_cf6aece5de_315 = _Cell(value_315)
            value_317 = local_t2p_l224_cf6aece5de_315
            value_318 = value_317
            value_319 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_312, value_313, value_314, value_318, True)
            value_320 = value_319
            value_321 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_320, True)
            local_t2p_l225_a8efe57cb0_321 = value_321
            value_323 = local_t2p_l225_a8efe57cb0_321
            value_324 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_323, 0.0, True)
            local_t2p_l226_6c9e9c148d_324 = value_324
            value_326 = None
            try:
                try:
                    def value_328():
                        nonlocal local_t2p_l182_cadb927072_3, local_t2p_l183_c8ce4b4dfb_4, local_t2p_l226_6c9e9c148d_324
                        while True:
                            value_329 = local_t2p_l226_6c9e9c148d_324
                            value_330 = value_329 >= 0.0
                            value_331 = value_330
                            if not value_331:
                                break
                            try:
                                value_332 = local_t2p_l225_a8efe57cb0_321
                                value_333 = local_t2p_l226_6c9e9c148d_324
                                value_334 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_332, value_333, True)
                                local_t2p_l227_2d4d13c241_334 = value_334
                                value_336 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "seen", False, True)
                                local_t2p_l228_6a7fb1bc94_336 = value_336
                                value_338 = local_t2p_l228_6a7fb1bc94_336
                                value_339 = local_t2p_l227_2d4d13c241_334
                                value_340 = 1.0
                                value_341 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_340,))
                                value_342 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_339, value_341, True)
                                value_343 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_338, value_342, True)
                                value_344 = local_t2p_l228_6a7fb1bc94_336
                                value_345 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_344, True)
                                value_346 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_345, "cycle", True)
                                value_347 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_346, True)
                                if value_347:
                                    value_348 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
                                    value_349 = "Cycle detected: "
                                    value_350 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_349,))
                                    value_351 = "#/"
                                    value_352 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_351,))
                                    value_353 = local_t2p_l228_6a7fb1bc94_336
                                    value_354 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_353, True)
                                    value_355 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_354, "cycle", True)
                                    local_t2p_l229_5aaa784563_355 = value_355
                                    value_357 = local_t2p_l229_5aaa784563_355
                                    value_358 = value_357.tag
                                    value_359 = value_358 == 0
                                    value_360 = value_359
                                    if not value_359:
                                        value_361 = local_t2p_l229_5aaa784563_355
                                        value_362 = value_361.tag
                                        value_363 = value_362 == 1
                                        value_360 = value_363
                                    if value_360:
                                        value_365 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_364 = value_365
                                    else:
                                        def value_366():
                                            nonlocal local_t2p_l182_cadb927072_3, local_t2p_l183_c8ce4b4dfb_4, local_t2p_l226_6c9e9c148d_324
                                            value_367 = local_t2p_l229_5aaa784563_355
                                            local_t2p_l230_8e22a7c75d_367 = value_367
                                            value_369 = local_t2p_l230_8e22a7c75d_367
                                            value_370 = "join"
                                            value_371 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_370,))
                                            value_372 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_369, value_371, True)
                                            local_t2p_l231_a364d5672e_372 = value_372
                                            value_374 = local_t2p_l230_8e22a7c75d_367
                                            value_375 = local_t2p_l231_a364d5672e_372
                                            value_376 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_374, value_375, True)
                                            local_t2p_l232_30d45adcf1_376 = value_376
                                            value_378 = local_t2p_l232_30d45adcf1_376
                                            value_379 = local_t2p_l230_8e22a7c75d_367
                                            value_380 = local_t2p_l231_a364d5672e_372
                                            value_381 = "/"
                                            value_382 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_381,))
                                            value_383 = _Cell(value_382)
                                            value_384 = _Vector([value_383], 1)
                                            local_t2p_l233_e0ea624ee3_384 = _Cell(value_384)
                                            value_386 = local_t2p_l233_e0ea624ee3_384
                                            value_387 = value_386
                                            value_388 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_378, value_379, value_380, value_387, True)
                                            value_389 = value_388
                                            return value_389
                                        value_390 = value_366()
                                        value_364 = value_390
                                    value_391 = value_364
                                    value_392 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_391, True)
                                    value_393 = "/<root>"
                                    value_394 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_393,))
                                    value_395 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_392, value_394, True)
                                    value_396 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_352, value_395, True)
                                    value_397 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_350, value_396, True)
                                    value_398 = "\n\nSet the `cycles` parameter to `\"ref\"` to resolve cyclical schemas with defs."
                                    value_399 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_398,))
                                    value_400 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_397, value_399, True)
                                    value_401 = _Cell(value_400)
                                    value_402 = _Vector([value_401], 1)
                                    local_t2p_l234_99f8724dff_402 = _Cell(value_402)
                                    value_404 = local_t2p_l234_99f8724dff_402
                                    value_405 = value_404
                                    value_406 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_348, value_405, True)
                                    raise _Thrown("_exception_e18b50ad06c684", value_406, True)
                                else:
                                    pass
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                value_407 = local_t2p_l225_a8efe57cb0_321
                                value_408 = local_t2p_l226_6c9e9c148d_324
                                value_409 = value_408 + 1.0
                                value_410 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_407, value_409, True)
                                local_t2p_l226_6c9e9c148d_324 = value_410
                            except _Continue:
                                continue
                            except _Break:
                                break
                    value_328()
                except _Thrown as value_327:
                    if value_327.type_key == "_exception_e18b50ad06c684":
                        local_t2p_l235_26c22d455c_410 = _Cell(value_327.value)
                        value_412 = None
                        try:
                            try:
                                def value_414():
                                    nonlocal local_t2p_l182_cadb927072_3, local_t2p_l183_c8ce4b4dfb_4, local_t2p_l226_6c9e9c148d_324
                                    value_415 = local_t2p_l225_a8efe57cb0_321
                                    value_416 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_415, True)
                                value_414()
                            except _Thrown as value_413:
                                if value_413.type_key == "_exception_e18b50ad06c684":
                                    local_t2p_l236_fe30b3e5b5_416 = _Cell(value_413.value)
                                else:
                                    raise
                        except BaseException as value_413:
                            value_412 = value_413
                        if not isinstance(value_412, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_412):
                                    pass
                            except BaseException as value_413:
                                value_412 = value_413
                        if value_412 is not None:
                            raise value_412
                        value_418 = local_t2p_l235_26c22d455c_410._value if not local_t2p_l235_26c22d455c_410._state else local_t2p_l235_26c22d455c_410.get()
                        raise _Thrown("_exception_e18b50ad06c684", value_418, True)
                    else:
                        raise
            except BaseException as value_327:
                value_326 = value_327
            if not isinstance(value_326, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_326):
                        def value_419():
                            nonlocal local_t2p_l182_cadb927072_3, local_t2p_l183_c8ce4b4dfb_4, local_t2p_l226_6c9e9c148d_324
                            value_420 = local_t2p_l225_a8efe57cb0_321
                            value_421 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_420, True)
                        value_419()
                except BaseException as value_327:
                    value_326 = value_327
            if value_326 is not None:
                raise value_326
        else:
            pass
        value_422 = local_t2p_l182_cadb927072_3
        value_423 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_422, "seen", True)
        local_t2p_l237_c486ecb3d7_423 = value_423
        value_425 = local_t2p_l237_c486ecb3d7_423
        value_426 = "entries"
        value_427 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_426,))
        value_428 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_425, value_427, True)
        local_t2p_l238_82cc8a8f4f_428 = value_428
        value_430 = local_t2p_l237_c486ecb3d7_423
        value_431 = local_t2p_l238_82cc8a8f4f_428
        value_432 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_430, value_431, True)
        local_t2p_l239_4a1fc9c484_432 = value_432
        value_434 = local_t2p_l239_4a1fc9c484_432
        value_435 = local_t2p_l237_c486ecb3d7_423
        value_436 = local_t2p_l238_82cc8a8f4f_428
        value_437 = _Vector([], 0)
        local_t2p_l240_b2de68daa3_437 = _Cell(value_437)
        value_439 = local_t2p_l240_b2de68daa3_437
        value_440 = value_439
        value_441 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_434, value_435, value_436, value_440, True)
        value_442 = value_441
        value_443 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_442, True)
        local_t2p_l241_ea025e53d8_443 = value_443
        value_445 = local_t2p_l241_ea025e53d8_443
        value_446 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_445, 0.0, True)
        local_t2p_l242_b6edf2537f_446 = value_446
        value_448 = None
        try:
            try:
                while True:
                    value_450 = local_t2p_l242_b6edf2537f_446
                    value_451 = value_450 >= 0.0
                    value_452 = value_451
                    if not value_452:
                        break
                    try:
                        def value_453():
                            nonlocal local_t2p_l182_cadb927072_3, local_t2p_l183_c8ce4b4dfb_4, local_t2p_l242_b6edf2537f_446
                            value_454 = local_t2p_l241_ea025e53d8_443
                            value_455 = local_t2p_l242_b6edf2537f_446
                            value_456 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_454, value_455, True)
                            local_t2p_l243_ca8ea9adc4_456 = value_456
                            value_458 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "seen", False, True)
                            local_t2p_l244_a1c0e986e2_458 = value_458
                            value_460 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "id", False, True)
                            local_t2p_l245_2dbae27358_460 = value_460
                            value_462 = local_t2p_l244_a1c0e986e2_458
                            value_463 = local_t2p_l243_ca8ea9adc4_456
                            value_464 = 1.0
                            value_465 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_464,))
                            value_466 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_463, value_465, True)
                            value_467 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_462, value_466, True)
                            value_468 = local_t2p_l183_c8ce4b4dfb_4
                            value_469 = local_t2p_l243_ca8ea9adc4_456
                            value_470 = 0.0
                            value_471 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_470,))
                            value_472 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_469, value_471, True)
                            value_473 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_468, value_472, True)
                            value_474 = value_473
                            value_475 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_474,))
                            value_476 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_475, True)
                            if value_476:
                                value_477 = local_t2p_l187_a8ac76b31e_12
                                value_478 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_477, True)
                                value_479 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_480 = local_t2p_l243_ca8ea9adc4_456
                                value_481 = _Cell(value_480)
                                value_482 = _Vector([value_481], 1)
                                local_t2p_l246_0cb76d6b74_482 = _Cell(value_482)
                                value_484 = local_t2p_l246_0cb76d6b74_482
                                value_485 = value_484
                                value_486 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_478, value_479, value_485, "extractToDef", True, True)
                                raise _Continue()
                            else:
                                pass
                            value_487 = local_t2p_l182_cadb927072_3
                            value_488 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_487, "external", True)
                            value_489 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_488, True)
                            if value_489:
                                value_490 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ext", False, True)
                                local_t2p_l247_8ba40fafca_490 = value_490
                                value_492 = local_t2p_l247_8ba40fafca_490
                                value_493 = local_t2p_l182_cadb927072_3
                                value_494 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_493, "external", True)
                                value_495 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_494, "registry", True)
                                local_t2p_l248_babe08786a_495 = value_495
                                value_497 = local_t2p_l248_babe08786a_495
                                value_498 = "get"
                                value_499 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_498,))
                                value_500 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_497, value_499, True)
                                local_t2p_l249_fdaedc4341_500 = value_500
                                value_502 = local_t2p_l248_babe08786a_495
                                value_503 = local_t2p_l249_fdaedc4341_500
                                value_504 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_502, value_503, True)
                                local_t2p_l250_56655f14ae_504 = value_504
                                value_506 = local_t2p_l250_56655f14ae_504
                                value_507 = local_t2p_l248_babe08786a_495
                                value_508 = local_t2p_l249_fdaedc4341_500
                                value_509 = local_t2p_l243_ca8ea9adc4_456
                                value_510 = 0.0
                                value_511 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_510,))
                                value_512 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_509, value_511, True)
                                value_513 = _Cell(value_512)
                                value_514 = _Vector([value_513], 1)
                                local_t2p_l251_ee109d0e5e_514 = _Cell(value_514)
                                value_516 = local_t2p_l251_ee109d0e5e_514
                                value_517 = value_516
                                value_518 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_506, value_507, value_508, value_517, True)
                                value_519 = value_518
                                local_t2p_l252_8ef0626be3_519 = value_519
                                value_521 = local_t2p_l252_8ef0626be3_519
                                value_522 = value_521.tag
                                value_523 = value_522 == 0
                                value_524 = value_523
                                if not value_523:
                                    value_525 = local_t2p_l252_8ef0626be3_519
                                    value_526 = value_525.tag
                                    value_527 = value_526 == 1
                                    value_524 = value_527
                                if value_524:
                                    value_529 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    value_528 = value_529
                                else:
                                    value_530 = local_t2p_l252_8ef0626be3_519
                                    value_531 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_530, "id", True)
                                    value_528 = value_531
                                value_532 = value_528
                                value_533 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_492, value_532, True)
                                value_534 = local_t2p_l183_c8ce4b4dfb_4
                                value_535 = local_t2p_l243_ca8ea9adc4_456
                                value_536 = 0.0
                                value_537 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_536,))
                                value_538 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_535, value_537, True)
                                value_539 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_534, value_538, True)
                                value_540 = not (value_539)
                                value_541 = value_540
                                value_542 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_541,))
                                local_t2p_l253_976a7ba71d_542 = value_542
                                value_544 = local_t2p_l253_976a7ba71d_542
                                value_545 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_544, True)
                                if value_545:
                                    value_547 = local_t2p_l247_8ba40fafca_490
                                    value_548 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_547, True)
                                    value_546 = value_548
                                else:
                                    value_549 = local_t2p_l253_976a7ba71d_542
                                    value_546 = value_549
                                value_550 = value_546
                                value_551 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_550, True)
                                if value_551:
                                    value_552 = local_t2p_l187_a8ac76b31e_12
                                    value_553 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_552, True)
                                    value_554 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    value_555 = local_t2p_l243_ca8ea9adc4_456
                                    value_556 = _Cell(value_555)
                                    value_557 = _Vector([value_556], 1)
                                    local_t2p_l254_9eb1c5a67d_557 = _Cell(value_557)
                                    value_559 = local_t2p_l254_9eb1c5a67d_557
                                    value_560 = value_559
                                    value_561 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_553, value_554, value_560, "extractToDef", True, True)
                                    raise _Continue()
                                else:
                                    pass
                            else:
                                pass
                            value_562 = local_t2p_l245_2dbae27358_460
                            value_563 = local_t2p_l182_cadb927072_3
                            value_564 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_563, "metadataRegistry", True)
                            local_t2p_l255_f3b5395029_564 = value_564
                            value_566 = local_t2p_l255_f3b5395029_564
                            value_567 = "get"
                            value_568 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_567,))
                            value_569 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_566, value_568, True)
                            local_t2p_l256_f6bd75e590_569 = value_569
                            value_571 = local_t2p_l255_f3b5395029_564
                            value_572 = local_t2p_l256_f6bd75e590_569
                            value_573 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_571, value_572, True)
                            local_t2p_l257_5f50f1db47_573 = value_573
                            value_575 = local_t2p_l257_5f50f1db47_573
                            value_576 = local_t2p_l255_f3b5395029_564
                            value_577 = local_t2p_l256_f6bd75e590_569
                            value_578 = local_t2p_l243_ca8ea9adc4_456
                            value_579 = 0.0
                            value_580 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_579,))
                            value_581 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_578, value_580, True)
                            value_582 = _Cell(value_581)
                            value_583 = _Vector([value_582], 1)
                            local_t2p_l258_e93f55970c_583 = _Cell(value_583)
                            value_585 = local_t2p_l258_e93f55970c_583
                            value_586 = value_585
                            value_587 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_575, value_576, value_577, value_586, True)
                            value_588 = value_587
                            local_t2p_l259_a965fa378c_588 = value_588
                            value_590 = local_t2p_l259_a965fa378c_588
                            value_591 = value_590.tag
                            value_592 = value_591 == 0
                            value_593 = value_592
                            if not value_592:
                                value_594 = local_t2p_l259_a965fa378c_588
                                value_595 = value_594.tag
                                value_596 = value_595 == 1
                                value_593 = value_596
                            if value_593:
                                value_598 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_597 = value_598
                            else:
                                value_599 = local_t2p_l259_a965fa378c_588
                                value_600 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_599, "id", True)
                                value_597 = value_600
                            value_601 = value_597
                            value_602 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_562, value_601, True)
                            value_603 = local_t2p_l245_2dbae27358_460
                            value_604 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_603, True)
                            value_605 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_604, True)
                            if value_605:
                                value_606 = local_t2p_l187_a8ac76b31e_12
                                value_607 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_606, True)
                                value_608 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_609 = local_t2p_l243_ca8ea9adc4_456
                                value_610 = _Cell(value_609)
                                value_611 = _Vector([value_610], 1)
                                local_t2p_l260_14554628c3_611 = _Cell(value_611)
                                value_613 = local_t2p_l260_14554628c3_611
                                value_614 = value_613
                                value_615 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_607, value_608, value_614, "extractToDef", True, True)
                                raise _Continue()
                            else:
                                pass
                            value_616 = local_t2p_l244_a1c0e986e2_458
                            value_617 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_616, True)
                            value_618 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_617, "cycle", True)
                            value_619 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_618, True)
                            if value_619:
                                value_620 = local_t2p_l187_a8ac76b31e_12
                                value_621 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_620, True)
                                value_622 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_623 = local_t2p_l243_ca8ea9adc4_456
                                value_624 = _Cell(value_623)
                                value_625 = _Vector([value_624], 1)
                                local_t2p_l261_2cf8e99793_625 = _Cell(value_625)
                                value_627 = local_t2p_l261_2cf8e99793_625
                                value_628 = value_627
                                value_629 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_621, value_622, value_628, "extractToDef", True, True)
                                raise _Continue()
                            else:
                                pass
                            value_630 = local_t2p_l244_a1c0e986e2_458
                            value_631 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_630, True)
                            value_632 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_631, "count", True)
                            value_633 = 1.0
                            value_634 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_633,))
                            value_635 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_632, value_634, "Gt", True)
                            value_636 = value_635
                            value_637 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_636,))
                            value_638 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_637, True)
                            if value_638:
                                value_639 = local_t2p_l182_cadb927072_3
                                value_640 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_639, "reused", True)
                                value_641 = "ref"
                                value_642 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_641,))
                                value_643 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_640, value_642, True)
                                value_644 = value_643
                                value_645 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_644,))
                                value_646 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_645, True)
                                if value_646:
                                    value_647 = local_t2p_l187_a8ac76b31e_12
                                    value_648 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_647, True)
                                    value_649 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    value_650 = local_t2p_l243_ca8ea9adc4_456
                                    value_651 = _Cell(value_650)
                                    value_652 = _Vector([value_651], 1)
                                    local_t2p_l262_1a84a42345_652 = _Cell(value_652)
                                    value_654 = local_t2p_l262_1a84a42345_652
                                    value_655 = value_654
                                    value_656 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_648, value_649, value_655, "extractToDef", True, True)
                                else:
                                    pass
                            else:
                                pass
                        value_453()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_657():
                            nonlocal local_t2p_l182_cadb927072_3, local_t2p_l183_c8ce4b4dfb_4, local_t2p_l242_b6edf2537f_446
                            value_658 = local_t2p_l241_ea025e53d8_443
                            value_659 = local_t2p_l242_b6edf2537f_446
                            value_660 = value_659 + 1.0
                            value_661 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_658, value_660, True)
                            local_t2p_l242_b6edf2537f_446 = value_661
                        value_657()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_449:
                if value_449.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l263_8a9df07565_661 = _Cell(value_449.value)
                    value_663 = None
                    try:
                        try:
                            def value_665():
                                nonlocal local_t2p_l182_cadb927072_3, local_t2p_l183_c8ce4b4dfb_4, local_t2p_l242_b6edf2537f_446
                                value_666 = local_t2p_l241_ea025e53d8_443
                                value_667 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_666, True)
                            value_665()
                        except _Thrown as value_664:
                            if value_664.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l264_f5e4a8caf5_667 = _Cell(value_664.value)
                            else:
                                raise
                    except BaseException as value_664:
                        value_663 = value_664
                    if not isinstance(value_663, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_663):
                                pass
                        except BaseException as value_664:
                            value_663 = value_664
                    if value_663 is not None:
                        raise value_663
                    value_669 = local_t2p_l263_8a9df07565_661._value if not local_t2p_l263_8a9df07565_661._state else local_t2p_l263_8a9df07565_661.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_669, True)
                else:
                    raise
        except BaseException as value_449:
            value_448 = value_449
        if not isinstance(value_448, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_448):
                    value_670 = local_t2p_l241_ea025e53d8_443
                    value_671 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_670, True)
            except BaseException as value_449:
                value_448 = value_449
        if value_448 is not None:
            raise value_448
        value_672 = local_t2p_l182_cadb927072_3
        value_673 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_672, "external", True)
        value_674 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_673, True)
        if value_674:
            value_675 = local_t2p_l182_cadb927072_3
            local_t2p_l265_b22032509d_675 = value_675
            value_677 = "sharedDefsExtractedFor"
            value_678 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_677,))
            local_t2p_l266_fee92970db_678 = value_678
            value_680 = local_t2p_l182_cadb927072_3
            value_681 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_680, "external", True)
            local_t2p_l267_652bd99482_681 = value_681
            value_683 = local_t2p_l265_b22032509d_675
            value_684 = local_t2p_l266_fee92970db_678
            value_685 = local_t2p_l267_652bd99482_681
            value_686 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_683, value_684, value_685, True, True)
            value_687 = local_t2p_l267_652bd99482_681
            value_688 = value_687
            value_689 = value_688
        else:
            pass
        value_690 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_690)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c25e049cb3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c25e049cb3(state, local_t2p_l910_a5cac83124_0, local_t2p_l911_219720eed0_1, local_t2p_l912_0f23a44815_2, local_t2p_l913_fad8ad5d81_3, local_t2p_l914_cc39e8f058_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c25e049cb3"
    if not _by_value:
        local_t2p_l910_a5cac83124_0 = local_t2p_l910_a5cac83124_0._value if not local_t2p_l910_a5cac83124_0._state else local_t2p_l910_a5cac83124_0.get()
        local_t2p_l911_219720eed0_1 = local_t2p_l911_219720eed0_1._value if not local_t2p_l911_219720eed0_1._state else local_t2p_l911_219720eed0_1.get()
        local_t2p_l912_0f23a44815_2 = local_t2p_l912_0f23a44815_2._value if not local_t2p_l912_0f23a44815_2._state else local_t2p_l912_0f23a44815_2.get()
        local_t2p_l914_cc39e8f058_4 = local_t2p_l914_cc39e8f058_4._value if not local_t2p_l914_cc39e8f058_4._state else local_t2p_l914_cc39e8f058_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c25e049cb3, unit_51fda80c043a, unit_deb830e77966
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c25e049cb3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_6 as unit_deb830e77966
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c25e049cb3 = True
    try:
        value_6 = local_t2p_l910_a5cac83124_0
        value_7 = local_t2p_l914_cc39e8f058_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l911_219720eed0_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l912_0f23a44815_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l914_cc39e8f058_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_deb830e77966.fn____npm_cache_packages_e149b34141797f1bdf_9b3a6b2e85(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fe50b77c82 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fe50b77c82(state, local_t2p_l1061_5e89641294_0, local_t2p_l1062_6b4fc901c6_1, local_t2p_l1063_0832bcb60b_2, local_t2p_l1064_86bb99a3f7_3, local_t2p_l1065_b6437e2bdf_4, local_t2p_l1066_a9cef2f0ee_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fe50b77c82"
    if not _by_value:
        local_t2p_l1061_5e89641294_0 = local_t2p_l1061_5e89641294_0._value if not local_t2p_l1061_5e89641294_0._state else local_t2p_l1061_5e89641294_0.get()
        local_t2p_l1062_6b4fc901c6_1 = local_t2p_l1062_6b4fc901c6_1._value if not local_t2p_l1062_6b4fc901c6_1._state else local_t2p_l1062_6b4fc901c6_1.get()
        local_t2p_l1063_0832bcb60b_2 = local_t2p_l1063_0832bcb60b_2._value if not local_t2p_l1063_0832bcb60b_2._state else local_t2p_l1063_0832bcb60b_2.get()
        local_t2p_l1064_86bb99a3f7_3 = local_t2p_l1064_86bb99a3f7_3._value if not local_t2p_l1064_86bb99a3f7_3._state else local_t2p_l1064_86bb99a3f7_3.get()
        local_t2p_l1066_a9cef2f0ee_5 = local_t2p_l1066_a9cef2f0ee_5._value if not local_t2p_l1066_a9cef2f0ee_5._state else local_t2p_l1066_a9cef2f0ee_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fe50b77c82, unit_51fda80c043a, unit_d33207cfb7ea
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fe50b77c82:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_b as unit_d33207cfb7ea
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fe50b77c82 = True
    try:
        value_7 = local_t2p_l1061_5e89641294_0
        value_8 = local_t2p_l1062_6b4fc901c6_1
        value_9 = local_t2p_l1066_a9cef2f0ee_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1063_0832bcb60b_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1064_86bb99a3f7_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1066_a9cef2f0ee_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_d33207cfb7ea.fn____npm_cache_packages_e149b34141797f1bdf_932184fd39(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3f3ee3fc2e = False
def fn____npm_cache_packages_e149b34141797f1bdf_3f3ee3fc2e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3f3ee3fc2e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3f3ee3fc2e, unit_73e301235121, unit_b4498f1e517c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3f3ee3fc2e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_7 as unit_b4498f1e517c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3f3ee3fc2e = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_ffcf3a26fc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_ffcf3a26fc, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_ffcf3a26fc), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:18011", "finalize", 2.0, "function finalize(ctx, schema) {\n    const root = ctx.seen.get(schema);\n    if (!root)\n        throw new Error(\"Unprocessed schema. This is a bug in Zod.\");\n    // flatten refs - inherit properties from parent schemas\n    const flattenRef = (zodSchema) => {\n        const seen = ctx.seen.get(zodSchema);\n        // already processed\n        if (seen.ref === null)\n            return;\n        const schema = seen.def ?? seen.schema;\n        const _cached = { ...schema };\n        const ref = seen.ref;\n        seen.ref = null; // prevent infinite recursion\n        if (ref) {\n            flattenRef(ref);\n            const refSeen = ctx.seen.get(ref);\n            const refSchema = refSeen.schema;\n            // merge referenced schema into current\n            if (refSchema.$ref && (ctx.target === \"draft-07\" || ctx.target === \"draft-04\" || ctx.target === \"openapi-3.0\")) {\n                // older drafts can't combine $ref with other properties\n                schema.allOf = schema.allOf ?? [];\n                schema.allOf.push(refSchema);\n            }\n            else {\n                assignProps(schema, refSchema);\n            }\n            // restore child's own properties (child wins)\n            assignProps(schema, _cached);\n            const isParentRef = zodSchema._zod.parent === ref;\n            // For parent chain, child is a refinement - remove parent-only properties\n            if (isParentRef) {\n                for (const key in schema) {\n                    if (key === \"$ref\" || key === \"allOf\")\n                        continue;\n                    if (!(key in _cached)) {\n                        delete schema[key];\n                    }\n                }\n            }\n            // When ref was extracted to $defs, remove properties that match the definition\n            if (refSchema.$ref && refSeen.def) {\n                for (const key in schema) {\n                    if (key === \"$ref\" || key === \"allOf\")\n                        continue;\n                    if (key in refSeen.def && JSON.stringify(schema[key]) === JSON.stringify(refSeen.def[key])) {\n                        delete schema[key];\n                    }\n                }\n            }\n        }\n        // If parent was extracted (has $ref), propagate $ref to this schema. This handles cases like: readonly().meta({id}).describe() where processor sets ref to innerType but parent should be referenced\n        const parent = zodSchema._zod.parent;\n        if (parent && parent !== ref) {\n            // Ensure parent is processed first so its def has inherited properties\n            flattenRef(parent);\n            const parentSeen = ctx.seen.get(parent);\n            if (parentSeen?.schema.$ref) {\n                schema.$ref = parentSeen.schema.$ref;\n                // De-duplicate with parent's definition\n                if (parentSeen.def) {\n                    for (const key in schema) {\n                        if (key === \"$ref\" || key === \"allOf\")\n                            continue;\n                        if (key in parentSeen.def && JSON.stringify(schema[key]) === JSON.stringify(parentSeen.def[key])) {\n                            delete schema[key];\n                        }\n                    }\n                }\n            }\n        }\n        // execute overrides\n        ctx.override({\n            zodSchema: zodSchema,\n            jsonSchema: schema,\n            path: seen.path ?? [],\n        });\n    };\n    // Flattening walks the whole map and clears each `ref` as it goes, so a second call over the same map is a no-op scan. Skip it outright once it has run for a registry conversion.\n    if (!ctx.external || ctx.sharedEmitDoneFor !== ctx.external) {\n        for (const entry of [...ctx.seen.entries()].reverse()) {\n            flattenRef(entry[0]);\n        }\n        if (ctx.target !== \"openapi-3.0\") {\n            for (const entry of ctx.seen.entries()) {\n                compactTypeUnion(entry[1].def ?? entry[1].schema);\n            }\n        }\n        for (const rewrite of ctx.deferred)\n            rewrite();\n        // After flattening, every member that was extracted is a `$ref`, so the fold sees the final shape. A schema that inherits an intersection — through `z.lazy`, or any `ref` chain — holds the same `allOf` array, so fold by array identity to catch every copy.\n        if (ctx.intersections.length) {\n            const carriers = new Map();\n            for (const seen of ctx.seen.values()) {\n                for (const json of [seen.schema, seen.def]) {\n                    const allOf = json?.allOf;\n                    if (!Array.isArray(allOf))\n                        continue;\n                    const existing = carriers.get(allOf);\n                    if (existing)\n                        existing.push(json);\n                    else\n                        carriers.set(allOf, [json]);\n                }\n            }\n            for (const allOf of ctx.intersections) {\n                for (const json of carriers.get(allOf) ?? [])\n                    foldIntersection(json);\n            }\n        }\n    }\n    const result = {};\n    if (ctx.target === \"draft-2020-12\") {\n        result.$schema = \"https://json-schema.org/draft/2020-12/schema\";\n    }\n    else if (ctx.target === \"draft-07\") {\n        result.$schema = \"http://json-schema.org/draft-07/schema#\";\n    }\n    else if (ctx.target === \"draft-04\") {\n        result.$schema = \"http://json-schema.org/draft-04/schema#\";\n    }\n    else if (ctx.target === \"openapi-3.0\") {\n        // OpenAPI 3.0 schema objects should not include a $schema property\n    }\n    else {\n        // Arbitrary string values are allowed but won't have a $schema property set\n    }\n    if (ctx.external?.uri) {\n        const id = ctx.external.registry.get(schema)?.id;\n        if (!id)\n            throw new Error(\"Schema is missing an `id` property\");\n        result.$id = ctx.external.uri(id);\n    }\n    // when the root was extracted into $defs, `root.schema` is the `$ref` wrapper and `root.def` is the body that now lives under $defs\n    assignProps(result, root.defId ? root.schema : (root.def ?? root.schema));\n    // The `id` in `.meta()` is a Zod-specific registration tag used to extract schemas into $defs — it is not user-facing JSON Schema metadata. Strip it from the output body where it would otherwise leak. The id is preserved implicitly via the $defs key (and via $ref paths).\n    const rootMetaId = ctx.metadataRegistry.get(schema)?.id;\n    if (rootMetaId !== undefined && result.id === rootMetaId)\n        delete result.id;\n    // build defs object. With `external`, `defs` is the shared object every schema writes into, so the same entries are reassigned on every call. Without it, `defs` is fresh per call and must be rebuilt.\n    const defs = ctx.external?.defs ?? {};\n    if (!ctx.external || ctx.sharedEmitDoneFor !== ctx.external) {\n        for (const entry of ctx.seen.entries()) {\n            const seen = entry[1];\n            if (seen.def && seen.defId) {\n                if (seen.def.id === seen.defId)\n                    delete seen.def.id;\n                assignProp(defs, seen.defId, seen.def);\n            }\n        }\n    }\n    if (ctx.external)\n        ctx.sharedEmitDoneFor = ctx.external;\n    // set definitions in result\n    if (ctx.external) {\n    }\n    else {\n        if (Object.keys(defs).length > 0) {\n            if (ctx.target === \"draft-2020-12\") {\n                result.$defs = defs;\n            }\n            else {\n                result.definitions = defs;\n            }\n        }\n    }\n    try {\n        // this \"finalizes\" this schema and ensures all cycles are removed each call to finalize() is functionally independent though the seen map is shared\n        const finalized = JSON.parse(JSON.stringify(result));\n        Object.defineProperty(finalized, \"~standard\", {\n            value: {\n                ...schema[\"~standard\"],\n                jsonSchema: {\n                    input: createStandardJSONSchemaMethod(schema, \"input\", ctx.processors),\n                    output: createStandardJSONSchemaMethod(schema, \"output\", ctx.processors),\n                },\n            },\n            enumerable: false,\n            writable: false,\n        });\n        return finalized;\n    }\n    catch (_err) {\n        throw new Error(\"Error converting schema to JSON.\");\n    }\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value
