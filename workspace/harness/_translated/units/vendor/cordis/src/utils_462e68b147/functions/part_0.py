# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_utils_ts_handleError_9_87322016e1 = False
def fn_vendor_cordis_src_utils_ts_handleError_9_87322016e1(state, local_t2p_l169_cfb1510321_0, local_t2p_l170_ee05324780_1, local_t2p_l171_a234491217_2, local_t2p_l172_329f1406cf_3, local_t2p_l173_06567c6827_4, local_t2p_l174_40543aba3e_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_handleError_9_87322016e1"
    if not _by_value:
        local_t2p_l172_329f1406cf_3 = local_t2p_l172_329f1406cf_3._value if not local_t2p_l172_329f1406cf_3._state else local_t2p_l172_329f1406cf_3.get()
        local_t2p_l173_06567c6827_4 = local_t2p_l173_06567c6827_4._value if not local_t2p_l173_06567c6827_4._state else local_t2p_l173_06567c6827_4.get()
        local_t2p_l174_40543aba3e_5 = local_t2p_l174_40543aba3e_5._value if not local_t2p_l174_40543aba3e_5._state else local_t2p_l174_40543aba3e_5.get()
    global _linked_fn_vendor_cordis_src_utils_ts_handleError_9_87322016e1, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_handleError_9_87322016e1:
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
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_handleError_9_87322016e1 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "innerLines", False, True)
        local_t2p_l175_9a4619eb6b_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "lines", False, True)
        local_t2p_l176_e12fe5541c_9 = value_9
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "index", True, True)
        local_t2p_l177_6943ff4e80_11 = value_11
        value_13 = local_t2p_l175_9a4619eb6b_7
        value_14 = local_t2p_l172_329f1406cf_3
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "error", True)
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "stack", True)
        local_t2p_l178_3fae759af4_16 = value_16
        value_18 = local_t2p_l178_3fae759af4_16
        value_19 = "split"
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_18, value_20, True)
        local_t2p_l179_3f91bb9e57_21 = value_21
        value_23 = local_t2p_l178_3fae759af4_16
        value_24 = local_t2p_l179_3f91bb9e57_21
        value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_23, value_24, True)
        local_t2p_l180_1b5db7117d_25 = value_25
        value_27 = local_t2p_l180_1b5db7117d_25
        value_28 = local_t2p_l178_3fae759af4_16
        value_29 = local_t2p_l179_3f91bb9e57_21
        value_30 = "\n"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = _Cell(value_31)
        value_33 = _Vector([value_32], 1)
        local_t2p_l181_d33c509333_33 = _Cell(value_33)
        value_35 = local_t2p_l181_d33c509333_33
        value_36 = value_35
        value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_27, value_28, value_29, value_36, True)
        value_38 = value_37
        value_39 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_38, True)
        value_40 = local_t2p_l173_06567c6827_4
        local_t2p_l182_cadb927072_40 = value_40
        value_42 = local_t2p_l182_cadb927072_40
        value_43 = value_42.tag
        value_44 = value_43 == 0
        value_45 = value_44
        if not value_44:
            value_46 = local_t2p_l182_cadb927072_40
            value_47 = value_46.tag
            value_48 = value_47 == 1
            value_45 = value_48
        if value_45:
            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_49 = value_50
        else:
            value_51 = local_t2p_l182_cadb927072_40
            value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_51, "stack", True)
            value_49 = value_52
        value_53 = value_49
        value_54 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_53, True)
        value_55 = value_54
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
        value_57 = "string"
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
        value_59 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_56, value_58, True)
        value_60 = not (value_59)
        value_61 = value_60
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_61,))
        value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_62, True)
        if value_63:
            value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "outerError", False, True)
            local_t2p_l183_c8ce4b4dfb_64 = value_64
            value_66 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "lines", False, True)
            local_t2p_l184_b59a86a168_66 = value_66
            value_68 = local_t2p_l183_c8ce4b4dfb_64
            value_69 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
            value_70 = local_t2p_l173_06567c6827_4
            value_71 = _Cell(value_70)
            value_72 = _Vector([value_71], 1)
            local_t2p_l185_cf50a3ed13_72 = _Cell(value_72)
            value_74 = local_t2p_l185_cf50a3ed13_72
            value_75 = value_74
            value_76 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_69, value_75, True)
            value_77 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_68, value_76, True)
            value_78 = local_t2p_l184_b59a86a168_66
            value_79 = local_t2p_l183_c8ce4b4dfb_64
            value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_79, True)
            value_81 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_80, "stack", True)
            local_t2p_l186_9ff616a9ae_81 = value_81
            value_83 = local_t2p_l186_9ff616a9ae_81
            value_84 = "split"
            value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
            value_86 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_83, value_85, True)
            local_t2p_l187_a8ac76b31e_86 = value_86
            value_88 = local_t2p_l186_9ff616a9ae_81
            value_89 = local_t2p_l187_a8ac76b31e_86
            value_90 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_88, value_89, True)
            local_t2p_l188_42f5e9db0d_90 = value_90
            value_92 = local_t2p_l188_42f5e9db0d_90
            value_93 = local_t2p_l186_9ff616a9ae_81
            value_94 = local_t2p_l187_a8ac76b31e_86
            value_95 = "\n"
            value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
            value_97 = _Cell(value_96)
            value_98 = _Vector([value_97], 1)
            local_t2p_l189_8a5c294126_98 = _Cell(value_98)
            value_100 = local_t2p_l189_8a5c294126_98
            value_101 = value_100
            value_102 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_92, value_93, value_94, value_101, True)
            value_103 = value_102
            value_104 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_78, value_103, True)
            value_105 = local_t2p_l184_b59a86a168_66
            value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_105, True)
            local_t2p_l190_f685e4f0ec_106 = value_106
            value_108 = local_t2p_l190_f685e4f0ec_106
            value_109 = "splice"
            value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_109,))
            value_111 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_108, value_110, True)
            local_t2p_l191_cb775d94fb_111 = value_111
            value_113 = local_t2p_l190_f685e4f0ec_106
            value_114 = local_t2p_l191_cb775d94fb_111
            value_115 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_113, value_114, True)
            local_t2p_l192_b4c235048b_115 = value_115
            value_117 = local_t2p_l192_b4c235048b_115
            value_118 = local_t2p_l190_f685e4f0ec_106
            value_119 = local_t2p_l191_cb775d94fb_111
            value_120 = _Vector([], 0)
            local_t2p_l193_447a231ebb_120 = _Cell(value_120)
            value_122 = local_t2p_l193_447a231ebb_120._value if not local_t2p_l193_447a231ebb_120._state else local_t2p_l193_447a231ebb_120.get()
            value_123 = 1.0
            value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_123,))
            value_125 = value_122.capacity
            try:
                value_122.cells.append(_Cell(value_124))
                value_126 = len(value_122.cells)
                value_122.capacity = value_125 if value_126 <= value_125 else max(value_126, max(1, value_125 * 2))
                if value_122.capacity != value_125:
                    value_122.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_127 = local_t2p_l193_447a231ebb_120._value if not local_t2p_l193_447a231ebb_120._state else local_t2p_l193_447a231ebb_120.get()
            value_128 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Infinity", True, True)
            value_129 = value_127.capacity
            try:
                value_127.cells.append(_Cell(value_128))
                value_130 = len(value_127.cells)
                value_127.capacity = value_129 if value_130 <= value_129 else max(value_130, max(1, value_129 * 2))
                if value_127.capacity != value_129:
                    value_127.owner = object()
            except (MemoryError, OverflowError):
                raise PortableFault(1, None)
            value_131 = local_t2p_l193_447a231ebb_120
            value_132 = local_t2p_l174_40543aba3e_5
            value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            def value_134():
                nonlocal local_t2p_l172_329f1406cf_3, local_t2p_l173_06567c6827_4, local_t2p_l174_40543aba3e_5
                value_135 = _Vector([], 0)
                local_t2p_l194_cfeac37c04_135 = _Cell(value_135)
                value_137 = local_t2p_l194_cfeac37c04_135
                value_138 = value_137
                return value_138
            value_139 = value_134()
            value_140 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_132, value_133, value_139, "getOuterStack", True, True)
            value_141 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_131, value_140, True)
            value_142 = local_t2p_l193_447a231ebb_120
            value_143 = value_142
            value_144 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_117, value_118, value_119, value_143, True)
            value_145 = value_144
            value_146 = local_t2p_l183_c8ce4b4dfb_64
            value_147 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_146, True)
            local_t2p_l195_c327a541d6_147 = value_147
            value_149 = "stack"
            value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_149,))
            local_t2p_l196_c7afb23433_150 = value_150
            def value_152():
                nonlocal local_t2p_l172_329f1406cf_3, local_t2p_l173_06567c6827_4, local_t2p_l174_40543aba3e_5
                value_153 = local_t2p_l184_b59a86a168_66
                value_154 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_153, True)
                local_t2p_l197_205f8a75d2_154 = value_154
                value_156 = local_t2p_l197_205f8a75d2_154
                value_157 = "join"
                value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_157,))
                value_159 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_156, value_158, True)
                local_t2p_l198_da5bf2b888_159 = value_159
                value_161 = local_t2p_l197_205f8a75d2_154
                value_162 = local_t2p_l198_da5bf2b888_159
                value_163 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_161, value_162, True)
                local_t2p_l199_7c77063e68_163 = value_163
                value_165 = local_t2p_l199_7c77063e68_163
                value_166 = local_t2p_l197_205f8a75d2_154
                value_167 = local_t2p_l198_da5bf2b888_159
                value_168 = "\n"
                value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_168,))
                value_170 = _Cell(value_169)
                value_171 = _Vector([value_170], 1)
                local_t2p_l200_41909c15b8_171 = _Cell(value_171)
                value_173 = local_t2p_l200_41909c15b8_171
                value_174 = value_173
                value_175 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_165, value_166, value_167, value_174, True)
                value_176 = value_175
                return value_176
            value_177 = value_152()
            local_t2p_l201_6cec617665_177 = value_177
            value_179 = local_t2p_l195_c327a541d6_147
            value_180 = local_t2p_l196_c7afb23433_150
            value_181 = local_t2p_l201_6cec617665_177
            value_182 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_179, value_180, value_181, True, True)
            value_183 = local_t2p_l201_6cec617665_177
            value_184 = value_183
            value_185 = value_184
            value_186 = local_t2p_l183_c8ce4b4dfb_64
            value_187 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_186, True)
            raise _Thrown("_exception_e18b50ad06c684", value_187, True)
        else:
            pass
        value_188 = local_t2p_l176_e12fe5541c_9
        value_189 = local_t2p_l173_06567c6827_4
        value_190 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_189, "stack", True)
        local_t2p_l202_29620d5fd4_190 = value_190
        value_192 = local_t2p_l202_29620d5fd4_190
        value_193 = "split"
        value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_193,))
        value_195 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_192, value_194, True)
        local_t2p_l203_4e0e49947a_195 = value_195
        value_197 = local_t2p_l202_29620d5fd4_190
        value_198 = local_t2p_l203_4e0e49947a_195
        value_199 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_197, value_198, True)
        local_t2p_l204_5d2babe075_199 = value_199
        value_201 = local_t2p_l204_5d2babe075_199
        value_202 = local_t2p_l202_29620d5fd4_190
        value_203 = local_t2p_l203_4e0e49947a_195
        value_204 = "\n"
        value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_204,))
        value_206 = _Cell(value_205)
        value_207 = _Vector([value_206], 1)
        local_t2p_l205_1523613f66_207 = _Cell(value_207)
        value_209 = local_t2p_l205_1523613f66_207
        value_210 = value_209
        value_211 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_201, value_202, value_203, value_210, True)
        value_212 = value_211
        value_213 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_188, value_212, True)
        value_214 = local_t2p_l177_6943ff4e80_11
        value_215 = local_t2p_l176_e12fe5541c_9
        value_216 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_215, True)
        local_t2p_l206_5d7f623191_216 = value_216
        value_218 = local_t2p_l206_5d7f623191_216
        value_219 = "indexOf"
        value_220 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_219,))
        value_221 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_218, value_220, True)
        local_t2p_l207_f203ca8f52_221 = value_221
        value_223 = local_t2p_l206_5d7f623191_216
        value_224 = local_t2p_l207_f203ca8f52_221
        value_225 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_223, value_224, True)
        local_t2p_l208_22c452a454_225 = value_225
        value_227 = local_t2p_l208_22c452a454_225
        value_228 = local_t2p_l206_5d7f623191_216
        value_229 = local_t2p_l207_f203ca8f52_221
        value_230 = local_t2p_l175_9a4619eb6b_7
        value_231 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_230, True)
        value_232 = 2.0
        value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_232,))
        value_234 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_231, value_233, True)
        value_235 = _Cell(value_234)
        value_236 = _Vector([value_235], 1)
        local_t2p_l209_724b6680cc_236 = _Cell(value_236)
        value_238 = local_t2p_l209_724b6680cc_236
        value_239 = value_238
        value_240 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_227, value_228, value_229, value_239, True)
        value_241 = value_240
        value_242 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_214, value_241, True)
        value_243 = local_t2p_l177_6943ff4e80_11
        value_244 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_243, True)
        value_245 = 1.0
        value_246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_245,))
        value_247 = unit_de618a50001c.fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5(state, value_246, True)
        value_248 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_244, value_247, True)
        value_249 = value_248
        value_250 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_249,))
        value_251 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_250, True)
        if value_251:
            value_252 = local_t2p_l173_06567c6827_4
            raise _Thrown("_exception_e18b50ad06c684", value_252, True)
        else:
            pass
        value_253 = local_t2p_l177_6943ff4e80_11
        value_254 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_253, "index", True)
        local_t2p_l210_0f00f135c2_254 = value_254
        value_256 = local_t2p_l210_0f00f135c2_254
        value_257 = local_t2p_l172_329f1406cf_3
        value_258 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_257, "offset", True)
        value_259 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_256, value_258, True)
        local_t2p_l211_804722c2e7_259 = value_259
        value_261 = local_t2p_l177_6943ff4e80_11
        value_262 = local_t2p_l211_804722c2e7_259
        value_263 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_261, value_262, True)
        value_264 = local_t2p_l211_804722c2e7_259
        value_265 = value_264
        value_266 = value_265
        value_267 = value_266
        while True:
            value_268 = local_t2p_l177_6943ff4e80_11
            value_269 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_268, True)
            value_270 = 0.0
            value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_270,))
            value_272 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_269, value_271, "Gt", True)
            value_273 = value_272
            value_274 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_273,))
            value_275 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_274, True)
            value_276 = value_275
            if not value_276:
                break
            try:
                value_277 = local_t2p_l176_e12fe5541c_9
                value_278 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_277, True)
                value_279 = local_t2p_l177_6943ff4e80_11
                value_280 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_279, True)
                value_281 = 1.0
                value_282 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_281,))
                value_283 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_280, value_282, True)
                value_284 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_278, value_283, True)
                local_t2p_l212_c44a312e45_284 = value_284
                value_286 = local_t2p_l212_c44a312e45_284
                value_287 = "endsWith"
                value_288 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_287,))
                value_289 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_286, value_288, True)
                local_t2p_l213_82c75efeee_289 = value_289
                value_291 = local_t2p_l212_c44a312e45_284
                value_292 = local_t2p_l213_82c75efeee_289
                value_293 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_291, value_292, True)
                local_t2p_l214_0cab2ba1c0_293 = value_293
                value_295 = local_t2p_l214_0cab2ba1c0_293
                value_296 = local_t2p_l212_c44a312e45_284
                value_297 = local_t2p_l213_82c75efeee_289
                value_298 = " (<anonymous>)"
                value_299 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_298,))
                value_300 = _Cell(value_299)
                value_301 = _Vector([value_300], 1)
                local_t2p_l215_d22d0faa12_301 = _Cell(value_301)
                value_303 = local_t2p_l215_d22d0faa12_301
                value_304 = value_303
                value_305 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_295, value_296, value_297, value_304, True)
                value_306 = value_305
                value_307 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_306, True)
                value_308 = not (value_307)
                value_309 = value_308
                value_310 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_309,))
                value_311 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_310, True)
                if value_311:
                    raise _Break()
                else:
                    pass
                value_312 = local_t2p_l177_6943ff4e80_11
                value_313 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_312, "index", True)
                local_t2p_l216_8c17a7d239_313 = value_313
                value_315 = local_t2p_l216_8c17a7d239_313
                value_316 = 1.0
                value_317 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_316,))
                value_318 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_315, value_317, True)
                local_t2p_l217_b4ca42f6f8_318 = value_318
                value_320 = local_t2p_l177_6943ff4e80_11
                value_321 = local_t2p_l217_b4ca42f6f8_318
                value_322 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_320, value_321, True)
                value_323 = local_t2p_l217_b4ca42f6f8_318
                value_324 = value_323
                value_325 = value_324
                value_326 = value_325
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
        value_327 = local_t2p_l176_e12fe5541c_9
        value_328 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_327, True)
        local_t2p_l218_d0778f7314_328 = value_328
        value_330 = local_t2p_l218_d0778f7314_328
        value_331 = "splice"
        value_332 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_331,))
        value_333 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_330, value_332, True)
        local_t2p_l219_02df5149c4_333 = value_333
        value_335 = local_t2p_l218_d0778f7314_328
        value_336 = local_t2p_l219_02df5149c4_333
        value_337 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_335, value_336, True)
        local_t2p_l220_e44eb8cb0e_337 = value_337
        value_339 = local_t2p_l220_e44eb8cb0e_337
        value_340 = local_t2p_l218_d0778f7314_328
        value_341 = local_t2p_l219_02df5149c4_333
        value_342 = _Vector([], 0)
        local_t2p_l221_d6c300ab65_342 = _Cell(value_342)
        value_344 = local_t2p_l221_d6c300ab65_342._value if not local_t2p_l221_d6c300ab65_342._state else local_t2p_l221_d6c300ab65_342.get()
        value_345 = local_t2p_l177_6943ff4e80_11
        value_346 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_345, True)
        value_347 = value_344.capacity
        try:
            value_344.cells.append(_Cell(value_346))
            value_348 = len(value_344.cells)
            value_344.capacity = value_347 if value_348 <= value_347 else max(value_348, max(1, value_347 * 2))
            if value_344.capacity != value_347:
                value_344.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_349 = local_t2p_l221_d6c300ab65_342._value if not local_t2p_l221_d6c300ab65_342._state else local_t2p_l221_d6c300ab65_342.get()
        value_350 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Infinity", True, True)
        value_351 = value_349.capacity
        try:
            value_349.cells.append(_Cell(value_350))
            value_352 = len(value_349.cells)
            value_349.capacity = value_351 if value_352 <= value_351 else max(value_352, max(1, value_351 * 2))
            if value_349.capacity != value_351:
                value_349.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_353 = local_t2p_l221_d6c300ab65_342
        value_354 = local_t2p_l174_40543aba3e_5
        value_355 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_356 = _Vector([], 0)
        local_t2p_l222_6f0d581dde_356 = _Cell(value_356)
        value_358 = local_t2p_l222_6f0d581dde_356
        value_359 = value_358
        value_360 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_354, value_355, value_359, "getOuterStack", True, True)
        value_361 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_353, value_360, True)
        value_362 = local_t2p_l221_d6c300ab65_342
        value_363 = value_362
        value_364 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_339, value_340, value_341, value_363, True)
        value_365 = value_364
        value_366 = local_t2p_l173_06567c6827_4
        local_t2p_l223_5ab93ccfa9_366 = value_366
        value_368 = "stack"
        value_369 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_368,))
        local_t2p_l224_cf6aece5de_369 = value_369
        value_371 = local_t2p_l176_e12fe5541c_9
        value_372 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_371, True)
        local_t2p_l225_a8efe57cb0_372 = value_372
        value_374 = local_t2p_l225_a8efe57cb0_372
        value_375 = "join"
        value_376 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_375,))
        value_377 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_374, value_376, True)
        local_t2p_l226_6c9e9c148d_377 = value_377
        value_379 = local_t2p_l225_a8efe57cb0_372
        value_380 = local_t2p_l226_6c9e9c148d_377
        value_381 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_379, value_380, True)
        local_t2p_l227_2d4d13c241_381 = value_381
        value_383 = local_t2p_l227_2d4d13c241_381
        value_384 = local_t2p_l225_a8efe57cb0_372
        value_385 = local_t2p_l226_6c9e9c148d_377
        value_386 = "\n"
        value_387 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_386,))
        value_388 = _Cell(value_387)
        value_389 = _Vector([value_388], 1)
        local_t2p_l228_6a7fb1bc94_389 = _Cell(value_389)
        value_391 = local_t2p_l228_6a7fb1bc94_389
        value_392 = value_391
        value_393 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_383, value_384, value_385, value_392, True)
        value_394 = value_393
        local_t2p_l229_5aaa784563_394 = value_394
        value_396 = local_t2p_l223_5ab93ccfa9_366
        value_397 = local_t2p_l224_cf6aece5de_369
        value_398 = local_t2p_l229_5aaa784563_394
        value_399 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_396, value_397, value_398, True, True)
        value_400 = local_t2p_l229_5aaa784563_394
        value_401 = value_400
        value_402 = value_401
        value_403 = local_t2p_l173_06567c6827_4
        raise _Thrown("_exception_e18b50ad06c684", value_403, True)
        value_404 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_404)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_fn_525____9ef0497bac = False
