# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_34506e30a5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_34506e30a5(state, local_t2p_l245_2dbae27358_0, local_t2p_l246_0cb76d6b74_1, local_t2p_l247_8ba40fafca_2, local_t2p_l248_babe08786a_3, local_t2p_l249_fdaedc4341_4, local_t2p_l250_56655f14ae_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_34506e30a5"
    if not _by_value:
        local_t2p_l245_2dbae27358_0 = local_t2p_l245_2dbae27358_0._value if not local_t2p_l245_2dbae27358_0._state else local_t2p_l245_2dbae27358_0.get()
        local_t2p_l246_0cb76d6b74_1 = local_t2p_l246_0cb76d6b74_1._value if not local_t2p_l246_0cb76d6b74_1._state else local_t2p_l246_0cb76d6b74_1.get()
        local_t2p_l250_56655f14ae_5 = local_t2p_l250_56655f14ae_5._value if not local_t2p_l250_56655f14ae_5._state else local_t2p_l250_56655f14ae_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_34506e30a5, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_34506e30a5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_34506e30a5 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "isMultiple", False, True)
        local_t2p_l251_ee109d0e5e_7 = value_7
        value_9 = local_t2p_l250_56655f14ae_5
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "value", True)
        value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = local_t2p_l246_0cb76d6b74_1
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "value", True)
        value_16 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_15, True)
        value_17 = value_16
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
        value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_13, value_18, True)
        value_20 = not (value_19)
        value_21 = value_20
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_21,))
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_22, True)
        if value_23:
            value_24 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
            value_25 = "Cannot mix number and bigint in multiple_of check."
            value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
            value_27 = _Cell(value_26)
            value_28 = _Vector([value_27], 1)
            local_t2p_l252_8ef0626be3_28 = _Cell(value_28)
            value_30 = local_t2p_l252_8ef0626be3_28
            value_31 = value_30
            value_32 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_24, value_31, True)
            raise _Thrown("_exception_e18b50ad06c684", value_32, True)
        else:
            pass
        value_33 = local_t2p_l251_ee109d0e5e_7
        value_34 = local_t2p_l250_56655f14ae_5
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, "value", True)
        value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_35, True)
        value_37 = value_36
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
        value_39 = "bigint"
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
        value_41 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_38, value_40, True)
        value_42 = value_41
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_42,))
        value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_43, True)
        if value_44:
            value_46 = local_t2p_l246_0cb76d6b74_1
            value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, "value", True)
            value_48 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "BigInt", True, True)
            value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_50 = 0.0
            value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_50,))
            value_52 = _Cell(value_51)
            value_53 = _Vector([value_52], 1)
            local_t2p_l253_976a7ba71d_53 = _Cell(value_53)
            value_55 = local_t2p_l253_976a7ba71d_53
            value_56 = value_55
            value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_48, value_49, value_56, "BigInt", True, True)
            value_58 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_47, value_57, True)
            value_59 = not (value_58)
            value_60 = value_59
            value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_60,))
            local_t2p_l254_9eb1c5a67d_61 = value_61
            value_63 = local_t2p_l254_9eb1c5a67d_61
            value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_63, True)
            if value_64:
                value_66 = local_t2p_l250_56655f14ae_5
                value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_66, "value", True)
                value_68 = local_t2p_l246_0cb76d6b74_1
                value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_68, "value", True)
                value_70 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsRemainder_370981____7ca9cbac00(state, value_67, value_69, True)
                value_71 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "BigInt", True, True)
                value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_73 = 0.0
                value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_73,))
                value_75 = _Cell(value_74)
                value_76 = _Vector([value_75], 1)
                local_t2p_l255_f3b5395029_76 = _Cell(value_76)
                value_78 = local_t2p_l255_f3b5395029_76
                value_79 = value_78
                value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_71, value_72, value_79, "BigInt", True, True)
                value_81 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_70, value_80, True)
                value_82 = value_81
                value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_82,))
                value_65 = value_83
            else:
                value_84 = local_t2p_l254_9eb1c5a67d_61
                value_65 = value_84
            value_85 = value_65
            value_45 = value_85
        else:
            value_86 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
            value_86 = value_86._value if not value_86._state else value_86.get()
            value_87 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_86, True)
            local_t2p_l256_f6bd75e590_87 = value_87
            value_89 = local_t2p_l256_f6bd75e590_87
            value_90 = "floatSafeRemainder"
            value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_90,))
            value_92 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_89, value_91, True)
            local_t2p_l257_5f50f1db47_92 = value_92
            value_94 = local_t2p_l256_f6bd75e590_87
            value_95 = local_t2p_l257_5f50f1db47_92
            value_96 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_94, value_95, True)
            local_t2p_l258_e93f55970c_96 = value_96
            value_98 = local_t2p_l258_e93f55970c_96
            value_99 = local_t2p_l256_f6bd75e590_87
            value_100 = local_t2p_l257_5f50f1db47_92
            value_101 = local_t2p_l250_56655f14ae_5
            value_102 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_101, "value", True)
            value_103 = _Cell(value_102)
            value_104 = local_t2p_l246_0cb76d6b74_1
            value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_104, "value", True)
            value_106 = _Cell(value_105)
            value_107 = _Vector([value_103, value_106], 2)
            local_t2p_l259_a965fa378c_107 = _Cell(value_107)
            value_109 = local_t2p_l259_a965fa378c_107
            value_110 = value_109
            value_111 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_98, value_99, value_100, value_110, True)
            value_112 = value_111
            value_113 = 0.0
            value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_113,))
            value_115 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_112, value_114, True)
            value_116 = value_115
            value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_116,))
            value_45 = value_117
        value_118 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_33, value_45, True)
        value_119 = local_t2p_l251_ee109d0e5e_7
        value_120 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_119, True)
        value_121 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_120, True)
        if value_121:
            value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            raise _Return(value_122)
        else:
            pass
        value_123 = local_t2p_l250_56655f14ae_5
        value_124 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_123, "issues", True)
        local_t2p_l260_14554628c3_124 = value_124
        value_126 = local_t2p_l260_14554628c3_124
        value_127 = "push"
        value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_127,))
        value_129 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_126, value_128, True)
        local_t2p_l261_2cf8e99793_129 = value_129
        value_131 = local_t2p_l260_14554628c3_124
        value_132 = local_t2p_l261_2cf8e99793_129
        value_133 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_131, value_132, True)
        local_t2p_l262_1a84a42345_133 = value_133
        value_135 = local_t2p_l262_1a84a42345_133
        value_136 = local_t2p_l260_14554628c3_124
        value_137 = local_t2p_l261_2cf8e99793_129
        value_138 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l263_8a9df07565_138 = value_138
        value_140 = local_t2p_l263_8a9df07565_138
        value_141 = local_t2p_l250_56655f14ae_5
        value_142 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_141, "value", True)
        value_143 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_142, True)
        value_144 = value_143
        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_144,))
        value_146 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_140, "origin", value_145, True)
        value_147 = local_t2p_l263_8a9df07565_138
        value_148 = "not_multiple_of"
        value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_148,))
        value_150 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_147, "code", value_149, True)
        value_151 = local_t2p_l263_8a9df07565_138
        value_152 = local_t2p_l246_0cb76d6b74_1
        value_153 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_152, "value", True)
        value_154 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_151, "divisor", value_153, True)
        value_155 = local_t2p_l263_8a9df07565_138
        value_156 = local_t2p_l250_56655f14ae_5
        value_157 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_156, "value", True)
        value_158 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_155, "input", value_157, True)
        value_159 = local_t2p_l263_8a9df07565_138
        value_160 = local_t2p_l245_2dbae27358_0
        value_161 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_159, "inst", value_160, True)
        value_162 = local_t2p_l263_8a9df07565_138
        value_163 = local_t2p_l246_0cb76d6b74_1
        value_164 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_163, "abort", True)
        value_165 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_164, True)
        value_166 = not (value_165)
        value_167 = value_166
        value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_167,))
        value_169 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_162, "continue", value_168, True)
        value_170 = local_t2p_l263_8a9df07565_138
        value_171 = value_170
        value_172 = _Cell(value_171)
        value_173 = _Vector([value_172], 1)
        local_t2p_l264_f5e4a8caf5_173 = _Cell(value_173)
        value_175 = local_t2p_l264_f5e4a8caf5_173
        value_176 = value_175
        value_177 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_135, value_136, value_137, value_176, True)
        value_178 = value_177
        value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_179)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_46a28455cb = False
