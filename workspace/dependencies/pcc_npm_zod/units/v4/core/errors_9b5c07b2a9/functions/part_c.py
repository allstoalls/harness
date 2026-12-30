# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_e38ddc68c7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e38ddc68c7(state, local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, local_t2p_l16_0ee134e0ea_2, local_t2p_l17_abcbcd630c_3, local_t2p_l18_8601e4b9fd_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e38ddc68c7"
    if not _by_value:
        local_t2p_l14_1e0578a88a_0 = local_t2p_l14_1e0578a88a_0._value if not local_t2p_l14_1e0578a88a_0._state else local_t2p_l14_1e0578a88a_0.get()
        local_t2p_l18_8601e4b9fd_4 = local_t2p_l18_8601e4b9fd_4._value if not local_t2p_l18_8601e4b9fd_4._state else local_t2p_l18_8601e4b9fd_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e38ddc68c7, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e38ddc68c7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e38ddc68c7 = True
    try:
        value_6 = local_t2p_l14_1e0578a88a_0
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "_zod", True)
        local_t2p_l19_4c1a73dcb3_7 = value_7
        value_9 = "message"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        local_t2p_l20_414de710bd_10 = value_10
        value_12 = local_t2p_l18_8601e4b9fd_4
        local_t2p_l21_5df930dc86_12 = value_12
        value_14 = local_t2p_l19_4c1a73dcb3_7
        value_15 = local_t2p_l20_414de710bd_10
        value_16 = local_t2p_l21_5df930dc86_12
        value_17 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_14, value_15, value_16, True, True)
        value_18 = local_t2p_l21_5df930dc86_12
        value_19 = value_18
        value_20 = value_19
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fcd7712006 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fcd7712006(state, local_t2p_l234_99f8724dff_0, local_t2p_l235_26c22d455c_1, local_t2p_l236_fe30b3e5b5_2, local_t2p_l237_c486ecb3d7_3, local_t2p_l238_82cc8a8f4f_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fcd7712006"
    if not _by_value:
        local_t2p_l237_c486ecb3d7_3 = local_t2p_l237_c486ecb3d7_3._value if not local_t2p_l237_c486ecb3d7_3._state else local_t2p_l237_c486ecb3d7_3.get()
        local_t2p_l238_82cc8a8f4f_4 = local_t2p_l238_82cc8a8f4f_4._value if not local_t2p_l238_82cc8a8f4f_4._state else local_t2p_l238_82cc8a8f4f_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fcd7712006, unit_232313f05355, unit_4bfbd134225b, unit_4c9a89de43eb, unit_4d89f1d7a209, unit_51fda80c043a, unit_6748c8aed5c7, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fcd7712006:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_9 as unit_4bfbd134225b
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_4 as unit_4c9a89de43eb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core import errors_9b5c07b2a9 as unit_6748c8aed5c7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fcd7712006 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "proto", False, True)
        local_t2p_l239_4a1fc9c484_6 = value_6
        value_8 = local_t2p_l237_c486ecb3d7_3
        local_t2p_l240_b2de68daa3_8 = value_8
        value_10 = "name"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        local_t2p_l241_ea025e53d8_11 = value_11
        value_13 = "$ZodError"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        local_t2p_l242_b6edf2537f_14 = value_14
        value_16 = local_t2p_l240_b2de68daa3_8
        value_17 = local_t2p_l241_ea025e53d8_11
        value_18 = local_t2p_l242_b6edf2537f_14
        value_19 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_16, value_17, value_18, True, True)
        value_20 = local_t2p_l242_b6edf2537f_14
        value_21 = value_20
        value_22 = value_21
        value_23 = state.global____npm_cache_packages_e149b34141797f1bdf_bc24dadaff
        value_23 = value_23._value if not value_23._state else value_23.get()
        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_23, "_issuesDesc", True)
        local_t2p_l243_ca8ea9adc4_24 = value_24
        value_26 = "value"
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
        local_t2p_l244_a1c0e986e2_27 = value_27
        value_29 = local_t2p_l238_82cc8a8f4f_4
        local_t2p_l245_2dbae27358_29 = value_29
        value_31 = local_t2p_l243_ca8ea9adc4_24
        value_32 = local_t2p_l244_a1c0e986e2_27
        value_33 = local_t2p_l245_2dbae27358_29
        value_34 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_31, value_32, value_33, True, True)
        value_35 = local_t2p_l245_2dbae27358_29
        value_36 = value_35
        value_37 = value_36
        value_38 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l246_0cb76d6b74_38 = value_38
        value_40 = local_t2p_l246_0cb76d6b74_38
        value_41 = "defineProperty"
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
        value_43 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_40, value_42, True)
        local_t2p_l247_8ba40fafca_43 = value_43
        value_45 = local_t2p_l246_0cb76d6b74_38
        value_46 = local_t2p_l247_8ba40fafca_43
        value_47 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_45, value_46, True)
        local_t2p_l248_babe08786a_47 = value_47
        value_49 = local_t2p_l248_babe08786a_47
        value_50 = local_t2p_l246_0cb76d6b74_38
        value_51 = local_t2p_l247_8ba40fafca_43
        value_52 = local_t2p_l237_c486ecb3d7_3
        value_53 = _Cell(value_52)
        value_54 = "issues"
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
        value_56 = _Cell(value_55)
        value_57 = state.global____npm_cache_packages_e149b34141797f1bdf_bc24dadaff
        value_57 = value_57._value if not value_57._state else value_57.get()
        value_58 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_57, "_issuesDesc", True)
        value_59 = _Cell(value_58)
        value_60 = _Vector([value_53, value_56, value_59], 3)
        local_t2p_l249_fdaedc4341_60 = _Cell(value_60)
        value_62 = local_t2p_l249_fdaedc4341_60
        value_63 = value_62
        value_64 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_49, value_50, value_51, value_63, True)
        value_65 = value_64
        value_66 = state.global____npm_cache_packages_e149b34141797f1bdf_bc24dadaff
        value_66 = value_66._value if not value_66._state else value_66.get()
        value_67 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_66, "_issuesDesc", True)
        local_t2p_l250_56655f14ae_67 = value_67
        value_69 = "value"
        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
        local_t2p_l251_ee109d0e5e_70 = value_70
        value_72 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        local_t2p_l252_8ef0626be3_72 = value_72
        value_74 = local_t2p_l250_56655f14ae_67
        value_75 = local_t2p_l251_ee109d0e5e_70
        value_76 = local_t2p_l252_8ef0626be3_72
        value_77 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_74, value_75, value_76, True, True)
        value_78 = local_t2p_l252_8ef0626be3_72
        value_79 = value_78
        value_80 = value_79
        value_81 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l253_976a7ba71d_81 = value_81
        value_83 = local_t2p_l253_976a7ba71d_81
        value_84 = "defineProperty"
        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
        value_86 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_83, value_85, True)
        local_t2p_l254_9eb1c5a67d_86 = value_86
        value_88 = local_t2p_l253_976a7ba71d_81
        value_89 = local_t2p_l254_9eb1c5a67d_86
        value_90 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_88, value_89, True)
        local_t2p_l255_f3b5395029_90 = value_90
        value_92 = local_t2p_l255_f3b5395029_90
        value_93 = local_t2p_l253_976a7ba71d_81
        value_94 = local_t2p_l254_9eb1c5a67d_86
        value_95 = local_t2p_l237_c486ecb3d7_3
        value_96 = _Cell(value_95)
        value_97 = "message"
        value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_97,))
        value_99 = _Cell(value_98)
        value_100 = state.global____npm_cache_packages_e149b34141797f1bdf_dcae06f633
        value_100 = value_100._value if not value_100._state else value_100.get()
        value_101 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_100, "_messageDesc", True)
        value_102 = _Cell(value_101)
        value_103 = _Vector([value_96, value_99, value_102], 3)
        local_t2p_l256_f6bd75e590_103 = _Cell(value_103)
        value_105 = local_t2p_l256_f6bd75e590_103
        value_106 = value_105
        value_107 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_92, value_93, value_94, value_106, True)
        value_108 = value_107
        value_109 = local_t2p_l239_4a1fc9c484_6
        value_110 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l257_5f50f1db47_110 = value_110
        value_112 = local_t2p_l257_5f50f1db47_110
        value_113 = "getPrototypeOf"
        value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_113,))
        value_115 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_112, value_114, True)
        local_t2p_l258_e93f55970c_115 = value_115
        value_117 = local_t2p_l257_5f50f1db47_110
        value_118 = local_t2p_l258_e93f55970c_115
        value_119 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_117, value_118, True)
        local_t2p_l259_a965fa378c_119 = value_119
        value_121 = local_t2p_l259_a965fa378c_119
        value_122 = local_t2p_l257_5f50f1db47_110
        value_123 = local_t2p_l258_e93f55970c_115
        value_124 = local_t2p_l237_c486ecb3d7_3
        value_125 = _Cell(value_124)
        value_126 = _Vector([value_125], 1)
        local_t2p_l260_14554628c3_126 = _Cell(value_126)
        value_128 = local_t2p_l260_14554628c3_126
        value_129 = value_128
        value_130 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_121, value_122, value_123, value_129, True)
        value_131 = value_130
        value_132 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_109, value_131, True)
        value_133 = state.global____npm_cache_packages_e149b34141797f1bdf_689203b24d
        value_133 = value_133._value if not value_133._state else value_133.get()
        value_134 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_133, "_installedToString", True)
        local_t2p_l261_2cf8e99793_134 = value_134
        value_136 = local_t2p_l261_2cf8e99793_134
        value_137 = "has"
        value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_137,))
        value_139 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_136, value_138, True)
        local_t2p_l262_1a84a42345_139 = value_139
        value_141 = local_t2p_l261_2cf8e99793_134
        value_142 = local_t2p_l262_1a84a42345_139
        value_143 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_141, value_142, True)
        local_t2p_l263_8a9df07565_143 = value_143
        value_145 = local_t2p_l263_8a9df07565_143
        value_146 = local_t2p_l261_2cf8e99793_134
        value_147 = local_t2p_l262_1a84a42345_139
        value_148 = local_t2p_l239_4a1fc9c484_6
        value_149 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_148, True)
        value_150 = _Cell(value_149)
        value_151 = _Vector([value_150], 1)
        local_t2p_l264_f5e4a8caf5_151 = _Cell(value_151)
        value_153 = local_t2p_l264_f5e4a8caf5_151
        value_154 = value_153
        value_155 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_145, value_146, value_147, value_154, True)
        value_156 = value_155
        value_157 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_156, True)
        value_158 = not (value_157)
        value_159 = value_158
        value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_159,))
        value_161 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_160, True)
        if value_161:
            value_162 = state.global____npm_cache_packages_e149b34141797f1bdf_689203b24d
            value_162 = value_162._value if not value_162._state else value_162.get()
            value_163 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_162, "_installedToString", True)
            local_t2p_l265_b22032509d_163 = value_163
            value_165 = local_t2p_l265_b22032509d_163
            value_166 = "add"
            value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_166,))
            value_168 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_165, value_167, True)
            local_t2p_l266_fee92970db_168 = value_168
            value_170 = local_t2p_l265_b22032509d_163
            value_171 = local_t2p_l266_fee92970db_168
            value_172 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_170, value_171, True)
            local_t2p_l267_652bd99482_172 = value_172
            value_174 = local_t2p_l267_652bd99482_172
            value_175 = local_t2p_l265_b22032509d_163
            value_176 = local_t2p_l266_fee92970db_168
            value_177 = local_t2p_l239_4a1fc9c484_6
            value_178 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_177, True)
            value_179 = _Cell(value_178)
            value_180 = _Vector([value_179], 1)
            local_t2p_l268_7121389634_180 = _Cell(value_180)
            value_182 = local_t2p_l268_7121389634_180
            value_183 = value_182
            value_184 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_174, value_175, value_176, value_183, True)
            value_185 = value_184
            value_186 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
            local_t2p_l269_2fffba3d24_186 = value_186
            value_188 = local_t2p_l269_2fffba3d24_186
            value_189 = "defineProperty"
            value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_189,))
            value_191 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_188, value_190, True)
            local_t2p_l270_e75ef8568a_191 = value_191
            value_193 = local_t2p_l269_2fffba3d24_186
            value_194 = local_t2p_l270_e75ef8568a_191
            value_195 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_193, value_194, True)
            local_t2p_l271_bf8de92c10_195 = value_195
            value_197 = local_t2p_l271_bf8de92c10_195
            value_198 = local_t2p_l269_2fffba3d24_186
            value_199 = local_t2p_l270_e75ef8568a_191
            value_200 = local_t2p_l239_4a1fc9c484_6
            value_201 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_200, True)
            value_202 = _Cell(value_201)
            value_203 = "toString"
            value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_203,))
            value_205 = _Cell(value_204)
            value_206 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l272_de3e04135b_206 = value_206
            value_208 = local_t2p_l272_de3e04135b_206
            value_209 = True
            value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_209,))
            value_211 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_208, "configurable", value_210, True)
            value_212 = local_t2p_l272_de3e04135b_206
            value_213 = False
            value_214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_213,))
            value_215 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_212, "enumerable", value_214, True)
            value_216 = local_t2p_l272_de3e04135b_206
            def value_217():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_4bfbd134225b.fn____npm_cache_packages_e149b34141797f1bdf_974076d845(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_217()
                return _Function(unit_4bfbd134225b.fn____npm_cache_packages_e149b34141797f1bdf_974076d845, invoke, clone, state._function_code(unit_4bfbd134225b.fn____npm_cache_packages_e149b34141797f1bdf_974076d845), (state, ))
            value_218 = value_217()
            value_219 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "get", 0.0, "get() {\n                const value = () => this.message;\n                Object.defineProperty(this, \"toString\", { value, configurable: true, writable: true });\n                return value;\n            }", False, True, value_218, True)
            value_220 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_216, "get", value_219, True)
            value_221 = local_t2p_l272_de3e04135b_206
            def value_222():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_4c9a89de43eb.fn____npm_cache_packages_e149b34141797f1bdf_59aa1ea316(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_222()
                return _Function(unit_4c9a89de43eb.fn____npm_cache_packages_e149b34141797f1bdf_59aa1ea316, invoke, clone, state._function_code(unit_4c9a89de43eb.fn____npm_cache_packages_e149b34141797f1bdf_59aa1ea316), (state, ))
            value_223 = value_222()
            value_224 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "set", 1.0, "set(value) {\n                Object.defineProperty(this, \"toString\", { value, configurable: true, writable: true });\n            }", False, True, value_223, True)
            value_225 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_221, "set", value_224, True)
            value_226 = local_t2p_l272_de3e04135b_206
            value_227 = value_226
            value_228 = _Cell(value_227)
            value_229 = _Vector([value_202, value_205, value_228], 3)
            local_t2p_l273_599ca134c8_229 = _Cell(value_229)
            value_231 = local_t2p_l273_599ca134c8_229
            value_232 = value_231
            value_233 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_197, value_198, value_199, value_232, True)
            value_234 = value_233
        else:
            pass
        value_235 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_235
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3f78ec3af9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3f78ec3af9(state, local_t2p_l294_45012bf809_0, local_t2p_l295_2000fa4f39_1, local_t2p_l296_e9b6d1fa5b_2, local_t2p_l297_2848b409cc_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3f78ec3af9"
    if not _by_value:
        local_t2p_l294_45012bf809_0 = local_t2p_l294_45012bf809_0._value if not local_t2p_l294_45012bf809_0._state else local_t2p_l294_45012bf809_0.get()
        local_t2p_l295_2000fa4f39_1 = local_t2p_l295_2000fa4f39_1._value if not local_t2p_l295_2000fa4f39_1._state else local_t2p_l295_2000fa4f39_1.get()
        local_t2p_l297_2848b409cc_3 = local_t2p_l297_2848b409cc_3._value if not local_t2p_l297_2848b409cc_3._state else local_t2p_l297_2848b409cc_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3f78ec3af9, unit_0caf6594dcc0
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3f78ec3af9:
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_b as unit_0caf6594dcc0
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3f78ec3af9 = True
    try:
        value_5 = local_t2p_l297_2848b409cc_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l294_45012bf809_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l295_2000fa4f39_1
        value_10 = _Cell(value_9)
        value_11 = unit_0caf6594dcc0.fn____npm_cache_packages_e149b34141797f1bdf_ce0bc7187f(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d33c23ac21 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d33c23ac21(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d33c23ac21"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d33c23ac21, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d33c23ac21:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d33c23ac21 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "$ZodError", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
