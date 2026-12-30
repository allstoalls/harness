# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_628aaa8901 = False
def fn____npm_cache_packages_e149b34141797f1bdf_628aaa8901(state, local_t2p_l159_6525af1b89_0, local_t2p_l160_dba3228c45_1, local_t2p_l161_56399994a4_2, local_t2p_l162_8080691cd2_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_628aaa8901"
    if not _by_value:
        local_t2p_l159_6525af1b89_0 = local_t2p_l159_6525af1b89_0._value if not local_t2p_l159_6525af1b89_0._state else local_t2p_l159_6525af1b89_0.get()
        local_t2p_l160_dba3228c45_1 = local_t2p_l160_dba3228c45_1._value if not local_t2p_l160_dba3228c45_1._state else local_t2p_l160_dba3228c45_1.get()
        local_t2p_l162_8080691cd2_3 = local_t2p_l162_8080691cd2_3._value if not local_t2p_l162_8080691cd2_3._state else local_t2p_l162_8080691cd2_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_628aaa8901, unit_3b63b15b2615, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_628aaa8901:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_2 as unit_3b63b15b2615
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_628aaa8901 = True
    try:
        value_5 = local_t2p_l162_8080691cd2_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l159_6525af1b89_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l160_dba3228c45_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l162_8080691cd2_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_3b63b15b2615.fn____npm_cache_packages_e149b34141797f1bdf_80e7e0855e(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3534bb4281 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3534bb4281(state, local_t2p_l287_01dde00aec_0, local_t2p_l288_8122bdc4d3_1, local_t2p_l289_4cb4af9464_2, local_t2p_l290_3751000242_3, local_t2p_l291_5809a249c8_4, local_t2p_l292_88a9b18506_5, local_t2p_l293_f687b2b006_6, local_t2p_l294_45012bf809_7, local_t2p_l295_2000fa4f39_8, local_t2p_l296_e9b6d1fa5b_9, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3534bb4281"
    if not _by_value:
        local_t2p_l287_01dde00aec_0 = local_t2p_l287_01dde00aec_0._value if not local_t2p_l287_01dde00aec_0._state else local_t2p_l287_01dde00aec_0.get()
        local_t2p_l288_8122bdc4d3_1 = local_t2p_l288_8122bdc4d3_1._value if not local_t2p_l288_8122bdc4d3_1._state else local_t2p_l288_8122bdc4d3_1.get()
        local_t2p_l289_4cb4af9464_2 = local_t2p_l289_4cb4af9464_2._value if not local_t2p_l289_4cb4af9464_2._state else local_t2p_l289_4cb4af9464_2.get()
        local_t2p_l290_3751000242_3 = local_t2p_l290_3751000242_3._value if not local_t2p_l290_3751000242_3._state else local_t2p_l290_3751000242_3.get()
        local_t2p_l291_5809a249c8_4 = local_t2p_l291_5809a249c8_4._value if not local_t2p_l291_5809a249c8_4._state else local_t2p_l291_5809a249c8_4.get()
        local_t2p_l292_88a9b18506_5 = local_t2p_l292_88a9b18506_5._value if not local_t2p_l292_88a9b18506_5._state else local_t2p_l292_88a9b18506_5.get()
        local_t2p_l296_e9b6d1fa5b_9 = local_t2p_l296_e9b6d1fa5b_9._value if not local_t2p_l296_e9b6d1fa5b_9._state else local_t2p_l296_e9b6d1fa5b_9.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3534bb4281, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3534bb4281:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3534bb4281 = True
    try:
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "input", False, True)
        local_t2p_l297_2848b409cc_11 = value_11
        value_13 = local_t2p_l297_2848b409cc_11
        value_14 = local_t2p_l296_e9b6d1fa5b_9
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "value", True)
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_15, True)
        value_17 = local_t2p_l289_4cb4af9464_2
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17, True)
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_18, True)
        if value_19:
            value_20 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Number", True, True)
            local_t2p_l298_485020c907_20 = value_20
            value_22 = local_t2p_l298_485020c907_20
            value_23 = "isInteger"
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
            value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_22, value_24, True)
            local_t2p_l299_75376850f1_25 = value_25
            value_27 = local_t2p_l298_485020c907_20
            value_28 = local_t2p_l299_75376850f1_25
            value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_27, value_28, True)
            local_t2p_l300_5837fcac6d_29 = value_29
            value_31 = local_t2p_l300_5837fcac6d_29
            value_32 = local_t2p_l298_485020c907_20
            value_33 = local_t2p_l299_75376850f1_25
            value_34 = local_t2p_l297_2848b409cc_11
            value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34, True)
            value_36 = _Cell(value_35)
            value_37 = _Vector([value_36], 1)
            local_t2p_l301_ffbfeb1fe0_37 = _Cell(value_37)
            value_39 = local_t2p_l301_ffbfeb1fe0_37
            value_40 = value_39
            value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_31, value_32, value_33, value_40, True)
            value_42 = value_41
            value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_42, True)
            value_44 = not (value_43)
            value_45 = value_44
            value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_45,))
            value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_46, True)
            if value_47:
                value_48 = local_t2p_l296_e9b6d1fa5b_9
                value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_48, "issues", True)
                local_t2p_l302_10e8864d93_49 = value_49
                value_51 = local_t2p_l302_10e8864d93_49
                value_52 = "push"
                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                value_54 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_51, value_53, True)
                local_t2p_l303_3e82642130_54 = value_54
                value_56 = local_t2p_l302_10e8864d93_49
                value_57 = local_t2p_l303_3e82642130_54
                value_58 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_56, value_57, True)
                local_t2p_l304_f7bf752b09_58 = value_58
                value_60 = local_t2p_l304_f7bf752b09_58
                value_61 = local_t2p_l302_10e8864d93_49
                value_62 = local_t2p_l303_3e82642130_54
                value_63 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                local_t2p_l305_b60955803d_63 = value_63
                value_65 = local_t2p_l305_b60955803d_63
                value_66 = local_t2p_l290_3751000242_3
                value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66, True)
                value_68 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_65, "expected", value_67, True)
                value_69 = local_t2p_l305_b60955803d_63
                value_70 = local_t2p_l288_8122bdc4d3_1
                value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_70, "format", True)
                value_72 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_69, "format", value_71, True)
                value_73 = local_t2p_l305_b60955803d_63
                value_74 = "invalid_type"
                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
                value_76 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_73, "code", value_75, True)
                value_77 = local_t2p_l305_b60955803d_63
                value_78 = False
                value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_78,))
                value_80 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_77, "continue", value_79, True)
                value_81 = local_t2p_l305_b60955803d_63
                value_82 = local_t2p_l297_2848b409cc_11
                value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_82, True)
                value_84 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_81, "input", value_83, True)
                value_85 = local_t2p_l305_b60955803d_63
                value_86 = local_t2p_l287_01dde00aec_0
                value_87 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_85, "inst", value_86, True)
                value_88 = local_t2p_l305_b60955803d_63
                value_89 = value_88
                value_90 = _Cell(value_89)
                value_91 = _Vector([value_90], 1)
                local_t2p_l306_e215249c92_91 = _Cell(value_91)
                value_93 = local_t2p_l306_e215249c92_91
                value_94 = value_93
                value_95 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_60, value_61, value_62, value_94, True)
                value_96 = value_95
                value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                return value_97
            else:
                pass
            value_98 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Number", True, True)
            local_t2p_l307_165bfd6498_98 = value_98
            value_100 = local_t2p_l307_165bfd6498_98
            value_101 = "isSafeInteger"
            value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_101,))
            value_103 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_100, value_102, True)
            local_t2p_l308_3e54626ab3_103 = value_103
            value_105 = local_t2p_l307_165bfd6498_98
            value_106 = local_t2p_l308_3e54626ab3_103
            value_107 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_105, value_106, True)
            local_t2p_l309_1a90556cb8_107 = value_107
            value_109 = local_t2p_l309_1a90556cb8_107
            value_110 = local_t2p_l307_165bfd6498_98
            value_111 = local_t2p_l308_3e54626ab3_103
            value_112 = local_t2p_l297_2848b409cc_11
            value_113 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_112, True)
            value_114 = _Cell(value_113)
            value_115 = _Vector([value_114], 1)
            local_t2p_l310_3975a271aa_115 = _Cell(value_115)
            value_117 = local_t2p_l310_3975a271aa_115
            value_118 = value_117
            value_119 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_109, value_110, value_111, value_118, True)
            value_120 = value_119
            value_121 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_120, True)
            value_122 = not (value_121)
            value_123 = value_122
            value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_123,))
            value_125 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_124, True)
            if value_125:
                value_126 = local_t2p_l297_2848b409cc_11
                value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_126, True)
                value_128 = 0.0
                value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_128,))
                value_130 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_127, value_129, "Gt", True)
                value_131 = value_130
                value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_131,))
                value_133 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_132, True)
                if value_133:
                    value_134 = local_t2p_l296_e9b6d1fa5b_9
                    value_135 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_134, "issues", True)
                    local_t2p_l311_53ad2dc0e0_135 = value_135
                    value_137 = local_t2p_l311_53ad2dc0e0_135
                    value_138 = "push"
                    value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_138,))
                    value_140 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_137, value_139, True)
                    local_t2p_l312_ab6f8b126c_140 = value_140
                    value_142 = local_t2p_l311_53ad2dc0e0_135
                    value_143 = local_t2p_l312_ab6f8b126c_140
                    value_144 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_142, value_143, True)
                    local_t2p_l313_f74b5ddcdd_144 = value_144
                    value_146 = local_t2p_l313_f74b5ddcdd_144
                    value_147 = local_t2p_l311_53ad2dc0e0_135
                    value_148 = local_t2p_l312_ab6f8b126c_140
                    value_149 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                    local_t2p_l314_1c638b37ab_149 = value_149
                    value_151 = local_t2p_l314_1c638b37ab_149
                    value_152 = local_t2p_l297_2848b409cc_11
                    value_153 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_152, True)
                    value_154 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_151, "input", value_153, True)
                    value_155 = local_t2p_l314_1c638b37ab_149
                    value_156 = "too_big"
                    value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_156,))
                    value_158 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_155, "code", value_157, True)
                    value_159 = local_t2p_l314_1c638b37ab_149
                    value_160 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Number", True, True)
                    value_161 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_160, "MAX_SAFE_INTEGER", True)
                    value_162 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_159, "maximum", value_161, True)
                    value_163 = local_t2p_l314_1c638b37ab_149
                    value_164 = "Integers must be within the safe integer range."
                    value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_164,))
                    value_166 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_163, "note", value_165, True)
                    value_167 = local_t2p_l314_1c638b37ab_149
                    value_168 = local_t2p_l287_01dde00aec_0
                    value_169 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_167, "inst", value_168, True)
                    value_170 = local_t2p_l314_1c638b37ab_149
                    value_171 = local_t2p_l290_3751000242_3
                    value_172 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_171, True)
                    value_173 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_170, "origin", value_172, True)
                    value_174 = local_t2p_l314_1c638b37ab_149
                    value_175 = True
                    value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_175,))
                    value_177 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_174, "inclusive", value_176, True)
                    value_178 = local_t2p_l314_1c638b37ab_149
                    value_179 = local_t2p_l288_8122bdc4d3_1
                    value_180 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_179, "abort", True)
                    value_181 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_180, True)
                    value_182 = not (value_181)
                    value_183 = value_182
                    value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_183,))
                    value_185 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_178, "continue", value_184, True)
                    value_186 = local_t2p_l314_1c638b37ab_149
                    value_187 = value_186
                    value_188 = _Cell(value_187)
                    value_189 = _Vector([value_188], 1)
                    local_t2p_l315_124c45f2b1_189 = _Cell(value_189)
                    value_191 = local_t2p_l315_124c45f2b1_189
                    value_192 = value_191
                    value_193 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_146, value_147, value_148, value_192, True)
                    value_194 = value_193
                else:
                    value_195 = local_t2p_l296_e9b6d1fa5b_9
                    value_196 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_195, "issues", True)
                    local_t2p_l316_152145f1e3_196 = value_196
                    value_198 = local_t2p_l316_152145f1e3_196
                    value_199 = "push"
                    value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_199,))
                    value_201 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_198, value_200, True)
                    local_t2p_l317_421895d534_201 = value_201
                    value_203 = local_t2p_l316_152145f1e3_196
                    value_204 = local_t2p_l317_421895d534_201
                    value_205 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_203, value_204, True)
                    local_t2p_l318_9016ab678c_205 = value_205
                    value_207 = local_t2p_l318_9016ab678c_205
                    value_208 = local_t2p_l316_152145f1e3_196
                    value_209 = local_t2p_l317_421895d534_201
                    value_210 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                    local_t2p_l319_55f9447d0a_210 = value_210
                    value_212 = local_t2p_l319_55f9447d0a_210
                    value_213 = local_t2p_l297_2848b409cc_11
                    value_214 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_213, True)
                    value_215 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_212, "input", value_214, True)
                    value_216 = local_t2p_l319_55f9447d0a_210
                    value_217 = "too_small"
                    value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_217,))
                    value_219 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_216, "code", value_218, True)
                    value_220 = local_t2p_l319_55f9447d0a_210
                    value_221 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Number", True, True)
                    value_222 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_221, "MIN_SAFE_INTEGER", True)
                    value_223 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_220, "minimum", value_222, True)
                    value_224 = local_t2p_l319_55f9447d0a_210
                    value_225 = "Integers must be within the safe integer range."
                    value_226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_225,))
                    value_227 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_224, "note", value_226, True)
                    value_228 = local_t2p_l319_55f9447d0a_210
                    value_229 = local_t2p_l287_01dde00aec_0
                    value_230 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_228, "inst", value_229, True)
                    value_231 = local_t2p_l319_55f9447d0a_210
                    value_232 = local_t2p_l290_3751000242_3
                    value_233 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_232, True)
                    value_234 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_231, "origin", value_233, True)
                    value_235 = local_t2p_l319_55f9447d0a_210
                    value_236 = True
                    value_237 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_236,))
                    value_238 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_235, "inclusive", value_237, True)
                    value_239 = local_t2p_l319_55f9447d0a_210
                    value_240 = local_t2p_l288_8122bdc4d3_1
                    value_241 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_240, "abort", True)
                    value_242 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_241, True)
                    value_243 = not (value_242)
                    value_244 = value_243
                    value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_244,))
                    value_246 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_239, "continue", value_245, True)
                    value_247 = local_t2p_l319_55f9447d0a_210
                    value_248 = value_247
                    value_249 = _Cell(value_248)
                    value_250 = _Vector([value_249], 1)
                    local_t2p_l320_011cf9de93_250 = _Cell(value_250)
                    value_252 = local_t2p_l320_011cf9de93_250
                    value_253 = value_252
                    value_254 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_207, value_208, value_209, value_253, True)
                    value_255 = value_254
                value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                return value_256
            else:
                pass
        else:
            pass
        value_257 = local_t2p_l297_2848b409cc_11
        value_258 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_257, True)
        value_259 = local_t2p_l291_5809a249c8_4
        value_260 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_259, True)
        value_261 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_258, value_260, "Lt", True)
        value_262 = value_261
        value_263 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_262,))
        value_264 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_263, True)
        if value_264:
            value_265 = local_t2p_l296_e9b6d1fa5b_9
            value_266 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_265, "issues", True)
            local_t2p_l321_fbd27d887b_266 = value_266
            value_268 = local_t2p_l321_fbd27d887b_266
            value_269 = "push"
            value_270 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_269,))
            value_271 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_268, value_270, True)
            local_t2p_l322_de35ee4485_271 = value_271
            value_273 = local_t2p_l321_fbd27d887b_266
            value_274 = local_t2p_l322_de35ee4485_271
            value_275 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_273, value_274, True)
            local_t2p_l323_ed570822ba_275 = value_275
            value_277 = local_t2p_l323_ed570822ba_275
            value_278 = local_t2p_l321_fbd27d887b_266
            value_279 = local_t2p_l322_de35ee4485_271
            value_280 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l324_b4cf9a5979_280 = value_280
            value_282 = local_t2p_l324_b4cf9a5979_280
            value_283 = "number"
            value_284 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_283,))
            value_285 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_282, "origin", value_284, True)
            value_286 = local_t2p_l324_b4cf9a5979_280
            value_287 = local_t2p_l297_2848b409cc_11
            value_288 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_287, True)
            value_289 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_286, "input", value_288, True)
            value_290 = local_t2p_l324_b4cf9a5979_280
            value_291 = "too_small"
            value_292 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_291,))
            value_293 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_290, "code", value_292, True)
            value_294 = local_t2p_l324_b4cf9a5979_280
            value_295 = local_t2p_l291_5809a249c8_4
            value_296 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_295, True)
            value_297 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_294, "minimum", value_296, True)
            value_298 = local_t2p_l324_b4cf9a5979_280
            value_299 = True
            value_300 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_299,))
            value_301 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_298, "inclusive", value_300, True)
            value_302 = local_t2p_l324_b4cf9a5979_280
            value_303 = local_t2p_l287_01dde00aec_0
            value_304 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_302, "inst", value_303, True)
            value_305 = local_t2p_l324_b4cf9a5979_280
            value_306 = local_t2p_l288_8122bdc4d3_1
            value_307 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_306, "abort", True)
            value_308 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_307, True)
            value_309 = not (value_308)
            value_310 = value_309
            value_311 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_310,))
            value_312 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_305, "continue", value_311, True)
            value_313 = local_t2p_l324_b4cf9a5979_280
            value_314 = value_313
            value_315 = _Cell(value_314)
            value_316 = _Vector([value_315], 1)
            local_t2p_l325_70cef00322_316 = _Cell(value_316)
            value_318 = local_t2p_l325_70cef00322_316
            value_319 = value_318
            value_320 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_277, value_278, value_279, value_319, True)
            value_321 = value_320
        else:
            pass
        value_322 = local_t2p_l297_2848b409cc_11
        value_323 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_322, True)
        value_324 = local_t2p_l292_88a9b18506_5
        value_325 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_324, True)
        value_326 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_323, value_325, "Gt", True)
        value_327 = value_326
        value_328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_327,))
        value_329 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_328, True)
        if value_329:
            value_330 = local_t2p_l296_e9b6d1fa5b_9
            value_331 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_330, "issues", True)
            local_t2p_l326_c078a6d1d4_331 = value_331
            value_333 = local_t2p_l326_c078a6d1d4_331
            value_334 = "push"
            value_335 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_334,))
            value_336 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_333, value_335, True)
            local_t2p_l327_e6eb69a503_336 = value_336
            value_338 = local_t2p_l326_c078a6d1d4_331
            value_339 = local_t2p_l327_e6eb69a503_336
            value_340 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_338, value_339, True)
            local_t2p_l328_670452ffce_340 = value_340
            value_342 = local_t2p_l328_670452ffce_340
            value_343 = local_t2p_l326_c078a6d1d4_331
            value_344 = local_t2p_l327_e6eb69a503_336
            value_345 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l329_66e44cccec_345 = value_345
            value_347 = local_t2p_l329_66e44cccec_345
            value_348 = "number"
            value_349 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_348,))
            value_350 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_347, "origin", value_349, True)
            value_351 = local_t2p_l329_66e44cccec_345
            value_352 = local_t2p_l297_2848b409cc_11
            value_353 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_352, True)
            value_354 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_351, "input", value_353, True)
            value_355 = local_t2p_l329_66e44cccec_345
            value_356 = "too_big"
            value_357 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_356,))
            value_358 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_355, "code", value_357, True)
            value_359 = local_t2p_l329_66e44cccec_345
            value_360 = local_t2p_l292_88a9b18506_5
            value_361 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_360, True)
            value_362 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_359, "maximum", value_361, True)
            value_363 = local_t2p_l329_66e44cccec_345
            value_364 = True
            value_365 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_364,))
            value_366 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_363, "inclusive", value_365, True)
            value_367 = local_t2p_l329_66e44cccec_345
            value_368 = local_t2p_l287_01dde00aec_0
            value_369 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_367, "inst", value_368, True)
            value_370 = local_t2p_l329_66e44cccec_345
            value_371 = local_t2p_l288_8122bdc4d3_1
            value_372 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_371, "abort", True)
            value_373 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_372, True)
            value_374 = not (value_373)
            value_375 = value_374
            value_376 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_375,))
            value_377 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_370, "continue", value_376, True)
            value_378 = local_t2p_l329_66e44cccec_345
            value_379 = value_378
            value_380 = _Cell(value_379)
            value_381 = _Vector([value_380], 1)
            local_t2p_l330_a7a556d2e6_381 = _Cell(value_381)
            value_383 = local_t2p_l330_a7a556d2e6_381
            value_384 = value_383
            value_385 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_342, value_343, value_344, value_384, True)
            value_386 = value_385
        else:
            pass
        value_387 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_387
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0a36619b8c = False
def fn____npm_cache_packages_e149b34141797f1bdf_0a36619b8c(state, local_t2p_l429_566fb868c4_0, local_t2p_l430_688a88d892_1, local_t2p_l431_a3c7a6ae7b_2, local_t2p_l432_a407c87dff_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0a36619b8c"
    if not _by_value:
        local_t2p_l429_566fb868c4_0 = local_t2p_l429_566fb868c4_0._value if not local_t2p_l429_566fb868c4_0._state else local_t2p_l429_566fb868c4_0.get()
        local_t2p_l430_688a88d892_1 = local_t2p_l430_688a88d892_1._value if not local_t2p_l430_688a88d892_1._state else local_t2p_l430_688a88d892_1.get()
        local_t2p_l432_a407c87dff_3 = local_t2p_l432_a407c87dff_3._value if not local_t2p_l432_a407c87dff_3._state else local_t2p_l432_a407c87dff_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a36619b8c, unit_1ecf3afdf6fe, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a36619b8c:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_0 as unit_1ecf3afdf6fe
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a36619b8c = True
    try:
        value_5 = local_t2p_l432_a407c87dff_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l429_566fb868c4_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l430_688a88d892_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l432_a407c87dff_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l432_a407c87dff_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_1ecf3afdf6fe.fn____npm_cache_packages_e149b34141797f1bdf_46a28455cb(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_97497db677 = False
def fn____npm_cache_packages_e149b34141797f1bdf_97497db677(state, local_t2p_l619_1075a75d17_0, local_t2p_l620_e3a4465859_1, local_t2p_l621_978a7447ec_2, local_t2p_l622_45ac3b43a3_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_97497db677"
    if not _by_value:
        local_t2p_l619_1075a75d17_0 = local_t2p_l619_1075a75d17_0._value if not local_t2p_l619_1075a75d17_0._state else local_t2p_l619_1075a75d17_0.get()
        local_t2p_l620_e3a4465859_1 = local_t2p_l620_e3a4465859_1._value if not local_t2p_l620_e3a4465859_1._state else local_t2p_l620_e3a4465859_1.get()
        local_t2p_l622_45ac3b43a3_3 = local_t2p_l622_45ac3b43a3_3._value if not local_t2p_l622_45ac3b43a3_3._state else local_t2p_l622_45ac3b43a3_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_97497db677, unit_24be71d3a32a, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_97497db677:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_c as unit_24be71d3a32a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_97497db677 = True
    try:
        value_5 = local_t2p_l622_45ac3b43a3_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l619_1075a75d17_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l620_e3a4465859_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l622_45ac3b43a3_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l622_45ac3b43a3_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_24be71d3a32a.fn____npm_cache_packages_e149b34141797f1bdf_89241435ea(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f4a121d20a = False
def fn____npm_cache_packages_e149b34141797f1bdf_f4a121d20a(state, local_t2p_l675_4094721b58_0, local_t2p_l676_0cbaeab165_1, local_t2p_l677_94601467aa_2, local_t2p_l678_6c87c6a3ff_3, local_t2p_l679_59386d15de_4, local_t2p_l680_60d4bff0cf_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f4a121d20a"
    if not _by_value:
        local_t2p_l675_4094721b58_0 = local_t2p_l675_4094721b58_0._value if not local_t2p_l675_4094721b58_0._state else local_t2p_l675_4094721b58_0.get()
        local_t2p_l676_0cbaeab165_1 = local_t2p_l676_0cbaeab165_1._value if not local_t2p_l676_0cbaeab165_1._state else local_t2p_l676_0cbaeab165_1.get()
        local_t2p_l680_60d4bff0cf_5 = local_t2p_l680_60d4bff0cf_5._value if not local_t2p_l680_60d4bff0cf_5._state else local_t2p_l680_60d4bff0cf_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f4a121d20a, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f4a121d20a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f4a121d20a = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "input", False, True)
        local_t2p_l681_68a5fc9c41_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "units", False, True)
        local_t2p_l682_ba80ab6d2f_9 = value_9
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "length", False, True)
        local_t2p_l683_80b808841d_11 = value_11
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "origin", False, True)
        local_t2p_l684_6b13b4dad6_13 = value_13
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "tooBig", False, True)
        local_t2p_l685_bed57af6b0_15 = value_15
        value_17 = local_t2p_l681_68a5fc9c41_7
        value_18 = local_t2p_l680_60d4bff0cf_5
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "value", True)
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_17, value_19, True)
        value_21 = local_t2p_l682_ba80ab6d2f_9
        value_22 = local_t2p_l681_68a5fc9c41_7
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22, True)
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "length", True)
        value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_24, True)
        value_26 = local_t2p_l683_80b808841d_11
        value_27 = local_t2p_l681_68a5fc9c41_7
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_27, True)
        value_29 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_28, True)
        value_30 = value_29
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = "string"
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
        value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_31, value_33, True)
        value_35 = value_34
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_35,))
        local_t2p_l686_92366ffb5a_36 = _Cell(value_36)
        while True:
            value_38 = True
            if not value_38:
                break
            try:
                value_39 = local_t2p_l686_92366ffb5a_36._value if not local_t2p_l686_92366ffb5a_36._state else local_t2p_l686_92366ffb5a_36.get()
                value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_39, True)
                if value_40:
                    value_41 = local_t2p_l682_ba80ab6d2f_9
                    value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_41, True)
                    value_43 = local_t2p_l676_0cbaeab165_1
                    value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_43, "length", True)
                    value_45 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_42, value_44, "Ge", True)
                    value_46 = value_45
                    value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_46,))
                    local_t2p_l686_92366ffb5a_36._value = value_47
                    local_t2p_l686_92366ffb5a_36._state = 0
                else:
                    raise _Break()
                value_48 = local_t2p_l686_92366ffb5a_36._value if not local_t2p_l686_92366ffb5a_36._state else local_t2p_l686_92366ffb5a_36.get()
                value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_48, True)
                if value_49:
                    value_50 = local_t2p_l682_ba80ab6d2f_9
                    value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50, True)
                    value_52 = local_t2p_l676_0cbaeab165_1
                    value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_52, "length", True)
                    value_54 = 2.0
                    value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_54,))
                    value_56 = unit_de618a50001c.fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d(state, value_53, value_55, True)
                    value_57 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_51, value_56, "Le", True)
                    value_58 = value_57
                    value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_58,))
                    local_t2p_l686_92366ffb5a_36._value = value_59
                    local_t2p_l686_92366ffb5a_36._state = 0
                else:
                    raise _Break()
                raise _Break()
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
        value_60 = local_t2p_l686_92366ffb5a_36._value if not local_t2p_l686_92366ffb5a_36._state else local_t2p_l686_92366ffb5a_36.get()
        value_61 = value_60
        value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_61, True)
        if value_62:
            value_64 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
            value_64 = value_64._value if not value_64._state else value_64.get()
            value_65 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_64, True)
            local_t2p_l687_bc56bf406b_65 = value_65
            value_67 = local_t2p_l687_bc56bf406b_65
            value_68 = "codePointLength"
            value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
            value_70 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_67, value_69, True)
            local_t2p_l688_493fa9e565_70 = value_70
            value_72 = local_t2p_l687_bc56bf406b_65
            value_73 = local_t2p_l688_493fa9e565_70
            value_74 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_72, value_73, True)
            local_t2p_l689_b1b645e8d3_74 = value_74
            value_76 = local_t2p_l689_b1b645e8d3_74
            value_77 = local_t2p_l687_bc56bf406b_65
            value_78 = local_t2p_l688_493fa9e565_70
            value_79 = local_t2p_l681_68a5fc9c41_7
            value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_79, True)
            value_81 = _Cell(value_80)
            value_82 = _Vector([value_81], 1)
            local_t2p_l690_e5fb00f723_82 = _Cell(value_82)
            value_84 = local_t2p_l690_e5fb00f723_82
            value_85 = value_84
            value_86 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_76, value_77, value_78, value_85, True)
            value_87 = value_86
            value_63 = value_87
        else:
            value_88 = local_t2p_l682_ba80ab6d2f_9
            value_89 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_88, True)
            value_63 = value_89
        value_90 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_63, True)
        value_91 = local_t2p_l683_80b808841d_11
        value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_91, True)
        value_93 = local_t2p_l676_0cbaeab165_1
        value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_93, "length", True)
        value_95 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_92, value_94, True)
        value_96 = value_95
        value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_96,))
        value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_97, True)
        if value_98:
            value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_99
        else:
            pass
        value_100 = local_t2p_l684_6b13b4dad6_13
        value_101 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_101 = value_101._value if not value_101._state else value_101.get()
        value_102 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_101, True)
        local_t2p_l691_23161ab220_102 = value_102
        value_104 = local_t2p_l691_23161ab220_102
        value_105 = "getLengthableOrigin"
        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
        value_107 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_104, value_106, True)
        local_t2p_l692_134db50d7d_107 = value_107
        value_109 = local_t2p_l691_23161ab220_102
        value_110 = local_t2p_l692_134db50d7d_107
        value_111 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_109, value_110, True)
        local_t2p_l693_291882e2f9_111 = value_111
        value_113 = local_t2p_l693_291882e2f9_111
        value_114 = local_t2p_l691_23161ab220_102
        value_115 = local_t2p_l692_134db50d7d_107
        value_116 = local_t2p_l681_68a5fc9c41_7
        value_117 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_116, True)
        value_118 = _Cell(value_117)
        value_119 = _Vector([value_118], 1)
        local_t2p_l694_4663863b8a_119 = _Cell(value_119)
        value_121 = local_t2p_l694_4663863b8a_119
        value_122 = value_121
        value_123 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_113, value_114, value_115, value_122, True)
        value_124 = value_123
        value_125 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_100, value_124, True)
        value_126 = local_t2p_l685_bed57af6b0_15
        value_127 = local_t2p_l683_80b808841d_11
        value_128 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_127, True)
        value_129 = local_t2p_l676_0cbaeab165_1
        value_130 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_129, "length", True)
        value_131 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_128, value_130, "Gt", True)
        value_132 = value_131
        value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_132,))
        value_134 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_126, value_133, True)
        value_135 = local_t2p_l680_60d4bff0cf_5
        value_136 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_135, "issues", True)
        local_t2p_l695_c036deef79_136 = value_136
        value_138 = local_t2p_l695_c036deef79_136
        value_139 = "push"
        value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_139,))
        value_141 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_138, value_140, True)
        local_t2p_l696_cdc11a75b6_141 = value_141
        value_143 = local_t2p_l695_c036deef79_136
        value_144 = local_t2p_l696_cdc11a75b6_141
        value_145 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_143, value_144, True)
        local_t2p_l697_7c5a81d2ed_145 = value_145
        value_147 = local_t2p_l697_7c5a81d2ed_145
        value_148 = local_t2p_l695_c036deef79_136
        value_149 = local_t2p_l696_cdc11a75b6_141
        value_150 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l698_842daee19c_150 = value_150
        value_152 = local_t2p_l698_842daee19c_150
        value_153 = local_t2p_l684_6b13b4dad6_13
        value_154 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_153, True)
        value_155 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_152, "origin", value_154, True)
        value_156 = local_t2p_l698_842daee19c_150
        value_157 = local_t2p_l685_bed57af6b0_15
        value_158 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_157, True)
        value_159 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_158, True)
        if value_159:
            value_161 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l699_7be156771c_161 = value_161
            value_163 = local_t2p_l699_7be156771c_161
            value_164 = "too_big"
            value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_164,))
            value_166 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_163, "code", value_165, True)
            value_167 = local_t2p_l699_7be156771c_161
            value_168 = local_t2p_l676_0cbaeab165_1
            value_169 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_168, "length", True)
            value_170 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_167, "maximum", value_169, True)
            value_171 = local_t2p_l699_7be156771c_161
            value_172 = value_171
            value_160 = value_172
        else:
            value_173 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l700_7aaa304b72_173 = value_173
            value_175 = local_t2p_l700_7aaa304b72_173
            value_176 = "too_small"
            value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_176,))
            value_178 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_175, "code", value_177, True)
            value_179 = local_t2p_l700_7aaa304b72_173
            value_180 = local_t2p_l676_0cbaeab165_1
            value_181 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_180, "length", True)
            value_182 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_179, "minimum", value_181, True)
            value_183 = local_t2p_l700_7aaa304b72_173
            value_184 = value_183
            value_160 = value_184
        value_185 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_156, value_160, True)
        value_186 = local_t2p_l698_842daee19c_150
        value_187 = True
        value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_187,))
        value_189 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_186, "inclusive", value_188, True)
        value_190 = local_t2p_l698_842daee19c_150
        value_191 = True
        value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_191,))
        value_193 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_190, "exact", value_192, True)
        value_194 = local_t2p_l698_842daee19c_150
        value_195 = local_t2p_l680_60d4bff0cf_5
        value_196 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_195, "value", True)
        value_197 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_194, "input", value_196, True)
        value_198 = local_t2p_l698_842daee19c_150
        value_199 = local_t2p_l675_4094721b58_0
        value_200 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_198, "inst", value_199, True)
        value_201 = local_t2p_l698_842daee19c_150
        value_202 = local_t2p_l676_0cbaeab165_1
        value_203 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_202, "abort", True)
        value_204 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_203, True)
        value_205 = not (value_204)
        value_206 = value_205
        value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_206,))
        value_208 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_201, "continue", value_207, True)
        value_209 = local_t2p_l698_842daee19c_150
        value_210 = value_209
        value_211 = _Cell(value_210)
        value_212 = _Vector([value_211], 1)
        local_t2p_l701_5f794eb7c4_212 = _Cell(value_212)
        value_214 = local_t2p_l701_5f794eb7c4_212
        value_215 = value_214
        value_216 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_147, value_148, value_149, value_215, True)
        value_217 = value_216
        value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_218
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_58a890bdbc = False
def fn____npm_cache_packages_e149b34141797f1bdf_58a890bdbc(state, local_t2p_l760_affd952862_0, local_t2p_l761_f1fa3d661f_1, local_t2p_l762_958dc011ef_2):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_58a890bdbc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_58a890bdbc, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_58a890bdbc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_58a890bdbc = True
    _leaf_result = None
    value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_4
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c43b29e8e7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c43b29e8e7(state, local_t2p_l964_7a71a6f838_0, local_t2p_l965_1be1a4cd78_1, local_t2p_l966_8e3c83d514_2, local_t2p_l967_d5ebaad8cd_3, local_t2p_l968_65a52202e9_4, local_t2p_l969_1e297a988f_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c43b29e8e7"
    if not _by_value:
        local_t2p_l964_7a71a6f838_0 = local_t2p_l964_7a71a6f838_0._value if not local_t2p_l964_7a71a6f838_0._state else local_t2p_l964_7a71a6f838_0.get()
        local_t2p_l965_1be1a4cd78_1 = local_t2p_l965_1be1a4cd78_1._value if not local_t2p_l965_1be1a4cd78_1._state else local_t2p_l965_1be1a4cd78_1.get()
        local_t2p_l969_1e297a988f_5 = local_t2p_l969_1e297a988f_5._value if not local_t2p_l969_1e297a988f_5._state else local_t2p_l969_1e297a988f_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c43b29e8e7, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c43b29e8e7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c43b29e8e7 = True
    try:
        value_7 = local_t2p_l969_1e297a988f_5
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "value", True)
        local_t2p_l970_28eefd140d_8 = value_8
        value_10 = local_t2p_l970_28eefd140d_8
        value_11 = "endsWith"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l971_7d5ffef7e2_13 = value_13
        value_15 = local_t2p_l970_28eefd140d_8
        value_16 = local_t2p_l971_7d5ffef7e2_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l972_aad8dd7193_17 = value_17
        value_19 = local_t2p_l972_aad8dd7193_17
        value_20 = local_t2p_l970_28eefd140d_8
        value_21 = local_t2p_l971_7d5ffef7e2_13
        value_22 = local_t2p_l965_1be1a4cd78_1
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "suffix", True)
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l973_88efa1536a_25 = _Cell(value_25)
        value_27 = local_t2p_l973_88efa1536a_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_28, True)
        value_30 = value_29
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_30, True)
        if value_31:
            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_32
        else:
            pass
        value_33 = local_t2p_l969_1e297a988f_5
        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_33, "issues", True)
        local_t2p_l974_6c445a6902_34 = value_34
        value_36 = local_t2p_l974_6c445a6902_34
        value_37 = "push"
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
        value_39 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_36, value_38, True)
        local_t2p_l975_343ca477a0_39 = value_39
        value_41 = local_t2p_l974_6c445a6902_34
        value_42 = local_t2p_l975_343ca477a0_39
        value_43 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_41, value_42, True)
        local_t2p_l976_f1addb610b_43 = value_43
        value_45 = local_t2p_l976_f1addb610b_43
        value_46 = local_t2p_l974_6c445a6902_34
        value_47 = local_t2p_l975_343ca477a0_39
        value_48 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l977_5ddcbbd744_48 = value_48
        value_50 = local_t2p_l977_5ddcbbd744_48
        value_51 = "string"
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
        value_53 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_50, "origin", value_52, True)
        value_54 = local_t2p_l977_5ddcbbd744_48
        value_55 = "invalid_format"
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
        value_57 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_54, "code", value_56, True)
        value_58 = local_t2p_l977_5ddcbbd744_48
        value_59 = "ends_with"
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
        value_61 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_58, "format", value_60, True)
        value_62 = local_t2p_l977_5ddcbbd744_48
        value_63 = local_t2p_l965_1be1a4cd78_1
        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_63, "suffix", True)
        value_65 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_62, "suffix", value_64, True)
        value_66 = local_t2p_l977_5ddcbbd744_48
        value_67 = local_t2p_l969_1e297a988f_5
        value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_67, "value", True)
        value_69 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_66, "input", value_68, True)
        value_70 = local_t2p_l977_5ddcbbd744_48
        value_71 = local_t2p_l964_7a71a6f838_0
        value_72 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_70, "inst", value_71, True)
        value_73 = local_t2p_l977_5ddcbbd744_48
        value_74 = local_t2p_l965_1be1a4cd78_1
        value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_74, "abort", True)
        value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_75, True)
        value_77 = not (value_76)
        value_78 = value_77
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_78,))
        value_80 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_73, "continue", value_79, True)
        value_81 = local_t2p_l977_5ddcbbd744_48
        value_82 = value_81
        value_83 = _Cell(value_82)
        value_84 = _Vector([value_83], 1)
        local_t2p_l978_83591d0c96_84 = _Cell(value_84)
        value_86 = local_t2p_l978_83591d0c96_84
        value_87 = value_86
        value_88 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_45, value_46, value_47, value_87, True)
        value_89 = value_88
        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_90
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_36cfaaea52 = False
def fn____npm_cache_packages_e149b34141797f1bdf_36cfaaea52(state, local_t2p_l1067_c3e4b71e2a_0, local_t2p_l1068_9c6f4a6a20_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_36cfaaea52"
    if not _by_value:
        local_t2p_l1068_9c6f4a6a20_1 = local_t2p_l1068_9c6f4a6a20_1._value if not local_t2p_l1068_9c6f4a6a20_1._state else local_t2p_l1068_9c6f4a6a20_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_36cfaaea52, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_36cfaaea52:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_36cfaaea52 = True
    try:
        value_3 = local_t2p_l1068_9c6f4a6a20_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_26f5e90771 = False
def fn____npm_cache_packages_e149b34141797f1bdf_26f5e90771(state, local_t2p_l1221_e72ebc42ad_0, local_t2p_l1222_94c6521933_1, local_t2p_l1223_4ef665522d_2, local_t2p_l1224_64b0c2da61_3, local_t2p_l1225_5f46dc2204_4, local_t2p_l1226_e7e65226d2_5, local_t2p_l1227_ef2c531b43_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_26f5e90771"
    if not _by_value:
        local_t2p_l1221_e72ebc42ad_0 = local_t2p_l1221_e72ebc42ad_0._value if not local_t2p_l1221_e72ebc42ad_0._state else local_t2p_l1221_e72ebc42ad_0.get()
        local_t2p_l1222_94c6521933_1 = local_t2p_l1222_94c6521933_1._value if not local_t2p_l1222_94c6521933_1._state else local_t2p_l1222_94c6521933_1.get()
        local_t2p_l1223_4ef665522d_2 = local_t2p_l1223_4ef665522d_2._value if not local_t2p_l1223_4ef665522d_2._state else local_t2p_l1223_4ef665522d_2.get()
        local_t2p_l1224_64b0c2da61_3 = local_t2p_l1224_64b0c2da61_3._value if not local_t2p_l1224_64b0c2da61_3._state else local_t2p_l1224_64b0c2da61_3.get()
        local_t2p_l1225_5f46dc2204_4 = local_t2p_l1225_5f46dc2204_4._value if not local_t2p_l1225_5f46dc2204_4._state else local_t2p_l1225_5f46dc2204_4.get()
        local_t2p_l1227_ef2c531b43_6 = local_t2p_l1227_ef2c531b43_6._value if not local_t2p_l1227_ef2c531b43_6._state else local_t2p_l1227_ef2c531b43_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_26f5e90771, unit_24be71d3a32a, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_26f5e90771:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_c as unit_24be71d3a32a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_26f5e90771 = True
    try:
        value_8 = local_t2p_l1221_e72ebc42ad_0
        value_9 = local_t2p_l1222_94c6521933_1
        value_10 = local_t2p_l1223_4ef665522d_2
        value_11 = local_t2p_l1227_ef2c531b43_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1224_64b0c2da61_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1225_5f46dc2204_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l1227_ef2c531b43_6
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = unit_24be71d3a32a.fn____npm_cache_packages_e149b34141797f1bdf_1d734c1e75(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7b36406da2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7b36406da2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7b36406da2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7b36406da2, unit_cf0af30de88f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7b36406da2:
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7b36406da2 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_99231a9a88
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a79a26b409 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a79a26b409(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a79a26b409"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a79a26b409, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a79a26b409:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a79a26b409 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "$ZodCheckSizeEquals", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6a67f532f5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6a67f532f5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6a67f532f5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6a67f532f5, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6a67f532f5:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6a67f532f5 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "$ZodCheckRegex", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
