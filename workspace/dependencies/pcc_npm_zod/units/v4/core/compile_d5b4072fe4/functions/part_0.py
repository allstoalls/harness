# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_23f99d97f4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_23f99d97f4(state, local_t2p_l505_c54c4e8bce_0, local_t2p_l506_edb8dfdf9f_1, local_t2p_l507_974132fc1e_2, local_t2p_l508_c00033ee7a_3, local_t2p_l509_30ff9f5cf5_4, local_t2p_l510_f728cb540b_5, local_t2p_l511_fda375da5f_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_23f99d97f4"
    if not _by_value:
        local_t2p_l508_c00033ee7a_3 = local_t2p_l508_c00033ee7a_3._value if not local_t2p_l508_c00033ee7a_3._state else local_t2p_l508_c00033ee7a_3.get()
        local_t2p_l509_30ff9f5cf5_4 = local_t2p_l509_30ff9f5cf5_4._value if not local_t2p_l509_30ff9f5cf5_4._state else local_t2p_l509_30ff9f5cf5_4.get()
        local_t2p_l510_f728cb540b_5 = local_t2p_l510_f728cb540b_5._value if not local_t2p_l510_f728cb540b_5._state else local_t2p_l510_f728cb540b_5.get()
        local_t2p_l511_fda375da5f_6 = local_t2p_l511_fda375da5f_6._value if not local_t2p_l511_fda375da5f_6._state else local_t2p_l511_fda375da5f_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_23f99d97f4, unit_27fa1200fdb8, unit_2fd2b32da27f, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b33c606c9e38, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_d8c8de904049, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_23f99d97f4:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_7 as unit_d8c8de904049
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_23f99d97f4 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "shape", False, True)
        local_t2p_l512_06d1e42187_8 = value_8
        value_10 = local_t2p_l510_f728cb540b_5
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "when", True)
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_11, True)
        if value_12:
            value_13 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb
            value_13 = value_13._value if not value_13._state else value_13.get()
            value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_13, "ZodCompileUnsupportedError", True)
            value_15 = "check with a custom \"when\" condition"
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
            value_17 = _Cell(value_16)
            value_18 = _Vector([value_17], 1)
            local_t2p_l513_e75f8ec5d5_18 = _Cell(value_18)
            value_20 = local_t2p_l513_e75f8ec5d5_18
            value_21 = value_20
            value_22 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_14, value_21, True)
            raise _Thrown("_exception_e18b50ad06c684", value_22, True)
        else:
            pass
        value_23 = local_t2p_l508_c00033ee7a_3
        local_t2p_l514_a1b60fd3d9_23 = value_23
        value_25 = local_t2p_l514_a1b60fd3d9_23
        value_26 = "write"
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
        value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_25, value_27, True)
        local_t2p_l515_5a7553e71f_28 = value_28
        value_30 = local_t2p_l514_a1b60fd3d9_23
        value_31 = local_t2p_l515_5a7553e71f_28
        value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_30, value_31, True)
        local_t2p_l516_ae30b01bc5_32 = value_32
        value_34 = local_t2p_l516_ae30b01bc5_32
        value_35 = local_t2p_l514_a1b60fd3d9_23
        value_36 = local_t2p_l515_5a7553e71f_28
        value_37 = "if ("
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
        value_39 = local_t2p_l511_fda375da5f_6
        value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_39, True)
        value_41 = " == null) return INVALID;"
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
        value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_40, value_42, True)
        value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_38, value_43, True)
        value_45 = _Cell(value_44)
        value_46 = _Vector([value_45], 1)
        local_t2p_l517_0d317d136f_46 = _Cell(value_46)
        value_48 = local_t2p_l517_0d317d136f_46
        value_49 = value_48
        value_50 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_34, value_35, value_36, value_49, True)
        value_51 = value_50
        value_52 = local_t2p_l512_06d1e42187_8
        value_53 = local_t2p_l510_f728cb540b_5
        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_53, "shape", True)
        value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_52, value_54, True)
        value_56 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l518_0660c091ee_56 = value_56
        value_58 = local_t2p_l518_0660c091ee_56
        value_59 = "ownKeys"
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
        value_61 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_58, value_60, True)
        local_t2p_l519_8cffd8b1b1_61 = value_61
        value_63 = local_t2p_l518_0660c091ee_56
        value_64 = local_t2p_l519_8cffd8b1b1_61
        value_65 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_63, value_64, True)
        local_t2p_l520_24a0ed1c81_65 = value_65
        value_67 = local_t2p_l520_24a0ed1c81_65
        value_68 = local_t2p_l518_0660c091ee_56
        value_69 = local_t2p_l519_8cffd8b1b1_61
        value_70 = local_t2p_l512_06d1e42187_8
        value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_70, True)
        value_72 = _Cell(value_71)
        value_73 = _Vector([value_72], 1)
        local_t2p_l521_fb7dbd9e24_73 = _Cell(value_73)
        value_75 = local_t2p_l521_fb7dbd9e24_73
        value_76 = value_75
        value_77 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_67, value_68, value_69, value_76, True)
        value_78 = value_77
        value_79 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_78, True)
        local_t2p_l522_60f1e343f3_79 = value_79
        value_81 = local_t2p_l522_60f1e343f3_79
        value_82 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_81, 0.0, True)
        local_t2p_l523_dc52ff6926_82 = value_82
        value_84 = None
        try:
            try:
                while True:
                    value_86 = local_t2p_l523_dc52ff6926_82
                    value_87 = value_86 >= 0.0
                    value_88 = value_87
                    if not value_88:
                        break
                    try:
                        def value_89():
                            nonlocal local_t2p_l508_c00033ee7a_3, local_t2p_l509_30ff9f5cf5_4, local_t2p_l510_f728cb540b_5, local_t2p_l511_fda375da5f_6, local_t2p_l523_dc52ff6926_82
                            value_90 = local_t2p_l522_60f1e343f3_79
                            value_91 = local_t2p_l523_dc52ff6926_82
                            value_92 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_90, value_91, True)
                            local_t2p_l524_fe15ee999e_92 = value_92
                            value_94 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "keyExpr", False, True)
                            local_t2p_l525_a3d70e171d_94 = value_94
                            value_96 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "inputVar", False, True)
                            local_t2p_l526_573d1a5220_96 = value_96
                            value_98 = local_t2p_l525_a3d70e171d_94
                            value_99 = local_t2p_l524_fe15ee999e_92
                            value_100 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_99, True)
                            value_101 = value_100
                            value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_101,))
                            value_103 = "symbol"
                            value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_103,))
                            value_105 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_102, value_104, True)
                            value_106 = value_105
                            value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_106,))
                            value_108 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_107, True)
                            if value_108:
                                def value_110():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_110()
                                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
                                value_111 = value_110()
                                value_112 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185", "addConstant", 2.0, "function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}", True, True, value_111, True)
                                value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_114 = local_t2p_l509_30ff9f5cf5_4
                                value_115 = _Cell(value_114)
                                value_116 = local_t2p_l524_fe15ee999e_92
                                value_117 = _Cell(value_116)
                                value_118 = _Vector([value_115, value_117], 2)
                                local_t2p_l527_e0c5459c24_118 = _Cell(value_118)
                                value_120 = local_t2p_l527_e0c5459c24_118
                                value_121 = value_120
                                value_122 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_112, value_113, value_121, "addConstant", True, True)
                                value_109 = value_122
                            else:
                                value_123 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
                                value_123 = value_123._value if not value_123._state else value_123.get()
                                value_124 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_123, True)
                                local_t2p_l528_c499f3437c_124 = value_124
                                value_126 = local_t2p_l528_c499f3437c_124
                                value_127 = "esc"
                                value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_127,))
                                value_129 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_126, value_128, True)
                                local_t2p_l529_e1ecbfe862_129 = value_129
                                value_131 = local_t2p_l528_c499f3437c_124
                                value_132 = local_t2p_l529_e1ecbfe862_129
                                value_133 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_131, value_132, True)
                                local_t2p_l530_ba9203539e_133 = value_133
                                value_135 = local_t2p_l530_ba9203539e_133
                                value_136 = local_t2p_l528_c499f3437c_124
                                value_137 = local_t2p_l529_e1ecbfe862_129
                                value_138 = local_t2p_l524_fe15ee999e_92
                                value_139 = _Cell(value_138)
                                value_140 = _Vector([value_139], 1)
                                local_t2p_l531_fc838e851f_140 = _Cell(value_140)
                                value_142 = local_t2p_l531_fc838e851f_140
                                value_143 = value_142
                                value_144 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_135, value_136, value_137, value_143, True)
                                value_145 = value_144
                                value_109 = value_145
                            value_146 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_98, value_109, True)
                            value_147 = local_t2p_l526_573d1a5220_96
                            def value_148():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_148()
                                return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                            value_149 = value_148()
                            value_150 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852", "newVar", 1.0, "function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}", True, True, value_149, True)
                            value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            value_152 = local_t2p_l509_30ff9f5cf5_4
                            value_153 = _Cell(value_152)
                            value_154 = _Vector([value_153], 1)
                            local_t2p_l532_691e756ac2_154 = _Cell(value_154)
                            value_156 = local_t2p_l532_691e756ac2_154
                            value_157 = value_156
                            value_158 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_150, value_151, value_157, "newVar", True, True)
                            value_159 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_147, value_158, True)
                            value_160 = local_t2p_l508_c00033ee7a_3
                            local_t2p_l533_ecda6dd5e5_160 = value_160
                            value_162 = local_t2p_l533_ecda6dd5e5_160
                            value_163 = "write"
                            value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_163,))
                            value_165 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_162, value_164, True)
                            local_t2p_l534_4bfc2a95c8_165 = value_165
                            value_167 = local_t2p_l533_ecda6dd5e5_160
                            value_168 = local_t2p_l534_4bfc2a95c8_165
                            value_169 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_167, value_168, True)
                            local_t2p_l535_ce7ac7303c_169 = value_169
                            value_171 = local_t2p_l535_ce7ac7303c_169
                            value_172 = local_t2p_l533_ecda6dd5e5_160
                            value_173 = local_t2p_l534_4bfc2a95c8_165
                            value_174 = "const "
                            value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_174,))
                            value_176 = local_t2p_l526_573d1a5220_96
                            value_177 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_176, True)
                            value_178 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_177, True)
                            value_179 = " = "
                            value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_179,))
                            value_181 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_178, value_180, True)
                            value_182 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_175, value_181, True)
                            value_183 = local_t2p_l511_fda375da5f_6
                            value_184 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_183, True)
                            value_185 = "["
                            value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_185,))
                            value_187 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_184, value_186, True)
                            value_188 = local_t2p_l525_a3d70e171d_94
                            value_189 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_188, True)
                            value_190 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_189, True)
                            value_191 = "];"
                            value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_191,))
                            value_193 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_190, value_192, True)
                            value_194 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_187, value_193, True)
                            value_195 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_182, value_194, True)
                            value_196 = _Cell(value_195)
                            value_197 = _Vector([value_196], 1)
                            local_t2p_l536_9efe786c56_197 = _Cell(value_197)
                            value_199 = local_t2p_l536_9efe786c56_197
                            value_200 = value_199
                            value_201 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_171, value_172, value_173, value_200, True)
                            value_202 = value_201
                            def value_203():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_203()
                                return _Function(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396, invoke, clone, state._function_code(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396), (state, ))
                            value_204 = value_203()
                            value_205 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:11456", "compileChild", 4.0, "function compileChild(doc, ctx, schema, accessor, needsValue = true) {\n    const contentLen = doc.content.length;\n    const constantCount = ctx.constants.size;\n    const constantCounter = ctx.constantCounter;\n    const varCounter = ctx.varCounter;\n    try {\n        return generateCheck(doc, ctx, schema, accessor, needsValue);\n    }\n    catch (err) {\n        if (!(err instanceof ZodCompileUnsupportedError) || !err.islandable)\n            throw err;\n        doc.content.length = contentLen;\n        if (ctx.constants.size > constantCount) {\n            const trailing = Array.from(ctx.constants.keys()).slice(constantCount);\n            for (const k of trailing)\n                ctx.constants.delete(k);\n        }\n        ctx.constantCounter = constantCounter;\n        ctx.varCounter = varCounter;\n        return emitRuntimeIsland(doc, ctx, schema, accessor);\n    }\n}", True, True, value_204, True)
                            value_206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            value_207 = local_t2p_l508_c00033ee7a_3
                            value_208 = _Cell(value_207)
                            value_209 = local_t2p_l509_30ff9f5cf5_4
                            value_210 = _Cell(value_209)
                            value_211 = local_t2p_l512_06d1e42187_8
                            value_212 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_211, True)
                            value_213 = local_t2p_l524_fe15ee999e_92
                            value_214 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_212, value_213, True)
                            value_215 = _Cell(value_214)
                            value_216 = local_t2p_l526_573d1a5220_96
                            value_217 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_216, True)
                            value_218 = _Cell(value_217)
                            value_219 = False
                            value_220 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_219,))
                            value_221 = _Cell(value_220)
                            value_222 = _Vector([value_208, value_210, value_215, value_218, value_221], 5)
                            local_t2p_l537_b6bbef3564_222 = _Cell(value_222)
                            value_224 = local_t2p_l537_b6bbef3564_222
                            value_225 = value_224
                            value_226 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_205, value_206, value_225, "compileChild", True, True)
                        value_89()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_227():
                            nonlocal local_t2p_l508_c00033ee7a_3, local_t2p_l509_30ff9f5cf5_4, local_t2p_l510_f728cb540b_5, local_t2p_l511_fda375da5f_6, local_t2p_l523_dc52ff6926_82
                            value_228 = local_t2p_l522_60f1e343f3_79
                            value_229 = local_t2p_l523_dc52ff6926_82
                            value_230 = value_229 + 1.0
                            value_231 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_228, value_230, True)
                            local_t2p_l523_dc52ff6926_82 = value_231
                        value_227()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_85:
                if value_85.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l538_5b7157ca52_231 = _Cell(value_85.value)
                    value_233 = None
                    try:
                        try:
                            def value_235():
                                nonlocal local_t2p_l508_c00033ee7a_3, local_t2p_l509_30ff9f5cf5_4, local_t2p_l510_f728cb540b_5, local_t2p_l511_fda375da5f_6, local_t2p_l523_dc52ff6926_82
                                value_236 = local_t2p_l522_60f1e343f3_79
                                value_237 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_236, True)
                            value_235()
                        except _Thrown as value_234:
                            if value_234.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l539_8d81df9e6d_237 = _Cell(value_234.value)
                            else:
                                raise
                    except BaseException as value_234:
                        value_233 = value_234
                    if not isinstance(value_233, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_233):
                                pass
                        except BaseException as value_234:
                            value_233 = value_234
                    if value_233 is not None:
                        raise value_233
                    value_239 = local_t2p_l538_5b7157ca52_231._value if not local_t2p_l538_5b7157ca52_231._state else local_t2p_l538_5b7157ca52_231.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_239, True)
                else:
                    raise
        except BaseException as value_85:
            value_84 = value_85
        if not isinstance(value_84, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_84):
                    value_240 = local_t2p_l522_60f1e343f3_79
                    value_241 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_240, True)
            except BaseException as value_85:
                value_84 = value_85
        if value_84 is not None:
            raise value_84
        value_242 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_242)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8a8341325c = False
