# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_6c5ef3267f = False
def fn____npm_cache_packages_e149b34141797f1bdf_6c5ef3267f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6c5ef3267f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6c5ef3267f, unit_c6a971e3d376
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6c5ef3267f:
        from pcc_npm_zod.units.v4.core import registries_6ce8e88ea1 as unit_c6a971e3d376
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6c5ef3267f = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_43669fa668
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_932184fd39 = False
def fn____npm_cache_packages_e149b34141797f1bdf_932184fd39(state, local_t2p_l971_7d5ffef7e2_0, local_t2p_l972_aad8dd7193_1, local_t2p_l973_88efa1536a_2, local_t2p_l974_6c445a6902_3, local_t2p_l975_343ca477a0_4, local_t2p_l976_f1addb610b_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_932184fd39"
    if not _by_value:
        local_t2p_l971_7d5ffef7e2_0 = local_t2p_l971_7d5ffef7e2_0._value if not local_t2p_l971_7d5ffef7e2_0._state else local_t2p_l971_7d5ffef7e2_0.get()
        local_t2p_l972_aad8dd7193_1 = local_t2p_l972_aad8dd7193_1._value if not local_t2p_l972_aad8dd7193_1._state else local_t2p_l972_aad8dd7193_1.get()
        local_t2p_l976_f1addb610b_5 = local_t2p_l976_f1addb610b_5._value if not local_t2p_l976_f1addb610b_5._state else local_t2p_l976_f1addb610b_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_932184fd39, unit_232313f05355, unit_32323df03657, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_932184fd39:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_8 as unit_32323df03657
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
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
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_932184fd39 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "seen", False, True)
        local_t2p_l977_5ddcbbd744_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "schema", False, True)
        local_t2p_l978_83591d0c96_9 = value_9
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_cached", False, True)
        local_t2p_l979_34bd622c05_11 = value_11
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ref", False, True)
        local_t2p_l980_a8ab78fe8b_13 = value_13
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "parent", False, True)
        local_t2p_l981_fdcc19d9fb_15 = value_15
        value_17 = local_t2p_l977_5ddcbbd744_7
        value_18 = local_t2p_l971_7d5ffef7e2_0
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "seen", True)
        local_t2p_l982_9f3ce3e41f_19 = value_19
        value_21 = local_t2p_l982_9f3ce3e41f_19
        value_22 = "get"
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_21, value_23, True)
        local_t2p_l983_a39571ced0_24 = value_24
        value_26 = local_t2p_l982_9f3ce3e41f_19
        value_27 = local_t2p_l983_a39571ced0_24
        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_26, value_27, True)
        local_t2p_l984_4cbc439eff_28 = value_28
        value_30 = local_t2p_l984_4cbc439eff_28
        value_31 = local_t2p_l982_9f3ce3e41f_19
        value_32 = local_t2p_l983_a39571ced0_24
        value_33 = local_t2p_l976_f1addb610b_5
        value_34 = _Cell(value_33)
        value_35 = _Vector([value_34], 1)
        local_t2p_l985_b7ab385b8e_35 = _Cell(value_35)
        value_37 = local_t2p_l985_b7ab385b8e_35
        value_38 = value_37
        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_30, value_31, value_32, value_38, True)
        value_40 = value_39
        value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_17, value_40, True)
        value_42 = local_t2p_l977_5ddcbbd744_7
        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42, True)
        value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_43, "ref", True)
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_46 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_44, value_45, True)
        value_47 = value_46
        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_47,))
        value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_48, True)
        if value_49:
            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_50
        else:
            pass
        value_51 = local_t2p_l978_83591d0c96_9
        value_52 = local_t2p_l977_5ddcbbd744_7
        value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_52, True)
        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_53, "def", True)
        local_t2p_l986_7abf4359b2_54 = value_54
        value_56 = local_t2p_l986_7abf4359b2_54
        value_57 = value_56.tag
        value_58 = value_57 == 0
        value_59 = value_58
        if not value_58:
            value_60 = local_t2p_l986_7abf4359b2_54
            value_61 = value_60.tag
            value_62 = value_61 == 1
            value_59 = value_62
        if value_59:
            value_64 = local_t2p_l977_5ddcbbd744_7
            value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_64, True)
            value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_65, "schema", True)
            value_63 = value_66
        else:
            value_67 = local_t2p_l986_7abf4359b2_54
            value_63 = value_67
        value_68 = value_63
        value_69 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_51, value_68, True)
        value_70 = local_t2p_l979_34bd622c05_11
        value_71 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l987_128bf4d0e4_71 = value_71
        value_73 = local_t2p_l987_128bf4d0e4_71
        value_74 = local_t2p_l978_83591d0c96_9
        value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_74, True)
        value_76 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_73, value_75, True)
        value_77 = local_t2p_l987_128bf4d0e4_71
        value_78 = value_77
        value_79 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_70, value_78, True)
        value_80 = local_t2p_l980_a8ab78fe8b_13
        value_81 = local_t2p_l977_5ddcbbd744_7
        value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_81, True)
        value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_82, "ref", True)
        value_84 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_80, value_83, True)
        value_85 = local_t2p_l977_5ddcbbd744_7
        value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_85, True)
        local_t2p_l988_22dce53925_86 = value_86
        value_88 = "ref"
        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_88,))
        local_t2p_l989_7163d6439f_89 = value_89
        value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        local_t2p_l990_71e5d6f3a1_91 = value_91
        value_93 = local_t2p_l988_22dce53925_86
        value_94 = local_t2p_l989_7163d6439f_89
        value_95 = local_t2p_l990_71e5d6f3a1_91
        value_96 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_93, value_94, value_95, True, True)
        value_97 = local_t2p_l990_71e5d6f3a1_91
        value_98 = value_97
        value_99 = value_98
        value_100 = local_t2p_l980_a8ab78fe8b_13
        value_101 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_100, True)
        value_102 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_101, True)
        if value_102:
            value_103 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "refSeen", False, True)
            local_t2p_l991_c63456b38a_103 = value_103
            value_105 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "refSchema", False, True)
            local_t2p_l992_84ffb169fd_105 = value_105
            value_107 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "isParentRef", False, True)
            local_t2p_l993_41c02d6681_107 = value_107
            value_109 = local_t2p_l972_aad8dd7193_1
            value_110 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_109, True)
            value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_112 = local_t2p_l980_a8ab78fe8b_13
            value_113 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_112, True)
            value_114 = _Cell(value_113)
            value_115 = _Vector([value_114], 1)
            local_t2p_l994_e408dcbc06_115 = _Cell(value_115)
            value_117 = local_t2p_l994_e408dcbc06_115
            value_118 = value_117
            value_119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_110, value_111, value_118, "flattenRef", True, True)
            value_120 = local_t2p_l991_c63456b38a_103
            value_121 = local_t2p_l971_7d5ffef7e2_0
            value_122 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_121, "seen", True)
            local_t2p_l995_e0740b51c7_122 = value_122
            value_124 = local_t2p_l995_e0740b51c7_122
            value_125 = "get"
            value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_125,))
            value_127 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_124, value_126, True)
            local_t2p_l996_fe74c5e2ac_127 = value_127
            value_129 = local_t2p_l995_e0740b51c7_122
            value_130 = local_t2p_l996_fe74c5e2ac_127
            value_131 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_129, value_130, True)
            local_t2p_l997_2b492acdb8_131 = value_131
            value_133 = local_t2p_l997_2b492acdb8_131
            value_134 = local_t2p_l995_e0740b51c7_122
            value_135 = local_t2p_l996_fe74c5e2ac_127
            value_136 = local_t2p_l980_a8ab78fe8b_13
            value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_136, True)
            value_138 = _Cell(value_137)
            value_139 = _Vector([value_138], 1)
            local_t2p_l998_cf72a4614e_139 = _Cell(value_139)
            value_141 = local_t2p_l998_cf72a4614e_139
            value_142 = value_141
            value_143 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_133, value_134, value_135, value_142, True)
            value_144 = value_143
            value_145 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_120, value_144, True)
            value_146 = local_t2p_l992_84ffb169fd_105
            value_147 = local_t2p_l991_c63456b38a_103
            value_148 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_147, True)
            value_149 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_148, "schema", True)
            value_150 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_146, value_149, True)
            value_151 = local_t2p_l992_84ffb169fd_105
            value_152 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_151, True)
            value_153 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_152, "$ref", True)
            local_t2p_l999_3cd42adecc_153 = value_153
            value_155 = local_t2p_l999_3cd42adecc_153
            value_156 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_155, True)
            if value_156:
                value_158 = local_t2p_l971_7d5ffef7e2_0
                value_159 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_158, "target", True)
                value_160 = "draft-07"
                value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_160,))
                value_162 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_159, value_161, True)
                value_163 = value_162
                value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_163,))
                local_t2p_l1000_690feb8b54_164 = _Cell(value_164)
                while True:
                    value_166 = True
                    if not value_166:
                        break
                    try:
                        value_167 = local_t2p_l1000_690feb8b54_164._value if not local_t2p_l1000_690feb8b54_164._state else local_t2p_l1000_690feb8b54_164.get()
                        value_168 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_167, True)
                        value_169 = not (value_168)
                        if value_169:
                            value_170 = local_t2p_l971_7d5ffef7e2_0
                            value_171 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_170, "target", True)
                            value_172 = "draft-04"
                            value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_172,))
                            value_174 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_171, value_173, True)
                            value_175 = value_174
                            value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_175,))
                            local_t2p_l1000_690feb8b54_164._value = value_176
                            local_t2p_l1000_690feb8b54_164._state = 0
                        else:
                            raise _Break()
                        value_177 = local_t2p_l1000_690feb8b54_164._value if not local_t2p_l1000_690feb8b54_164._state else local_t2p_l1000_690feb8b54_164.get()
                        value_178 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_177, True)
                        value_179 = not (value_178)
                        if value_179:
                            value_180 = local_t2p_l971_7d5ffef7e2_0
                            value_181 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_180, "target", True)
                            value_182 = "openapi-3.0"
                            value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_182,))
                            value_184 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_181, value_183, True)
                            value_185 = value_184
                            value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_185,))
                            local_t2p_l1000_690feb8b54_164._value = value_186
                            local_t2p_l1000_690feb8b54_164._state = 0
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
                value_187 = local_t2p_l1000_690feb8b54_164._value if not local_t2p_l1000_690feb8b54_164._state else local_t2p_l1000_690feb8b54_164.get()
                value_188 = value_187
                value_157 = value_188
            else:
                value_189 = local_t2p_l999_3cd42adecc_153
                value_157 = value_189
            value_190 = value_157
            value_191 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_190, True)
            if value_191:
                value_192 = local_t2p_l978_83591d0c96_9
                value_193 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_192, True)
                local_t2p_l1001_6a48753693_193 = value_193
                value_195 = "allOf"
                value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_195,))
                local_t2p_l1002_a29de88e82_196 = value_196
                value_198 = local_t2p_l978_83591d0c96_9
                value_199 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_198, True)
                value_200 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_199, "allOf", True)
                local_t2p_l1003_db9667e87b_200 = value_200
                value_202 = local_t2p_l1003_db9667e87b_200
                value_203 = value_202.tag
                value_204 = value_203 == 0
                value_205 = value_204
                if not value_204:
                    value_206 = local_t2p_l1003_db9667e87b_200
                    value_207 = value_206.tag
                    value_208 = value_207 == 1
                    value_205 = value_208
                if value_205:
                    value_210 = _Vector([], 0)
                    local_t2p_l1004_c427ada3bf_210 = _Cell(value_210)
                    value_212 = local_t2p_l1004_c427ada3bf_210
                    value_213 = value_212
                    value_214 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_213, True)
                    value_209 = value_214
                else:
                    value_215 = local_t2p_l1003_db9667e87b_200
                    value_209 = value_215
                value_216 = value_209
                local_t2p_l1005_b9cccd6e93_216 = value_216
                value_218 = local_t2p_l1001_6a48753693_193
                value_219 = local_t2p_l1002_a29de88e82_196
                value_220 = local_t2p_l1005_b9cccd6e93_216
                value_221 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_218, value_219, value_220, True, True)
                value_222 = local_t2p_l1005_b9cccd6e93_216
                value_223 = value_222
                value_224 = value_223
                value_225 = local_t2p_l978_83591d0c96_9
                value_226 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_225, True)
                value_227 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_226, "allOf", True)
                local_t2p_l1006_14395d4aad_227 = value_227
                value_229 = local_t2p_l1006_14395d4aad_227
                value_230 = "push"
                value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_230,))
                value_232 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_229, value_231, True)
                local_t2p_l1007_cf393ce8a8_232 = value_232
                value_234 = local_t2p_l1006_14395d4aad_227
                value_235 = local_t2p_l1007_cf393ce8a8_232
                value_236 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_234, value_235, True)
                local_t2p_l1008_bf0a245b94_236 = value_236
                value_238 = local_t2p_l1008_bf0a245b94_236
                value_239 = local_t2p_l1006_14395d4aad_227
                value_240 = local_t2p_l1007_cf393ce8a8_232
                value_241 = local_t2p_l992_84ffb169fd_105
                value_242 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_241, True)
                value_243 = _Cell(value_242)
                value_244 = _Vector([value_243], 1)
                local_t2p_l1009_59750beb02_244 = _Cell(value_244)
                value_246 = local_t2p_l1009_59750beb02_244
                value_247 = value_246
                value_248 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_238, value_239, value_240, value_247, True)
                value_249 = value_248
            else:
                def value_250():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_250()
                    return _Function(unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b, invoke, clone, state._function_code(unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b), (state, ))
                value_251 = value_250()
                value_252 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:99", "assignProps", 1.0, "function assignProps(target, ...sources) {\n    for (const source of sources) {\n        for (const key of Reflect.ownKeys(source)) {\n            if (Object.prototype.propertyIsEnumerable.call(source, key)) {\n                assignProp(target, key, source[key]);\n            }\n        }\n    }\n    return target;\n}", True, True, value_251, True)
                value_253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_254 = local_t2p_l978_83591d0c96_9
                value_255 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_254, True)
                value_256 = _Cell(value_255)
                value_257 = local_t2p_l992_84ffb169fd_105
                value_258 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_257, True)
                value_259 = _Cell(value_258)
                value_260 = _Vector([value_256, value_259], 2)
                local_t2p_l1010_9d06159309_260 = _Cell(value_260)
                value_262 = local_t2p_l1010_9d06159309_260
                value_263 = value_262
                value_264 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_252, value_253, value_263, "assignProps", True, True)
            def value_265():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_265()
                return _Function(unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b, invoke, clone, state._function_code(unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b), (state, ))
            value_266 = value_265()
            value_267 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:99", "assignProps", 1.0, "function assignProps(target, ...sources) {\n    for (const source of sources) {\n        for (const key of Reflect.ownKeys(source)) {\n            if (Object.prototype.propertyIsEnumerable.call(source, key)) {\n                assignProp(target, key, source[key]);\n            }\n        }\n    }\n    return target;\n}", True, True, value_266, True)
            value_268 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_269 = local_t2p_l978_83591d0c96_9
            value_270 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_269, True)
            value_271 = _Cell(value_270)
            value_272 = local_t2p_l979_34bd622c05_11
            value_273 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_272, True)
            value_274 = _Cell(value_273)
            value_275 = _Vector([value_271, value_274], 2)
            local_t2p_l1011_0b8148a55f_275 = _Cell(value_275)
            value_277 = local_t2p_l1011_0b8148a55f_275
            value_278 = value_277
            value_279 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_267, value_268, value_278, "assignProps", True, True)
            value_280 = local_t2p_l993_41c02d6681_107
            value_281 = local_t2p_l976_f1addb610b_5
            value_282 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_281, "_zod", True)
            value_283 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_282, "parent", True)
            value_284 = local_t2p_l980_a8ab78fe8b_13
            value_285 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_284, True)
            value_286 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_283, value_285, True)
            value_287 = value_286
            value_288 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_287,))
            value_289 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_280, value_288, True)
            value_290 = local_t2p_l993_41c02d6681_107
            value_291 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_290, True)
            value_292 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_291, True)
            if value_292:
                value_293 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
                local_t2p_l1012_d9641f60b9_293 = value_293
                value_295 = local_t2p_l978_83591d0c96_9
                value_296 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_295, True)
                value_297 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d(state, value_296, True)
                local_t2p_l1013_78f7c393d1_297 = value_297
                while True:
                    value_299 = local_t2p_l1013_78f7c393d1_297
                    value_300 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac(state, value_299, True)
                    value_301 = value_300
                    if not value_301:
                        break
                    try:
                        value_302 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
                        local_t2p_l1014_c613cca9a6_302 = value_302
                        value_304 = local_t2p_l1014_c613cca9a6_302
                        value_305 = local_t2p_l1013_78f7c393d1_297
                        value_306 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2(state, value_305, True)
                        value_307 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_304, value_306, True)
                        value_308 = local_t2p_l1014_c613cca9a6_302
                        value_309 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_308, True)
                        value_310 = "$ref"
                        value_311 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_310,))
                        value_312 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_309, value_311, True)
                        value_313 = value_312
                        value_314 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_313,))
                        local_t2p_l1015_0e45ce844a_314 = value_314
                        value_316 = local_t2p_l1015_0e45ce844a_314
                        value_317 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_316, True)
                        if value_317:
                            value_319 = local_t2p_l1015_0e45ce844a_314
                            value_318 = value_319
                        else:
                            value_320 = local_t2p_l1014_c613cca9a6_302
                            value_321 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_320, True)
                            value_322 = "allOf"
                            value_323 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_322,))
                            value_324 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_321, value_323, True)
                            value_325 = value_324
                            value_326 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_325,))
                            value_318 = value_326
                        value_327 = value_318
                        value_328 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_327, True)
                        if value_328:
                            def value_329():
                                nonlocal local_t2p_l971_7d5ffef7e2_0, local_t2p_l972_aad8dd7193_1, local_t2p_l976_f1addb610b_5
                                raise _Continue()
                            value_329()
                        else:
                            pass
                        value_330 = local_t2p_l979_34bd622c05_11
                        value_331 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_330, True)
                        value_332 = local_t2p_l1014_c613cca9a6_302
                        value_333 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_332, True)
                        value_334 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_331, value_333, True)
                        value_335 = value_334
                        value_336 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_335,))
                        value_337 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_336, True)
                        value_338 = not (value_337)
                        value_339 = value_338
                        value_340 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_339,))
                        value_341 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_340, True)
                        if value_341:
                            def value_342():
                                nonlocal local_t2p_l971_7d5ffef7e2_0, local_t2p_l972_aad8dd7193_1, local_t2p_l976_f1addb610b_5
                                value_343 = local_t2p_l978_83591d0c96_9
                                value_344 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_343, True)
                                value_345 = local_t2p_l1014_c613cca9a6_302
                                value_346 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_345, True)
                                value_347 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b(state, value_344, value_346, True, True)
                                value_348 = value_347
                                value_349 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_348,))
                            value_342()
                        else:
                            pass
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
            else:
                pass
            value_350 = local_t2p_l992_84ffb169fd_105
            value_351 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_350, True)
            value_352 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_351, "$ref", True)
            local_t2p_l1016_c31e294762_352 = value_352
            value_354 = local_t2p_l1016_c31e294762_352
            value_355 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_354, True)
            if value_355:
                value_357 = local_t2p_l991_c63456b38a_103
                value_358 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_357, True)
                value_359 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_358, "def", True)
                value_356 = value_359
            else:
                value_360 = local_t2p_l1016_c31e294762_352
                value_356 = value_360
            value_361 = value_356
            value_362 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_361, True)
            if value_362:
                value_363 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
                local_t2p_l1017_9476119c8e_363 = value_363
                value_365 = local_t2p_l978_83591d0c96_9
                value_366 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_365, True)
                value_367 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d(state, value_366, True)
                local_t2p_l1018_14cb2ba68c_367 = value_367
                while True:
                    value_369 = local_t2p_l1018_14cb2ba68c_367
                    value_370 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac(state, value_369, True)
                    value_371 = value_370
                    if not value_371:
                        break
                    try:
                        value_372 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
                        local_t2p_l1019_ac9ed1027f_372 = value_372
                        value_374 = local_t2p_l1019_ac9ed1027f_372
                        value_375 = local_t2p_l1018_14cb2ba68c_367
                        value_376 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2(state, value_375, True)
                        value_377 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_374, value_376, True)
                        value_378 = local_t2p_l1019_ac9ed1027f_372
                        value_379 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_378, True)
                        value_380 = "$ref"
                        value_381 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_380,))
                        value_382 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_379, value_381, True)
                        value_383 = value_382
                        value_384 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_383,))
                        local_t2p_l1020_1030a3f7bd_384 = value_384
                        value_386 = local_t2p_l1020_1030a3f7bd_384
                        value_387 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_386, True)
                        if value_387:
                            value_389 = local_t2p_l1020_1030a3f7bd_384
                            value_388 = value_389
                        else:
                            value_390 = local_t2p_l1019_ac9ed1027f_372
                            value_391 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_390, True)
                            value_392 = "allOf"
                            value_393 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_392,))
                            value_394 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_391, value_393, True)
                            value_395 = value_394
                            value_396 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_395,))
                            value_388 = value_396
                        value_397 = value_388
                        value_398 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_397, True)
                        if value_398:
                            def value_399():
                                nonlocal local_t2p_l971_7d5ffef7e2_0, local_t2p_l972_aad8dd7193_1, local_t2p_l976_f1addb610b_5
                                raise _Continue()
                            value_399()
                        else:
                            pass
                        value_400 = local_t2p_l991_c63456b38a_103
                        value_401 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_400, True)
                        value_402 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_401, "def", True)
                        value_403 = local_t2p_l1019_ac9ed1027f_372
                        value_404 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_403, True)
                        value_405 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_402, value_404, True)
                        value_406 = value_405
                        value_407 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_406,))
                        local_t2p_l1021_4bcb4f8976_407 = value_407
                        value_409 = local_t2p_l1021_4bcb4f8976_407
                        value_410 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_409, True)
                        if value_410:
                            def value_412():
                                nonlocal local_t2p_l971_7d5ffef7e2_0, local_t2p_l972_aad8dd7193_1, local_t2p_l976_f1addb610b_5
                                value_413 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
                                local_t2p_l1022_a0269abee9_413 = value_413
                                value_415 = local_t2p_l1022_a0269abee9_413
                                value_416 = "stringify"
                                value_417 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_416,))
                                value_418 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_415, value_417, True)
                                local_t2p_l1023_c295018892_418 = value_418
                                value_420 = local_t2p_l1022_a0269abee9_413
                                value_421 = local_t2p_l1023_c295018892_418
                                value_422 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_420, value_421, True)
                                local_t2p_l1024_b77f686448_422 = value_422
                                value_424 = local_t2p_l1024_b77f686448_422
                                value_425 = local_t2p_l1022_a0269abee9_413
                                value_426 = local_t2p_l1023_c295018892_418
                                value_427 = local_t2p_l978_83591d0c96_9
                                value_428 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_427, True)
                                value_429 = local_t2p_l1019_ac9ed1027f_372
                                value_430 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_429, True)
                                value_431 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_428, value_430, True)
                                value_432 = _Cell(value_431)
                                value_433 = _Vector([value_432], 1)
                                local_t2p_l1025_d9659c70bd_433 = _Cell(value_433)
                                value_435 = local_t2p_l1025_d9659c70bd_433
                                value_436 = value_435
                                value_437 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_424, value_425, value_426, value_436, True)
                                value_438 = value_437
                                return value_438
                            value_439 = value_412()
                            def value_440():
                                nonlocal local_t2p_l971_7d5ffef7e2_0, local_t2p_l972_aad8dd7193_1, local_t2p_l976_f1addb610b_5
                                value_441 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
                                local_t2p_l1026_e9986fd524_441 = value_441
                                value_443 = local_t2p_l1026_e9986fd524_441
                                value_444 = "stringify"
                                value_445 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_444,))
                                value_446 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_443, value_445, True)
                                local_t2p_l1027_13f322c0dc_446 = value_446
                                value_448 = local_t2p_l1026_e9986fd524_441
                                value_449 = local_t2p_l1027_13f322c0dc_446
                                value_450 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_448, value_449, True)
                                local_t2p_l1028_479a90378c_450 = value_450
                                value_452 = local_t2p_l1028_479a90378c_450
                                value_453 = local_t2p_l1026_e9986fd524_441
                                value_454 = local_t2p_l1027_13f322c0dc_446
                                value_455 = local_t2p_l991_c63456b38a_103
                                value_456 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_455, True)
                                value_457 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_456, "def", True)
                                value_458 = local_t2p_l1019_ac9ed1027f_372
                                value_459 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_458, True)
                                value_460 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_457, value_459, True)
                                value_461 = _Cell(value_460)
                                value_462 = _Vector([value_461], 1)
                                local_t2p_l1029_2426763fb3_462 = _Cell(value_462)
                                value_464 = local_t2p_l1029_2426763fb3_462
                                value_465 = value_464
                                value_466 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_452, value_453, value_454, value_465, True)
                                value_467 = value_466
                                return value_467
                            value_468 = value_440()
                            value_469 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_439, value_468, True)
                            value_470 = value_469
                            value_471 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_470,))
                            value_411 = value_471
                        else:
                            value_472 = local_t2p_l1021_4bcb4f8976_407
                            value_411 = value_472
                        value_473 = value_411
                        value_474 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_473, True)
                        if value_474:
                            def value_475():
                                nonlocal local_t2p_l971_7d5ffef7e2_0, local_t2p_l972_aad8dd7193_1, local_t2p_l976_f1addb610b_5
                                value_476 = local_t2p_l978_83591d0c96_9
                                value_477 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_476, True)
                                value_478 = local_t2p_l1019_ac9ed1027f_372
                                value_479 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_478, True)
                                value_480 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b(state, value_477, value_479, True, True)
                                value_481 = value_480
                                value_482 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_481,))
                            value_475()
                        else:
                            pass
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
            else:
                pass
        else:
            pass
        value_483 = local_t2p_l981_fdcc19d9fb_15
        value_484 = local_t2p_l976_f1addb610b_5
        value_485 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_484, "_zod", True)
        value_486 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_485, "parent", True)
        value_487 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_483, value_486, True)
        value_488 = local_t2p_l981_fdcc19d9fb_15
        value_489 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_488, True)
        local_t2p_l1030_27ce635381_489 = value_489
        value_491 = local_t2p_l1030_27ce635381_489
        value_492 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_491, True)
        if value_492:
            value_494 = local_t2p_l981_fdcc19d9fb_15
            value_495 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_494, True)
            value_496 = local_t2p_l980_a8ab78fe8b_13
            value_497 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_496, True)
            value_498 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_495, value_497, True)
            value_499 = not (value_498)
            value_500 = value_499
            value_501 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_500,))
            value_493 = value_501
        else:
            value_502 = local_t2p_l1030_27ce635381_489
            value_493 = value_502
        value_503 = value_493
        value_504 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_503, True)
        if value_504:
            value_505 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "parentSeen", False, True)
            local_t2p_l1031_6529ea265b_505 = value_505
            value_507 = local_t2p_l972_aad8dd7193_1
            value_508 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_507, True)
            value_509 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_510 = local_t2p_l981_fdcc19d9fb_15
            value_511 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_510, True)
            value_512 = _Cell(value_511)
            value_513 = _Vector([value_512], 1)
            local_t2p_l1032_ef2c76b35d_513 = _Cell(value_513)
            value_515 = local_t2p_l1032_ef2c76b35d_513
            value_516 = value_515
            value_517 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_508, value_509, value_516, "flattenRef", True, True)
            value_518 = local_t2p_l1031_6529ea265b_505
            value_519 = local_t2p_l971_7d5ffef7e2_0
            value_520 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_519, "seen", True)
            local_t2p_l1033_2226c52d3e_520 = value_520
            value_522 = local_t2p_l1033_2226c52d3e_520
            value_523 = "get"
            value_524 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_523,))
            value_525 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_522, value_524, True)
            local_t2p_l1034_89709077ed_525 = value_525
            value_527 = local_t2p_l1033_2226c52d3e_520
            value_528 = local_t2p_l1034_89709077ed_525
            value_529 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_527, value_528, True)
            local_t2p_l1035_96afe2a29e_529 = value_529
            value_531 = local_t2p_l1035_96afe2a29e_529
            value_532 = local_t2p_l1033_2226c52d3e_520
            value_533 = local_t2p_l1034_89709077ed_525
            value_534 = local_t2p_l981_fdcc19d9fb_15
            value_535 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_534, True)
            value_536 = _Cell(value_535)
            value_537 = _Vector([value_536], 1)
            local_t2p_l1036_fc230e2556_537 = _Cell(value_537)
            value_539 = local_t2p_l1036_fc230e2556_537
            value_540 = value_539
            value_541 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_531, value_532, value_533, value_540, True)
            value_542 = value_541
            value_543 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_518, value_542, True)
            value_544 = local_t2p_l1031_6529ea265b_505
            value_545 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_544, True)
            local_t2p_l1037_810c09e7d3_545 = value_545
            value_547 = local_t2p_l1037_810c09e7d3_545
            value_548 = value_547.tag
            value_549 = value_548 == 0
            value_550 = value_549
            if not value_549:
                value_551 = local_t2p_l1037_810c09e7d3_545
                value_552 = value_551.tag
                value_553 = value_552 == 1
                value_550 = value_553
            if value_550:
                value_555 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_554 = value_555
            else:
                value_556 = local_t2p_l1037_810c09e7d3_545
                value_557 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_556, "schema", True)
                value_558 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_557, "$ref", True)
                value_554 = value_558
            value_559 = value_554
            value_560 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_559, True)
            if value_560:
                value_561 = local_t2p_l978_83591d0c96_9
                value_562 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_561, True)
                local_t2p_l1038_e517f62b16_562 = value_562
                value_564 = "$ref"
                value_565 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_564,))
                local_t2p_l1039_1785849b0e_565 = value_565
                value_567 = local_t2p_l1031_6529ea265b_505
                value_568 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_567, True)
                value_569 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_568, "schema", True)
                value_570 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_569, "$ref", True)
                local_t2p_l1040_4a3a623d6b_570 = value_570
                value_572 = local_t2p_l1038_e517f62b16_562
                value_573 = local_t2p_l1039_1785849b0e_565
                value_574 = local_t2p_l1040_4a3a623d6b_570
                value_575 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_572, value_573, value_574, True, True)
                value_576 = local_t2p_l1040_4a3a623d6b_570
                value_577 = value_576
                value_578 = value_577
                value_579 = local_t2p_l1031_6529ea265b_505
                value_580 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_579, True)
                value_581 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_580, "def", True)
                value_582 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_581, True)
                if value_582:
                    value_583 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
                    local_t2p_l1041_ac7d1b4b58_583 = value_583
                    value_585 = local_t2p_l978_83591d0c96_9
                    value_586 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_585, True)
                    value_587 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d(state, value_586, True)
                    local_t2p_l1042_a61ab5391d_587 = value_587
                    while True:
                        value_589 = local_t2p_l1042_a61ab5391d_587
                        value_590 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac(state, value_589, True)
                        value_591 = value_590
                        if not value_591:
                            break
                        try:
                            value_592 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
                            local_t2p_l1043_5ebca06a31_592 = value_592
                            value_594 = local_t2p_l1043_5ebca06a31_592
                            value_595 = local_t2p_l1042_a61ab5391d_587
                            value_596 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2(state, value_595, True)
                            value_597 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_594, value_596, True)
                            def value_598():
                                nonlocal local_t2p_l971_7d5ffef7e2_0, local_t2p_l972_aad8dd7193_1, local_t2p_l976_f1addb610b_5
                                value_599 = local_t2p_l1043_5ebca06a31_592
                                value_600 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_599, True)
                                value_601 = "$ref"
                                value_602 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_601,))
                                value_603 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_600, value_602, True)
                                value_604 = value_603
                                value_605 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_604,))
                                local_t2p_l1044_8a09be45bd_605 = value_605
                                value_607 = local_t2p_l1044_8a09be45bd_605
                                value_608 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_607, True)
                                if value_608:
                                    value_610 = local_t2p_l1044_8a09be45bd_605
                                    value_609 = value_610
                                else:
                                    value_611 = local_t2p_l1043_5ebca06a31_592
                                    value_612 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_611, True)
                                    value_613 = "allOf"
                                    value_614 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_613,))
                                    value_615 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_612, value_614, True)
                                    value_616 = value_615
                                    value_617 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_616,))
                                    value_609 = value_617
                                value_618 = value_609
                                return value_618
                            value_619 = value_598()
                            value_620 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_619, True)
                            if value_620:
                                def value_621():
                                    nonlocal local_t2p_l971_7d5ffef7e2_0, local_t2p_l972_aad8dd7193_1, local_t2p_l976_f1addb610b_5
                                    raise _Continue()
                                value_621()
                            else:
                                pass
                            def value_622():
                                nonlocal local_t2p_l971_7d5ffef7e2_0, local_t2p_l972_aad8dd7193_1, local_t2p_l976_f1addb610b_5
                                value_623 = local_t2p_l1031_6529ea265b_505
                                value_624 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_623, True)
                                value_625 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_624, "def", True)
                                value_626 = local_t2p_l1043_5ebca06a31_592
                                value_627 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_626, True)
                                value_628 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_625, value_627, True)
                                value_629 = value_628
                                value_630 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_629,))
                                local_t2p_l1045_ab2d5a769b_630 = value_630
                                value_632 = local_t2p_l1045_ab2d5a769b_630
                                value_633 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_632, True)
                                if value_633:
                                    value_635 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
                                    local_t2p_l1046_8a5979f102_635 = value_635
                                    value_637 = local_t2p_l1046_8a5979f102_635
                                    value_638 = "stringify"
                                    value_639 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_638,))
                                    value_640 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_637, value_639, True)
                                    local_t2p_l1047_ebda1aa032_640 = value_640
                                    value_642 = local_t2p_l1046_8a5979f102_635
                                    value_643 = local_t2p_l1047_ebda1aa032_640
                                    value_644 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_642, value_643, True)
                                    local_t2p_l1048_766e164b27_644 = value_644
                                    value_646 = local_t2p_l1048_766e164b27_644
                                    value_647 = local_t2p_l1046_8a5979f102_635
                                    value_648 = local_t2p_l1047_ebda1aa032_640
                                    value_649 = local_t2p_l978_83591d0c96_9
                                    value_650 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_649, True)
                                    value_651 = local_t2p_l1043_5ebca06a31_592
                                    value_652 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_651, True)
                                    value_653 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_650, value_652, True)
                                    value_654 = _Cell(value_653)
                                    value_655 = _Vector([value_654], 1)
                                    local_t2p_l1049_1a0bc7ea77_655 = _Cell(value_655)
                                    value_657 = local_t2p_l1049_1a0bc7ea77_655
                                    value_658 = value_657
                                    value_659 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_646, value_647, value_648, value_658, True)
                                    value_660 = value_659
                                    value_661 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
                                    local_t2p_l1050_c6e972a369_661 = value_661
                                    value_663 = local_t2p_l1050_c6e972a369_661
                                    value_664 = "stringify"
                                    value_665 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_664,))
                                    value_666 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_663, value_665, True)
                                    local_t2p_l1051_c275c7fbfe_666 = value_666
                                    value_668 = local_t2p_l1050_c6e972a369_661
                                    value_669 = local_t2p_l1051_c275c7fbfe_666
                                    value_670 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_668, value_669, True)
                                    local_t2p_l1052_78b45c0cec_670 = value_670
                                    value_672 = local_t2p_l1052_78b45c0cec_670
                                    value_673 = local_t2p_l1050_c6e972a369_661
                                    value_674 = local_t2p_l1051_c275c7fbfe_666
                                    value_675 = local_t2p_l1031_6529ea265b_505
                                    value_676 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_675, True)
                                    value_677 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_676, "def", True)
                                    value_678 = local_t2p_l1043_5ebca06a31_592
                                    value_679 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_678, True)
                                    value_680 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_677, value_679, True)
                                    value_681 = _Cell(value_680)
                                    value_682 = _Vector([value_681], 1)
                                    local_t2p_l1053_2918442e62_682 = _Cell(value_682)
                                    value_684 = local_t2p_l1053_2918442e62_682
                                    value_685 = value_684
                                    value_686 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_672, value_673, value_674, value_685, True)
                                    value_687 = value_686
                                    value_688 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_660, value_687, True)
                                    value_689 = value_688
                                    value_690 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_689,))
                                    value_634 = value_690
                                else:
                                    value_691 = local_t2p_l1045_ab2d5a769b_630
                                    value_634 = value_691
                                value_692 = value_634
                                return value_692
                            value_693 = value_622()
                            value_694 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_693, True)
                            if value_694:
                                def value_695():
                                    nonlocal local_t2p_l971_7d5ffef7e2_0, local_t2p_l972_aad8dd7193_1, local_t2p_l976_f1addb610b_5
                                    value_696 = local_t2p_l978_83591d0c96_9
                                    value_697 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_696, True)
                                    value_698 = local_t2p_l1043_5ebca06a31_592
                                    value_699 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_698, True)
                                    value_700 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b(state, value_697, value_699, True, True)
                                    value_701 = value_700
                                    value_702 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_701,))
                                value_695()
                            else:
                                pass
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
                else:
                    pass
            else:
                pass
        else:
            pass
        value_703 = local_t2p_l971_7d5ffef7e2_0
        local_t2p_l1054_6d22659b4b_703 = value_703
        value_705 = local_t2p_l1054_6d22659b4b_703
        value_706 = "override"
        value_707 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_706,))
        value_708 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_705, value_707, True)
        local_t2p_l1055_c754651b30_708 = value_708
        value_710 = local_t2p_l1054_6d22659b4b_703
        value_711 = local_t2p_l1055_c754651b30_708
        value_712 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_710, value_711, True)
        local_t2p_l1056_07a6cac437_712 = value_712
        value_714 = local_t2p_l1056_07a6cac437_712
        value_715 = local_t2p_l1054_6d22659b4b_703
        value_716 = local_t2p_l1055_c754651b30_708
        value_717 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1057_38a370793d_717 = value_717
        value_719 = local_t2p_l1057_38a370793d_717
        value_720 = local_t2p_l976_f1addb610b_5
        value_721 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_719, "zodSchema", value_720, True)
        value_722 = local_t2p_l1057_38a370793d_717
        value_723 = local_t2p_l978_83591d0c96_9
        value_724 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_723, True)
        value_725 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_722, "jsonSchema", value_724, True)
        value_726 = local_t2p_l1057_38a370793d_717
        value_727 = local_t2p_l977_5ddcbbd744_7
        value_728 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_727, True)
        value_729 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_728, "path", True)
        local_t2p_l1058_45c2ad1b1e_729 = value_729
        value_731 = local_t2p_l1058_45c2ad1b1e_729
        value_732 = value_731.tag
        value_733 = value_732 == 0
        value_734 = value_733
        if not value_733:
            value_735 = local_t2p_l1058_45c2ad1b1e_729
            value_736 = value_735.tag
            value_737 = value_736 == 1
            value_734 = value_737
        if value_734:
            value_739 = _Vector([], 0)
            local_t2p_l1059_28710943fe_739 = _Cell(value_739)
            value_741 = local_t2p_l1059_28710943fe_739
            value_742 = value_741
            value_743 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_742, True)
            value_738 = value_743
        else:
            value_744 = local_t2p_l1058_45c2ad1b1e_729
            value_738 = value_744
        value_745 = value_738
        value_746 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_726, "path", value_745, True)
        value_747 = local_t2p_l1057_38a370793d_717
        value_748 = value_747
        value_749 = _Cell(value_748)
        value_750 = _Vector([value_749], 1)
        local_t2p_l1060_b52a25be5c_750 = _Cell(value_750)
        value_752 = local_t2p_l1060_b52a25be5c_750
        value_753 = value_752
        value_754 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_714, value_715, value_716, value_753, True)
        value_755 = value_754
        value_756 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_756
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1c20e6c6e3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1c20e6c6e3(state, local_t2p_l1067_c3e4b71e2a_0, local_t2p_l1068_9c6f4a6a20_1, local_t2p_l1069_35e641afb9_2, local_t2p_l1070_222e61ecf2_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1c20e6c6e3"
    if not _by_value:
        local_t2p_l1067_c3e4b71e2a_0 = local_t2p_l1067_c3e4b71e2a_0._value if not local_t2p_l1067_c3e4b71e2a_0._state else local_t2p_l1067_c3e4b71e2a_0.get()
        local_t2p_l1068_9c6f4a6a20_1 = local_t2p_l1068_9c6f4a6a20_1._value if not local_t2p_l1068_9c6f4a6a20_1._state else local_t2p_l1068_9c6f4a6a20_1.get()
        local_t2p_l1070_222e61ecf2_3 = local_t2p_l1070_222e61ecf2_3._value if not local_t2p_l1070_222e61ecf2_3._state else local_t2p_l1070_222e61ecf2_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c20e6c6e3, unit_3a82fba7b74a, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c20e6c6e3:
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_1 as unit_3a82fba7b74a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c20e6c6e3 = True
    try:
        value_5 = local_t2p_l1068_9c6f4a6a20_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1070_222e61ecf2_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1067_c3e4b71e2a_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1070_222e61ecf2_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_3a82fba7b74a.fn____npm_cache_packages_e149b34141797f1bdf_6e6dc1d2e1(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_864b58facf = False
def fn____npm_cache_packages_e149b34141797f1bdf_864b58facf(state, local_t2p_l1140_d1dba124eb_0, local_t2p_l1141_7fa8b14fcb_1, local_t2p_l1142_1894439895_2, local_t2p_l1143_8eebfb4069_3, local_t2p_l1144_c87b11c899_4, local_t2p_l1145_410750a4d8_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_864b58facf"
    if not _by_value:
        local_t2p_l1143_8eebfb4069_3 = local_t2p_l1143_8eebfb4069_3._value if not local_t2p_l1143_8eebfb4069_3._state else local_t2p_l1143_8eebfb4069_3.get()
        local_t2p_l1144_c87b11c899_4 = local_t2p_l1144_c87b11c899_4._value if not local_t2p_l1144_c87b11c899_4._state else local_t2p_l1144_c87b11c899_4.get()
        local_t2p_l1145_410750a4d8_5 = local_t2p_l1145_410750a4d8_5._value if not local_t2p_l1145_410750a4d8_5._state else local_t2p_l1145_410750a4d8_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_864b58facf, unit_232313f05355, unit_ac2a4879f67a, unit_b4498f1e517c, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_864b58facf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_7 as unit_b4498f1e517c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_864b58facf = True
    try:
        value_7 = local_t2p_l1145_410750a4d8_5
        local_t2p_l1146_cfff42b6f7_7 = value_7
        value_9 = local_t2p_l1146_cfff42b6f7_7
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = _storage._equal_e18b50ad06c684(value_9, value_10)
        if value_11:
            value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l1147_0f0441cc3f_13 = value_13
            value_15 = local_t2p_l1147_0f0441cc3f_13
            value_16 = value_15
            value_12 = value_16
        else:
            value_17 = local_t2p_l1146_cfff42b6f7_7
            value_12 = value_17
        value_18 = value_12
        local_t2p_l1148_47a2de92d5_18 = value_18
        value_20 = local_t2p_l1143_8eebfb4069_3
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l1144_c87b11c899_4
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l1148_47a2de92d5_18
        value_25 = _Cell(value_24)
        def value_26(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_d48879d797(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_27 = capture0._value if not capture0._state else capture0.get()
                value_28 = _storage._copy_e18b50ad06c684(value_27, True)
                value_29 = _Cell(value_28)
                value_30 = capture1._value if not capture1._state else capture1.get()
                value_31 = _storage._copy_e18b50ad06c684(value_30, True)
                value_32 = _Cell(value_31)
                value_33 = capture2._value if not capture2._state else capture2.get()
                value_34 = _storage._copy_e18b50ad06c684(value_33, True)
                value_35 = _Cell(value_34)
                return value_26(value_29, value_32, value_35)
            return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_d48879d797, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_d48879d797), (state, capture0, capture1, capture2,))
        value_36 = value_26(value_21, value_23, value_25)
        value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(params) => {\n    const { libraryOptions, target } = params ?? {};\n    const ctx = initializeContext({ ...(libraryOptions ?? {}), target, io, processors });\n    processSchema(schema, ctx);\n    extractDefs(ctx, schema);\n    return finalize(ctx, schema);\n}", False, True, value_36, True)
        return value_37
        return None
    except _Return as returned:
        return returned.value