def fn_vendor_cordis_src_utils_ts_t2p_fn_525____9ef0497bac(state, local_t2p_l368_362cc58a57_0, local_t2p_l369_94f30f14f9_1, local_t2p_l370_2b87c65c33_2, local_t2p_l371_6ecd3c440e_3, local_t2p_l372_e9c71ca793_4, local_t2p_l373_fd1ef3ff75_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_fn_525____9ef0497bac"
    if not _by_value:
        local_t2p_l369_94f30f14f9_1 = local_t2p_l369_94f30f14f9_1._value if not local_t2p_l369_94f30f14f9_1._state else local_t2p_l369_94f30f14f9_1.get()
        local_t2p_l370_2b87c65c33_2 = local_t2p_l370_2b87c65c33_2._value if not local_t2p_l370_2b87c65c33_2._state else local_t2p_l370_2b87c65c33_2.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_525____9ef0497bac, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_525____9ef0497bac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_525____9ef0497bac = True
    try:
        value_7 = local_t2p_l369_94f30f14f9_1
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "map", True)
        local_t2p_l374_9ec5c4477e_8 = value_8
        value_10 = local_t2p_l374_9ec5c4477e_8
        value_11 = "delete"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l375_d66d67585e_13 = value_13
        value_15 = local_t2p_l374_9ec5c4477e_8
        value_16 = local_t2p_l375_d66d67585e_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l376_fb16f85676_17 = value_17
        value_19 = local_t2p_l376_fb16f85676_17
        value_20 = local_t2p_l374_9ec5c4477e_8
        value_21 = local_t2p_l375_d66d67585e_13
        value_22 = local_t2p_l370_2b87c65c33_2
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22, True)
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l377_3c3776ac74_25 = _Cell(value_25)
        value_27 = local_t2p_l377_3c3776ac74_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_28, True)
        value_30 = value_29
        return value_30
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_fn_4713___1fc696b8e7 = False
def fn_vendor_cordis_src_utils_ts_t2p_fn_4713___1fc696b8e7(state, local_t2p_l479_05409d6a8c_0, local_t2p_l480_3616a0eccc_1, local_t2p_l481_b96326ab50_2, local_t2p_l482_951451dd01_3, local_t2p_l483_22f2ebc3d5_4, local_t2p_l484_6f79ce13b2_5, local_t2p_l485_5c45851d91_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_fn_4713___1fc696b8e7"
    if not _by_value:
        local_t2p_l479_05409d6a8c_0 = local_t2p_l479_05409d6a8c_0._value if not local_t2p_l479_05409d6a8c_0._state else local_t2p_l479_05409d6a8c_0.get()
        local_t2p_l483_22f2ebc3d5_4 = local_t2p_l483_22f2ebc3d5_4._value if not local_t2p_l483_22f2ebc3d5_4._state else local_t2p_l483_22f2ebc3d5_4.get()
        local_t2p_l484_6f79ce13b2_5 = local_t2p_l484_6f79ce13b2_5._value if not local_t2p_l484_6f79ce13b2_5._state else local_t2p_l484_6f79ce13b2_5.get()
        local_t2p_l485_5c45851d91_6 = local_t2p_l485_5c45851d91_6._value if not local_t2p_l485_5c45851d91_6._state else local_t2p_l485_5c45851d91_6.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_4713___1fc696b8e7, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_4713___1fc696b8e7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_4713___1fc696b8e7 = True
    try:
        value_8 = local_t2p_l479_05409d6a8c_0
        value_9 = local_t2p_l484_6f79ce13b2_5
        value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_8, value_9, True)
        value_11 = value_10
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
        local_t2p_l486_cac44bebe9_12 = value_12
        value_14 = local_t2p_l486_cac44bebe9_12
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
        if value_15:
            value_17 = local_t2p_l484_6f79ce13b2_5
            value_18 = "constructor"
            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
            value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_17, value_19, True)
            value_21 = not (value_20)
            value_22 = value_21
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
            value_16 = value_23
        else:
            value_24 = local_t2p_l486_cac44bebe9_12
            value_16 = value_24
        value_25 = value_16
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_25, True)
        if value_26:
            value_27 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
            local_t2p_l487_b0a398fc1c_27 = value_27
            value_29 = local_t2p_l487_b0a398fc1c_27
            value_30 = "get"
            value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
            value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
            local_t2p_l488_78b76163f2_32 = value_32
            value_34 = local_t2p_l487_b0a398fc1c_27
            value_35 = local_t2p_l488_78b76163f2_32
            value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
            local_t2p_l489_42336b02b8_36 = value_36
            value_38 = local_t2p_l489_42336b02b8_36
            value_39 = local_t2p_l487_b0a398fc1c_27
            value_40 = local_t2p_l488_78b76163f2_32
            value_41 = local_t2p_l479_05409d6a8c_0
            value_42 = _Cell(value_41)
            value_43 = local_t2p_l484_6f79ce13b2_5
            value_44 = _Cell(value_43)
            value_45 = local_t2p_l485_5c45851d91_6
            value_46 = _Cell(value_45)
            value_47 = _Vector([value_42, value_44, value_46], 3)
            local_t2p_l490_58e23165ad_47 = _Cell(value_47)
            value_49 = local_t2p_l490_58e23165ad_47
            value_50 = value_49
            value_51 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_50, True)
            value_52 = value_51
            return value_52
        else:
            pass
        value_53 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l491_126243e8fb_53 = value_53
        value_55 = local_t2p_l491_126243e8fb_53
        value_56 = "get"
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
        value_58 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_55, value_57, True)
        local_t2p_l492_e3178678e3_58 = value_58
        value_60 = local_t2p_l491_126243e8fb_53
        value_61 = local_t2p_l492_e3178678e3_58
        value_62 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_60, value_61, True)
        local_t2p_l493_fa8f39ed4f_62 = value_62
        value_64 = local_t2p_l493_fa8f39ed4f_62
        value_65 = local_t2p_l491_126243e8fb_53
        value_66 = local_t2p_l492_e3178678e3_58
        value_67 = local_t2p_l483_22f2ebc3d5_4
        value_68 = _Cell(value_67)
        value_69 = local_t2p_l484_6f79ce13b2_5
        value_70 = _Cell(value_69)
        value_71 = local_t2p_l485_5c45851d91_6
        value_72 = _Cell(value_71)
        value_73 = _Vector([value_68, value_70, value_72], 3)
        local_t2p_l494_ab787e6efb_73 = _Cell(value_73)
        value_75 = local_t2p_l494_ab787e6efb_73
        value_76 = value_75
        value_77 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_64, value_65, value_66, value_76, True)
        value_78 = value_77
        return value_78
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_79
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_fn_10830__8b55d7a723 = False
def fn_vendor_cordis_src_utils_ts_t2p_fn_10830__8b55d7a723(state, local_t2p_l710_4392852b6a_0, local_t2p_l711_e6ca9a797e_1, local_t2p_l712_bf83713cf2_2, local_t2p_l713_5ca124dbfe_3, local_t2p_l714_8cfc59fefb_4, local_t2p_l715_cfe8407563_5, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_fn_10830__8b55d7a723"
    if not _by_value:
        local_t2p_l710_4392852b6a_0 = local_t2p_l710_4392852b6a_0._value if not local_t2p_l710_4392852b6a_0._state else local_t2p_l710_4392852b6a_0.get()
        local_t2p_l711_e6ca9a797e_1 = local_t2p_l711_e6ca9a797e_1._value if not local_t2p_l711_e6ca9a797e_1._state else local_t2p_l711_e6ca9a797e_1.get()
        local_t2p_l715_cfe8407563_5 = local_t2p_l715_cfe8407563_5._value if not local_t2p_l715_cfe8407563_5._state else local_t2p_l715_cfe8407563_5.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_10830__8b55d7a723, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_e747652a7159
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_10830__8b55d7a723:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_d as unit_e747652a7159
        _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_10830__8b55d7a723 = True
    try:
        def value_7():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_call_vend_94c76dc568(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_7()
            return _Function(unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_call_vend_94c76dc568, invoke, clone, state._function_code(unit_e747652a7159.fn_vendor_cordis_src_utils_ts_t2p_call_vend_94c76dc568), (state, ))
        value_8 = value_7()
        value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_utils_ts:9660", "handleError", 3.0, "", True, True, value_8, True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = local_t2p_l711_e6ca9a797e_1
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11, True)
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l715_cfe8407563_5
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l710_4392852b6a_0
        value_17 = _Cell(value_16)
        value_18 = _Vector([value_13, value_15, value_17], 3)
        local_t2p_l716_627dc18c6e_18 = _Cell(value_18)
        value_20 = local_t2p_l716_627dc18c6e_18
        value_21 = value_20
        value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_21, "handleError", True, True)
        return value_22
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_246338ffa7 = False
def fn_vendor_cordis_src_utils_ts_t2p_export_ve_246338ffa7(state):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_export_ve_246338ffa7"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_246338ffa7, unit_5b26a7a07153, unit_73e301235121
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_246338ffa7:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_c as unit_5b26a7a07153
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_246338ffa7 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_vend_a4ca9fa58d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_vend_a4ca9fa58d, invoke, clone, state._function_code(unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_vend_a4ca9fa58d), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_utils_ts:3682", "isObject", 1.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_symbols_1175__430d00088c = False
def fn_vendor_cordis_src_utils_ts_symbols_1175__430d00088c(state):
    "Generated function: fn_vendor_cordis_src_utils_ts_symbols_1175__430d00088c"
    global _linked_fn_vendor_cordis_src_utils_ts_symbols_1175__430d00088c, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_symbols_1175__430d00088c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_symbols_1175__430d00088c = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "symbols", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