def fn____npm_cache_packages_e149b34141797f1bdf_46a28455cb(state, local_t2p_l406_d8306e591d_0, local_t2p_l407_abe4c55afc_1, local_t2p_l408_0278637f05_2, local_t2p_l409_9f61996219_3, local_t2p_l410_988862de5b_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_46a28455cb"
    if not _by_value:
        local_t2p_l409_9f61996219_3 = local_t2p_l409_9f61996219_3._value if not local_t2p_l409_9f61996219_3._state else local_t2p_l409_9f61996219_3.get()
        local_t2p_l410_988862de5b_4 = local_t2p_l410_988862de5b_4._value if not local_t2p_l410_988862de5b_4._state else local_t2p_l410_988862de5b_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_46a28455cb, unit_27fa1200fdb8, unit_34334cf39871, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_cf0af30de88f, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_46a28455cb:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_f as unit_34334cf39871
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_46a28455cb = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "minimum", False, True)
        local_t2p_l411_d1da75cbbd_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "maximum", False, True)
        local_t2p_l412_d6f2a82f83_8 = value_8
        value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_60155db9a6
        value_10 = value_10._value if not value_10._state else value_10.get()
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_10, "$ZodCheck", True)
        local_t2p_l413_db0194291d_11 = value_11
        value_13 = local_t2p_l413_db0194291d_11
        value_14 = "init"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_13, value_15, True)
        local_t2p_l414_2e85eb511f_16 = value_16
        value_18 = local_t2p_l413_db0194291d_11
        value_19 = local_t2p_l414_2e85eb511f_16
        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_18, value_19, True)
        local_t2p_l415_301f0c8f2d_20 = value_20
        value_22 = local_t2p_l415_301f0c8f2d_20
        value_23 = local_t2p_l413_db0194291d_11
        value_24 = local_t2p_l414_2e85eb511f_16
        value_25 = local_t2p_l409_9f61996219_3
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l410_988862de5b_4
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_26, value_28], 2)
        local_t2p_l416_80449e707c_29 = _Cell(value_29)
        value_31 = local_t2p_l416_80449e707c_29
        value_32 = value_31
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_22, value_23, value_24, value_32, True)
        value_34 = value_33
        value_35 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_35 = value_35._value if not value_35._state else value_35.get()
        value_36 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_35, True)
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "BIGINT_FORMAT_RANGES", True)
        value_38 = local_t2p_l410_988862de5b_4
        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_38, "format", True)
        value_40 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_37, value_39, True)
        value_41 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_40, True)
        local_t2p_l417_d86c330bbb_41 = value_41
        value_43 = local_t2p_l411_d1da75cbbd_6
        local_t2p_l418_86f5d81ddc_43 = _Cell(None, False)
        value_45 = None
        try:
            try:
                value_47 = local_t2p_l417_d86c330bbb_41
                value_48 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_47, 0.0, True)
                local_t2p_l418_86f5d81ddc_43._value = value_48
                local_t2p_l418_86f5d81ddc_43._state = 0
            except _Thrown as value_46:
                if value_46.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l419_2e543eb58d_48 = _Cell(value_46.value)
                    value_50 = None
                    try:
                        try:
                            def value_52():
                                nonlocal local_t2p_l409_9f61996219_3, local_t2p_l410_988862de5b_4
                                value_53 = None
                                try:
                                    try:
                                        value_55 = local_t2p_l417_d86c330bbb_41
                                        value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_55, True)
                                    except _Thrown as value_54:
                                        if value_54.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l420_2323411c5e_56 = _Cell(value_54.value)
                                        else:
                                            raise
                                except BaseException as value_54:
                                    value_53 = value_54
                                if not isinstance(value_53, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_53):
                                            pass
                                    except BaseException as value_54:
                                        value_53 = value_54
                                if value_53 is not None:
                                    raise value_53
                            value_52()
                        except _Thrown as value_51:
                            if value_51.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l421_8683cd7679_57 = _Cell(value_51.value)
                            else:
                                raise
                    except BaseException as value_51:
                        value_50 = value_51
                    if not isinstance(value_50, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_50):
                                pass
                        except BaseException as value_51:
                            value_50 = value_51
                    if value_50 is not None:
                        raise value_50
                    value_59 = local_t2p_l419_2e543eb58d_48._value if not local_t2p_l419_2e543eb58d_48._state else local_t2p_l419_2e543eb58d_48.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_59, True)
                else:
                    raise
        except BaseException as value_46:
            value_45 = value_46
        if not isinstance(value_45, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_45):
                    pass
            except BaseException as value_46:
                value_45 = value_46
        if value_45 is not None:
            raise value_45
        value_60 = local_t2p_l418_86f5d81ddc_43._value if not local_t2p_l418_86f5d81ddc_43._state else local_t2p_l418_86f5d81ddc_43.get()
        value_61 = value_60
        value_62 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_43, value_61, True)
        value_63 = local_t2p_l412_d6f2a82f83_8
        local_t2p_l422_e0d8907585_63 = _Cell(None, False)
        value_65 = None
        try:
            try:
                value_67 = local_t2p_l417_d86c330bbb_41
                value_68 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_67, 1.0, True)
                local_t2p_l422_e0d8907585_63._value = value_68
                local_t2p_l422_e0d8907585_63._state = 0
            except _Thrown as value_66:
                if value_66.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l423_fc274b76e1_68 = _Cell(value_66.value)
                    value_70 = None
                    try:
                        try:
                            def value_72():
                                nonlocal local_t2p_l409_9f61996219_3, local_t2p_l410_988862de5b_4
                                value_73 = None
                                try:
                                    try:
                                        value_75 = local_t2p_l417_d86c330bbb_41
                                        value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_75, True)
                                    except _Thrown as value_74:
                                        if value_74.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l424_7b20a309d4_76 = _Cell(value_74.value)
                                        else:
                                            raise
                                except BaseException as value_74:
                                    value_73 = value_74
                                if not isinstance(value_73, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_73):
                                            pass
                                    except BaseException as value_74:
                                        value_73 = value_74
                                if value_73 is not None:
                                    raise value_73
                            value_72()
                        except _Thrown as value_71:
                            if value_71.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l425_ecf64a3b95_77 = _Cell(value_71.value)
                            else:
                                raise
                    except BaseException as value_71:
                        value_70 = value_71
                    if not isinstance(value_70, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_70):
                                pass
                        except BaseException as value_71:
                            value_70 = value_71
                    if value_70 is not None:
                        raise value_70
                    value_79 = local_t2p_l423_fc274b76e1_68._value if not local_t2p_l423_fc274b76e1_68._state else local_t2p_l423_fc274b76e1_68.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_79, True)
                else:
                    raise
        except BaseException as value_66:
            value_65 = value_66
        if not isinstance(value_65, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_65):
                    pass
            except BaseException as value_66:
                value_65 = value_66
        if value_65 is not None:
            raise value_65
        value_80 = local_t2p_l422_e0d8907585_63._value if not local_t2p_l422_e0d8907585_63._state else local_t2p_l422_e0d8907585_63.get()
        value_81 = value_80
        value_82 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_63, value_81, True)
        value_83 = local_t2p_l417_d86c330bbb_41
        value_84 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_83, 2.0, True)
        value_85 = local_t2p_l409_9f61996219_3
        value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_85, "_zod", True)
        local_t2p_l426_7af04a8f4d_86 = value_86
        value_88 = "check"
        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_88,))
        local_t2p_l427_7597dba74e_89 = value_89
        value_91 = local_t2p_l409_9f61996219_3
        value_92 = _Cell(value_91)
        value_93 = local_t2p_l410_988862de5b_4
        value_94 = _Cell(value_93)
        value_95 = local_t2p_l411_d1da75cbbd_6
        value_96 = _Cell(value_95)
        value_97 = local_t2p_l412_d6f2a82f83_8
        value_98 = _Cell(value_97)
        def value_99(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return unit_34334cf39871.fn____npm_cache_packages_e149b34141797f1bdf_bdbc0a17fb(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_100 = capture0._value if not capture0._state else capture0.get()
                value_101 = _storage._copy_e18b50ad06c684(value_100, True)
                value_102 = _Cell(value_101)
                value_103 = capture1._value if not capture1._state else capture1.get()
                value_104 = _storage._copy_e18b50ad06c684(value_103, True)
                value_105 = _Cell(value_104)
                value_106 = capture2._value if not capture2._state else capture2.get()
                value_107 = _Cell(value_106)
                value_108 = capture3._value if not capture3._state else capture3.get()
                value_109 = _Cell(value_108)
                return value_99(value_102, value_105, value_107, value_109)
            return _Function(unit_34334cf39871.fn____npm_cache_packages_e149b34141797f1bdf_bdbc0a17fb, invoke, clone, state._function_code(unit_34334cf39871.fn____npm_cache_packages_e149b34141797f1bdf_bdbc0a17fb), (state, capture0, capture1, capture2, capture3,))
        value_110 = value_99(value_92, value_94, value_96, value_98)
        value_111 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(payload) => {\n        const input = payload.value;\n        if (input < minimum) {\n            payload.issues.push({\n                origin: \"bigint\",\n                input,\n                code: \"too_small\",\n                minimum: minimum,\n                inclusive: true,\n                inst,\n                continue: !def.abort,\n            });\n        }\n        if (input > maximum) {\n            payload.issues.push({\n                origin: \"bigint\",\n                input,\n                code: \"too_big\",\n                maximum,\n                inclusive: true,\n                inst,\n                continue: !def.abort,\n            });\n        }\n    }", False, True, value_110, True)
        local_t2p_l428_bb839307d8_111 = value_111
        value_113 = local_t2p_l426_7af04a8f4d_86
        value_114 = local_t2p_l427_7597dba74e_89
        value_115 = local_t2p_l428_bb839307d8_111
        value_116 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_113, value_114, value_115, True, True)
        value_117 = local_t2p_l428_bb839307d8_111
        value_118 = value_117
        value_119 = value_118
        value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_120)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ac6c080965 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ac6c080965(state, local_t2p_l763_8a8c0ae1d2_0, local_t2p_l764_cc48d4c60a_1, local_t2p_l765_375e29e749_2, local_t2p_l766_b9767ceb6a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ac6c080965"
    if not _by_value:
        local_t2p_l763_8a8c0ae1d2_0 = local_t2p_l763_8a8c0ae1d2_0._value if not local_t2p_l763_8a8c0ae1d2_0._state else local_t2p_l763_8a8c0ae1d2_0.get()
        local_t2p_l764_cc48d4c60a_1 = local_t2p_l764_cc48d4c60a_1._value if not local_t2p_l764_cc48d4c60a_1._state else local_t2p_l764_cc48d4c60a_1.get()
        local_t2p_l766_b9767ceb6a_3 = local_t2p_l766_b9767ceb6a_3._value if not local_t2p_l766_b9767ceb6a_3._state else local_t2p_l766_b9767ceb6a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ac6c080965, unit_782ed6e3d340
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ac6c080965:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_5 as unit_782ed6e3d340
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ac6c080965 = True
    try:
        value_5 = local_t2p_l766_b9767ceb6a_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l763_8a8c0ae1d2_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l764_cc48d4c60a_1
        value_10 = _Cell(value_9)
        value_11 = unit_782ed6e3d340.fn____npm_cache_packages_e149b34141797f1bdf_58a890bdbc(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7b4600e388 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7b4600e388(state, local_t2p_l814_96e50a172b_0, local_t2p_l815_2b5c5f8886_1, local_t2p_l816_7a38bb7514_2, local_t2p_l817_3c945fe32a_3, local_t2p_l818_9c61db4393_4, local_t2p_l819_ac1b72ef0e_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7b4600e388"
    if not _by_value:
        local_t2p_l814_96e50a172b_0 = local_t2p_l814_96e50a172b_0._value if not local_t2p_l814_96e50a172b_0._state else local_t2p_l814_96e50a172b_0.get()
        local_t2p_l815_2b5c5f8886_1 = local_t2p_l815_2b5c5f8886_1._value if not local_t2p_l815_2b5c5f8886_1._state else local_t2p_l815_2b5c5f8886_1.get()
        local_t2p_l816_7a38bb7514_2 = local_t2p_l816_7a38bb7514_2._value if not local_t2p_l816_7a38bb7514_2._state else local_t2p_l816_7a38bb7514_2.get()
        local_t2p_l817_3c945fe32a_3 = local_t2p_l817_3c945fe32a_3._value if not local_t2p_l817_3c945fe32a_3._state else local_t2p_l817_3c945fe32a_3.get()
        local_t2p_l819_ac1b72ef0e_5 = local_t2p_l819_ac1b72ef0e_5._value if not local_t2p_l819_ac1b72ef0e_5._state else local_t2p_l819_ac1b72ef0e_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7b4600e388, unit_51fda80c043a, unit_fe3700ffc78b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7b4600e388:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_9 as unit_fe3700ffc78b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7b4600e388 = True
    try:
        value_7 = local_t2p_l814_96e50a172b_0
        value_8 = local_t2p_l815_2b5c5f8886_1
        value_9 = local_t2p_l819_ac1b72ef0e_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l816_7a38bb7514_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l817_3c945fe32a_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l819_ac1b72ef0e_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_fe3700ffc78b.fn____npm_cache_packages_e149b34141797f1bdf_67d14847ba(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0fc43b1294 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0fc43b1294(state, local_t2p_l979_34bd622c05_0, local_t2p_l980_a8ab78fe8b_1, local_t2p_l981_fdcc19d9fb_2, local_t2p_l982_9f3ce3e41f_3, local_t2p_l983_a39571ced0_4, local_t2p_l984_4cbc439eff_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0fc43b1294"
    if not _by_value:
        local_t2p_l979_34bd622c05_0 = local_t2p_l979_34bd622c05_0._value if not local_t2p_l979_34bd622c05_0._state else local_t2p_l979_34bd622c05_0.get()
        local_t2p_l980_a8ab78fe8b_1 = local_t2p_l980_a8ab78fe8b_1._value if not local_t2p_l980_a8ab78fe8b_1._state else local_t2p_l980_a8ab78fe8b_1.get()
        local_t2p_l981_fdcc19d9fb_2 = local_t2p_l981_fdcc19d9fb_2._value if not local_t2p_l981_fdcc19d9fb_2._state else local_t2p_l981_fdcc19d9fb_2.get()
        local_t2p_l982_9f3ce3e41f_3 = local_t2p_l982_9f3ce3e41f_3._value if not local_t2p_l982_9f3ce3e41f_3._state else local_t2p_l982_9f3ce3e41f_3.get()
        local_t2p_l984_4cbc439eff_5 = local_t2p_l984_4cbc439eff_5._value if not local_t2p_l984_4cbc439eff_5._state else local_t2p_l984_4cbc439eff_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0fc43b1294, unit_51fda80c043a, unit_782ed6e3d340
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0fc43b1294:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_5 as unit_782ed6e3d340
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0fc43b1294 = True
    try:
        value_7 = local_t2p_l979_34bd622c05_0
        value_8 = local_t2p_l980_a8ab78fe8b_1
        value_9 = local_t2p_l984_4cbc439eff_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l981_fdcc19d9fb_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l982_9f3ce3e41f_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l984_4cbc439eff_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_782ed6e3d340.fn____npm_cache_packages_e149b34141797f1bdf_c43b29e8e7(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2f97a4b9b1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2f97a4b9b1(state, local_t2p_l1015_0e45ce844a_0, local_t2p_l1016_c31e294762_1, local_t2p_l1017_9476119c8e_2, local_t2p_l1018_14cb2ba68c_3, local_t2p_l1019_ac9ed1027f_4, local_t2p_l1020_1030a3f7bd_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2f97a4b9b1"
    if not _by_value:
        local_t2p_l1015_0e45ce844a_0 = local_t2p_l1015_0e45ce844a_0._value if not local_t2p_l1015_0e45ce844a_0._state else local_t2p_l1015_0e45ce844a_0.get()
        local_t2p_l1016_c31e294762_1 = local_t2p_l1016_c31e294762_1._value if not local_t2p_l1016_c31e294762_1._state else local_t2p_l1016_c31e294762_1.get()
        local_t2p_l1020_1030a3f7bd_5 = local_t2p_l1020_1030a3f7bd_5._value if not local_t2p_l1020_1030a3f7bd_5._state else local_t2p_l1020_1030a3f7bd_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2f97a4b9b1, unit_19a025ef17d0, unit_73e301235121, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2f97a4b9b1:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_d as unit_19a025ef17d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2f97a4b9b1 = True
    try:
        def value_7():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_19a025ef17d0.fn____npm_cache_packages_e149b34141797f1bdf_b2ed4a8946(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_7()
            return _Function(unit_19a025ef17d0.fn____npm_cache_packages_e149b34141797f1bdf_b2ed4a8946, invoke, clone, state._function_code(unit_19a025ef17d0.fn____npm_cache_packages_e149b34141797f1bdf_b2ed4a8946), (state, ))
        value_8 = value_7()
        value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_checks_js:16546", "handleCheckPropertyResult", 3.0, "function handleCheckPropertyResult(result, payload, property) {\n    if (result.issues.length) {\n        payload.issues.push(...util.prefixIssues(property, result.issues));\n    }\n}", True, True, value_8, True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = local_t2p_l1020_1030a3f7bd_5
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1016_c31e294762_1
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1015_0e45ce844a_0
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "property", True)
        value_17 = _Cell(value_16)
        value_18 = _Vector([value_12, value_14, value_17], 3)
        local_t2p_l1021_4bcb4f8976_18 = _Cell(value_18)
        value_20 = local_t2p_l1021_4bcb4f8976_18
        value_21 = value_20
        value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_21, "handleCheckPropertyResult", True, True)
        return value_22
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dd14691245 = False
def fn____npm_cache_packages_e149b34141797f1bdf_dd14691245(state, local_t2p_l1063_0832bcb60b_0, local_t2p_l1064_86bb99a3f7_1, local_t2p_l1065_b6437e2bdf_2, local_t2p_l1066_a9cef2f0ee_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dd14691245"
    if not _by_value:
        local_t2p_l1063_0832bcb60b_0 = local_t2p_l1063_0832bcb60b_0._value if not local_t2p_l1063_0832bcb60b_0._state else local_t2p_l1063_0832bcb60b_0.get()
        local_t2p_l1064_86bb99a3f7_1 = local_t2p_l1064_86bb99a3f7_1._value if not local_t2p_l1064_86bb99a3f7_1._state else local_t2p_l1064_86bb99a3f7_1.get()
        local_t2p_l1066_a9cef2f0ee_3 = local_t2p_l1066_a9cef2f0ee_3._value if not local_t2p_l1066_a9cef2f0ee_3._state else local_t2p_l1066_a9cef2f0ee_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dd14691245, unit_51fda80c043a, unit_c145ccf070f2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dd14691245:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_b as unit_c145ccf070f2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dd14691245 = True
    try:
        value_5 = local_t2p_l1066_a9cef2f0ee_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1063_0832bcb60b_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1064_86bb99a3f7_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1066_a9cef2f0ee_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1066_a9cef2f0ee_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_c145ccf070f2.fn____npm_cache_packages_e149b34141797f1bdf_0bb9e73834(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0e3259a628 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0e3259a628(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0e3259a628"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0e3259a628, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0e3259a628:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0e3259a628 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "$ZodCheckBigIntFormat", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3a1a67aca3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3a1a67aca3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3a1a67aca3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3a1a67aca3, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3a1a67aca3:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3a1a67aca3 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "$ZodCheckMaxSize", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c4ad079575 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c4ad079575(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c4ad079575"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4ad079575, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4ad079575:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4ad079575 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "$ZodCheckOverwrite", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