def fn____npm_cache_packages_e149b34141797f1bdf_8a8341325c(state, local_t2p_l2192_5d1ef80db9_0, local_t2p_l2193_ac1846a32d_1, local_t2p_l2194_af407fae4f_2, local_t2p_l2195_c3c4fc91dd_3, local_t2p_l2196_3c6419624f_4, local_t2p_l2197_874d0bf6f4_5, local_t2p_l2198_0cc618c779_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8a8341325c"
    if not _by_value:
        local_t2p_l2195_c3c4fc91dd_3 = local_t2p_l2195_c3c4fc91dd_3._value if not local_t2p_l2195_c3c4fc91dd_3._state else local_t2p_l2195_c3c4fc91dd_3.get()
        local_t2p_l2196_3c6419624f_4 = local_t2p_l2196_3c6419624f_4._value if not local_t2p_l2196_3c6419624f_4._state else local_t2p_l2196_3c6419624f_4.get()
        local_t2p_l2197_874d0bf6f4_5 = local_t2p_l2197_874d0bf6f4_5._value if not local_t2p_l2197_874d0bf6f4_5._state else local_t2p_l2197_874d0bf6f4_5.get()
        local_t2p_l2198_0cc618c779_6 = local_t2p_l2198_0cc618c779_6._value if not local_t2p_l2198_0cc618c779_6._state else local_t2p_l2198_0cc618c779_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a8341325c, unit_2fd2b32da27f, unit_3096248fcb8f, unit_51fda80c043a, unit_67ea2f6cc884, unit_73e301235121, unit_7b3fe7ddb961, unit_8fa2f7a08b7e, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b0a1f694f5e0, unit_b33c606c9e38, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a8341325c:
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_5 as unit_3096248fcb8f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_9 as unit_8fa2f7a08b7e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_1 as unit_b0a1f694f5e0
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a8341325c = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "def", False, True)
        local_t2p_l2199_cf8cf7ed6a_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "inputOutput", False, True)
        local_t2p_l2200_6ccf5f0f22_10 = value_10
        value_12 = local_t2p_l2199_cf8cf7ed6a_8
        value_13 = local_t2p_l2197_874d0bf6f4_5
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "_zod", True)
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "def", True)
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_15, True)
        value_17 = local_t2p_l2200_6ccf5f0f22_10
        def value_18():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_18()
            return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d), (state, ))
        value_19 = value_18()
        value_20 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:34243", "generateCheck", 4.0, "function generateCheck(doc, ctx, schema, accessor, needsValue = true) {\n    const def = schema._zod.def;\n    const type = def.type;\n    // A coercing schema would compile to the bare type test and reject what it should convert; inside a union that reads as a rejected branch, so refuse at codegen.\n    if (def.coerce) {\n        throw new ZodCompileUnsupportedError(`coercion (z.coerce.${type}())`);\n    }\n    // A node builds its output when its caller reads one, or when it carries checks of its own, since a check reads what was built. One polarity for the whole walk: this is what the node does, and it is what its children are told they need.\n    const buildsValue = needsValue || !!def.checks?.length;\n    let typeAccessor;\n    switch (type) {\n        case \"string\":\n            typeAccessor = generateStringCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"number\":\n            typeAccessor = generateNumberCheck(doc, schema, accessor);\n            break;\n        case \"boolean\":\n            typeAccessor = generateBooleanCheck(doc, accessor);\n            break;\n        case \"bigint\":\n            typeAccessor = generateBigIntCheck(doc, schema, accessor);\n            break;\n        case \"symbol\":\n            typeAccessor = generateSymbolCheck(doc, accessor);\n            break;\n        case \"undefined\":\n            typeAccessor = generateUndefinedCheck(doc, accessor);\n            break;\n        case \"null\":\n            typeAccessor = generateNullCheck(doc, accessor);\n            break;\n        case \"any\":\n        case \"unknown\":\n            // No check needed - pass through\n            typeAccessor = accessor;\n            break;\n        case \"never\":\n            doc.write(\"return INVALID;\");\n            typeAccessor = accessor;\n            break;\n        case \"void\":\n            typeAccessor = generateVoidCheck(doc, accessor);\n            break;\n        case \"nan\":\n            typeAccessor = generateNaNCheck(doc, accessor);\n            break;\n        case \"date\":\n            typeAccessor = generateDateCheck(doc, accessor);\n            break;\n        case \"object\":\n            typeAccessor = generateObjectCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"optional\":\n            typeAccessor = generateOptionalCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"nullable\":\n            typeAccessor = generateNullableCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"array\":\n            typeAccessor = generateArrayCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"literal\":\n            typeAccessor = generateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"enum\":\n            typeAccessor = generateEnumCheck(doc, ctx, schema, accessor);\n            break;\n        case \"readonly\": {\n            const innerOut = generateWrapperCheck(doc, ctx, schema, accessor);\n            // Runtime freezes the parsed value (schemas.ts handleReadonlyResult).\n            const frozenVar = newVar(ctx);\n            doc.write(`const ${frozenVar} = Object.freeze(${innerOut});`);\n            typeAccessor = frozenVar;\n            break;\n        }\n        case \"success\":\n            // Runtime output is `issues.length === 0`. The fast path only reaches\n            // here when the inner check passed (failure returns INVALID and the\n            // runtime fallback reproduces the inner issues), so the output is\n            // always `true`.\n            generateWrapperCheck(doc, ctx, schema, accessor);\n            typeAccessor = \"true\";\n            break;\n        case \"default\":\n        case \"prefault\":\n            typeAccessor = generateDefaultCheck(doc, ctx, schema, accessor);\n            break;\n        case \"nonoptional\":\n            typeAccessor = generateNonOptionalCheck(doc, ctx, schema, accessor);\n            break;\n        case \"tuple\":\n            typeAccessor = generateTupleCheck(doc, ctx, schema, accessor);\n            break;\n        case \"union\":\n            typeAccessor = generateUnionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"intersection\":\n            typeAccessor = generateIntersectionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"record\":\n            typeAccessor = generateRecordCheck(doc, ctx, schema, accessor);\n            break;\n        case \"map\":\n            typeAccessor = generateMapCheck(doc, ctx, schema, accessor);\n            break;\n        case \"set\":\n            typeAccessor = generateSetCheck(doc, ctx, schema, accessor);\n            break;\n        case \"file\":\n            typeAccessor = generateFileCheck(doc, accessor);\n            break;\n        case \"template_literal\":\n            typeAccessor = generateTemplateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"lazy\":\n            typeAccessor = generateLazyCheck(doc, ctx, schema, accessor);\n            break;\n        case \"pipe\":\n            typeAccessor = generatePipeCheck(doc, ctx, schema, accessor);\n            break;\n        case \"custom\":\n            typeAccessor = generateCustomCheck(doc, ctx, schema, accessor);\n            break;\n        case \"transform\":\n            typeAccessor = generateTransformCheck(doc, ctx, schema, accessor);\n            break;\n        case \"catch\":\n            typeAccessor = generateCatchCheck(doc, ctx, schema, accessor);\n            break;\n        default: {\n            void type;\n            throw new ZodCompileUnsupportedError(`schema type ${type}`);\n        }\n    }\n    // a node that built nothing has no checks to run: not building requires an empty check list\n    if (typeAccessor === null)\n        return null;\n    // Generate checks after the type-specific validation (may transform value)\n    return generateChecks(doc, ctx, schema, typeAccessor);\n}", True, True, value_19, True)
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_22 = local_t2p_l2195_c3c4fc91dd_3
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l2196_3c6419624f_4
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l2199_cf8cf7ed6a_8
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_26, True)
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, "in", True)
        value_29 = _Cell(value_28)
        value_30 = local_t2p_l2198_0cc618c779_6
        value_31 = _Cell(value_30)
        value_32 = _Vector([value_23, value_25, value_29, value_31], 4)
        local_t2p_l2201_f1a41e2beb_32 = _Cell(value_32)
        value_34 = local_t2p_l2201_f1a41e2beb_32
        value_35 = value_34
        value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_20, value_21, value_35, "generateCheck", True, True)
        value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_17, value_36, True)
        value_38 = local_t2p_l2199_cf8cf7ed6a_8
        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38, True)
        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, "transform", True)
        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_40, True)
        if value_41:
            value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "transformFn", False, True)
            local_t2p_l2202_b1dbdc3107_42 = value_42
            value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "helperFn", False, True)
            local_t2p_l2203_03124d8564_44 = value_44
            value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "helperConst", False, True)
            local_t2p_l2204_b1cee2ea92_46 = value_46
            value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "transformedVar", False, True)
            local_t2p_l2205_6b8e7f2aa9_48 = value_48
            def value_50():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_4e526cf501(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_50()
                return _Function(unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_4e526cf501, invoke, clone, state._function_code(unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_4e526cf501), (state, ))
            value_51 = value_50()
            value_52 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:87599", "isAsyncFunction", 1.0, "function isAsyncFunction(fn) {\n    return (typeof fn === \"function\" &&\n        (fn.constructor.name === \"AsyncFunction\" ||\n            fn[Symbol.toStringTag] === \"AsyncFunction\"));\n}", True, True, value_51, True)
            value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_54 = local_t2p_l2199_cf8cf7ed6a_8
            value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54, True)
            value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_55, "transform", True)
            value_57 = _Cell(value_56)
            value_58 = _Vector([value_57], 1)
            local_t2p_l2206_50b2a06aa9_58 = _Cell(value_58)
            value_60 = local_t2p_l2206_50b2a06aa9_58
            value_61 = value_60
            value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_52, value_53, value_61, "isAsyncFunction", True, True)
            value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_62, True)
            if value_63:
                value_64 = state.global____npm_cache_packages_e149b34141797f1bdf_9a949a3422
                value_64 = value_64._value if not value_64._state else value_64.get()
                value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_64, "ZodCompileAsyncError", True)
                value_66 = "z.compile: async transforms in pipes are not supported"
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
                value_68 = _Cell(value_67)
                value_69 = _Vector([value_68], 1)
                local_t2p_l2207_7e6b794f58_69 = _Cell(value_69)
                value_71 = local_t2p_l2207_7e6b794f58_69
                value_72 = value_71
                value_73 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_65, value_72, True)
                raise _Thrown("_exception_e18b50ad06c684", value_73, True)
            else:
                pass
            value_74 = local_t2p_l2202_b1dbdc3107_42
            value_75 = local_t2p_l2199_cf8cf7ed6a_8
            value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_75, True)
            value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_76, "transform", True)
            value_78 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_74, value_77, True)
            value_79 = local_t2p_l2203_03124d8564_44
            value_80 = local_t2p_l2202_b1dbdc3107_42
            value_81 = _Cell(value_80)
            def value_82(capture0):
                def invoke(argument1, argument2, argument3, argument4):
                    return unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_c4d3577008(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                def clone():
                    value_83 = capture0._value if not capture0._state else capture0.get()
                    value_84 = _Cell(value_83)
                    return value_82(value_84)
                return _Function(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_c4d3577008, invoke, clone, state._function_code(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_c4d3577008), (state, capture0,))
            value_85 = value_82(value_81)
            value_86 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "helperFn", 1.0, "(value) => {\n            // `addIssue` has to be here: a transform reporting through it is reporting, not failing. Without it the call threw a TypeError that the old catch swallowed into a fallback, so every ctx.addIssue transform quietly lost its fast path and the real error was never visible.\n            const fakePayload = { value, issues: [], addIssue: pushIssue };\n            // A throw is deliberately not caught. The interpreter lets one propagate out of the whole parse; swallowing it into INVALID turned a thrown error into a merely-rejected union branch, so a later branch answered instead.\n            const result = transformFn(value, fakePayload);\n            if (result instanceof Promise)\n                return INVALID;\n            return fakePayload.issues.length === 0 ? result : INVALID;\n        }", False, True, value_85, True)
            value_87 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_79, value_86, True)
            value_88 = local_t2p_l2204_b1cee2ea92_46
            def value_89():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_74d48eb310(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_89()
                return _Function(unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_74d48eb310, invoke, clone, state._function_code(unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_74d48eb310), (state, ))
            value_90 = value_89()
            value_91 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10755", "addUserConstant", 2.0, "function addUserConstant(ctx, fn) {\n    ctx.definite = false;\n    return addConstant(ctx, fn);\n}", True, True, value_90, True)
            value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_93 = local_t2p_l2196_3c6419624f_4
            value_94 = _Cell(value_93)
            value_95 = local_t2p_l2203_03124d8564_44
            value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_95, True)
            value_97 = _Cell(value_96)
            value_98 = _Vector([value_94, value_97], 2)
            local_t2p_l2208_2e513eded3_98 = _Cell(value_98)
            value_100 = local_t2p_l2208_2e513eded3_98
            value_101 = value_100
            value_102 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_91, value_92, value_101, "addUserConstant", True, True)
            value_103 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_88, value_102, True)
            value_104 = local_t2p_l2205_6b8e7f2aa9_48
            def value_105():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_105()
                return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
            value_106 = value_105()
            value_107 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852", "newVar", 1.0, "function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}", True, True, value_106, True)
            value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_109 = local_t2p_l2196_3c6419624f_4
            value_110 = _Cell(value_109)
            value_111 = _Vector([value_110], 1)
            local_t2p_l2209_153e489c1a_111 = _Cell(value_111)
            value_113 = local_t2p_l2209_153e489c1a_111
            value_114 = value_113
            value_115 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_107, value_108, value_114, "newVar", True, True)
            value_116 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_104, value_115, True)
            value_117 = local_t2p_l2195_c3c4fc91dd_3
            local_t2p_l2210_b4a30a906c_117 = value_117
            value_119 = local_t2p_l2210_b4a30a906c_117
            value_120 = "write"
            value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_120,))
            value_122 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_119, value_121, True)
            local_t2p_l2211_88f19e068a_122 = value_122
            value_124 = local_t2p_l2210_b4a30a906c_117
            value_125 = local_t2p_l2211_88f19e068a_122
            value_126 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_124, value_125, True)
            local_t2p_l2212_cbd54913f3_126 = value_126
            value_128 = local_t2p_l2212_cbd54913f3_126
            value_129 = local_t2p_l2210_b4a30a906c_117
            value_130 = local_t2p_l2211_88f19e068a_122
            value_131 = "const "
            value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_131,))
            value_133 = local_t2p_l2205_6b8e7f2aa9_48
            value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_133, True)
            value_135 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_134, True)
            value_136 = " = "
            value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_136,))
            value_138 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_135, value_137, True)
            value_139 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_132, value_138, True)
            value_140 = local_t2p_l2204_b1cee2ea92_46
            value_141 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_140, True)
            value_142 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_141, True)
            value_143 = "("
            value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_143,))
            value_145 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_142, value_144, True)
            value_146 = local_t2p_l2200_6ccf5f0f22_10
            value_147 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_146, True)
            value_148 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_147, True)
            value_149 = ");"
            value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_149,))
            value_151 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_148, value_150, True)
            value_152 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_145, value_151, True)
            value_153 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_139, value_152, True)
            value_154 = _Cell(value_153)
            value_155 = _Vector([value_154], 1)
            local_t2p_l2213_3f617efb4d_155 = _Cell(value_155)
            value_157 = local_t2p_l2213_3f617efb4d_155
            value_158 = value_157
            value_159 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_128, value_129, value_130, value_158, True)
            value_160 = value_159
            value_161 = local_t2p_l2195_c3c4fc91dd_3
            local_t2p_l2214_f5d40c78d1_161 = value_161
            value_163 = local_t2p_l2214_f5d40c78d1_161
            value_164 = "write"
            value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_164,))
            value_166 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_163, value_165, True)
            local_t2p_l2215_cc92003ec6_166 = value_166
            value_168 = local_t2p_l2214_f5d40c78d1_161
            value_169 = local_t2p_l2215_cc92003ec6_166
            value_170 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_168, value_169, True)
            local_t2p_l2216_a79b808d12_170 = value_170
            value_172 = local_t2p_l2216_a79b808d12_170
            value_173 = local_t2p_l2214_f5d40c78d1_161
            value_174 = local_t2p_l2215_cc92003ec6_166
            value_175 = "if ("
            value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_175,))
            value_177 = local_t2p_l2205_6b8e7f2aa9_48
            value_178 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_177, True)
            value_179 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_178, True)
            value_180 = " === INVALID) return INVALID;"
            value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_180,))
            value_182 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_179, value_181, True)
            value_183 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_176, value_182, True)
            value_184 = _Cell(value_183)
            value_185 = _Vector([value_184], 1)
            local_t2p_l2217_917c6f84b1_185 = _Cell(value_185)
            value_187 = local_t2p_l2217_917c6f84b1_185
            value_188 = value_187
            value_189 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_172, value_173, value_174, value_188, True)
            value_190 = value_189
            def value_191():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_191()
                return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d), (state, ))
            value_192 = value_191()
            value_193 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:34243", "generateCheck", 4.0, "function generateCheck(doc, ctx, schema, accessor, needsValue = true) {\n    const def = schema._zod.def;\n    const type = def.type;\n    // A coercing schema would compile to the bare type test and reject what it should convert; inside a union that reads as a rejected branch, so refuse at codegen.\n    if (def.coerce) {\n        throw new ZodCompileUnsupportedError(`coercion (z.coerce.${type}())`);\n    }\n    // A node builds its output when its caller reads one, or when it carries checks of its own, since a check reads what was built. One polarity for the whole walk: this is what the node does, and it is what its children are told they need.\n    const buildsValue = needsValue || !!def.checks?.length;\n    let typeAccessor;\n    switch (type) {\n        case \"string\":\n            typeAccessor = generateStringCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"number\":\n            typeAccessor = generateNumberCheck(doc, schema, accessor);\n            break;\n        case \"boolean\":\n            typeAccessor = generateBooleanCheck(doc, accessor);\n            break;\n        case \"bigint\":\n            typeAccessor = generateBigIntCheck(doc, schema, accessor);\n            break;\n        case \"symbol\":\n            typeAccessor = generateSymbolCheck(doc, accessor);\n            break;\n        case \"undefined\":\n            typeAccessor = generateUndefinedCheck(doc, accessor);\n            break;\n        case \"null\":\n            typeAccessor = generateNullCheck(doc, accessor);\n            break;\n        case \"any\":\n        case \"unknown\":\n            // No check needed - pass through\n            typeAccessor = accessor;\n            break;\n        case \"never\":\n            doc.write(\"return INVALID;\");\n            typeAccessor = accessor;\n            break;\n        case \"void\":\n            typeAccessor = generateVoidCheck(doc, accessor);\n            break;\n        case \"nan\":\n            typeAccessor = generateNaNCheck(doc, accessor);\n            break;\n        case \"date\":\n            typeAccessor = generateDateCheck(doc, accessor);\n            break;\n        case \"object\":\n            typeAccessor = generateObjectCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"optional\":\n            typeAccessor = generateOptionalCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"nullable\":\n            typeAccessor = generateNullableCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"array\":\n            typeAccessor = generateArrayCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"literal\":\n            typeAccessor = generateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"enum\":\n            typeAccessor = generateEnumCheck(doc, ctx, schema, accessor);\n            break;\n        case \"readonly\": {\n            const innerOut = generateWrapperCheck(doc, ctx, schema, accessor);\n            // Runtime freezes the parsed value (schemas.ts handleReadonlyResult).\n            const frozenVar = newVar(ctx);\n            doc.write(`const ${frozenVar} = Object.freeze(${innerOut});`);\n            typeAccessor = frozenVar;\n            break;\n        }\n        case \"success\":\n            // Runtime output is `issues.length === 0`. The fast path only reaches\n            // here when the inner check passed (failure returns INVALID and the\n            // runtime fallback reproduces the inner issues), so the output is\n            // always `true`.\n            generateWrapperCheck(doc, ctx, schema, accessor);\n            typeAccessor = \"true\";\n            break;\n        case \"default\":\n        case \"prefault\":\n            typeAccessor = generateDefaultCheck(doc, ctx, schema, accessor);\n            break;\n        case \"nonoptional\":\n            typeAccessor = generateNonOptionalCheck(doc, ctx, schema, accessor);\n            break;\n        case \"tuple\":\n            typeAccessor = generateTupleCheck(doc, ctx, schema, accessor);\n            break;\n        case \"union\":\n            typeAccessor = generateUnionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"intersection\":\n            typeAccessor = generateIntersectionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"record\":\n            typeAccessor = generateRecordCheck(doc, ctx, schema, accessor);\n            break;\n        case \"map\":\n            typeAccessor = generateMapCheck(doc, ctx, schema, accessor);\n            break;\n        case \"set\":\n            typeAccessor = generateSetCheck(doc, ctx, schema, accessor);\n            break;\n        case \"file\":\n            typeAccessor = generateFileCheck(doc, accessor);\n            break;\n        case \"template_literal\":\n            typeAccessor = generateTemplateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"lazy\":\n            typeAccessor = generateLazyCheck(doc, ctx, schema, accessor);\n            break;\n        case \"pipe\":\n            typeAccessor = generatePipeCheck(doc, ctx, schema, accessor);\n            break;\n        case \"custom\":\n            typeAccessor = generateCustomCheck(doc, ctx, schema, accessor);\n            break;\n        case \"transform\":\n            typeAccessor = generateTransformCheck(doc, ctx, schema, accessor);\n            break;\n        case \"catch\":\n            typeAccessor = generateCatchCheck(doc, ctx, schema, accessor);\n            break;\n        default: {\n            void type;\n            throw new ZodCompileUnsupportedError(`schema type ${type}`);\n        }\n    }\n    // a node that built nothing has no checks to run: not building requires an empty check list\n    if (typeAccessor === null)\n        return null;\n    // Generate checks after the type-specific validation (may transform value)\n    return generateChecks(doc, ctx, schema, typeAccessor);\n}", True, True, value_192, True)
            value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_195 = local_t2p_l2195_c3c4fc91dd_3
            value_196 = _Cell(value_195)
            value_197 = local_t2p_l2196_3c6419624f_4
            value_198 = _Cell(value_197)
            value_199 = local_t2p_l2199_cf8cf7ed6a_8
            value_200 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_199, True)
            value_201 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_200, "out", True)
            value_202 = _Cell(value_201)
            value_203 = local_t2p_l2205_6b8e7f2aa9_48
            value_204 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_203, True)
            value_205 = _Cell(value_204)
            value_206 = _Vector([value_196, value_198, value_202, value_205], 4)
            local_t2p_l2218_286f39190c_206 = _Cell(value_206)
            value_208 = local_t2p_l2218_286f39190c_206
            value_209 = value_208
            value_210 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_193, value_194, value_209, "generateCheck", True, True)
            raise _Return(value_210)
        else:
            def value_211():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_211()
                return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d), (state, ))
            value_212 = value_211()
            value_213 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:34243", "generateCheck", 4.0, "function generateCheck(doc, ctx, schema, accessor, needsValue = true) {\n    const def = schema._zod.def;\n    const type = def.type;\n    // A coercing schema would compile to the bare type test and reject what it should convert; inside a union that reads as a rejected branch, so refuse at codegen.\n    if (def.coerce) {\n        throw new ZodCompileUnsupportedError(`coercion (z.coerce.${type}())`);\n    }\n    // A node builds its output when its caller reads one, or when it carries checks of its own, since a check reads what was built. One polarity for the whole walk: this is what the node does, and it is what its children are told they need.\n    const buildsValue = needsValue || !!def.checks?.length;\n    let typeAccessor;\n    switch (type) {\n        case \"string\":\n            typeAccessor = generateStringCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"number\":\n            typeAccessor = generateNumberCheck(doc, schema, accessor);\n            break;\n        case \"boolean\":\n            typeAccessor = generateBooleanCheck(doc, accessor);\n            break;\n        case \"bigint\":\n            typeAccessor = generateBigIntCheck(doc, schema, accessor);\n            break;\n        case \"symbol\":\n            typeAccessor = generateSymbolCheck(doc, accessor);\n            break;\n        case \"undefined\":\n            typeAccessor = generateUndefinedCheck(doc, accessor);\n            break;\n        case \"null\":\n            typeAccessor = generateNullCheck(doc, accessor);\n            break;\n        case \"any\":\n        case \"unknown\":\n            // No check needed - pass through\n            typeAccessor = accessor;\n            break;\n        case \"never\":\n            doc.write(\"return INVALID;\");\n            typeAccessor = accessor;\n            break;\n        case \"void\":\n            typeAccessor = generateVoidCheck(doc, accessor);\n            break;\n        case \"nan\":\n            typeAccessor = generateNaNCheck(doc, accessor);\n            break;\n        case \"date\":\n            typeAccessor = generateDateCheck(doc, accessor);\n            break;\n        case \"object\":\n            typeAccessor = generateObjectCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"optional\":\n            typeAccessor = generateOptionalCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"nullable\":\n            typeAccessor = generateNullableCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"array\":\n            typeAccessor = generateArrayCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"literal\":\n            typeAccessor = generateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"enum\":\n            typeAccessor = generateEnumCheck(doc, ctx, schema, accessor);\n            break;\n        case \"readonly\": {\n            const innerOut = generateWrapperCheck(doc, ctx, schema, accessor);\n            // Runtime freezes the parsed value (schemas.ts handleReadonlyResult).\n            const frozenVar = newVar(ctx);\n            doc.write(`const ${frozenVar} = Object.freeze(${innerOut});`);\n            typeAccessor = frozenVar;\n            break;\n        }\n        case \"success\":\n            // Runtime output is `issues.length === 0`. The fast path only reaches\n            // here when the inner check passed (failure returns INVALID and the\n            // runtime fallback reproduces the inner issues), so the output is\n            // always `true`.\n            generateWrapperCheck(doc, ctx, schema, accessor);\n            typeAccessor = \"true\";\n            break;\n        case \"default\":\n        case \"prefault\":\n            typeAccessor = generateDefaultCheck(doc, ctx, schema, accessor);\n            break;\n        case \"nonoptional\":\n            typeAccessor = generateNonOptionalCheck(doc, ctx, schema, accessor);\n            break;\n        case \"tuple\":\n            typeAccessor = generateTupleCheck(doc, ctx, schema, accessor);\n            break;\n        case \"union\":\n            typeAccessor = generateUnionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"intersection\":\n            typeAccessor = generateIntersectionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"record\":\n            typeAccessor = generateRecordCheck(doc, ctx, schema, accessor);\n            break;\n        case \"map\":\n            typeAccessor = generateMapCheck(doc, ctx, schema, accessor);\n            break;\n        case \"set\":\n            typeAccessor = generateSetCheck(doc, ctx, schema, accessor);\n            break;\n        case \"file\":\n            typeAccessor = generateFileCheck(doc, accessor);\n            break;\n        case \"template_literal\":\n            typeAccessor = generateTemplateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"lazy\":\n            typeAccessor = generateLazyCheck(doc, ctx, schema, accessor);\n            break;\n        case \"pipe\":\n            typeAccessor = generatePipeCheck(doc, ctx, schema, accessor);\n            break;\n        case \"custom\":\n            typeAccessor = generateCustomCheck(doc, ctx, schema, accessor);\n            break;\n        case \"transform\":\n            typeAccessor = generateTransformCheck(doc, ctx, schema, accessor);\n            break;\n        case \"catch\":\n            typeAccessor = generateCatchCheck(doc, ctx, schema, accessor);\n            break;\n        default: {\n            void type;\n            throw new ZodCompileUnsupportedError(`schema type ${type}`);\n        }\n    }\n    // a node that built nothing has no checks to run: not building requires an empty check list\n    if (typeAccessor === null)\n        return null;\n    // Generate checks after the type-specific validation (may transform value)\n    return generateChecks(doc, ctx, schema, typeAccessor);\n}", True, True, value_212, True)
            value_214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_215 = local_t2p_l2195_c3c4fc91dd_3
            value_216 = _Cell(value_215)
            value_217 = local_t2p_l2196_3c6419624f_4
            value_218 = _Cell(value_217)
            value_219 = local_t2p_l2199_cf8cf7ed6a_8
            value_220 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_219, True)
            value_221 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_220, "out", True)
            value_222 = _Cell(value_221)
            value_223 = local_t2p_l2200_6ccf5f0f22_10
            value_224 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_223, True)
            value_225 = _Cell(value_224)
            value_226 = _Vector([value_216, value_218, value_222, value_225], 4)
            local_t2p_l2219_71a3c29293_226 = _Cell(value_226)
            value_228 = local_t2p_l2219_71a3c29293_226
            value_229 = value_228
            value_230 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_213, value_214, value_229, "generateCheck", True, True)
            raise _Return(value_230)
        value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_231)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bf82219f52 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bf82219f52(state, local_t2p_l2220_a1cb645d3d_0, local_t2p_l2221_8df52da5c4_1, local_t2p_l2222_483c1c1ad0_2, local_t2p_l2223_9cfcc964e7_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bf82219f52"
    if not _by_value:
        local_t2p_l2223_9cfcc964e7_3 = local_t2p_l2223_9cfcc964e7_3._value if not local_t2p_l2223_9cfcc964e7_3._state else local_t2p_l2223_9cfcc964e7_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf82219f52, unit_3d0c4d3b503e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf82219f52:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf82219f52 = True
    try:
        value_5 = local_t2p_l2223_9cfcc964e7_3
        value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_5, True)
        value_7 = value_6
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = "function"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        local_t2p_l2224_9f4ab76236_13 = value_13
        value_15 = local_t2p_l2224_9f4ab76236_13
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15, True)
        if value_16:
            value_18 = local_t2p_l2223_9cfcc964e7_3
            value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "constructor", True)
            value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "name", True)
            value_21 = "AsyncFunction"
            value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
            value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_20, value_22, True)
            value_24 = value_23
            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_24,))
            local_t2p_l2225_53e40170c7_25 = value_25
            value_27 = local_t2p_l2225_53e40170c7_25
            value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_27, True)
            if value_28:
                value_30 = local_t2p_l2225_53e40170c7_25
                value_29 = value_30
            else:
                value_31 = local_t2p_l2223_9cfcc964e7_3
                value_32 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
                value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_32, "toStringTag", True)
                value_34 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_31, value_33, True)
                value_35 = "AsyncFunction"
                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
                value_37 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_34, value_36, True)
                value_38 = value_37
                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_38,))
                value_29 = value_39
            value_40 = value_29
            value_17 = value_40
        else:
            value_41 = local_t2p_l2224_9f4ab76236_13
            value_17 = value_41
        value_42 = value_17
        return value_42
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_43
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e58e5db16f = False
def fn____npm_cache_packages_e149b34141797f1bdf_e58e5db16f(state, local_t2p_l2360_42eff40e7e_0, local_t2p_l2361_adc6937367_1, local_t2p_l2362_8e80d3f276_2, local_t2p_l2363_50fd08e87d_3, local_t2p_l2364_b0aa43fb22_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e58e5db16f"
    if not _by_value:
        local_t2p_l2360_42eff40e7e_0 = local_t2p_l2360_42eff40e7e_0._value if not local_t2p_l2360_42eff40e7e_0._state else local_t2p_l2360_42eff40e7e_0.get()
        local_t2p_l2362_8e80d3f276_2 = local_t2p_l2362_8e80d3f276_2._value if not local_t2p_l2362_8e80d3f276_2._state else local_t2p_l2362_8e80d3f276_2.get()
        local_t2p_l2363_50fd08e87d_3 = local_t2p_l2363_50fd08e87d_3._value if not local_t2p_l2363_50fd08e87d_3._state else local_t2p_l2363_50fd08e87d_3.get()
        local_t2p_l2364_b0aa43fb22_4 = local_t2p_l2364_b0aa43fb22_4._value if not local_t2p_l2364_b0aa43fb22_4._state else local_t2p_l2364_b0aa43fb22_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e58e5db16f, unit_232313f05355, unit_4d89f1d7a209, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e58e5db16f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e58e5db16f = True
    try:
        value_6 = local_t2p_l2363_50fd08e87d_3
        local_t2p_l2365_28709fb8c6_6 = value_6
        value_8 = local_t2p_l2365_28709fb8c6_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = _storage._equal_e18b50ad06c684(value_8, value_9)
        if value_10:
            value_12 = "z.compile does not support async refinements, transforms, or checks"
            value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
            value_11 = value_13
        else:
            value_14 = local_t2p_l2365_28709fb8c6_6
            value_11 = value_14
        value_15 = value_11
        local_t2p_l2366_fa80a698da_15 = value_15
        value_17 = local_t2p_l2362_8e80d3f276_2
        value_18 = local_t2p_l2361_adc6937367_1._value if not local_t2p_l2361_adc6937367_1._state else local_t2p_l2361_adc6937367_1.get()
        value_19 = local_t2p_l2366_fa80a698da_15
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_20], 1)
        local_t2p_l2367_4ccd34bbf2_21 = _Cell(value_21)
        value_23 = local_t2p_l2367_4ccd34bbf2_21
        value_24 = value_23
        value_25 = local_t2p_l2360_42eff40e7e_0
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25, True)
        value_27 = local_t2p_l2364_b0aa43fb22_4
        value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsSuperConstructValueAt_9_3e86d2dade(state, value_17, value_18, value_24, value_26, value_27, True)
        local_t2p_l2361_adc6937367_1._value = value_28
        local_t2p_l2361_adc6937367_1._state = 0
        value_29 = local_t2p_l2361_adc6937367_1._value if not local_t2p_l2361_adc6937367_1._state else local_t2p_l2361_adc6937367_1.get()
        local_t2p_l2368_391cf6e2d5_29 = value_29
        value_31 = "name"
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
        local_t2p_l2369_25b630f2fa_32 = value_32
        value_34 = "ZodCompileAsyncError"
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
        local_t2p_l2370_461196f39a_35 = value_35
        value_37 = local_t2p_l2368_391cf6e2d5_29
        value_38 = local_t2p_l2369_25b630f2fa_32
        value_39 = local_t2p_l2370_461196f39a_35
        value_40 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_37, value_38, value_39, True, True)
        value_41 = local_t2p_l2370_461196f39a_35
        value_42 = value_41
        value_43 = value_42
        value_44 = local_t2p_l2361_adc6937367_1._value if not local_t2p_l2361_adc6937367_1._state else local_t2p_l2361_adc6937367_1.get()
        return value_44
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd = False
def fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, local_t2p_l2480_39ca7350e3_0, local_t2p_l2481_fb58b9ced0_1, local_t2p_l2482_0eba94ae0f_2, local_t2p_l2483_0218ec63cd_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd"
    if not _by_value:
        local_t2p_l2480_39ca7350e3_0 = local_t2p_l2480_39ca7350e3_0._value if not local_t2p_l2480_39ca7350e3_0._state else local_t2p_l2480_39ca7350e3_0.get()
        local_t2p_l2481_fb58b9ced0_1 = local_t2p_l2481_fb58b9ced0_1._value if not local_t2p_l2481_fb58b9ced0_1._state else local_t2p_l2481_fb58b9ced0_1.get()
        local_t2p_l2483_0218ec63cd_3 = local_t2p_l2483_0218ec63cd_3._value if not local_t2p_l2483_0218ec63cd_3._state else local_t2p_l2483_0218ec63cd_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, unit_3096248fcb8f, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_5 as unit_3096248fcb8f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd = True
    try:
        value_5 = local_t2p_l2481_fb58b9ced0_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2483_0218ec63cd_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2480_39ca7350e3_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2483_0218ec63cd_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2483_0218ec63cd_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_f26e38a011(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6e56b03e3c = False
def fn____npm_cache_packages_e149b34141797f1bdf_6e56b03e3c(state, local_t2p_l2608_4d9e846211_0, local_t2p_l2609_de61bbf02c_1, local_t2p_l2610_fca7191765_2, local_t2p_l2611_006dd8deff_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6e56b03e3c"
    if not _by_value:
        local_t2p_l2608_4d9e846211_0 = local_t2p_l2608_4d9e846211_0._value if not local_t2p_l2608_4d9e846211_0._state else local_t2p_l2608_4d9e846211_0.get()
        local_t2p_l2609_de61bbf02c_1 = local_t2p_l2609_de61bbf02c_1._value if not local_t2p_l2609_de61bbf02c_1._state else local_t2p_l2609_de61bbf02c_1.get()
        local_t2p_l2611_006dd8deff_3 = local_t2p_l2611_006dd8deff_3._value if not local_t2p_l2611_006dd8deff_3._state else local_t2p_l2611_006dd8deff_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e56b03e3c, unit_51fda80c043a, unit_f8e191a28db2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e56b03e3c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_3 as unit_f8e191a28db2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e56b03e3c = True
    try:
        value_5 = local_t2p_l2609_de61bbf02c_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2611_006dd8deff_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2608_4d9e846211_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2611_006dd8deff_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2611_006dd8deff_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l2611_006dd8deff_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l2611_006dd8deff_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_39d50c8421(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8b88ef91ec = False
def fn____npm_cache_packages_e149b34141797f1bdf_8b88ef91ec(state, local_t2p_l2656_ad7650555a_0, local_t2p_l2657_81f0b54e1b_1, local_t2p_l2658_93bafbe743_2, local_t2p_l2659_61be9619bc_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8b88ef91ec"
    if not _by_value:
        local_t2p_l2656_ad7650555a_0 = local_t2p_l2656_ad7650555a_0._value if not local_t2p_l2656_ad7650555a_0._state else local_t2p_l2656_ad7650555a_0.get()
        local_t2p_l2657_81f0b54e1b_1 = local_t2p_l2657_81f0b54e1b_1._value if not local_t2p_l2657_81f0b54e1b_1._state else local_t2p_l2657_81f0b54e1b_1.get()
        local_t2p_l2659_61be9619bc_3 = local_t2p_l2659_61be9619bc_3._value if not local_t2p_l2659_61be9619bc_3._state else local_t2p_l2659_61be9619bc_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8b88ef91ec, unit_00ad6fb9aff2, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8b88ef91ec:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_f as unit_00ad6fb9aff2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8b88ef91ec = True
    try:
        value_5 = local_t2p_l2657_81f0b54e1b_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2659_61be9619bc_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2656_ad7650555a_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2659_61be9619bc_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2659_61be9619bc_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l2659_61be9619bc_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l2659_61be9619bc_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_a29c99242e(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_57d50acb79 = False
def fn____npm_cache_packages_e149b34141797f1bdf_57d50acb79(state, local_t2p_l2700_963f2ce52c_0, local_t2p_l2701_0416e5801a_1, local_t2p_l2702_74a5f46753_2, local_t2p_l2703_35e1611b86_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_57d50acb79"
    if not _by_value:
        local_t2p_l2700_963f2ce52c_0 = local_t2p_l2700_963f2ce52c_0._value if not local_t2p_l2700_963f2ce52c_0._state else local_t2p_l2700_963f2ce52c_0.get()
        local_t2p_l2701_0416e5801a_1 = local_t2p_l2701_0416e5801a_1._value if not local_t2p_l2701_0416e5801a_1._state else local_t2p_l2701_0416e5801a_1.get()
        local_t2p_l2703_35e1611b86_3 = local_t2p_l2703_35e1611b86_3._value if not local_t2p_l2703_35e1611b86_3._state else local_t2p_l2703_35e1611b86_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_57d50acb79, unit_3096248fcb8f, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_57d50acb79:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_5 as unit_3096248fcb8f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_57d50acb79 = True
    try:
        value_5 = local_t2p_l2701_0416e5801a_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2703_35e1611b86_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2700_963f2ce52c_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2703_35e1611b86_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2703_35e1611b86_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l2703_35e1611b86_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_44879b55c6(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_52c47f00ac = False
def fn____npm_cache_packages_e149b34141797f1bdf_52c47f00ac(state, local_t2p_l2730_ab07790db6_0, local_t2p_l2731_31cfe86c7f_1, local_t2p_l2732_79cec42f0e_2, local_t2p_l2733_78d7a10d67_3, local_t2p_l2734_635ad4ada6_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_52c47f00ac"
    if not _by_value:
        local_t2p_l2730_ab07790db6_0 = local_t2p_l2730_ab07790db6_0._value if not local_t2p_l2730_ab07790db6_0._state else local_t2p_l2730_ab07790db6_0.get()
        local_t2p_l2731_31cfe86c7f_1 = local_t2p_l2731_31cfe86c7f_1._value if not local_t2p_l2731_31cfe86c7f_1._state else local_t2p_l2731_31cfe86c7f_1.get()
        local_t2p_l2732_79cec42f0e_2 = local_t2p_l2732_79cec42f0e_2._value if not local_t2p_l2732_79cec42f0e_2._state else local_t2p_l2732_79cec42f0e_2.get()
        local_t2p_l2734_635ad4ada6_4 = local_t2p_l2734_635ad4ada6_4._value if not local_t2p_l2734_635ad4ada6_4._state else local_t2p_l2734_635ad4ada6_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_52c47f00ac, unit_51fda80c043a, unit_d68edc6a040f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_52c47f00ac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_c as unit_d68edc6a040f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_52c47f00ac = True
    try:
        value_6 = local_t2p_l2730_ab07790db6_0
        value_7 = local_t2p_l2734_635ad4ada6_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2731_31cfe86c7f_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2732_79cec42f0e_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2734_635ad4ada6_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_d68edc6a040f.fn____npm_cache_packages_e149b34141797f1bdf_1d9697f3c8(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_86ecf76914 = False
def fn____npm_cache_packages_e149b34141797f1bdf_86ecf76914(state, local_t2p_l2866_fc3f3a72d8_0, local_t2p_l2867_8f9bdcf0d5_1, local_t2p_l2868_b317765c19_2, local_t2p_l2869_ddd0305f97_3, local_t2p_l2870_2aee5315ee_4, local_t2p_l2871_691a6d4acb_5, local_t2p_l2872_70ca752c9f_6, local_t2p_l2873_c16f6eaadb_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_86ecf76914"
    if not _by_value:
        local_t2p_l2866_fc3f3a72d8_0 = local_t2p_l2866_fc3f3a72d8_0._value if not local_t2p_l2866_fc3f3a72d8_0._state else local_t2p_l2866_fc3f3a72d8_0.get()
        local_t2p_l2867_8f9bdcf0d5_1 = local_t2p_l2867_8f9bdcf0d5_1._value if not local_t2p_l2867_8f9bdcf0d5_1._state else local_t2p_l2867_8f9bdcf0d5_1.get()
        local_t2p_l2868_b317765c19_2 = local_t2p_l2868_b317765c19_2._value if not local_t2p_l2868_b317765c19_2._state else local_t2p_l2868_b317765c19_2.get()
        local_t2p_l2869_ddd0305f97_3 = local_t2p_l2869_ddd0305f97_3._value if not local_t2p_l2869_ddd0305f97_3._state else local_t2p_l2869_ddd0305f97_3.get()
        local_t2p_l2870_2aee5315ee_4 = local_t2p_l2870_2aee5315ee_4._value if not local_t2p_l2870_2aee5315ee_4._state else local_t2p_l2870_2aee5315ee_4.get()
        local_t2p_l2871_691a6d4acb_5 = local_t2p_l2871_691a6d4acb_5._value if not local_t2p_l2871_691a6d4acb_5._state else local_t2p_l2871_691a6d4acb_5.get()
        local_t2p_l2873_c16f6eaadb_7 = local_t2p_l2873_c16f6eaadb_7._value if not local_t2p_l2873_c16f6eaadb_7._state else local_t2p_l2873_c16f6eaadb_7.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_86ecf76914, unit_3096248fcb8f, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_86ecf76914:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_5 as unit_3096248fcb8f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_86ecf76914 = True
    try:
        value_9 = local_t2p_l2866_fc3f3a72d8_0
        value_10 = local_t2p_l2867_8f9bdcf0d5_1
        value_11 = local_t2p_l2868_b317765c19_2
        value_12 = local_t2p_l2869_ddd0305f97_3
        value_13 = local_t2p_l2873_c16f6eaadb_7
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l2870_2aee5315ee_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l2871_691a6d4acb_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l2873_c16f6eaadb_7
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_2ba3898be1(state, value_9, value_10, value_11, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e43607672b = False
def fn____npm_cache_packages_e149b34141797f1bdf_e43607672b(state, local_t2p_l2959_8b3942af24_0, local_t2p_l2960_92b5eae8dd_1, local_t2p_l2961_d12fe6e4bb_2, local_t2p_l2962_c6d30f3e06_3, local_t2p_l2963_2048be8036_4, local_t2p_l2964_14861fe307_5, local_t2p_l2965_732eec0d1f_6, local_t2p_l2966_87a1a1fcc1_7, local_t2p_l2967_7e3f89cce7_8, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e43607672b"
    if not _by_value:
        local_t2p_l2959_8b3942af24_0 = local_t2p_l2959_8b3942af24_0._value if not local_t2p_l2959_8b3942af24_0._state else local_t2p_l2959_8b3942af24_0.get()
        local_t2p_l2960_92b5eae8dd_1 = local_t2p_l2960_92b5eae8dd_1._value if not local_t2p_l2960_92b5eae8dd_1._state else local_t2p_l2960_92b5eae8dd_1.get()
        local_t2p_l2961_d12fe6e4bb_2 = local_t2p_l2961_d12fe6e4bb_2._value if not local_t2p_l2961_d12fe6e4bb_2._state else local_t2p_l2961_d12fe6e4bb_2.get()
        local_t2p_l2962_c6d30f3e06_3 = local_t2p_l2962_c6d30f3e06_3._value if not local_t2p_l2962_c6d30f3e06_3._state else local_t2p_l2962_c6d30f3e06_3.get()
        local_t2p_l2963_2048be8036_4 = local_t2p_l2963_2048be8036_4._value if not local_t2p_l2963_2048be8036_4._state else local_t2p_l2963_2048be8036_4.get()
        local_t2p_l2967_7e3f89cce7_8 = local_t2p_l2967_7e3f89cce7_8._value if not local_t2p_l2967_7e3f89cce7_8._state else local_t2p_l2967_7e3f89cce7_8.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e43607672b, unit_51fda80c043a, unit_67ea2f6cc884, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e43607672b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e43607672b = True
    try:
        value_10 = local_t2p_l2967_7e3f89cce7_8
        local_t2p_l2968_14d9bf9c0d_10 = value_10
        value_12 = local_t2p_l2968_14d9bf9c0d_10
        value_13 = "write"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_14, True)
        local_t2p_l2969_b7268b6272_15 = value_15
        value_17 = local_t2p_l2968_14d9bf9c0d_10
        value_18 = local_t2p_l2969_b7268b6272_15
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_18, True)
        local_t2p_l2970_da61af7284_19 = value_19
        value_21 = local_t2p_l2970_da61af7284_19
        value_22 = local_t2p_l2968_14d9bf9c0d_10
        value_23 = local_t2p_l2969_b7268b6272_15
        value_24 = "const "
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        value_26 = local_t2p_l2963_2048be8036_4
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_26, True)
        value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_27, True)
        value_29 = " = (() => {"
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
        value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_28, value_30, True)
        value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_25, value_31, True)
        value_33 = _Cell(value_32)
        value_34 = _Vector([value_33], 1)
        local_t2p_l2971_c8a9e9d2c3_34 = _Cell(value_34)
        value_36 = local_t2p_l2971_c8a9e9d2c3_34
        value_37 = value_36
        value_38 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_21, value_22, value_23, value_37, True)
        value_39 = value_38
        value_40 = local_t2p_l2967_7e3f89cce7_8
        local_t2p_l2972_0f3ca9c1b4_40 = value_40
        value_42 = local_t2p_l2972_0f3ca9c1b4_40
        value_43 = "indented"
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
        value_45 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_42, value_44, True)
        local_t2p_l2973_800e7dcfd4_45 = value_45
        value_47 = local_t2p_l2972_0f3ca9c1b4_40
        value_48 = local_t2p_l2973_800e7dcfd4_45
        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_47, value_48, True)
        local_t2p_l2974_b2c5e57c59_49 = value_49
        value_51 = local_t2p_l2974_b2c5e57c59_49
        value_52 = local_t2p_l2972_0f3ca9c1b4_40
        value_53 = local_t2p_l2973_800e7dcfd4_45
        value_54 = local_t2p_l2959_8b3942af24_0
        value_55 = _Cell(value_54)
        value_56 = local_t2p_l2960_92b5eae8dd_1
        value_57 = _Cell(value_56)
        value_58 = local_t2p_l2961_d12fe6e4bb_2
        value_59 = _Cell(value_58)
        def value_60(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_274375d431(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_61 = capture0._value if not capture0._state else capture0.get()
                value_62 = _storage._copy_e18b50ad06c684(value_61, True)
                value_63 = _Cell(value_62)
                value_64 = capture1._value if not capture1._state else capture1.get()
                value_65 = _storage._copy_e18b50ad06c684(value_64, True)
                value_66 = _Cell(value_65)
                value_67 = capture2._value if not capture2._state else capture2.get()
                value_68 = _Cell(value_67)
                return value_60(value_63, value_66, value_68)
            return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_274375d431, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_274375d431), (state, capture0, capture1, capture2,))
        value_69 = value_60(value_55, value_57, value_59)
        value_70 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(d2) => {\n                const innerOutput = generateCheck(d2, ctx, def.innerType, accessor);\n                d2.write(`return ${innerOutput};`);\n            }", False, True, value_69, True)
        value_71 = _Cell(value_70)
        value_72 = _Vector([value_71], 1)
        local_t2p_l2975_9375acc5e4_72 = _Cell(value_72)
        value_74 = local_t2p_l2975_9375acc5e4_72
        value_75 = value_74
        value_76 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_51, value_52, value_53, value_75, True)
        value_77 = value_76
        value_78 = local_t2p_l2967_7e3f89cce7_8
        local_t2p_l2976_bea3835ac1_78 = value_78
        value_80 = local_t2p_l2976_bea3835ac1_78
        value_81 = "write"
        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
        value_83 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_80, value_82, True)
        local_t2p_l2977_4caf908b11_83 = value_83
        value_85 = local_t2p_l2976_bea3835ac1_78
        value_86 = local_t2p_l2977_4caf908b11_83
        value_87 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_85, value_86, True)
        local_t2p_l2978_0c2ec2ebfe_87 = value_87
        value_89 = local_t2p_l2978_0c2ec2ebfe_87
        value_90 = local_t2p_l2976_bea3835ac1_78
        value_91 = local_t2p_l2977_4caf908b11_83
        value_92 = "})();"
        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_92,))
        value_94 = _Cell(value_93)
        value_95 = _Vector([value_94], 1)
        local_t2p_l2979_e598ed5474_95 = _Cell(value_95)
        value_97 = local_t2p_l2979_e598ed5474_95
        value_98 = value_97
        value_99 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_89, value_90, value_91, value_98, True)
        value_100 = value_99
        value_101 = local_t2p_l2967_7e3f89cce7_8
        local_t2p_l2980_0caf4e797e_101 = value_101
        value_103 = local_t2p_l2980_0caf4e797e_101
        value_104 = "write"
        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
        value_106 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_103, value_105, True)
        local_t2p_l2981_b24843ea65_106 = value_106
        value_108 = local_t2p_l2980_0caf4e797e_101
        value_109 = local_t2p_l2981_b24843ea65_106
        value_110 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_108, value_109, True)
        local_t2p_l2982_bd5ce9c8b0_110 = value_110
        value_112 = local_t2p_l2982_bd5ce9c8b0_110
        value_113 = local_t2p_l2980_0caf4e797e_101
        value_114 = local_t2p_l2981_b24843ea65_106
        value_115 = "if ("
        value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_115,))
        value_117 = local_t2p_l2963_2048be8036_4
        value_118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_117, True)
        value_119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_118, True)
        value_120 = " !== INVALID) "
        value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_120,))
        value_122 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_119, value_121, True)
        value_123 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_116, value_122, True)
        value_124 = local_t2p_l2962_c6d30f3e06_3
        value_125 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_124, True)
        value_126 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_125, True)
        value_127 = " = "
        value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_127,))
        value_129 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_126, value_128, True)
        value_130 = local_t2p_l2963_2048be8036_4
        value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_130, True)
        value_132 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_131, True)
        value_133 = ";"
        value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_133,))
        value_135 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_132, value_134, True)
        value_136 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_129, value_135, True)
        value_137 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_123, value_136, True)
        value_138 = _Cell(value_137)
        value_139 = _Vector([value_138], 1)
        local_t2p_l2983_3faeab1e86_139 = _Cell(value_139)
        value_141 = local_t2p_l2983_3faeab1e86_139
        value_142 = value_141
        value_143 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_112, value_113, value_114, value_142, True)
        value_144 = value_143
        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_145
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_506967c6a0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_506967c6a0(state, local_t2p_l3239_84e9b8a2b7_0, local_t2p_l3240_5ba4a7421c_1, local_t2p_l3241_7e66dcc557_2, local_t2p_l3242_1bd6788164_3, local_t2p_l3243_a3f2d213e8_4, local_t2p_l3244_26532435f3_5, local_t2p_l3245_dbf40dde5a_6, local_t2p_l3246_930081bc08_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_506967c6a0"
    if not _by_value:
        local_t2p_l3239_84e9b8a2b7_0 = local_t2p_l3239_84e9b8a2b7_0._value if not local_t2p_l3239_84e9b8a2b7_0._state else local_t2p_l3239_84e9b8a2b7_0.get()
        local_t2p_l3240_5ba4a7421c_1 = local_t2p_l3240_5ba4a7421c_1._value if not local_t2p_l3240_5ba4a7421c_1._state else local_t2p_l3240_5ba4a7421c_1.get()
        local_t2p_l3241_7e66dcc557_2 = local_t2p_l3241_7e66dcc557_2._value if not local_t2p_l3241_7e66dcc557_2._state else local_t2p_l3241_7e66dcc557_2.get()
        local_t2p_l3242_1bd6788164_3 = local_t2p_l3242_1bd6788164_3._value if not local_t2p_l3242_1bd6788164_3._state else local_t2p_l3242_1bd6788164_3.get()
        local_t2p_l3246_930081bc08_7 = local_t2p_l3246_930081bc08_7._value if not local_t2p_l3246_930081bc08_7._state else local_t2p_l3246_930081bc08_7.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_506967c6a0, unit_00ad6fb9aff2, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b33c606c9e38, unit_d68edc6a040f, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_506967c6a0:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_f as unit_00ad6fb9aff2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_c as unit_d68edc6a040f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_506967c6a0 = True
    try:
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "elemVar", False, True)
        local_t2p_l3247_7657c92deb_9 = value_9
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "branchVar", False, True)
        local_t2p_l3248_bc24b03d78_11 = value_11
        def value_13():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d68edc6a040f.fn____npm_cache_packages_e149b34141797f1bdf_1252c9f3d7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_13()
            return _Function(unit_d68edc6a040f.fn____npm_cache_packages_e149b34141797f1bdf_1252c9f3d7, invoke, clone, state._function_code(unit_d68edc6a040f.fn____npm_cache_packages_e149b34141797f1bdf_1252c9f3d7), (state, ))
        value_14 = value_13()
        value_15 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:54858", "dropsWhenAbsent", 1.0, "function dropsWhenAbsent(schema) {\n    return schema._zod.optin === \"optional\" && schema._zod.optout === \"optional\";\n}", True, True, value_14, True)
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_17 = local_t2p_l3242_1bd6788164_3
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17, True)
        value_19 = _Cell(value_18)
        value_20 = _Vector([value_19], 1)
        local_t2p_l3249_def8bdce5f_20 = _Cell(value_20)
        value_22 = local_t2p_l3249_def8bdce5f_20
        value_23 = value_22
        value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_15, value_16, value_23, "dropsWhenAbsent", True, True)
        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_24, True)
        if value_25:
            value_26 = local_t2p_l3246_930081bc08_7
            local_t2p_l3250_07b3ddc1e1_26 = value_26
            value_28 = local_t2p_l3250_07b3ddc1e1_26
            value_29 = "write"
            value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
            value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_28, value_30, True)
            local_t2p_l3251_10fe7ea290_31 = value_31
            value_33 = local_t2p_l3250_07b3ddc1e1_26
            value_34 = local_t2p_l3251_10fe7ea290_31
            value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_33, value_34, True)
            local_t2p_l3252_199b5cb9bc_35 = value_35
            value_37 = local_t2p_l3252_199b5cb9bc_35
            value_38 = local_t2p_l3250_07b3ddc1e1_26
            value_39 = local_t2p_l3251_10fe7ea290_31
            value_40 = ""
            value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
            value_42 = local_t2p_l3240_5ba4a7421c_1
            value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42, True)
            value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_43, True)
            value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_41, value_44, True)
            value_46 = ".length = "
            value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
            value_48 = local_t2p_l3241_7e66dcc557_2
            value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48, True)
            value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_49, True)
            value_51 = ";"
            value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
            value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_50, value_52, True)
            value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_47, value_53, True)
            value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_45, value_54, True)
            value_56 = _Cell(value_55)
            value_57 = _Vector([value_56], 1)
            local_t2p_l3253_937408518c_57 = _Cell(value_57)
            value_59 = local_t2p_l3253_937408518c_57
            value_60 = value_59
            value_61 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_37, value_38, value_39, value_60, True)
            value_62 = value_61
            value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_63
        else:
            pass
        value_64 = local_t2p_l3247_7657c92deb_9
        def value_65():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_65()
            return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
        value_66 = value_65()
        value_67 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852", "newVar", 1.0, "function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}", True, True, value_66, True)
        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_69 = local_t2p_l3239_84e9b8a2b7_0
        value_70 = _Cell(value_69)
        value_71 = _Vector([value_70], 1)
        local_t2p_l3254_959eb5e5ea_71 = _Cell(value_71)
        value_73 = local_t2p_l3254_959eb5e5ea_71
        value_74 = value_73
        value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_67, value_68, value_74, "newVar", True, True)
        value_76 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_64, value_75, True)
        value_77 = local_t2p_l3248_bc24b03d78_11
        def value_78():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_78()
            return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
        value_79 = value_78()
        value_80 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852", "newVar", 1.0, "function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}", True, True, value_79, True)
        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_82 = local_t2p_l3239_84e9b8a2b7_0
        value_83 = _Cell(value_82)
        value_84 = _Vector([value_83], 1)
        local_t2p_l3255_b5ae313434_84 = _Cell(value_84)
        value_86 = local_t2p_l3255_b5ae313434_84
        value_87 = value_86
        value_88 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_80, value_81, value_87, "newVar", True, True)
        value_89 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_77, value_88, True)
        value_90 = local_t2p_l3246_930081bc08_7
        local_t2p_l3256_7af833cd4c_90 = value_90
        value_92 = local_t2p_l3256_7af833cd4c_90
        value_93 = "write"
        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
        value_95 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_92, value_94, True)
        local_t2p_l3257_9ebeba6641_95 = value_95
        value_97 = local_t2p_l3256_7af833cd4c_90
        value_98 = local_t2p_l3257_9ebeba6641_95
        value_99 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_97, value_98, True)
        local_t2p_l3258_b260416300_99 = value_99
        value_101 = local_t2p_l3258_b260416300_99
        value_102 = local_t2p_l3256_7af833cd4c_90
        value_103 = local_t2p_l3257_9ebeba6641_95
        value_104 = "const "
        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
        value_106 = local_t2p_l3247_7657c92deb_9
        value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_106, True)
        value_108 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_107, True)
        value_109 = " = undefined;"
        value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_109,))
        value_111 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_108, value_110, True)
        value_112 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_105, value_111, True)
        value_113 = _Cell(value_112)
        value_114 = _Vector([value_113], 1)
        local_t2p_l3259_144c9f9242_114 = _Cell(value_114)
        value_116 = local_t2p_l3259_144c9f9242_114
        value_117 = value_116
        value_118 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_101, value_102, value_103, value_117, True)
        value_119 = value_118
        value_120 = local_t2p_l3246_930081bc08_7
        local_t2p_l3260_453502d88b_120 = value_120
        value_122 = local_t2p_l3260_453502d88b_120
        value_123 = "write"
        value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_123,))
        value_125 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_122, value_124, True)
        local_t2p_l3261_f34926ec41_125 = value_125
        value_127 = local_t2p_l3260_453502d88b_120
        value_128 = local_t2p_l3261_f34926ec41_125
        value_129 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_127, value_128, True)
        local_t2p_l3262_f0e64142cb_129 = value_129
        value_131 = local_t2p_l3262_f0e64142cb_129
        value_132 = local_t2p_l3260_453502d88b_120
        value_133 = local_t2p_l3261_f34926ec41_125
        value_134 = "const "
        value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_134,))
        value_136 = local_t2p_l3248_bc24b03d78_11
        value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_136, True)
        value_138 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_137, True)
        value_139 = " = (() => {"
        value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_139,))
        value_141 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_138, value_140, True)
        value_142 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_135, value_141, True)
        value_143 = _Cell(value_142)
        value_144 = _Vector([value_143], 1)
        local_t2p_l3263_280108fc7f_144 = _Cell(value_144)
        value_146 = local_t2p_l3263_280108fc7f_144
        value_147 = value_146
        value_148 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_131, value_132, value_133, value_147, True)
        value_149 = value_148
        value_150 = local_t2p_l3246_930081bc08_7
        local_t2p_l3264_8a226ad5bb_150 = value_150
        value_152 = local_t2p_l3264_8a226ad5bb_150
        value_153 = "indented"
        value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
        value_155 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_152, value_154, True)
        local_t2p_l3265_9f7e57829d_155 = value_155
        value_157 = local_t2p_l3264_8a226ad5bb_150
        value_158 = local_t2p_l3265_9f7e57829d_155
        value_159 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_157, value_158, True)
        local_t2p_l3266_a268427019_159 = value_159
        value_161 = local_t2p_l3266_a268427019_159
        value_162 = local_t2p_l3264_8a226ad5bb_150
        value_163 = local_t2p_l3265_9f7e57829d_155
        value_164 = local_t2p_l3239_84e9b8a2b7_0
        value_165 = _Cell(value_164)
        value_166 = local_t2p_l3242_1bd6788164_3
        value_167 = _Cell(value_166)
        value_168 = local_t2p_l3247_7657c92deb_9
        value_169 = _Cell(value_168)
        def value_170(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_b3535aa787(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_171 = capture0._value if not capture0._state else capture0.get()
                value_172 = _storage._copy_e18b50ad06c684(value_171, True)
                value_173 = _Cell(value_172)
                value_174 = capture1._value if not capture1._state else capture1.get()
                value_175 = _Cell(value_174)
                value_176 = capture2._value if not capture2._state else capture2.get()
                value_177 = _Cell(value_176)
                return value_170(value_173, value_175, value_177)
            return _Function(unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_b3535aa787, invoke, clone, state._function_code(unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_b3535aa787), (state, capture0, capture1, capture2,))
        value_178 = value_170(value_165, value_167, value_169)
        value_179 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(d3) => {\n                        const elemOutput = compileChild(d3, ctx, itemSchema, elemVar);\n                        d3.write(`return ${elemOutput};`);\n                    }", False, True, value_178, True)
        value_180 = _Cell(value_179)
        value_181 = _Vector([value_180], 1)
        local_t2p_l3267_09875f257f_181 = _Cell(value_181)
        value_183 = local_t2p_l3267_09875f257f_181
        value_184 = value_183
        value_185 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_161, value_162, value_163, value_184, True)
        value_186 = value_185
        value_187 = local_t2p_l3246_930081bc08_7
        local_t2p_l3268_acd627d0bb_187 = value_187
        value_189 = local_t2p_l3268_acd627d0bb_187
        value_190 = "write"
        value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_190,))
        value_192 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_189, value_191, True)
        local_t2p_l3269_da3862c4f4_192 = value_192
        value_194 = local_t2p_l3268_acd627d0bb_187
        value_195 = local_t2p_l3269_da3862c4f4_192
        value_196 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_194, value_195, True)
        local_t2p_l3270_edac18ac07_196 = value_196
        value_198 = local_t2p_l3270_edac18ac07_196
        value_199 = local_t2p_l3268_acd627d0bb_187
        value_200 = local_t2p_l3269_da3862c4f4_192
        value_201 = "})();"
        value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_201,))
        value_203 = _Cell(value_202)
        value_204 = _Vector([value_203], 1)
        local_t2p_l3271_64631f0be1_204 = _Cell(value_204)
        value_206 = local_t2p_l3271_64631f0be1_204
        value_207 = value_206
        value_208 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_198, value_199, value_200, value_207, True)
        value_209 = value_208
        value_210 = local_t2p_l3246_930081bc08_7
        local_t2p_l3272_6e70aa32de_210 = value_210
        value_212 = local_t2p_l3272_6e70aa32de_210
        value_213 = "write"
        value_214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_213,))
        value_215 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_212, value_214, True)
        local_t2p_l3273_93467d3db2_215 = value_215
        value_217 = local_t2p_l3272_6e70aa32de_210
        value_218 = local_t2p_l3273_93467d3db2_215
        value_219 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_217, value_218, True)
        local_t2p_l3274_746213927d_219 = value_219
        value_221 = local_t2p_l3274_746213927d_219
        value_222 = local_t2p_l3272_6e70aa32de_210
        value_223 = local_t2p_l3273_93467d3db2_215
        value_224 = "if ("
        value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_224,))
        value_226 = local_t2p_l3248_bc24b03d78_11
        value_227 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_226, True)
        value_228 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_227, True)
        value_229 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_225, value_228, True)
        value_230 = " === INVALID || "
        value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_230,))
        value_232 = local_t2p_l3248_bc24b03d78_11
        value_233 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_232, True)
        value_234 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_233, True)
        value_235 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_231, value_234, True)
        value_236 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_229, value_235, True)
        value_237 = " === undefined) "
        value_238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_237,))
        value_239 = local_t2p_l3240_5ba4a7421c_1
        value_240 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_239, True)
        value_241 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_240, True)
        value_242 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_238, value_241, True)
        value_243 = ".length = "
        value_244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_243,))
        value_245 = local_t2p_l3241_7e66dcc557_2
        value_246 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_245, True)
        value_247 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_246, True)
        value_248 = ";"
        value_249 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_248,))
        value_250 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_247, value_249, True)
        value_251 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_244, value_250, True)
        value_252 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_242, value_251, True)
        value_253 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_236, value_252, True)
        value_254 = _Cell(value_253)
        value_255 = _Vector([value_254], 1)
        local_t2p_l3275_c15127d773_255 = _Cell(value_255)
        value_257 = local_t2p_l3275_c15127d773_255
        value_258 = value_257
        value_259 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_221, value_222, value_223, value_258, True)
        value_260 = value_259
        value_261 = local_t2p_l3246_930081bc08_7
        local_t2p_l3276_4568ea5a5a_261 = value_261
        value_263 = local_t2p_l3276_4568ea5a5a_261
        value_264 = "write"
        value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_264,))
        value_266 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_263, value_265, True)
        local_t2p_l3277_bf08cdcc57_266 = value_266
        value_268 = local_t2p_l3276_4568ea5a5a_261
        value_269 = local_t2p_l3277_bf08cdcc57_266
        value_270 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_268, value_269, True)
        local_t2p_l3278_16953aae1f_270 = value_270
        value_272 = local_t2p_l3278_16953aae1f_270
        value_273 = local_t2p_l3276_4568ea5a5a_261
        value_274 = local_t2p_l3277_bf08cdcc57_266
        value_275 = "else "
        value_276 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_275,))
        value_277 = local_t2p_l3240_5ba4a7421c_1
        value_278 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_277, True)
        value_279 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_278, True)
        value_280 = "["
        value_281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_280,))
        value_282 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_279, value_281, True)
        value_283 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_276, value_282, True)
        value_284 = local_t2p_l3241_7e66dcc557_2
        value_285 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_284, True)
        value_286 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_285, True)
        value_287 = "] = "
        value_288 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_287,))
        value_289 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_286, value_288, True)
        value_290 = local_t2p_l3248_bc24b03d78_11
        value_291 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_290, True)
        value_292 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_291, True)
        value_293 = ";"
        value_294 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_293,))
        value_295 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_292, value_294, True)
        value_296 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_289, value_295, True)
        value_297 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_283, value_296, True)
        value_298 = _Cell(value_297)
        value_299 = _Vector([value_298], 1)
        local_t2p_l3279_c11c739f4f_299 = _Cell(value_299)
        value_301 = local_t2p_l3279_c11c739f4f_299
        value_302 = value_301
        value_303 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_272, value_273, value_274, value_302, True)
        value_304 = value_303
        value_305 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_305
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_656c81a8bf = False
def fn____npm_cache_packages_e149b34141797f1bdf_656c81a8bf(state, local_t2p_l3280_fcac4ce013_0, local_t2p_l3281_6ef702e8f3_1, local_t2p_l3282_35d285cc9b_2, local_t2p_l3283_e4e2975c1a_3, local_t2p_l3284_e369f983cb_4, local_t2p_l3285_c56f8236ee_5, local_t2p_l3286_ba44afa505_6, local_t2p_l3287_9701f60321_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_656c81a8bf"
    if not _by_value:
        local_t2p_l3280_fcac4ce013_0 = local_t2p_l3280_fcac4ce013_0._value if not local_t2p_l3280_fcac4ce013_0._state else local_t2p_l3280_fcac4ce013_0.get()
        local_t2p_l3281_6ef702e8f3_1 = local_t2p_l3281_6ef702e8f3_1._value if not local_t2p_l3281_6ef702e8f3_1._state else local_t2p_l3281_6ef702e8f3_1.get()
        local_t2p_l3282_35d285cc9b_2 = local_t2p_l3282_35d285cc9b_2._value if not local_t2p_l3282_35d285cc9b_2._state else local_t2p_l3282_35d285cc9b_2.get()
        local_t2p_l3283_e4e2975c1a_3 = local_t2p_l3283_e4e2975c1a_3._value if not local_t2p_l3283_e4e2975c1a_3._state else local_t2p_l3283_e4e2975c1a_3.get()
        local_t2p_l3284_e369f983cb_4 = local_t2p_l3284_e369f983cb_4._value if not local_t2p_l3284_e369f983cb_4._state else local_t2p_l3284_e369f983cb_4.get()
        local_t2p_l3285_c56f8236ee_5 = local_t2p_l3285_c56f8236ee_5._value if not local_t2p_l3285_c56f8236ee_5._state else local_t2p_l3285_c56f8236ee_5.get()
        local_t2p_l3287_9701f60321_7 = local_t2p_l3287_9701f60321_7._value if not local_t2p_l3287_9701f60321_7._state else local_t2p_l3287_9701f60321_7.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_656c81a8bf, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_656c81a8bf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_656c81a8bf = True
    try:
        value_9 = local_t2p_l3280_fcac4ce013_0
        value_10 = local_t2p_l3281_6ef702e8f3_1
        value_11 = local_t2p_l3282_35d285cc9b_2
        value_12 = local_t2p_l3283_e4e2975c1a_3
        value_13 = local_t2p_l3287_9701f60321_7
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l3284_e369f983cb_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l3285_c56f8236ee_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l3287_9701f60321_7
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = fn____npm_cache_packages_e149b34141797f1bdf_506967c6a0(state, value_9, value_10, value_11, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5c1bebf067 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5c1bebf067(state, local_t2p_l3360_c1c6c3d2ea_0, local_t2p_l3361_8882c635ea_1, local_t2p_l3362_08d795fbff_2, local_t2p_l3363_e13e180e3d_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5c1bebf067"
    if not _by_value:
        local_t2p_l3363_e13e180e3d_3 = local_t2p_l3363_e13e180e3d_3._value if not local_t2p_l3363_e13e180e3d_3._state else local_t2p_l3363_e13e180e3d_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c1bebf067, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c1bebf067:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c1bebf067 = True
    try:
        value_5 = local_t2p_l3363_e13e180e3d_3
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "_zod", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "def", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "type", True)
        value_9 = "literal"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        local_t2p_l3364_5f23bf9acb_13 = value_13
        value_15 = local_t2p_l3364_5f23bf9acb_13
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15, True)
        if value_16:
            value_18 = local_t2p_l3363_e13e180e3d_3
            value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "_zod", True)
            value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "def", True)
            value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, "checks", True)
            local_t2p_l3365_7063b1b2c3_21 = value_21
            value_23 = local_t2p_l3365_7063b1b2c3_21
            value_24 = value_23.tag
            value_25 = value_24 == 0
            value_26 = value_25
            if not value_25:
                value_27 = local_t2p_l3365_7063b1b2c3_21
                value_28 = value_27.tag
                value_29 = value_28 == 1
                value_26 = value_29
            if value_26:
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_30 = value_31
            else:
                value_32 = local_t2p_l3365_7063b1b2c3_21
                value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_32, "length", True)
                value_30 = value_33
            value_34 = value_30
            value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_34, True)
            value_36 = not (value_35)
            value_37 = value_36
            value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_37,))
            value_17 = value_38
        else:
            value_39 = local_t2p_l3364_5f23bf9acb_13
            value_17 = value_39
        value_40 = value_17
        return value_40
        return None
    except _Return as returned:
        return returned.value
