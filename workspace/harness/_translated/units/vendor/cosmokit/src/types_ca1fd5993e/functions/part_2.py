# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cosmokit_src_types_ts_t2p_module__fbffc78b5b = False
def fn_vendor_cosmokit_src_types_ts_t2p_module__fbffc78b5b(state):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_module__fbffc78b5b"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_module__fbffc78b5b, unit_dbeee1d3e2c3
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_module__fbffc78b5b:
        from harness._translated.units.vendor.cosmokit.src import misc_908289ddfb as unit_dbeee1d3e2c3
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_module__fbffc78b5b = True
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_1898_2eaabfe43b = False
def fn_vendor_cosmokit_src_types_ts_t2p_fn_1898_2eaabfe43b(state, local_t2p_l183_c8ce4b4dfb_0, local_t2p_l184_b59a86a168_1, local_t2p_l185_cf50a3ed13_2, local_t2p_l186_9ff616a9ae_3, local_t2p_l187_a8ac76b31e_4, local_t2p_l188_42f5e9db0d_5, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_fn_1898_2eaabfe43b"
    if not _by_value:
        local_t2p_l183_c8ce4b4dfb_0 = local_t2p_l183_c8ce4b4dfb_0._value if not local_t2p_l183_c8ce4b4dfb_0._state else local_t2p_l183_c8ce4b4dfb_0.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_1898_2eaabfe43b, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_1898_2eaabfe43b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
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
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_1898_2eaabfe43b = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "binary", True, True)
        local_t2p_l189_8a5c294126_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "bytes", False, True)
        local_t2p_l190_f685e4f0ec_9 = value_9
        value_11 = local_t2p_l183_c8ce4b4dfb_0
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11, True)
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_14 = local_t2p_l188_42f5e9db0d_5._value if not local_t2p_l188_42f5e9db0d_5._state else local_t2p_l188_42f5e9db0d_5.get()
        value_15 = _Cell(value_14)
        value_16 = _Vector([value_15], 1)
        local_t2p_l191_cb775d94fb_16 = _Cell(value_16)
        value_18 = local_t2p_l191_cb775d94fb_16
        value_19 = value_18
        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_12, value_13, value_19, "fromSource", True, True)
        local_t2p_l192_b4c235048b_20 = value_20
        value_22 = local_t2p_l192_b4c235048b_20
        local_t2p_l188_42f5e9db0d_5._value = value_22
        local_t2p_l188_42f5e9db0d_5._state = 0
        value_23 = local_t2p_l192_b4c235048b_20
        value_24 = value_23
        value_25 = value_24
        value_26 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, "Buffer", True, True)
        value_27 = value_26
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
        value_29 = "undefined"
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
        value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_28, value_30, True)
        value_32 = not (value_31)
        value_33 = value_32
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_33,))
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_34, True)
        if value_35:
            value_36 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Buffer", True, True)
            local_t2p_l193_447a231ebb_36 = value_36
            value_38 = local_t2p_l193_447a231ebb_36
            value_39 = "from"
            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
            value_41 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_38, value_40, True)
            local_t2p_l194_cfeac37c04_41 = value_41
            value_43 = local_t2p_l193_447a231ebb_36
            value_44 = local_t2p_l194_cfeac37c04_41
            value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_43, value_44, True)
            local_t2p_l195_c327a541d6_45 = value_45
            value_47 = local_t2p_l195_c327a541d6_45
            value_48 = local_t2p_l193_447a231ebb_36
            value_49 = local_t2p_l194_cfeac37c04_41
            value_50 = local_t2p_l188_42f5e9db0d_5._value if not local_t2p_l188_42f5e9db0d_5._state else local_t2p_l188_42f5e9db0d_5.get()
            value_51 = _Cell(value_50)
            value_52 = _Vector([value_51], 1)
            local_t2p_l196_c7afb23433_52 = _Cell(value_52)
            value_54 = local_t2p_l196_c7afb23433_52
            value_55 = value_54
            value_56 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_47, value_48, value_49, value_55, True)
            value_57 = value_56
            local_t2p_l197_205f8a75d2_57 = value_57
            value_59 = local_t2p_l197_205f8a75d2_57
            value_60 = "toString"
            value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
            value_62 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_59, value_61, True)
            local_t2p_l198_da5bf2b888_62 = value_62
            value_64 = local_t2p_l197_205f8a75d2_57
            value_65 = local_t2p_l198_da5bf2b888_62
            value_66 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_64, value_65, True)
            local_t2p_l199_7c77063e68_66 = value_66
            value_68 = local_t2p_l199_7c77063e68_66
            value_69 = local_t2p_l197_205f8a75d2_57
            value_70 = local_t2p_l198_da5bf2b888_62
            value_71 = "base64"
            value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_71,))
            value_73 = _Cell(value_72)
            value_74 = _Vector([value_73], 1)
            local_t2p_l200_41909c15b8_74 = _Cell(value_74)
            value_76 = local_t2p_l200_41909c15b8_74
            value_77 = value_76
            value_78 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_68, value_69, value_70, value_77, True)
            value_79 = value_78
            return value_79
        else:
            pass
        value_80 = local_t2p_l189_8a5c294126_7
        value_81 = ""
        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
        value_83 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_80, value_82, True)
        value_84 = local_t2p_l190_f685e4f0ec_9
        value_85 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Uint8Array", True, True)
        value_86 = local_t2p_l188_42f5e9db0d_5._value if not local_t2p_l188_42f5e9db0d_5._state else local_t2p_l188_42f5e9db0d_5.get()
        value_87 = _Cell(value_86)
        value_88 = _Vector([value_87], 1)
        local_t2p_l201_6cec617665_88 = _Cell(value_88)
        value_90 = local_t2p_l201_6cec617665_88
        value_91 = value_90
        value_92 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_85, value_91, True)
        value_93 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_84, value_92, True)
        value_94 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "i", True, True)
        local_t2p_l202_29620d5fd4_94 = _Cell(value_94)
        value_96 = local_t2p_l202_29620d5fd4_94._value if not local_t2p_l202_29620d5fd4_94._state else local_t2p_l202_29620d5fd4_94.get()
        value_97 = 0.0
        value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_97,))
        value_99 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_96, value_98, True)
        value_100 = local_t2p_l202_29620d5fd4_94._value if not local_t2p_l202_29620d5fd4_94._state else local_t2p_l202_29620d5fd4_94.get()
        value_101 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_100, True)
        local_t2p_l202_29620d5fd4_94._value = value_101
        local_t2p_l202_29620d5fd4_94._state = 0
        while True:
            value_102 = local_t2p_l202_29620d5fd4_94._value if not local_t2p_l202_29620d5fd4_94._state else local_t2p_l202_29620d5fd4_94.get()
            value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_102, True)
            value_104 = local_t2p_l190_f685e4f0ec_9
            value_105 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_104, True)
            value_106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_105, "byteLength", True)
            value_107 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_103, value_106, "Lt", True)
            value_108 = value_107
            value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_108,))
            value_110 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_109, True)
            value_111 = value_110
            if not value_111:
                break
            try:
                value_112 = local_t2p_l189_8a5c294126_7
                value_113 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_112, "binary", True)
                local_t2p_l203_4e0e49947a_113 = value_113
                value_115 = local_t2p_l203_4e0e49947a_113
                value_116 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "String", True, True)
                local_t2p_l204_5d2babe075_116 = value_116
                value_118 = local_t2p_l204_5d2babe075_116
                value_119 = "fromCharCode"
                value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_119,))
                value_121 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_118, value_120, True)
                local_t2p_l205_1523613f66_121 = value_121
                value_123 = local_t2p_l204_5d2babe075_116
                value_124 = local_t2p_l205_1523613f66_121
                value_125 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_123, value_124, True)
                local_t2p_l206_5d7f623191_125 = value_125
                value_127 = local_t2p_l206_5d7f623191_125
                value_128 = local_t2p_l204_5d2babe075_116
                value_129 = local_t2p_l205_1523613f66_121
                value_130 = local_t2p_l190_f685e4f0ec_9
                value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_130, True)
                value_132 = local_t2p_l202_29620d5fd4_94._value if not local_t2p_l202_29620d5fd4_94._state else local_t2p_l202_29620d5fd4_94.get()
                value_133 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_132, True)
                value_134 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_131, value_133, True)
                value_135 = _Cell(value_134)
                value_136 = _Vector([value_135], 1)
                local_t2p_l207_f203ca8f52_136 = _Cell(value_136)
                value_138 = local_t2p_l207_f203ca8f52_136
                value_139 = value_138
                value_140 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_127, value_128, value_129, value_139, True)
                value_141 = value_140
                value_142 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_115, value_141, True)
                local_t2p_l208_22c452a454_142 = value_142
                value_144 = local_t2p_l189_8a5c294126_7
                value_145 = local_t2p_l208_22c452a454_142
                value_146 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_144, value_145, True)
                value_147 = local_t2p_l208_22c452a454_142
                value_148 = value_147
                value_149 = value_148
                value_150 = value_149
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_151 = local_t2p_l202_29620d5fd4_94._value if not local_t2p_l202_29620d5fd4_94._state else local_t2p_l202_29620d5fd4_94.get()
                value_152 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_151, True)
                local_t2p_l202_29620d5fd4_94._value = value_152
                local_t2p_l202_29620d5fd4_94._state = 0
                value_153 = local_t2p_l202_29620d5fd4_94._value if not local_t2p_l202_29620d5fd4_94._state else local_t2p_l202_29620d5fd4_94.get()
                value_154 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_153, "i", True)
                value_155 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_154, True)
                local_t2p_l209_724b6680cc_155 = value_155
                value_157 = local_t2p_l209_724b6680cc_155
                value_158 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_157, 1.0, True)
                local_t2p_l210_0f00f135c2_158 = value_158
                value_160 = local_t2p_l202_29620d5fd4_94._value if not local_t2p_l202_29620d5fd4_94._state else local_t2p_l202_29620d5fd4_94.get()
                value_161 = local_t2p_l210_0f00f135c2_158
                value_162 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_160, value_161, True)
                value_163 = local_t2p_l209_724b6680cc_155
                value_164 = value_163
            except _Continue:
                continue
            except _Break:
                break
        value_165 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "btoa", True, True)
        value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_167 = local_t2p_l189_8a5c294126_7
        value_168 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_167, True)
        value_169 = _Cell(value_168)
        value_170 = _Vector([value_169], 1)
        local_t2p_l211_804722c2e7_170 = _Cell(value_170)
        value_172 = local_t2p_l211_804722c2e7_170
        value_173 = value_172
        value_174 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_165, value_166, value_173, "btoa", True, True)
        return value_174
        value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_175
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_call_59_82d29585e4 = False
def fn_vendor_cosmokit_src_types_ts_t2p_call_59_82d29585e4(state, local_t2p_l384_0b8bfe78f7_0, local_t2p_l385_56d5c46ce1_1, local_t2p_l386_24bcf44e94_2, local_t2p_l387_4172b1a838_3, local_t2p_l388_6f31287587_4, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_call_59_82d29585e4"
    if not _by_value:
        local_t2p_l384_0b8bfe78f7_0 = local_t2p_l384_0b8bfe78f7_0._value if not local_t2p_l384_0b8bfe78f7_0._state else local_t2p_l384_0b8bfe78f7_0.get()
        local_t2p_l385_56d5c46ce1_1 = local_t2p_l385_56d5c46ce1_1._value if not local_t2p_l385_56d5c46ce1_1._state else local_t2p_l385_56d5c46ce1_1.get()
        local_t2p_l386_24bcf44e94_2 = local_t2p_l386_24bcf44e94_2._value if not local_t2p_l386_24bcf44e94_2._state else local_t2p_l386_24bcf44e94_2.get()
        local_t2p_l388_6f31287587_4 = local_t2p_l388_6f31287587_4._value if not local_t2p_l388_6f31287587_4._state else local_t2p_l388_6f31287587_4.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_59_82d29585e4, unit_0d6800c00f43, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_59_82d29585e4:
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_5 as unit_0d6800c00f43
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_59_82d29585e4 = True
    try:
        value_6 = local_t2p_l384_0b8bfe78f7_0
        value_7 = local_t2p_l388_6f31287587_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l385_56d5c46ce1_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l386_24bcf44e94_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l388_6f31287587_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = local_t2p_l388_6f31287587_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
        value_17 = unit_0d6800c00f43.fn_vendor_cosmokit_src_types_ts_t2p_fn_5979_99057fd141(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_Binary_1319_5dc28b2ced = False
def fn_vendor_cosmokit_src_types_ts_Binary_1319_5dc28b2ced(state):
    "Generated function: fn_vendor_cosmokit_src_types_ts_Binary_1319_5dc28b2ced"
    global _linked_fn_vendor_cosmokit_src_types_ts_Binary_1319_5dc28b2ced, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_types_ts_Binary_1319_5dc28b2ced:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_types_ts_Binary_1319_5dc28b2ced = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59(state, "Binary", True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
