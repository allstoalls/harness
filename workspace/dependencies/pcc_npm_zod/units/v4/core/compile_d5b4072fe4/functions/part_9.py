# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_9436d5aadc = False
def fn____npm_cache_packages_e149b34141797f1bdf_9436d5aadc(state, local_t2p_l439_3c123da189_0, local_t2p_l440_8d797c0d3a_1, local_t2p_l441_8510a59661_2, local_t2p_l442_981916214f_3, local_t2p_l443_7cdff1acde_4, local_t2p_l444_0c7325cf67_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9436d5aadc"
    if not _by_value:
        local_t2p_l442_981916214f_3 = local_t2p_l442_981916214f_3._value if not local_t2p_l442_981916214f_3._state else local_t2p_l442_981916214f_3.get()
        local_t2p_l443_7cdff1acde_4 = local_t2p_l443_7cdff1acde_4._value if not local_t2p_l443_7cdff1acde_4._state else local_t2p_l443_7cdff1acde_4.get()
        local_t2p_l444_0c7325cf67_5 = local_t2p_l444_0c7325cf67_5._value if not local_t2p_l444_0c7325cf67_5._state else local_t2p_l444_0c7325cf67_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9436d5aadc, unit_2fd2b32da27f, unit_31073c9e2e5f, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9436d5aadc:
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4 import types as unit_31073c9e2e5f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9436d5aadc = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "format", False, True)
        local_t2p_l445_8af2c7bced_7 = value_7
        value_9 = local_t2p_l445_8af2c7bced_7
        value_10 = local_t2p_l443_7cdff1acde_4
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "format", True)
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_11, True)
        value_13 = local_t2p_l445_8af2c7bced_7
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13, True)
        local_t2p_l446_a340583acc_14 = value_14
        local_t2p_l447_55e12650b7_15 = 6
        value_17 = None
        try:
            try:
                value_19 = local_t2p_l447_55e12650b7_15
                value_20 = value_19 == 6
                value_21 = value_20
                if value_20:
                    value_22 = local_t2p_l446_a340583acc_14
                    value_23 = "safeint"
                    value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
                    value_25 = _storage._equal_e18b50ad06c684(value_22, value_24)
                    value_21 = value_25
                if value_21:
                    def value_26():
                        nonlocal local_t2p_l442_981916214f_3, local_t2p_l443_7cdff1acde_4, local_t2p_l444_0c7325cf67_5, local_t2p_l447_55e12650b7_15
                        local_t2p_l447_55e12650b7_15 = 0
                    value_26()
                else:
                    pass
                value_27 = local_t2p_l447_55e12650b7_15
                value_28 = value_27 == 6
                value_29 = value_28
                if value_28:
                    value_30 = local_t2p_l446_a340583acc_14
                    value_31 = "int32"
                    value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
                    value_33 = _storage._equal_e18b50ad06c684(value_30, value_32)
                    value_29 = value_33
                if value_29:
                    def value_34():
                        nonlocal local_t2p_l442_981916214f_3, local_t2p_l443_7cdff1acde_4, local_t2p_l444_0c7325cf67_5, local_t2p_l447_55e12650b7_15
                        local_t2p_l447_55e12650b7_15 = 1
                    value_34()
                else:
                    pass
                value_35 = local_t2p_l447_55e12650b7_15
                value_36 = value_35 == 6
                value_37 = value_36
                if value_36:
                    value_38 = local_t2p_l446_a340583acc_14
                    value_39 = "uint32"
                    value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
                    value_41 = _storage._equal_e18b50ad06c684(value_38, value_40)
                    value_37 = value_41
                if value_37:
                    def value_42():
                        nonlocal local_t2p_l442_981916214f_3, local_t2p_l443_7cdff1acde_4, local_t2p_l444_0c7325cf67_5, local_t2p_l447_55e12650b7_15
                        local_t2p_l447_55e12650b7_15 = 2
                    value_42()
                else:
                    pass
                value_43 = local_t2p_l447_55e12650b7_15
                value_44 = value_43 == 6
                value_45 = value_44
                if value_44:
                    value_46 = local_t2p_l446_a340583acc_14
                    value_47 = "float32"
                    value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
                    value_49 = _storage._equal_e18b50ad06c684(value_46, value_48)
                    value_45 = value_49
                if value_45:
                    def value_50():
                        nonlocal local_t2p_l442_981916214f_3, local_t2p_l443_7cdff1acde_4, local_t2p_l444_0c7325cf67_5, local_t2p_l447_55e12650b7_15
                        local_t2p_l447_55e12650b7_15 = 3
                    value_50()
                else:
                    pass
                value_51 = local_t2p_l447_55e12650b7_15
                value_52 = value_51 == 6
                value_53 = value_52
                if value_52:
                    value_54 = local_t2p_l446_a340583acc_14
                    value_55 = "float64"
                    value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
                    value_57 = _storage._equal_e18b50ad06c684(value_54, value_56)
                    value_53 = value_57
                if value_53:
                    def value_58():
                        nonlocal local_t2p_l442_981916214f_3, local_t2p_l443_7cdff1acde_4, local_t2p_l444_0c7325cf67_5, local_t2p_l447_55e12650b7_15
                        local_t2p_l447_55e12650b7_15 = 4
                    value_58()
                else:
                    pass
                value_59 = local_t2p_l447_55e12650b7_15
                value_60 = value_59 == 6
                if value_60:
                    def value_61():
                        nonlocal local_t2p_l442_981916214f_3, local_t2p_l443_7cdff1acde_4, local_t2p_l444_0c7325cf67_5, local_t2p_l447_55e12650b7_15
                        local_t2p_l447_55e12650b7_15 = 5
                    value_61()
                else:
                    pass
                value_62 = local_t2p_l447_55e12650b7_15
                value_63 = value_62 <= 0
                if value_63:
                    def value_64():
                        nonlocal local_t2p_l442_981916214f_3, local_t2p_l443_7cdff1acde_4, local_t2p_l444_0c7325cf67_5, local_t2p_l447_55e12650b7_15
                        value_65 = local_t2p_l442_981916214f_3
                        local_t2p_l448_5962b1b3fa_65 = value_65
                        value_67 = local_t2p_l448_5962b1b3fa_65
                        value_68 = "write"
                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                        value_70 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_67, value_69, True)
                        local_t2p_l449_a4336b834a_70 = value_70
                        value_72 = local_t2p_l448_5962b1b3fa_65
                        value_73 = local_t2p_l449_a4336b834a_70
                        value_74 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_72, value_73, True)
                        local_t2p_l450_ac16e4845a_74 = value_74
                        value_76 = local_t2p_l450_ac16e4845a_74
                        value_77 = local_t2p_l448_5962b1b3fa_65
                        value_78 = local_t2p_l449_a4336b834a_70
                        value_79 = "if (!Number.isSafeInteger("
                        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
                        value_81 = local_t2p_l444_0c7325cf67_5
                        value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_81, True)
                        value_83 = ")) return INVALID;"
                        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
                        value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_82, value_84, True)
                        value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_80, value_85, True)
                        value_87 = _Cell(value_86)
                        value_88 = _Vector([value_87], 1)
                        local_t2p_l451_be64301109_88 = _Cell(value_88)
                        value_90 = local_t2p_l451_be64301109_88
                        value_91 = value_90
                        value_92 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_76, value_77, value_78, value_91, True)
                        value_93 = value_92
                        value_94 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_e90de72bcb._empty_0
                        raise _Thrown("_exception_1b50926a288f18", value_94, True)
                    value_64()
                else:
                    pass
                value_95 = local_t2p_l447_55e12650b7_15
                value_96 = value_95 <= 1
                if value_96:
                    def value_97():
                        nonlocal local_t2p_l442_981916214f_3, local_t2p_l443_7cdff1acde_4, local_t2p_l444_0c7325cf67_5, local_t2p_l447_55e12650b7_15
                        value_98 = local_t2p_l442_981916214f_3
                        local_t2p_l452_bb5b1c697e_98 = value_98
                        value_100 = local_t2p_l452_bb5b1c697e_98
                        value_101 = "write"
                        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_101,))
                        value_103 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_100, value_102, True)
                        local_t2p_l453_89415d9cf4_103 = value_103
                        value_105 = local_t2p_l452_bb5b1c697e_98
                        value_106 = local_t2p_l453_89415d9cf4_103
                        value_107 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_105, value_106, True)
                        local_t2p_l454_5c168e2a85_107 = value_107
                        value_109 = local_t2p_l454_5c168e2a85_107
                        value_110 = local_t2p_l452_bb5b1c697e_98
                        value_111 = local_t2p_l453_89415d9cf4_103
                        value_112 = "if (!Number.isInteger("
                        value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_112,))
                        value_114 = local_t2p_l444_0c7325cf67_5
                        value_115 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_114, True)
                        value_116 = ") || "
                        value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_116,))
                        value_118 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_115, value_117, True)
                        value_119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_113, value_118, True)
                        value_120 = local_t2p_l444_0c7325cf67_5
                        value_121 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_120, True)
                        value_122 = " < -2147483648 || "
                        value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_122,))
                        value_124 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_121, value_123, True)
                        value_125 = local_t2p_l444_0c7325cf67_5
                        value_126 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_125, True)
                        value_127 = " > 2147483647) return INVALID;"
                        value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_127,))
                        value_129 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_126, value_128, True)
                        value_130 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_124, value_129, True)
                        value_131 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_119, value_130, True)
                        value_132 = _Cell(value_131)
                        value_133 = _Vector([value_132], 1)
                        local_t2p_l455_0676711305_133 = _Cell(value_133)
                        value_135 = local_t2p_l455_0676711305_133
                        value_136 = value_135
                        value_137 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_109, value_110, value_111, value_136, True)
                        value_138 = value_137
                        value_139 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_e90de72bcb._empty_0
                        raise _Thrown("_exception_1b50926a288f18", value_139, True)
                    value_97()
                else:
                    pass
                value_140 = local_t2p_l447_55e12650b7_15
                value_141 = value_140 <= 2
                if value_141:
                    def value_142():
                        nonlocal local_t2p_l442_981916214f_3, local_t2p_l443_7cdff1acde_4, local_t2p_l444_0c7325cf67_5, local_t2p_l447_55e12650b7_15
                        value_143 = local_t2p_l442_981916214f_3
                        local_t2p_l456_b9221b7e47_143 = value_143
                        value_145 = local_t2p_l456_b9221b7e47_143
                        value_146 = "write"
                        value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_146,))
                        value_148 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_145, value_147, True)
                        local_t2p_l457_5c93c63624_148 = value_148
                        value_150 = local_t2p_l456_b9221b7e47_143
                        value_151 = local_t2p_l457_5c93c63624_148
                        value_152 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_150, value_151, True)
                        local_t2p_l458_738c2d6f83_152 = value_152
                        value_154 = local_t2p_l458_738c2d6f83_152
                        value_155 = local_t2p_l456_b9221b7e47_143
                        value_156 = local_t2p_l457_5c93c63624_148
                        value_157 = "if (!Number.isInteger("
                        value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_157,))
                        value_159 = local_t2p_l444_0c7325cf67_5
                        value_160 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_159, True)
                        value_161 = ") || "
                        value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_161,))
                        value_163 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_160, value_162, True)
                        value_164 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_158, value_163, True)
                        value_165 = local_t2p_l444_0c7325cf67_5
                        value_166 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_165, True)
                        value_167 = " < 0 || "
                        value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_167,))
                        value_169 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_166, value_168, True)
                        value_170 = local_t2p_l444_0c7325cf67_5
                        value_171 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_170, True)
                        value_172 = " > 4294967295) return INVALID;"
                        value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_172,))
                        value_174 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_171, value_173, True)
                        value_175 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_169, value_174, True)
                        value_176 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_164, value_175, True)
                        value_177 = _Cell(value_176)
                        value_178 = _Vector([value_177], 1)
                        local_t2p_l459_f025a8fe43_178 = _Cell(value_178)
                        value_180 = local_t2p_l459_f025a8fe43_178
                        value_181 = value_180
                        value_182 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_154, value_155, value_156, value_181, True)
                        value_183 = value_182
                        value_184 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_e90de72bcb._empty_0
                        raise _Thrown("_exception_1b50926a288f18", value_184, True)
                    value_142()
                else:
                    pass
                value_185 = local_t2p_l447_55e12650b7_15
                value_186 = value_185 <= 3
                if value_186:
                    def value_187():
                        nonlocal local_t2p_l442_981916214f_3, local_t2p_l443_7cdff1acde_4, local_t2p_l444_0c7325cf67_5, local_t2p_l447_55e12650b7_15
                        value_188 = local_t2p_l442_981916214f_3
                        local_t2p_l460_9b507ad7c4_188 = value_188
                        value_190 = local_t2p_l460_9b507ad7c4_188
                        value_191 = "write"
                        value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_191,))
                        value_193 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_190, value_192, True)
                        local_t2p_l461_2459c399db_193 = value_193
                        value_195 = local_t2p_l460_9b507ad7c4_188
                        value_196 = local_t2p_l461_2459c399db_193
                        value_197 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_195, value_196, True)
                        local_t2p_l462_8dbc4a143e_197 = value_197
                        value_199 = local_t2p_l462_8dbc4a143e_197
                        value_200 = local_t2p_l460_9b507ad7c4_188
                        value_201 = local_t2p_l461_2459c399db_193
                        value_202 = "if (!Number.isFinite("
                        value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_202,))
                        value_204 = local_t2p_l444_0c7325cf67_5
                        value_205 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_204, True)
                        value_206 = ") || "
                        value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_206,))
                        value_208 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_205, value_207, True)
                        value_209 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_203, value_208, True)
                        value_210 = local_t2p_l444_0c7325cf67_5
                        value_211 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_210, True)
                        value_212 = " < -3.4028234663852886e38 || "
                        value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_212,))
                        value_214 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_211, value_213, True)
                        value_215 = local_t2p_l444_0c7325cf67_5
                        value_216 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_215, True)
                        value_217 = " > 3.4028234663852886e38) return INVALID;"
                        value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_217,))
                        value_219 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_216, value_218, True)
                        value_220 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_214, value_219, True)
                        value_221 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_209, value_220, True)
                        value_222 = _Cell(value_221)
                        value_223 = _Vector([value_222], 1)
                        local_t2p_l463_04970c883d_223 = _Cell(value_223)
                        value_225 = local_t2p_l463_04970c883d_223
                        value_226 = value_225
                        value_227 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_199, value_200, value_201, value_226, True)
                        value_228 = value_227
                        value_229 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_e90de72bcb._empty_0
                        raise _Thrown("_exception_1b50926a288f18", value_229, True)
                    value_187()
                else:
                    pass
                value_230 = local_t2p_l447_55e12650b7_15
                value_231 = value_230 <= 4
                if value_231:
                    def value_232():
                        nonlocal local_t2p_l442_981916214f_3, local_t2p_l443_7cdff1acde_4, local_t2p_l444_0c7325cf67_5, local_t2p_l447_55e12650b7_15
                        value_233 = local_t2p_l442_981916214f_3
                        local_t2p_l464_06b95a23fa_233 = value_233
                        value_235 = local_t2p_l464_06b95a23fa_233
                        value_236 = "write"
                        value_237 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_236,))
                        value_238 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_235, value_237, True)
                        local_t2p_l465_674f3ec0aa_238 = value_238
                        value_240 = local_t2p_l464_06b95a23fa_233
                        value_241 = local_t2p_l465_674f3ec0aa_238
                        value_242 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_240, value_241, True)
                        local_t2p_l466_b2a921a891_242 = value_242
                        value_244 = local_t2p_l466_b2a921a891_242
                        value_245 = local_t2p_l464_06b95a23fa_233
                        value_246 = local_t2p_l465_674f3ec0aa_238
                        value_247 = "if (!Number.isFinite("
                        value_248 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_247,))
                        value_249 = local_t2p_l444_0c7325cf67_5
                        value_250 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_249, True)
                        value_251 = ")) return INVALID;"
                        value_252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_251,))
                        value_253 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_250, value_252, True)
                        value_254 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_248, value_253, True)
                        value_255 = _Cell(value_254)
                        value_256 = _Vector([value_255], 1)
                        local_t2p_l467_77efe3b9a4_256 = _Cell(value_256)
                        value_258 = local_t2p_l467_77efe3b9a4_256
                        value_259 = value_258
                        value_260 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_244, value_245, value_246, value_259, True)
                        value_261 = value_260
                        value_262 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_e90de72bcb._empty_0
                        raise _Thrown("_exception_1b50926a288f18", value_262, True)
                    value_232()
                else:
                    pass
                value_263 = local_t2p_l447_55e12650b7_15
                value_264 = value_263 <= 5
                if value_264:
                    def value_265():
                        nonlocal local_t2p_l442_981916214f_3, local_t2p_l443_7cdff1acde_4, local_t2p_l444_0c7325cf67_5, local_t2p_l447_55e12650b7_15
                        value_266 = local_t2p_l445_8af2c7bced_7
                        value_267 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_266, True)
                        value_268 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_269 = value_268
                        value_270 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb
                        value_270 = value_270._value if not value_270._state else value_270.get()
                        value_271 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_270, "ZodCompileUnsupportedError", True)
                        value_272 = "number format "
                        value_273 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_272,))
                        value_274 = local_t2p_l445_8af2c7bced_7
                        value_275 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_274, True)
                        value_276 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_275, True)
                        value_277 = ""
                        value_278 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_277,))
                        value_279 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_276, value_278, True)
                        value_280 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_273, value_279, True)
                        value_281 = _Cell(value_280)
                        value_282 = _Vector([value_281], 1)
                        local_t2p_l468_2160f67ed6_282 = _Cell(value_282)
                        value_284 = local_t2p_l468_2160f67ed6_282
                        value_285 = value_284
                        value_286 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_271, value_285, True)
                        raise _Thrown("_exception_e18b50ad06c684", value_286, True)
                    value_265()
                else:
                    pass
            except _Thrown as value_18:
                if value_18.type_key == "_exception_1b50926a288f18":
                    local_t2p_l469_aa49a37ac2_286 = _Cell(value_18.value)
                else:
                    raise
        except BaseException as value_18:
            value_17 = value_18
        if not isinstance(value_17, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_17):
                    pass
            except BaseException as value_18:
                value_17 = value_18
        if value_17 is not None:
            raise value_17
        value_288 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_288)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0db58c3e12 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0db58c3e12(state, local_t2p_l791_77a3dcc44d_0, local_t2p_l792_e80decd9ae_1, local_t2p_l793_344a959441_2, local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0db58c3e12"
    if not _by_value:
        local_t2p_l794_27b0d47a26_3 = local_t2p_l794_27b0d47a26_3._value if not local_t2p_l794_27b0d47a26_3._state else local_t2p_l794_27b0d47a26_3.get()
        local_t2p_l795_04ea3e215e_4 = local_t2p_l795_04ea3e215e_4._value if not local_t2p_l795_04ea3e215e_4._state else local_t2p_l795_04ea3e215e_4.get()
        local_t2p_l796_5bc983b448_5 = local_t2p_l796_5bc983b448_5._value if not local_t2p_l796_5bc983b448_5._state else local_t2p_l796_5bc983b448_5.get()
        local_t2p_l797_4bfa0013d6_6 = local_t2p_l797_4bfa0013d6_6._value if not local_t2p_l797_4bfa0013d6_6._state else local_t2p_l797_4bfa0013d6_6.get()
        local_t2p_l798_4cfe301086_7 = local_t2p_l798_4cfe301086_7._value if not local_t2p_l798_4cfe301086_7._state else local_t2p_l798_4cfe301086_7.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0db58c3e12, unit_00ad6fb9aff2, unit_116b1926e7a0, unit_20d5a04e0279, unit_2fd2b32da27f, unit_3096248fcb8f, unit_31073c9e2e5f, unit_444b26dc5b65, unit_51fda80c043a, unit_67ea2f6cc884, unit_71e806ae5b9b, unit_73e301235121, unit_7b3fe7ddb961, unit_932fa0dc201b, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b0a1f694f5e0, unit_b33c606c9e38, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_d8c8de904049, unit_e96060603661, unit_f8e191a28db2, unit_fa6768f26563, unit_ffbe78d6f837
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0db58c3e12:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_f as unit_00ad6fb9aff2
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_6 as unit_116b1926e7a0
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_e as unit_20d5a04e0279
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_5 as unit_3096248fcb8f
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4 import types as unit_31073c9e2e5f
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_b as unit_444b26dc5b65
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_4 as unit_71e806ae5b9b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_0 as unit_932fa0dc201b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_1 as unit_b0a1f694f5e0
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_7 as unit_d8c8de904049
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_8 as unit_e96060603661
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_3 as unit_f8e191a28db2
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_a as unit_ffbe78d6f837
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0db58c3e12 = True
    try:
        value_9 = local_t2p_l798_4cfe301086_7
        local_t2p_l799_63244c57b8_9 = value_9
        value_11 = local_t2p_l799_63244c57b8_9
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = _storage._equal_e18b50ad06c684(value_11, value_12)
        if value_13:
            value_15 = True
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
            value_14 = value_16
        else:
            value_17 = local_t2p_l799_63244c57b8_9
            value_14 = value_17
        value_18 = value_14
        local_t2p_l800_01416cdfca_18 = value_18
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "def", False, True)
        local_t2p_l801_04995216b3_20 = value_20
        value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "type", False, True)
        local_t2p_l802_ff0ab0d4d6_22 = value_22
        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "buildsValue", False, True)
        local_t2p_l803_d977491218_24 = value_24
        value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "typeAccessor", True, True)
        local_t2p_l804_35ac0914a3_26 = value_26
        value_28 = local_t2p_l801_04995216b3_20
        value_29 = local_t2p_l796_5bc983b448_5
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, "_zod", True)
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, "def", True)
        value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_28, value_31, True)
        value_33 = local_t2p_l802_ff0ab0d4d6_22
        value_34 = local_t2p_l801_04995216b3_20
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34, True)
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, "type", True)
        value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_33, value_36, True)
        value_38 = local_t2p_l801_04995216b3_20
        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38, True)
        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, "coerce", True)
        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_40, True)
        if value_41:
            value_42 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb
            value_42 = value_42._value if not value_42._state else value_42.get()
            value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_42, "ZodCompileUnsupportedError", True)
            value_44 = "coercion (z.coerce."
            value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
            value_46 = local_t2p_l802_ff0ab0d4d6_22
            value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46, True)
            value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_47, True)
            value_49 = "())"
            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
            value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_48, value_50, True)
            value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_45, value_51, True)
            value_53 = _Cell(value_52)
            value_54 = _Vector([value_53], 1)
            local_t2p_l805_7b21692dbc_54 = _Cell(value_54)
            value_56 = local_t2p_l805_7b21692dbc_54
            value_57 = value_56
            value_58 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_43, value_57, True)
            raise _Thrown("_exception_e18b50ad06c684", value_58, True)
        else:
            pass
        value_59 = local_t2p_l803_d977491218_24
        value_60 = local_t2p_l800_01416cdfca_18
        local_t2p_l806_16615175a1_60 = value_60
        value_62 = local_t2p_l806_16615175a1_60
        value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_62, True)
        if value_63:
            value_65 = local_t2p_l806_16615175a1_60
            value_64 = value_65
        else:
            value_66 = local_t2p_l801_04995216b3_20
            value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66, True)
            value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_67, "checks", True)
            local_t2p_l807_11a7516021_68 = value_68
            value_70 = local_t2p_l807_11a7516021_68
            value_71 = value_70.tag
            value_72 = value_71 == 0
            value_73 = value_72
            if not value_72:
                value_74 = local_t2p_l807_11a7516021_68
                value_75 = value_74.tag
                value_76 = value_75 == 1
                value_73 = value_76
            if value_73:
                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_77 = value_78
            else:
                value_79 = local_t2p_l807_11a7516021_68
                value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_79, "length", True)
                value_77 = value_80
            value_81 = value_77
            value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_81, True)
            value_83 = not (value_82)
            value_84 = value_83
            value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_84,))
            value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_85, True)
            value_87 = not (value_86)
            value_88 = value_87
            value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_88,))
            value_64 = value_89
        value_90 = value_64
        value_91 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_59, value_90, True)
        value_92 = local_t2p_l804_35ac0914a3_26
        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_94 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_92, value_93, True)
        value_95 = local_t2p_l802_ff0ab0d4d6_22
        value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_95, True)
        local_t2p_l808_fcfd6368a8_96 = value_96
        local_t2p_l809_89e6ac0d34_97 = 38
        value_99 = None
        try:
            try:
                value_101 = local_t2p_l809_89e6ac0d34_97
                value_102 = value_101 == 38
                value_103 = value_102
                if value_102:
                    value_104 = local_t2p_l808_fcfd6368a8_96
                    value_105 = "string"
                    value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
                    value_107 = _storage._equal_e18b50ad06c684(value_104, value_106)
                    value_103 = value_107
                if value_103:
                    def value_108():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 0
                    value_108()
                else:
                    pass
                value_109 = local_t2p_l809_89e6ac0d34_97
                value_110 = value_109 == 38
                value_111 = value_110
                if value_110:
                    value_112 = local_t2p_l808_fcfd6368a8_96
                    value_113 = "number"
                    value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_113,))
                    value_115 = _storage._equal_e18b50ad06c684(value_112, value_114)
                    value_111 = value_115
                if value_111:
                    def value_116():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 1
                    value_116()
                else:
                    pass
                value_117 = local_t2p_l809_89e6ac0d34_97
                value_118 = value_117 == 38
                value_119 = value_118
                if value_118:
                    value_120 = local_t2p_l808_fcfd6368a8_96
                    value_121 = "boolean"
                    value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_121,))
                    value_123 = _storage._equal_e18b50ad06c684(value_120, value_122)
                    value_119 = value_123
                if value_119:
                    def value_124():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 2
                    value_124()
                else:
                    pass
                value_125 = local_t2p_l809_89e6ac0d34_97
                value_126 = value_125 == 38
                value_127 = value_126
                if value_126:
                    value_128 = local_t2p_l808_fcfd6368a8_96
                    value_129 = "bigint"
                    value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_129,))
                    value_131 = _storage._equal_e18b50ad06c684(value_128, value_130)
                    value_127 = value_131
                if value_127:
                    def value_132():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 3
                    value_132()
                else:
                    pass
                value_133 = local_t2p_l809_89e6ac0d34_97
                value_134 = value_133 == 38
                value_135 = value_134
                if value_134:
                    value_136 = local_t2p_l808_fcfd6368a8_96
                    value_137 = "symbol"
                    value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_137,))
                    value_139 = _storage._equal_e18b50ad06c684(value_136, value_138)
                    value_135 = value_139
                if value_135:
                    def value_140():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 4
                    value_140()
                else:
                    pass
                value_141 = local_t2p_l809_89e6ac0d34_97
                value_142 = value_141 == 38
                value_143 = value_142
                if value_142:
                    value_144 = local_t2p_l808_fcfd6368a8_96
                    value_145 = "undefined"
                    value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_145,))
                    value_147 = _storage._equal_e18b50ad06c684(value_144, value_146)
                    value_143 = value_147
                if value_143:
                    def value_148():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 5
                    value_148()
                else:
                    pass
                value_149 = local_t2p_l809_89e6ac0d34_97
                value_150 = value_149 == 38
                value_151 = value_150
                if value_150:
                    value_152 = local_t2p_l808_fcfd6368a8_96
                    value_153 = "null"
                    value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
                    value_155 = _storage._equal_e18b50ad06c684(value_152, value_154)
                    value_151 = value_155
                if value_151:
                    def value_156():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 6
                    value_156()
                else:
                    pass
                value_157 = local_t2p_l809_89e6ac0d34_97
                value_158 = value_157 == 38
                value_159 = value_158
                if value_158:
                    value_160 = local_t2p_l808_fcfd6368a8_96
                    value_161 = "any"
                    value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_161,))
                    value_163 = _storage._equal_e18b50ad06c684(value_160, value_162)
                    value_159 = value_163
                if value_159:
                    def value_164():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 7
                    value_164()
                else:
                    pass
                value_165 = local_t2p_l809_89e6ac0d34_97
                value_166 = value_165 == 38
                value_167 = value_166
                if value_166:
                    value_168 = local_t2p_l808_fcfd6368a8_96
                    value_169 = "unknown"
                    value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_169,))
                    value_171 = _storage._equal_e18b50ad06c684(value_168, value_170)
                    value_167 = value_171
                if value_167:
                    def value_172():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 8
                    value_172()
                else:
                    pass
                value_173 = local_t2p_l809_89e6ac0d34_97
                value_174 = value_173 == 38
                value_175 = value_174
                if value_174:
                    value_176 = local_t2p_l808_fcfd6368a8_96
                    value_177 = "never"
                    value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_177,))
                    value_179 = _storage._equal_e18b50ad06c684(value_176, value_178)
                    value_175 = value_179
                if value_175:
                    def value_180():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 9
                    value_180()
                else:
                    pass
                value_181 = local_t2p_l809_89e6ac0d34_97
                value_182 = value_181 == 38
                value_183 = value_182
                if value_182:
                    value_184 = local_t2p_l808_fcfd6368a8_96
                    value_185 = "void"
                    value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_185,))
                    value_187 = _storage._equal_e18b50ad06c684(value_184, value_186)
                    value_183 = value_187
                if value_183:
                    def value_188():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 10
                    value_188()
                else:
                    pass
                value_189 = local_t2p_l809_89e6ac0d34_97
                value_190 = value_189 == 38
                value_191 = value_190
                if value_190:
                    value_192 = local_t2p_l808_fcfd6368a8_96
                    value_193 = "nan"
                    value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_193,))
                    value_195 = _storage._equal_e18b50ad06c684(value_192, value_194)
                    value_191 = value_195
                if value_191:
                    def value_196():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 11
                    value_196()
                else:
                    pass
                value_197 = local_t2p_l809_89e6ac0d34_97
                value_198 = value_197 == 38
                value_199 = value_198
                if value_198:
                    value_200 = local_t2p_l808_fcfd6368a8_96
                    value_201 = "date"
                    value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_201,))
                    value_203 = _storage._equal_e18b50ad06c684(value_200, value_202)
                    value_199 = value_203
                if value_199:
                    def value_204():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 12
                    value_204()
                else:
                    pass
                value_205 = local_t2p_l809_89e6ac0d34_97
                value_206 = value_205 == 38
                value_207 = value_206
                if value_206:
                    value_208 = local_t2p_l808_fcfd6368a8_96
                    value_209 = "object"
                    value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_209,))
                    value_211 = _storage._equal_e18b50ad06c684(value_208, value_210)
                    value_207 = value_211
                if value_207:
                    def value_212():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 13
                    value_212()
                else:
                    pass
                value_213 = local_t2p_l809_89e6ac0d34_97
                value_214 = value_213 == 38
                value_215 = value_214
                if value_214:
                    value_216 = local_t2p_l808_fcfd6368a8_96
                    value_217 = "optional"
                    value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_217,))
                    value_219 = _storage._equal_e18b50ad06c684(value_216, value_218)
                    value_215 = value_219
                if value_215:
                    def value_220():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 14
                    value_220()
                else:
                    pass
                value_221 = local_t2p_l809_89e6ac0d34_97
                value_222 = value_221 == 38
                value_223 = value_222
                if value_222:
                    value_224 = local_t2p_l808_fcfd6368a8_96
                    value_225 = "nullable"
                    value_226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_225,))
                    value_227 = _storage._equal_e18b50ad06c684(value_224, value_226)
                    value_223 = value_227
                if value_223:
                    def value_228():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 15
                    value_228()
                else:
                    pass
                value_229 = local_t2p_l809_89e6ac0d34_97
                value_230 = value_229 == 38
                value_231 = value_230
                if value_230:
                    value_232 = local_t2p_l808_fcfd6368a8_96
                    value_233 = "array"
                    value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_233,))
                    value_235 = _storage._equal_e18b50ad06c684(value_232, value_234)
                    value_231 = value_235
                if value_231:
                    def value_236():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 16
                    value_236()
                else:
                    pass
                value_237 = local_t2p_l809_89e6ac0d34_97
                value_238 = value_237 == 38
                value_239 = value_238
                if value_238:
                    value_240 = local_t2p_l808_fcfd6368a8_96
                    value_241 = "literal"
                    value_242 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_241,))
                    value_243 = _storage._equal_e18b50ad06c684(value_240, value_242)
                    value_239 = value_243
                if value_239:
                    def value_244():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 17
                    value_244()
                else:
                    pass
                value_245 = local_t2p_l809_89e6ac0d34_97
                value_246 = value_245 == 38
                value_247 = value_246
                if value_246:
                    value_248 = local_t2p_l808_fcfd6368a8_96
                    value_249 = "enum"
                    value_250 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_249,))
                    value_251 = _storage._equal_e18b50ad06c684(value_248, value_250)
                    value_247 = value_251
                if value_247:
                    def value_252():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 18
                    value_252()
                else:
                    pass
                value_253 = local_t2p_l809_89e6ac0d34_97
                value_254 = value_253 == 38
                value_255 = value_254
                if value_254:
                    value_256 = local_t2p_l808_fcfd6368a8_96
                    value_257 = "readonly"
                    value_258 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_257,))
                    value_259 = _storage._equal_e18b50ad06c684(value_256, value_258)
                    value_255 = value_259
                if value_255:
                    def value_260():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 19
                    value_260()
                else:
                    pass
                value_261 = local_t2p_l809_89e6ac0d34_97
                value_262 = value_261 == 38
                value_263 = value_262
                if value_262:
                    value_264 = local_t2p_l808_fcfd6368a8_96
                    value_265 = "success"
                    value_266 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_265,))
                    value_267 = _storage._equal_e18b50ad06c684(value_264, value_266)
                    value_263 = value_267
                if value_263:
                    def value_268():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 20
                    value_268()
                else:
                    pass
                value_269 = local_t2p_l809_89e6ac0d34_97
                value_270 = value_269 == 38
                value_271 = value_270
                if value_270:
                    value_272 = local_t2p_l808_fcfd6368a8_96
                    value_273 = "default"
                    value_274 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_273,))
                    value_275 = _storage._equal_e18b50ad06c684(value_272, value_274)
                    value_271 = value_275
                if value_271:
                    def value_276():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 21
                    value_276()
                else:
                    pass
                value_277 = local_t2p_l809_89e6ac0d34_97
                value_278 = value_277 == 38
                value_279 = value_278
                if value_278:
                    value_280 = local_t2p_l808_fcfd6368a8_96
                    value_281 = "prefault"
                    value_282 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_281,))
                    value_283 = _storage._equal_e18b50ad06c684(value_280, value_282)
                    value_279 = value_283
                if value_279:
                    def value_284():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 22
                    value_284()
                else:
                    pass
                value_285 = local_t2p_l809_89e6ac0d34_97
                value_286 = value_285 == 38
                value_287 = value_286
                if value_286:
                    value_288 = local_t2p_l808_fcfd6368a8_96
                    value_289 = "nonoptional"
                    value_290 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_289,))
                    value_291 = _storage._equal_e18b50ad06c684(value_288, value_290)
                    value_287 = value_291
                if value_287:
                    def value_292():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 23
                    value_292()
                else:
                    pass
                value_293 = local_t2p_l809_89e6ac0d34_97
                value_294 = value_293 == 38
                value_295 = value_294
                if value_294:
                    value_296 = local_t2p_l808_fcfd6368a8_96
                    value_297 = "tuple"
                    value_298 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_297,))
                    value_299 = _storage._equal_e18b50ad06c684(value_296, value_298)
                    value_295 = value_299
                if value_295:
                    def value_300():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 24
                    value_300()
                else:
                    pass
                value_301 = local_t2p_l809_89e6ac0d34_97
                value_302 = value_301 == 38
                value_303 = value_302
                if value_302:
                    value_304 = local_t2p_l808_fcfd6368a8_96
                    value_305 = "union"
                    value_306 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_305,))
                    value_307 = _storage._equal_e18b50ad06c684(value_304, value_306)
                    value_303 = value_307
                if value_303:
                    def value_308():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 25
                    value_308()
                else:
                    pass
                value_309 = local_t2p_l809_89e6ac0d34_97
                value_310 = value_309 == 38
                value_311 = value_310
                if value_310:
                    value_312 = local_t2p_l808_fcfd6368a8_96
                    value_313 = "intersection"
                    value_314 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_313,))
                    value_315 = _storage._equal_e18b50ad06c684(value_312, value_314)
                    value_311 = value_315
                if value_311:
                    def value_316():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 26
                    value_316()
                else:
                    pass
                value_317 = local_t2p_l809_89e6ac0d34_97
                value_318 = value_317 == 38
                value_319 = value_318
                if value_318:
                    value_320 = local_t2p_l808_fcfd6368a8_96
                    value_321 = "record"
                    value_322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_321,))
                    value_323 = _storage._equal_e18b50ad06c684(value_320, value_322)
                    value_319 = value_323
                if value_319:
                    def value_324():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 27
                    value_324()
                else:
                    pass
                value_325 = local_t2p_l809_89e6ac0d34_97
                value_326 = value_325 == 38
                value_327 = value_326
                if value_326:
                    value_328 = local_t2p_l808_fcfd6368a8_96
                    value_329 = "map"
                    value_330 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_329,))
                    value_331 = _storage._equal_e18b50ad06c684(value_328, value_330)
                    value_327 = value_331
                if value_327:
                    def value_332():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 28
                    value_332()
                else:
                    pass
                value_333 = local_t2p_l809_89e6ac0d34_97
                value_334 = value_333 == 38
                value_335 = value_334
                if value_334:
                    value_336 = local_t2p_l808_fcfd6368a8_96
                    value_337 = "set"
                    value_338 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_337,))
                    value_339 = _storage._equal_e18b50ad06c684(value_336, value_338)
                    value_335 = value_339
                if value_335:
                    def value_340():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 29
                    value_340()
                else:
                    pass
                value_341 = local_t2p_l809_89e6ac0d34_97
                value_342 = value_341 == 38
                value_343 = value_342
                if value_342:
                    value_344 = local_t2p_l808_fcfd6368a8_96
                    value_345 = "file"
                    value_346 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_345,))
                    value_347 = _storage._equal_e18b50ad06c684(value_344, value_346)
                    value_343 = value_347
                if value_343:
                    def value_348():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 30
                    value_348()
                else:
                    pass
                value_349 = local_t2p_l809_89e6ac0d34_97
                value_350 = value_349 == 38
                value_351 = value_350
                if value_350:
                    value_352 = local_t2p_l808_fcfd6368a8_96
                    value_353 = "template_literal"
                    value_354 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_353,))
                    value_355 = _storage._equal_e18b50ad06c684(value_352, value_354)
                    value_351 = value_355
                if value_351:
                    def value_356():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 31
                    value_356()
                else:
                    pass
                value_357 = local_t2p_l809_89e6ac0d34_97
                value_358 = value_357 == 38
                value_359 = value_358
                if value_358:
                    value_360 = local_t2p_l808_fcfd6368a8_96
                    value_361 = "lazy"
                    value_362 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_361,))
                    value_363 = _storage._equal_e18b50ad06c684(value_360, value_362)
                    value_359 = value_363
                if value_359:
                    def value_364():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 32
                    value_364()
                else:
                    pass
                value_365 = local_t2p_l809_89e6ac0d34_97
                value_366 = value_365 == 38
                value_367 = value_366
                if value_366:
                    value_368 = local_t2p_l808_fcfd6368a8_96
                    value_369 = "pipe"
                    value_370 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_369,))
                    value_371 = _storage._equal_e18b50ad06c684(value_368, value_370)
                    value_367 = value_371
                if value_367:
                    def value_372():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 33
                    value_372()
                else:
                    pass
                value_373 = local_t2p_l809_89e6ac0d34_97
                value_374 = value_373 == 38
                value_375 = value_374
                if value_374:
                    value_376 = local_t2p_l808_fcfd6368a8_96
                    value_377 = "custom"
                    value_378 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_377,))
                    value_379 = _storage._equal_e18b50ad06c684(value_376, value_378)
                    value_375 = value_379
                if value_375:
                    def value_380():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 34
                    value_380()
                else:
                    pass
                value_381 = local_t2p_l809_89e6ac0d34_97
                value_382 = value_381 == 38
                value_383 = value_382
                if value_382:
                    value_384 = local_t2p_l808_fcfd6368a8_96
                    value_385 = "transform"
                    value_386 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_385,))
                    value_387 = _storage._equal_e18b50ad06c684(value_384, value_386)
                    value_383 = value_387
                if value_383:
                    def value_388():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 35
                    value_388()
                else:
                    pass
                value_389 = local_t2p_l809_89e6ac0d34_97
                value_390 = value_389 == 38
                value_391 = value_390
                if value_390:
                    value_392 = local_t2p_l808_fcfd6368a8_96
                    value_393 = "catch"
                    value_394 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_393,))
                    value_395 = _storage._equal_e18b50ad06c684(value_392, value_394)
                    value_391 = value_395
                if value_391:
                    def value_396():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 36
                    value_396()
                else:
                    pass
                value_397 = local_t2p_l809_89e6ac0d34_97
                value_398 = value_397 == 38
                if value_398:
                    def value_399():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        local_t2p_l809_89e6ac0d34_97 = 37
                    value_399()
                else:
                    pass
                value_400 = local_t2p_l809_89e6ac0d34_97
                value_401 = value_400 <= 0
                if value_401:
                    def value_402():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        def value_403():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_6871d386c1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_403()
                            return _Function(unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_6871d386c1, invoke, clone, state._function_code(unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_6871d386c1), (state, ))
                        value_404 = value_403()
                        value_405 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:40113", "generateStringCheck", 4.0, "function generateStringCheck(doc, ctx, schema, accessor, needsValue = true) {\n    doc.write(`if (typeof ${accessor} !== \"string\") return INVALID;`);\n    // z.email() carries its format on the def, z.string().email() in def.checks; both route here so the format table has no second copy to drift from.\n    const def = schema._zod.def;\n    if (def.format === undefined)\n        return accessor;\n    return generateStringFormatCheck(doc, ctx, def, accessor, needsValue);\n}", True, True, value_404, True)
                        value_406 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_407 = local_t2p_l794_27b0d47a26_3
                        value_408 = _Cell(value_407)
                        value_409 = local_t2p_l795_04ea3e215e_4
                        value_410 = _Cell(value_409)
                        value_411 = local_t2p_l796_5bc983b448_5
                        value_412 = _Cell(value_411)
                        value_413 = local_t2p_l797_4bfa0013d6_6
                        value_414 = _Cell(value_413)
                        value_415 = local_t2p_l803_d977491218_24
                        value_416 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_415, True)
                        value_417 = _Cell(value_416)
                        value_418 = _Vector([value_408, value_410, value_412, value_414, value_417], 5)
                        local_t2p_l810_81e3dd0f30_418 = _Cell(value_418)
                        value_420 = local_t2p_l810_81e3dd0f30_418
                        value_421 = value_420
                        value_422 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_405, value_406, value_421, "generateStringCheck", True, True)
                        local_t2p_l811_dbc73851c1_422 = value_422
                        value_424 = local_t2p_l804_35ac0914a3_26
                        value_425 = local_t2p_l811_dbc73851c1_422
                        value_426 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_424, value_425, True)
                        value_427 = local_t2p_l811_dbc73851c1_422
                        value_428 = value_427
                        value_429 = value_428
                        value_430 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_430, True)
                    value_402()
                else:
                    pass
                value_431 = local_t2p_l809_89e6ac0d34_97
                value_432 = value_431 <= 1
                if value_432:
                    def value_433():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        def value_434():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_2bfc32315b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_434()
                            return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_2bfc32315b, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_2bfc32315b), (state, ))
                        value_435 = value_434()
                        value_436 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:40583", "generateNumberCheck", 3.0, "function generateNumberCheck(doc, schema, accessor) {\n    // Runtime z.number() rejects NaN and ±Infinity. Number.isFinite covers both.\n    doc.write(`if (typeof ${accessor} !== \"number\" || !Number.isFinite(${accessor})) return INVALID;`);\n    // Mini factories like z.int(), z.int32(), z.uint32(), z.float32() bake a number_format check into the schema def itself (not into def.checks). Apply the same constraint here.\n    const def = schema._zod.def;\n    if (def.check === \"number_format\" && def.format) {\n        generateNumberFormatCheck(doc, { format: def.format }, accessor);\n    }\n    return accessor;\n}", True, True, value_435, True)
                        value_437 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_438 = local_t2p_l794_27b0d47a26_3
                        value_439 = _Cell(value_438)
                        value_440 = local_t2p_l796_5bc983b448_5
                        value_441 = _Cell(value_440)
                        value_442 = local_t2p_l797_4bfa0013d6_6
                        value_443 = _Cell(value_442)
                        value_444 = _Vector([value_439, value_441, value_443], 3)
                        local_t2p_l812_8be75d12a9_444 = _Cell(value_444)
                        value_446 = local_t2p_l812_8be75d12a9_444
                        value_447 = value_446
                        value_448 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_436, value_437, value_447, "generateNumberCheck", True, True)
                        local_t2p_l813_c80be2be52_448 = value_448
                        value_450 = local_t2p_l804_35ac0914a3_26
                        value_451 = local_t2p_l813_c80be2be52_448
                        value_452 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_450, value_451, True)
                        value_453 = local_t2p_l813_c80be2be52_448
                        value_454 = value_453
                        value_455 = value_454
                        value_456 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_456, True)
                    value_433()
                else:
                    pass
                value_457 = local_t2p_l809_89e6ac0d34_97
                value_458 = value_457 <= 2
                if value_458:
                    def value_459():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        def value_460():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_d83ad1d60e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_460()
                            return _Function(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_d83ad1d60e, invoke, clone, state._function_code(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_d83ad1d60e), (state, ))
                        value_461 = value_460()
                        value_462 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:41195", "generateBooleanCheck", 2.0, "function generateBooleanCheck(doc, accessor) {\n    doc.write(`if (typeof ${accessor} !== \"boolean\") return INVALID;`);\n    return accessor;\n}", True, True, value_461, True)
                        value_463 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_464 = local_t2p_l794_27b0d47a26_3
                        value_465 = _Cell(value_464)
                        value_466 = local_t2p_l797_4bfa0013d6_6
                        value_467 = _Cell(value_466)
                        value_468 = _Vector([value_465, value_467], 2)
                        local_t2p_l814_96e50a172b_468 = _Cell(value_468)
                        value_470 = local_t2p_l814_96e50a172b_468
                        value_471 = value_470
                        value_472 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_462, value_463, value_471, "generateBooleanCheck", True, True)
                        local_t2p_l815_2b5c5f8886_472 = value_472
                        value_474 = local_t2p_l804_35ac0914a3_26
                        value_475 = local_t2p_l815_2b5c5f8886_472
                        value_476 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_474, value_475, True)
                        value_477 = local_t2p_l815_2b5c5f8886_472
                        value_478 = value_477
                        value_479 = value_478
                        value_480 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_480, True)
                    value_459()
                else:
                    pass
                value_481 = local_t2p_l809_89e6ac0d34_97
                value_482 = value_481 <= 3
                if value_482:
                    def value_483():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        def value_484():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_57d50acb79(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_484()
                            return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_57d50acb79, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_57d50acb79), (state, ))
                        value_485 = value_484()
                        value_486 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:41337", "generateBigIntCheck", 3.0, "function generateBigIntCheck(doc, schema, accessor) {\n    doc.write(`if (typeof ${accessor} !== \"bigint\") return INVALID;`);\n    // Handle bigint format (int64, uint64) directly on the schema def\n    const def = schema._zod.def;\n    if (def.format) {\n        switch (def.format) {\n            case \"int64\":\n                doc.write(`if (${accessor} < -9223372036854775808n || ${accessor} > 9223372036854775807n) return INVALID;`);\n                break;\n            case \"uint64\":\n                doc.write(`if (${accessor} < 0n || ${accessor} > 18446744073709551615n) return INVALID;`);\n                break;\n        }\n    }\n    return accessor;\n}", True, True, value_485, True)
                        value_487 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_488 = local_t2p_l794_27b0d47a26_3
                        value_489 = _Cell(value_488)
                        value_490 = local_t2p_l796_5bc983b448_5
                        value_491 = _Cell(value_490)
                        value_492 = local_t2p_l797_4bfa0013d6_6
                        value_493 = _Cell(value_492)
                        value_494 = _Vector([value_489, value_491, value_493], 3)
                        local_t2p_l816_7a38bb7514_494 = _Cell(value_494)
                        value_496 = local_t2p_l816_7a38bb7514_494
                        value_497 = value_496
                        value_498 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_486, value_487, value_497, "generateBigIntCheck", True, True)
                        local_t2p_l817_3c945fe32a_498 = value_498
                        value_500 = local_t2p_l804_35ac0914a3_26
                        value_501 = local_t2p_l817_3c945fe32a_498
                        value_502 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_500, value_501, True)
                        value_503 = local_t2p_l817_3c945fe32a_498
                        value_504 = value_503
                        value_505 = value_504
                        value_506 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_506, True)
                    value_483()
                else:
                    pass
                value_507 = local_t2p_l809_89e6ac0d34_97
                value_508 = value_507 <= 4
                if value_508:
                    def value_509():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        def value_510():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_8945fb0d4c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_510()
                            return _Function(unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_8945fb0d4c, invoke, clone, state._function_code(unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_8945fb0d4c), (state, ))
                        value_511 = value_510()
                        value_512 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:41988", "generateSymbolCheck", 2.0, "function generateSymbolCheck(doc, accessor) {\n    doc.write(`if (typeof ${accessor} !== \"symbol\") return INVALID;`);\n    return accessor;\n}", True, True, value_511, True)
                        value_513 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_514 = local_t2p_l794_27b0d47a26_3
                        value_515 = _Cell(value_514)
                        value_516 = local_t2p_l797_4bfa0013d6_6
                        value_517 = _Cell(value_516)
                        value_518 = _Vector([value_515, value_517], 2)
                        local_t2p_l818_9c61db4393_518 = _Cell(value_518)
                        value_520 = local_t2p_l818_9c61db4393_518
                        value_521 = value_520
                        value_522 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_512, value_513, value_521, "generateSymbolCheck", True, True)
                        local_t2p_l819_ac1b72ef0e_522 = value_522
                        value_524 = local_t2p_l804_35ac0914a3_26
                        value_525 = local_t2p_l819_ac1b72ef0e_522
                        value_526 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_524, value_525, True)
                        value_527 = local_t2p_l819_ac1b72ef0e_522
                        value_528 = value_527
                        value_529 = value_528
                        value_530 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_530, True)
                    value_509()
                else:
                    pass
                value_531 = local_t2p_l809_89e6ac0d34_97
                value_532 = value_531 <= 5
                if value_532:
                    def value_533():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        def value_534():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_ffbe78d6f837.fn____npm_cache_packages_e149b34141797f1bdf_8913fc124d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_534()
                            return _Function(unit_ffbe78d6f837.fn____npm_cache_packages_e149b34141797f1bdf_8913fc124d, invoke, clone, state._function_code(unit_ffbe78d6f837.fn____npm_cache_packages_e149b34141797f1bdf_8913fc124d), (state, ))
                        value_535 = value_534()
                        value_536 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:42128", "generateUndefinedCheck", 2.0, "function generateUndefinedCheck(doc, accessor) {\n    doc.write(`if (${accessor} !== undefined) return INVALID;`);\n    return accessor;\n}", True, True, value_535, True)
                        value_537 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_538 = local_t2p_l794_27b0d47a26_3
                        value_539 = _Cell(value_538)
                        value_540 = local_t2p_l797_4bfa0013d6_6
                        value_541 = _Cell(value_540)
                        value_542 = _Vector([value_539, value_541], 2)
                        local_t2p_l820_155c17c366_542 = _Cell(value_542)
                        value_544 = local_t2p_l820_155c17c366_542
                        value_545 = value_544
                        value_546 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_536, value_537, value_545, "generateUndefinedCheck", True, True)
                        local_t2p_l821_1fd1a58e33_546 = value_546
                        value_548 = local_t2p_l804_35ac0914a3_26
                        value_549 = local_t2p_l821_1fd1a58e33_546
                        value_550 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_548, value_549, True)
                        value_551 = local_t2p_l821_1fd1a58e33_546
                        value_552 = value_551
                        value_553 = value_552
                        value_554 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_554, True)
                    value_533()
                else:
                    pass
                value_555 = local_t2p_l809_89e6ac0d34_97
                value_556 = value_555 <= 6
                if value_556:
                    def value_557():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        def value_558():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_a8166305be(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_558()
                            return _Function(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_a8166305be, invoke, clone, state._function_code(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_a8166305be), (state, ))
                        value_559 = value_558()
                        value_560 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:42265", "generateNullCheck", 2.0, "function generateNullCheck(doc, accessor) {\n    doc.write(`if (${accessor} !== null) return INVALID;`);\n    return accessor;\n}", True, True, value_559, True)
                        value_561 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_562 = local_t2p_l794_27b0d47a26_3
                        value_563 = _Cell(value_562)
                        value_564 = local_t2p_l797_4bfa0013d6_6
                        value_565 = _Cell(value_564)
                        value_566 = _Vector([value_563, value_565], 2)
                        local_t2p_l822_2e65f76d5d_566 = _Cell(value_566)
                        value_568 = local_t2p_l822_2e65f76d5d_566
                        value_569 = value_568
                        value_570 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_560, value_561, value_569, "generateNullCheck", True, True)
                        local_t2p_l823_f61a35aebc_570 = value_570
                        value_572 = local_t2p_l804_35ac0914a3_26
                        value_573 = local_t2p_l823_f61a35aebc_570
                        value_574 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_572, value_573, True)
                        value_575 = local_t2p_l823_f61a35aebc_570
                        value_576 = value_575
                        value_577 = value_576
                        value_578 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_578, True)
                    value_557()
                else:
                    pass
                value_579 = local_t2p_l809_89e6ac0d34_97
                value_580 = value_579 <= 7
                if value_580:
                    pass
                else:
                    pass
                value_581 = local_t2p_l809_89e6ac0d34_97
                value_582 = value_581 <= 8
                if value_582:
                    def value_583():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        value_584 = local_t2p_l797_4bfa0013d6_6
                        local_t2p_l824_24222d541b_584 = value_584
                        value_586 = local_t2p_l804_35ac0914a3_26
                        value_587 = local_t2p_l824_24222d541b_584
                        value_588 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_586, value_587, True)
                        value_589 = local_t2p_l824_24222d541b_584
                        value_590 = value_589
                        value_591 = value_590
                        value_592 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_592, True)
                    value_583()
                else:
                    pass
                value_593 = local_t2p_l809_89e6ac0d34_97
                value_594 = value_593 <= 9
                if value_594:
                    def value_595():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        value_596 = local_t2p_l794_27b0d47a26_3
                        local_t2p_l825_ee2860b1a6_596 = value_596
                        value_598 = local_t2p_l825_ee2860b1a6_596
                        value_599 = "write"
                        value_600 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_599,))
                        value_601 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_598, value_600, True)
                        local_t2p_l826_eb84f48600_601 = value_601
                        value_603 = local_t2p_l825_ee2860b1a6_596
                        value_604 = local_t2p_l826_eb84f48600_601
                        value_605 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_603, value_604, True)
                        local_t2p_l827_cb9fe9de61_605 = value_605
                        value_607 = local_t2p_l827_cb9fe9de61_605
                        value_608 = local_t2p_l825_ee2860b1a6_596
                        value_609 = local_t2p_l826_eb84f48600_601
                        value_610 = "return INVALID;"
                        value_611 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_610,))
                        value_612 = _Cell(value_611)
                        value_613 = _Vector([value_612], 1)
                        local_t2p_l828_23cbb029ff_613 = _Cell(value_613)
                        value_615 = local_t2p_l828_23cbb029ff_613
                        value_616 = value_615
                        value_617 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_607, value_608, value_609, value_616, True)
                        value_618 = value_617
                        value_619 = local_t2p_l797_4bfa0013d6_6
                        local_t2p_l829_99e41982d7_619 = value_619
                        value_621 = local_t2p_l804_35ac0914a3_26
                        value_622 = local_t2p_l829_99e41982d7_619
                        value_623 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_621, value_622, True)
                        value_624 = local_t2p_l829_99e41982d7_619
                        value_625 = value_624
                        value_626 = value_625
                        value_627 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_627, True)
                    value_595()
                else:
                    pass
                value_628 = local_t2p_l809_89e6ac0d34_97
                value_629 = value_628 <= 10
                if value_629:
                    def value_630():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        def value_631():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_82fd85ee7a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_631()
                            return _Function(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_82fd85ee7a, invoke, clone, state._function_code(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_82fd85ee7a), (state, ))
                        value_632 = value_631()
                        value_633 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:42392", "generateVoidCheck", 2.0, "function generateVoidCheck(doc, accessor) {\n    doc.write(`if (${accessor} !== undefined) return INVALID;`);\n    return accessor;\n}", True, True, value_632, True)
                        value_634 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_635 = local_t2p_l794_27b0d47a26_3
                        value_636 = _Cell(value_635)
                        value_637 = local_t2p_l797_4bfa0013d6_6
                        value_638 = _Cell(value_637)
                        value_639 = _Vector([value_636, value_638], 2)
                        local_t2p_l830_503ec3ddf1_639 = _Cell(value_639)
                        value_641 = local_t2p_l830_503ec3ddf1_639
                        value_642 = value_641
                        value_643 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_633, value_634, value_642, "generateVoidCheck", True, True)
                        local_t2p_l831_ccd751c3fb_643 = value_643
                        value_645 = local_t2p_l804_35ac0914a3_26
                        value_646 = local_t2p_l831_ccd751c3fb_643
                        value_647 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_645, value_646, True)
                        value_648 = local_t2p_l831_ccd751c3fb_643
                        value_649 = value_648
                        value_650 = value_649
                        value_651 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_651, True)
                    value_630()
                else:
                    pass
                value_652 = local_t2p_l809_89e6ac0d34_97
                value_653 = value_652 <= 11
                if value_653:
                    def value_654():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        def value_655():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_46cbccff3a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_655()
                            return _Function(unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_46cbccff3a, invoke, clone, state._function_code(unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_46cbccff3a), (state, ))
                        value_656 = value_655()
                        value_657 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:42524", "generateNaNCheck", 2.0, "function generateNaNCheck(doc, accessor) {\n    doc.write(`if (typeof ${accessor} !== \"number\" || !Number.isNaN(${accessor})) return INVALID;`);\n    return accessor;\n}", True, True, value_656, True)
                        value_658 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_659 = local_t2p_l794_27b0d47a26_3
                        value_660 = _Cell(value_659)
                        value_661 = local_t2p_l797_4bfa0013d6_6
                        value_662 = _Cell(value_661)
                        value_663 = _Vector([value_660, value_662], 2)
                        local_t2p_l832_11000a4a39_663 = _Cell(value_663)
                        value_665 = local_t2p_l832_11000a4a39_663
                        value_666 = value_665
                        value_667 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_657, value_658, value_666, "generateNaNCheck", True, True)
                        local_t2p_l833_1647a4a6e9_667 = value_667
                        value_669 = local_t2p_l804_35ac0914a3_26
                        value_670 = local_t2p_l833_1647a4a6e9_667
                        value_671 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_669, value_670, True)
                        value_672 = local_t2p_l833_1647a4a6e9_667
                        value_673 = value_672
                        value_674 = value_673
                        value_675 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_675, True)
                    value_654()
                else:
                    pass
                value_676 = local_t2p_l809_89e6ac0d34_97
                value_677 = value_676 <= 12
                if value_677:
                    def value_678():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        def value_679():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_7343c55af3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_679()
                            return _Function(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_7343c55af3, invoke, clone, state._function_code(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_7343c55af3), (state, ))
                        value_680 = value_679()
                        value_681 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:42691", "generateDateCheck", 2.0, "function generateDateCheck(doc, accessor) {\n    doc.write(`if (!(${accessor} instanceof Date) || Number.isNaN(${accessor}.getTime())) return INVALID;`);\n    return accessor;\n}", True, True, value_680, True)
                        value_682 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_683 = local_t2p_l794_27b0d47a26_3
                        value_684 = _Cell(value_683)
                        value_685 = local_t2p_l797_4bfa0013d6_6
                        value_686 = _Cell(value_685)
                        value_687 = _Vector([value_684, value_686], 2)
                        local_t2p_l834_20f6b72b5c_687 = _Cell(value_687)
                        value_689 = local_t2p_l834_20f6b72b5c_687
                        value_690 = value_689
                        value_691 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_681, value_682, value_690, "generateDateCheck", True, True)
                        local_t2p_l835_11a38ffe53_691 = value_691
                        value_693 = local_t2p_l804_35ac0914a3_26
                        value_694 = local_t2p_l835_11a38ffe53_691
                        value_695 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_693, value_694, True)
                        value_696 = local_t2p_l835_11a38ffe53_691
                        value_697 = value_696
                        value_698 = value_697
                        value_699 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_699, True)
                    value_678()
                else:
                    pass
                value_700 = local_t2p_l809_89e6ac0d34_97
                value_701 = value_700 <= 13
                if value_701:
                    def value_702():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        def value_703():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_530cf5b44d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_703()
                            return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_530cf5b44d, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_530cf5b44d), (state, ))
                        value_704 = value_703()
                        value_705 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:42867", "generateObjectCheck", 4.0, "function generateObjectCheck(doc, ctx, schema, accessor, buildsValue = true) {\n    const def = schema._zod.def;\n    // Check that input is a non-null, non-array object\n    doc.write(`if (typeof ${accessor} !== \"object\" || ${accessor} === null || Array.isArray(${accessor})) return INVALID;`);\n    const shape = def.shape;\n    const keys = Object.keys(shape);\n    const symbolKeys = Object.getOwnPropertySymbols(shape);\n    // a symbol has no source literal, so it is hoisted as a constant; `keys` stays string-only where the emitted code uses `for...in`\n    const allKeys = symbolKeys.length ? [...keys, ...symbolKeys] : keys;\n    const keyExpr = (k) => (typeof k === \"symbol\" ? addConstant(ctx, k) : util.esc(k));\n    const propKey = (k) => (typeof k === \"symbol\" ? `[${keyExpr(k)}]` : util.esc(k));\n    const propShape = shape;\n    // `__proto__` as an own shape key can't be expressed in an output object literal (the literal form sets the prototype instead of an own property).\n    if (keys.includes(\"__proto__\")) {\n        throw new ZodCompileUnsupportedError('object shape key \"__proto__\"');\n    }\n    // Map from key to output accessor for that property\n    const propOutputs = new Map();\n    // Validate each property and collect output accessors\n    for (const key of allKeys) {\n        const propSchema = propShape[key];\n        const kx = keyExpr(key);\n        // Always cache the property read: the runtime reads input[key] exactly once, so a getter must not be re-read by checks or output assembly.\n        const inputVar = newVar(ctx);\n        doc.write(`const ${inputVar} = ${accessor}[${kx}];`);\n        if (propSchema._zod.optin !== undefined) {\n            // Any optin rung means the key may be omitted. The runtime runs the property anyway and ignores issues only when the key is genuinely absent, which is what makes exactOptional compositional.\n            const outputVar = newVar(ctx);\n            doc.write(`let ${outputVar} = (() => {`);\n            doc.indented((d) => {\n                const outputAccessor = compileChild(d, ctx, propSchema, inputVar);\n                d.write(`return ${outputAccessor};`);\n            });\n            doc.write(`})();`);\n            if (propSchema._zod.optout === \"optional\") {\n                doc.write(`if (${outputVar} === INVALID) {`);\n                doc.indented((d) => {\n                    d.write(`if (${kx} in ${accessor}) return INVALID;`);\n                    d.write(`${outputVar} = undefined;`);\n                });\n                doc.write(`}`);\n            }\n            else {\n                doc.write(`if (${outputVar} === INVALID) return INVALID;`);\n            }\n            propOutputs.set(key, outputVar);\n        }\n        else {\n            if (requiresPresenceCheck(propSchema)) {\n                doc.write(`if (!(${kx} in ${accessor})) return INVALID;`);\n            }\n            // Generate check and get output accessor\n            const outputAccessor = compileChild(doc, ctx, propSchema, inputVar, buildsValue);\n            if (outputAccessor !== null)\n                propOutputs.set(key, outputAccessor);\n        }\n    }\n    // Handle catchall\n    const catchall = def.catchall;\n    let unknownKeysMode = \"none\";\n    if (catchall) {\n        const catchallType = catchall._zod.def.type;\n        if (catchallType === \"never\") {\n            // Strict: one `for...in`, as the runtime does, so inherited enumerable keys count. An undeclared `__proto__` is reported here and excluded only from the output (#6221); an own-key count would wrongly reject a class instance.\n            const condition = keys.map((k) => `k !== ${util.esc(k)}`).join(\" && \") || \"true\";\n            doc.write(`for (const k in ${accessor}) {`);\n            doc.indented((d) => {\n                d.write(`if (${condition}) return INVALID;`);\n            });\n            doc.write(`}`);\n        }\n        else if ((catchallType === \"unknown\" || catchallType === \"any\") && !catchall._zod.def.checks?.length) {\n            unknownKeysMode = \"passthrough\";\n        }\n        else {\n            unknownKeysMode = \"schema\";\n        }\n    }\n    // else: strip mode (no catchall) - unknown keys ignored, only include known keys\n    // defaulted required outputs keep their keys even when undefined\n    const outputVar = newVar(ctx);\n    const hasConditionalKeys = allKeys.some((k) => mayOmitUndefined(propShape[k]) || dropsWhenAbsent(propShape[k]));\n    // Assert mode: every declared key is validated above, so the output literal and the unknown-key copy are pure waste. A `never` catchall already emitted its rejection loop; a schema catchall still has to validate the values it would otherwise have stored.\n    if (!buildsValue) {\n        if (unknownKeysMode === \"schema\") {\n            const knownSet = keys.length > 0 ? addConstant(ctx, new Set(keys)) : null;\n            doc.write(`for (const k in ${accessor}) {`);\n            doc.indented((d) => {\n                d.write(`if (k === \"__proto__\") continue;`);\n                if (knownSet)\n                    d.write(`if (${knownSet}.has(k)) continue;`);\n                const valVar = newVar(ctx);\n                d.write(`const ${valVar} = ${accessor}[k];`);\n                compileChild(d, ctx, catchall, valVar, false);\n            });\n            doc.write(`}`);\n        }\n        return null;\n    }\n    if (!hasConditionalKeys) {\n        const propLiterals = allKeys.map((k) => `${propKey(k)}: ${propOutputs.get(k)}`).join(\", \");\n        doc.write(`const ${outputVar} = { ${propLiterals} };`);\n    }\n    else {\n        doc.write(`const ${outputVar} = {};`);\n        for (const k of allKeys) {\n            const kx = keyExpr(k);\n            const out = propOutputs.get(k);\n            if (dropsWhenAbsent(propShape[k])) {\n                doc.write(`if (${kx} in ${accessor}) ${outputVar}[${kx}] = ${out};`);\n            }\n            else if (mayOmitUndefined(propShape[k])) {\n                doc.write(`if (${out} !== undefined || ${kx} in ${accessor}) ${outputVar}[${kx}] = ${out};`);\n            }\n            else {\n                doc.write(`${outputVar}[${kx}] = ${out};`);\n            }\n        }\n    }\n    if (unknownKeysMode !== \"none\") {\n        // Unknown keys are written directly into the output after shape keys — for...in (like the runtime) so inherited enumerables participate.\n        const knownSet = keys.length > 0 ? addConstant(ctx, new Set(keys)) : null;\n        doc.write(`for (const k in ${accessor}) {`);\n        doc.indented((d) => {\n            // Skip __proto__: assigning obj[\"__proto__\"] on a plain {} replaces the prototype via the setter rather than adding an own property. Mirrors the runtime catchall fix (#5898).\n            d.write(`if (k === \"__proto__\") continue;`);\n            if (knownSet)\n                d.write(`if (${knownSet}.has(k)) continue;`);\n            if (unknownKeysMode === \"passthrough\") {\n                d.write(`${outputVar}[k] = ${accessor}[k];`);\n            }\n            else {\n                const valVar = newVar(ctx);\n                d.write(`const ${valVar} = ${accessor}[k];`);\n                const catchallOut = compileChild(d, ctx, catchall, valVar);\n                d.write(`${outputVar}[k] = ${catchallOut};`);\n            }\n        });\n        doc.write(`}`);\n    }\n    return outputVar;\n}", True, True, value_704, True)
                        value_706 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_707 = local_t2p_l794_27b0d47a26_3
                        value_708 = _Cell(value_707)
                        value_709 = local_t2p_l795_04ea3e215e_4
                        value_710 = _Cell(value_709)
                        value_711 = local_t2p_l796_5bc983b448_5
                        value_712 = _Cell(value_711)
                        value_713 = local_t2p_l797_4bfa0013d6_6
                        value_714 = _Cell(value_713)
                        value_715 = local_t2p_l803_d977491218_24
                        value_716 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_715, True)
                        value_717 = _Cell(value_716)
                        value_718 = _Vector([value_708, value_710, value_712, value_714, value_717], 5)
                        local_t2p_l836_70b0063153_718 = _Cell(value_718)
                        value_720 = local_t2p_l836_70b0063153_718
                        value_721 = value_720
                        value_722 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_705, value_706, value_721, "generateObjectCheck", True, True)
                        local_t2p_l837_b176fe1916_722 = value_722
                        value_724 = local_t2p_l804_35ac0914a3_26
                        value_725 = local_t2p_l837_b176fe1916_722
                        value_726 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_724, value_725, True)
                        value_727 = local_t2p_l837_b176fe1916_722
                        value_728 = value_727
                        value_729 = value_728
                        value_730 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_730, True)
                    value_702()
                else:
                    pass
                value_731 = local_t2p_l809_89e6ac0d34_97
                value_732 = value_731 <= 14
                if value_732:
                    def value_733():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        def value_734():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_6cf347742c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_734()
                            return _Function(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_6cf347742c, invoke, clone, state._function_code(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_6cf347742c), (state, ))
                        value_735 = value_734()
                        value_736 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:50155", "generateOptionalCheck", 4.0, "function generateOptionalCheck(doc, ctx, schema, accessor, buildsValue = true) {\n    const def = schema._zod.def;\n    if (isExactOptional(schema)) {\n        return generateCheck(doc, ctx, def.innerType, accessor, buildsValue);\n    }\n    // Same question $ZodOptional asks: only the top rung of the optin ladder substitutes a value for an absent input, so only it is worth running on `undefined`. Every other rung leaves the value intact, which is the skip branch below.\n    if (def.innerType._zod.optin === \"defaulted\") {\n        const outputVar = newVar(ctx);\n        const branchVar = newVar(ctx);\n        doc.write(`let ${outputVar};`);\n        doc.write(`if (${accessor} === undefined) {`);\n        doc.indented((d) => {\n            d.write(`const ${branchVar} = (() => {`);\n            d.indented((d2) => {\n                const innerOutput = generateCheck(d2, ctx, def.innerType, accessor);\n                d2.write(`return ${innerOutput};`);\n            });\n            d.write(`})();`);\n            d.write(`if (${branchVar} !== INVALID) ${outputVar} = ${branchVar};`);\n        });\n        doc.write(`} else {`);\n        doc.indented((d) => {\n            const innerOutput = generateCheck(d, ctx, def.innerType, accessor);\n            d.write(`${outputVar} = ${innerOutput};`);\n        });\n        doc.write(`}`);\n        return outputVar;\n    }\n    const outputVar = buildsValue ? newVar(ctx) : null;\n    if (outputVar)\n        doc.write(`let ${outputVar};`);\n    doc.write(`if (${accessor} !== undefined) {`);\n    doc.indented((d) => {\n        const innerOutput = generateCheck(d, ctx, def.innerType, accessor, buildsValue);\n        if (outputVar && innerOutput !== null)\n            d.write(`${outputVar} = ${innerOutput};`);\n    });\n    doc.write(`}`);\n    return outputVar;\n}", True, True, value_735, True)
                        value_737 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_738 = local_t2p_l794_27b0d47a26_3
                        value_739 = _Cell(value_738)
                        value_740 = local_t2p_l795_04ea3e215e_4
                        value_741 = _Cell(value_740)
                        value_742 = local_t2p_l796_5bc983b448_5
                        value_743 = _Cell(value_742)
                        value_744 = local_t2p_l797_4bfa0013d6_6
                        value_745 = _Cell(value_744)
                        value_746 = local_t2p_l803_d977491218_24
                        value_747 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_746, True)
                        value_748 = _Cell(value_747)
                        value_749 = _Vector([value_739, value_741, value_743, value_745, value_748], 5)
                        local_t2p_l838_d87e7a1018_749 = _Cell(value_749)
                        value_751 = local_t2p_l838_d87e7a1018_749
                        value_752 = value_751
                        value_753 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_736, value_737, value_752, "generateOptionalCheck", True, True)
                        local_t2p_l839_a396722b54_753 = value_753
                        value_755 = local_t2p_l804_35ac0914a3_26
                        value_756 = local_t2p_l839_a396722b54_753
                        value_757 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_755, value_756, True)
                        value_758 = local_t2p_l839_a396722b54_753
                        value_759 = value_758
                        value_760 = value_759
                        value_761 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_761, True)
                    value_733()
                else:
                    pass
                value_762 = local_t2p_l809_89e6ac0d34_97
                value_763 = value_762 <= 15
                if value_763:
                    def value_764():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        def value_765():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_3644cba936(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_765()
                            return _Function(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_3644cba936, invoke, clone, state._function_code(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_3644cba936), (state, ))
                        value_766 = value_765()
                        value_767 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:56540", "generateNullableCheck", 4.0, "function generateNullableCheck(doc, ctx, schema, accessor, buildsValue = true) {\n    const def = schema._zod.def;\n    const outputVar = buildsValue ? newVar(ctx) : null;\n    if (outputVar)\n        doc.write(`let ${outputVar} = null;`);\n    doc.write(`if (${accessor} !== null) {`);\n    doc.indented((d) => {\n        const innerOutput = generateCheck(d, ctx, def.innerType, accessor, buildsValue);\n        if (outputVar && innerOutput !== null)\n            d.write(`${outputVar} = ${innerOutput};`);\n    });\n    doc.write(`}`);\n    return outputVar;\n}", True, True, value_766, True)
                        value_768 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_769 = local_t2p_l794_27b0d47a26_3
                        value_770 = _Cell(value_769)
                        value_771 = local_t2p_l795_04ea3e215e_4
                        value_772 = _Cell(value_771)
                        value_773 = local_t2p_l796_5bc983b448_5
                        value_774 = _Cell(value_773)
                        value_775 = local_t2p_l797_4bfa0013d6_6
                        value_776 = _Cell(value_775)
                        value_777 = local_t2p_l803_d977491218_24
                        value_778 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_777, True)
                        value_779 = _Cell(value_778)
                        value_780 = _Vector([value_770, value_772, value_774, value_776, value_779], 5)
                        local_t2p_l840_306f836722_780 = _Cell(value_780)
                        value_782 = local_t2p_l840_306f836722_780
                        value_783 = value_782
                        value_784 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_767, value_768, value_783, "generateNullableCheck", True, True)
                        local_t2p_l841_64d3f155f0_784 = value_784
                        value_786 = local_t2p_l804_35ac0914a3_26
                        value_787 = local_t2p_l841_64d3f155f0_784
                        value_788 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_786, value_787, True)
                        value_789 = local_t2p_l841_64d3f155f0_784
                        value_790 = value_789
                        value_791 = value_790
                        value_792 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_792, True)
                    value_764()
                else:
                    pass
                value_793 = local_t2p_l809_89e6ac0d34_97
                value_794 = value_793 <= 16
                if value_794:
                    def value_795():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        def value_796():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_d6288fc631(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_796()
                            return _Function(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_d6288fc631, invoke, clone, state._function_code(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_d6288fc631), (state, ))
                        value_797 = value_796()
                        value_798 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:57316", "generateArrayCheck", 4.0, "function generateArrayCheck(doc, ctx, schema, accessor, buildsValue = true) {\n    const def = schema._zod.def;\n    doc.write(`if (!Array.isArray(${accessor})) return INVALID;`);\n    generateSizeGate(doc, schema, `${accessor}.length`);\n    // Build a new array with validated/transformed elements.\n    const outputVar = buildsValue ? newVar(ctx) : null;\n    const iVar = newVar(ctx);\n    const elemVar = newVar(ctx);\n    if (outputVar)\n        doc.write(`const ${outputVar} = new Array(${accessor}.length);`);\n    doc.write(`for (let ${iVar} = 0; ${iVar} < ${accessor}.length; ${iVar}++) {`);\n    doc.indented((d) => {\n        d.write(`const ${elemVar} = ${accessor}[${iVar}];`);\n        const elemOutput = compileChild(d, ctx, def.element, elemVar, buildsValue);\n        if (outputVar && elemOutput !== null)\n            d.write(`${outputVar}[${iVar}] = ${elemOutput};`);\n    });\n    doc.write(`}`);\n    return outputVar;\n}", True, True, value_797, True)
                        value_799 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_800 = local_t2p_l794_27b0d47a26_3
                        value_801 = _Cell(value_800)
                        value_802 = local_t2p_l795_04ea3e215e_4
                        value_803 = _Cell(value_802)
                        value_804 = local_t2p_l796_5bc983b448_5
                        value_805 = _Cell(value_804)
                        value_806 = local_t2p_l797_4bfa0013d6_6
                        value_807 = _Cell(value_806)
                        value_808 = local_t2p_l803_d977491218_24
                        value_809 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_808, True)
                        value_810 = _Cell(value_809)
                        value_811 = _Vector([value_801, value_803, value_805, value_807, value_810], 5)
                        local_t2p_l842_6642327029_811 = _Cell(value_811)
                        value_813 = local_t2p_l842_6642327029_811
                        value_814 = value_813
                        value_815 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_798, value_799, value_814, "generateArrayCheck", True, True)
                        local_t2p_l843_fa5e63dcb0_815 = value_815
                        value_817 = local_t2p_l804_35ac0914a3_26
                        value_818 = local_t2p_l843_fa5e63dcb0_815
                        value_819 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_817, value_818, True)
                        value_820 = local_t2p_l843_fa5e63dcb0_815
                        value_821 = value_820
                        value_822 = value_821
                        value_823 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_823, True)
                    value_795()
                else:
                    pass
                value_824 = local_t2p_l809_89e6ac0d34_97
                value_825 = value_824 <= 17
                if value_825:
                    def value_826():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        def value_827():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_8b88ef91ec(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_827()
                            return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_8b88ef91ec, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_8b88ef91ec), (state, ))
                        value_828 = value_827()
                        value_829 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:58240", "generateLiteralCheck", 4.0, "function generateLiteralCheck(doc, ctx, schema, accessor) {\n    const def = schema._zod.def;\n    const values = def.values;\n    // Anything but a single value goes through Set.has: multi-value so every value participates, empty so nothing does — values[0] would be undefined and compile to an `!== undefined` check that accepts it. Single-value stays inlined for speed.\n    if (values.length !== 1) {\n        const literalSet = addConstant(ctx, new Set(values));\n        doc.write(`if (!${literalSet}.has(${accessor})) return INVALID;`);\n        return accessor;\n    }\n    const value = values[0];\n    // `$ZodLiteral` matches with `values.has`, i.e. SameValueZero, so NaN matches itself. `x !== NaN` is true for every input, which would reject everything — hand it to the same Set form the multi-value path uses.\n    if (typeof value === \"number\" && Number.isNaN(value)) {\n        const literalSet = addConstant(ctx, new Set(values));\n        doc.write(`if (!${literalSet}.has(${accessor})) return INVALID;`);\n        return accessor;\n    }\n    if (typeof value === \"string\") {\n        doc.write(`if (${accessor} !== ${util.esc(value)}) return INVALID;`);\n    }\n    else if (typeof value === \"number\" || typeof value === \"boolean\") {\n        doc.write(`if (${accessor} !== ${value}) return INVALID;`);\n    }\n    else if (value === null) {\n        doc.write(`if (${accessor} !== null) return INVALID;`);\n    }\n    else if (value === undefined) {\n        doc.write(`if (${accessor} !== undefined) return INVALID;`);\n    }\n    else if (typeof value === \"bigint\") {\n        doc.write(`if (${accessor} !== ${value}n) return INVALID;`);\n    }\n    else {\n        throw new ZodCompileUnsupportedError(`literal type ${typeof value}`);\n    }\n    return accessor;\n}", True, True, value_828, True)
                        value_830 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_831 = local_t2p_l794_27b0d47a26_3
                        value_832 = _Cell(value_831)
                        value_833 = local_t2p_l795_04ea3e215e_4
                        value_834 = _Cell(value_833)
                        value_835 = local_t2p_l796_5bc983b448_5
                        value_836 = _Cell(value_835)
                        value_837 = local_t2p_l797_4bfa0013d6_6
                        value_838 = _Cell(value_837)
                        value_839 = _Vector([value_832, value_834, value_836, value_838], 4)
                        local_t2p_l844_629c53ca5e_839 = _Cell(value_839)
                        value_841 = local_t2p_l844_629c53ca5e_839
                        value_842 = value_841
                        value_843 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_829, value_830, value_842, "generateLiteralCheck", True, True)
                        local_t2p_l845_203952d32f_843 = value_843
                        value_845 = local_t2p_l804_35ac0914a3_26
                        value_846 = local_t2p_l845_203952d32f_843
                        value_847 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_845, value_846, True)
                        value_848 = local_t2p_l845_203952d32f_843
                        value_849 = value_848
                        value_850 = value_849
                        value_851 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_851, True)
                    value_826()
                else:
                    pass
                value_852 = local_t2p_l809_89e6ac0d34_97
                value_853 = value_852 <= 18
                if value_853:
                    def value_854():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        def value_855():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_6ca50e0cdb(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_855()
                            return _Function(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_6ca50e0cdb, invoke, clone, state._function_code(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_6ca50e0cdb), (state, ))
                        value_856 = value_855()
                        value_857 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:60000", "generateEnumCheck", 4.0, "function generateEnumCheck(doc, ctx, schema, accessor) {\n    const values = schema._zod.values;\n    // z.partialRecord and friends clear `_zod.values`, leaving no set to test membership against. Throw rather than emit INVALID so a union falls back whole instead of counting a false rejection.\n    if (!values) {\n        throw new ZodCompileUnsupportedError(\"enum schema without enumerated values\");\n    }\n    const enumSet = addConstant(ctx, values);\n    doc.write(`if (!${enumSet}.has(${accessor})) return INVALID;`);\n    return accessor;\n}", True, True, value_856, True)
                        value_858 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_859 = local_t2p_l794_27b0d47a26_3
                        value_860 = _Cell(value_859)
                        value_861 = local_t2p_l795_04ea3e215e_4
                        value_862 = _Cell(value_861)
                        value_863 = local_t2p_l796_5bc983b448_5
                        value_864 = _Cell(value_863)
                        value_865 = local_t2p_l797_4bfa0013d6_6
                        value_866 = _Cell(value_865)
                        value_867 = _Vector([value_860, value_862, value_864, value_866], 4)
                        local_t2p_l846_4f06959680_867 = _Cell(value_867)
                        value_869 = local_t2p_l846_4f06959680_867
                        value_870 = value_869
                        value_871 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_857, value_858, value_870, "generateEnumCheck", True, True)
                        local_t2p_l847_6e7a22aa7c_871 = value_871
                        value_873 = local_t2p_l804_35ac0914a3_26
                        value_874 = local_t2p_l847_6e7a22aa7c_871
                        value_875 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_873, value_874, True)
                        value_876 = local_t2p_l847_6e7a22aa7c_871
                        value_877 = value_876
                        value_878 = value_877
                        value_879 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_879, True)
                    value_854()
                else:
                    pass
                value_880 = local_t2p_l809_89e6ac0d34_97
                value_881 = value_880 <= 19
                if value_881:
                    def value_882():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        value_883 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "innerOut", False, True)
                        local_t2p_l848_a567c30fd7_883 = value_883
                        value_885 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "frozenVar", False, True)
                        local_t2p_l849_f06c4e3c00_885 = value_885
                        value_887 = local_t2p_l848_a567c30fd7_883
                        def value_888():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn____npm_cache_packages_e149b34141797f1bdf_e6f56cb600(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_888()
                            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_e6f56cb600, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_e6f56cb600), (state, ))
                        value_889 = value_888()
                        value_890 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:60542", "generateWrapperCheck", 4.0, "function generateWrapperCheck(doc, ctx, schema, accessor) {\n    const def = schema._zod.def;\n    return generateCheck(doc, ctx, def.innerType, accessor);\n}", True, True, value_889, True)
                        value_891 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_892 = local_t2p_l794_27b0d47a26_3
                        value_893 = _Cell(value_892)
                        value_894 = local_t2p_l795_04ea3e215e_4
                        value_895 = _Cell(value_894)
                        value_896 = local_t2p_l796_5bc983b448_5
                        value_897 = _Cell(value_896)
                        value_898 = local_t2p_l797_4bfa0013d6_6
                        value_899 = _Cell(value_898)
                        value_900 = _Vector([value_893, value_895, value_897, value_899], 4)
                        local_t2p_l850_0b696ecda2_900 = _Cell(value_900)
                        value_902 = local_t2p_l850_0b696ecda2_900
                        value_903 = value_902
                        value_904 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_890, value_891, value_903, "generateWrapperCheck", True, True)
                        value_905 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_887, value_904, True)
                        value_906 = local_t2p_l849_f06c4e3c00_885
                        def value_907():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_907()
                            return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                        value_908 = value_907()
                        value_909 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852", "newVar", 1.0, "function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}", True, True, value_908, True)
                        value_910 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_911 = local_t2p_l795_04ea3e215e_4
                        value_912 = _Cell(value_911)
                        value_913 = _Vector([value_912], 1)
                        local_t2p_l851_e0ba5d4a20_913 = _Cell(value_913)
                        value_915 = local_t2p_l851_e0ba5d4a20_913
                        value_916 = value_915
                        value_917 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_909, value_910, value_916, "newVar", True, True)
                        value_918 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_906, value_917, True)
                        value_919 = local_t2p_l794_27b0d47a26_3
                        local_t2p_l852_424eb2d74c_919 = value_919
                        value_921 = local_t2p_l852_424eb2d74c_919
                        value_922 = "write"
                        value_923 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_922,))
                        value_924 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_921, value_923, True)
                        local_t2p_l853_a16b08583d_924 = value_924
                        value_926 = local_t2p_l852_424eb2d74c_919
                        value_927 = local_t2p_l853_a16b08583d_924
                        value_928 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_926, value_927, True)
                        local_t2p_l854_15d1a88b43_928 = value_928
                        value_930 = local_t2p_l854_15d1a88b43_928
                        value_931 = local_t2p_l852_424eb2d74c_919
                        value_932 = local_t2p_l853_a16b08583d_924
                        value_933 = "const "
                        value_934 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_933,))
                        value_935 = local_t2p_l849_f06c4e3c00_885
                        value_936 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_935, True)
                        value_937 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_936, True)
                        value_938 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_934, value_937, True)
                        value_939 = " = Object.freeze("
                        value_940 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_939,))
                        value_941 = local_t2p_l848_a567c30fd7_883
                        value_942 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_941, True)
                        value_943 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_942, True)
                        value_944 = ");"
                        value_945 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_944,))
                        value_946 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_943, value_945, True)
                        value_947 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_940, value_946, True)
                        value_948 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_938, value_947, True)
                        value_949 = _Cell(value_948)
                        value_950 = _Vector([value_949], 1)
                        local_t2p_l855_9448e4b991_950 = _Cell(value_950)
                        value_952 = local_t2p_l855_9448e4b991_950
                        value_953 = value_952
                        value_954 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_930, value_931, value_932, value_953, True)
                        value_955 = value_954
                        value_956 = local_t2p_l849_f06c4e3c00_885
                        value_957 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_956, True)
                        local_t2p_l856_5b0935ece8_957 = value_957
                        value_959 = local_t2p_l804_35ac0914a3_26
                        value_960 = local_t2p_l856_5b0935ece8_957
                        value_961 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_959, value_960, True)
                        value_962 = local_t2p_l856_5b0935ece8_957
                        value_963 = value_962
                        value_964 = value_963
                        value_965 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_965, True)
                    value_882()
                else:
                    pass
                value_966 = local_t2p_l809_89e6ac0d34_97
                value_967 = value_966 <= 20
                if value_967:
                    def value_968():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        def value_969():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn____npm_cache_packages_e149b34141797f1bdf_e6f56cb600(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_969()
                            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_e6f56cb600, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_e6f56cb600), (state, ))
                        value_970 = value_969()
                        value_971 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:60542", "generateWrapperCheck", 4.0, "function generateWrapperCheck(doc, ctx, schema, accessor) {\n    const def = schema._zod.def;\n    return generateCheck(doc, ctx, def.innerType, accessor);\n}", True, True, value_970, True)
                        value_972 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_973 = local_t2p_l794_27b0d47a26_3
                        value_974 = _Cell(value_973)
                        value_975 = local_t2p_l795_04ea3e215e_4
                        value_976 = _Cell(value_975)
                        value_977 = local_t2p_l796_5bc983b448_5
                        value_978 = _Cell(value_977)
                        value_979 = local_t2p_l797_4bfa0013d6_6
                        value_980 = _Cell(value_979)
                        value_981 = _Vector([value_974, value_976, value_978, value_980], 4)
                        local_t2p_l857_d26d744a14_981 = _Cell(value_981)
                        value_983 = local_t2p_l857_d26d744a14_981
                        value_984 = value_983
                        value_985 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_971, value_972, value_984, "generateWrapperCheck", True, True)
                        value_986 = "true"
                        value_987 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_986,))
                        local_t2p_l858_b94bc366e1_987 = value_987
                        value_989 = local_t2p_l804_35ac0914a3_26
                        value_990 = local_t2p_l858_b94bc366e1_987
                        value_991 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_989, value_990, True)
                        value_992 = local_t2p_l858_b94bc366e1_987
                        value_993 = value_992
                        value_994 = value_993
                        value_995 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_995, True)
                    value_968()
                else:
                    pass
                value_996 = local_t2p_l809_89e6ac0d34_97
                value_997 = value_996 <= 21
                if value_997:
                    pass
                else:
                    pass
                value_998 = local_t2p_l809_89e6ac0d34_97
                value_999 = value_998 <= 22
                if value_999:
                    def value_1000():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        def value_1001():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_bd16192313(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_1001()
                            return _Function(unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_bd16192313, invoke, clone, state._function_code(unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_bd16192313), (state, ))
                        value_1002 = value_1001()
                        value_1003 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:60698", "generateDefaultCheck", 4.0, "function generateDefaultCheck(doc, ctx, schema, accessor) {\n    const def = schema._zod.def;\n    // `defaultValue` is an accessor on schemas built through the classic/mini\n    // factories and a plain data property on ones rebuilt programmatically\n    // (deepPartial and friends). Read it off the def either way — taking only\n    // `descriptor.get` silently dropped the default for the second kind, so\n    // `.default(v)` compiled to `undefined` instead of `v`.\n    const descriptor = Object.getOwnPropertyDescriptor(schema._zod.def, \"defaultValue\");\n    const defaultGetter = descriptor\n        ? () => schema._zod.def.defaultValue\n        : undefined;\n    // prefault differs from default: undefined-input is first replaced with the prefault value, then run through the inner schema.\n    if (schema._zod.def.type === \"prefault\") {\n        if (!defaultGetter) {\n            return generateCheck(doc, ctx, def.innerType, accessor);\n        }\n        const defaultFn = addConstant(ctx, defaultGetter);\n        const inputVar = newVar(ctx);\n        doc.write(`let ${inputVar} = ${accessor};`);\n        doc.write(`if (${accessor} === undefined) ${inputVar} = ${defaultFn}();`);\n        return generateCheck(doc, ctx, def.innerType, inputVar);\n    }\n    const outputVar = newVar(ctx);\n    // Default allows undefined (replaces with default value), otherwise validates inner type\n    if (defaultGetter) {\n        const defaultFn = addConstant(ctx, defaultGetter);\n        const cloneFn = addConstant(ctx, util.shallowClone);\n        doc.write(`let ${outputVar};`);\n        doc.write(`if (${accessor} === undefined) {`);\n        doc.indented((d) => {\n            // Shallow-clone the default so callers can mutate the result without affecting subsequent parses (#5855 — also covers Map/Set).\n            d.write(`${outputVar} = ${cloneFn}(${defaultFn}());`);\n        });\n        doc.write(`} else {`);\n        doc.indented((d) => {\n            const innerOutput = generateCheck(d, ctx, def.innerType, accessor);\n            d.write(`${outputVar} = ${innerOutput} === undefined ? ${cloneFn}(${defaultFn}()) : ${innerOutput};`);\n        });\n        doc.write(`}`);\n    }\n    else {\n        doc.write(`let ${outputVar};`);\n        doc.write(`if (${accessor} !== undefined) {`);\n        doc.indented((d) => {\n            const innerOutput = generateCheck(d, ctx, def.innerType, accessor);\n            d.write(`${outputVar} = ${innerOutput};`);\n        });\n        doc.write(`}`);\n    }\n    return outputVar;\n}", True, True, value_1002, True)
                        value_1004 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_1005 = local_t2p_l794_27b0d47a26_3
                        value_1006 = _Cell(value_1005)
                        value_1007 = local_t2p_l795_04ea3e215e_4
                        value_1008 = _Cell(value_1007)
                        value_1009 = local_t2p_l796_5bc983b448_5
                        value_1010 = _Cell(value_1009)
                        value_1011 = local_t2p_l797_4bfa0013d6_6
                        value_1012 = _Cell(value_1011)
                        value_1013 = _Vector([value_1006, value_1008, value_1010, value_1012], 4)
                        local_t2p_l859_766004e18a_1013 = _Cell(value_1013)
                        value_1015 = local_t2p_l859_766004e18a_1013
                        value_1016 = value_1015
                        value_1017 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1003, value_1004, value_1016, "generateDefaultCheck", True, True)
                        local_t2p_l860_be2c5d7a16_1017 = value_1017
                        value_1019 = local_t2p_l804_35ac0914a3_26
                        value_1020 = local_t2p_l860_be2c5d7a16_1017
                        value_1021 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1019, value_1020, True)
                        value_1022 = local_t2p_l860_be2c5d7a16_1017
                        value_1023 = value_1022
                        value_1024 = value_1023
                        value_1025 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_1025, True)
                    value_1000()
                else:
                    pass
                value_1026 = local_t2p_l809_89e6ac0d34_97
                value_1027 = value_1026 <= 23
                if value_1027:
                    def value_1028():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        def value_1029():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_aadba17e03(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_1029()
                            return _Function(unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_aadba17e03, invoke, clone, state._function_code(unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_aadba17e03), (state, ))
                        value_1030 = value_1029()
                        value_1031 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:63205", "generateNonOptionalCheck", 4.0, "function generateNonOptionalCheck(doc, ctx, schema, accessor) {\n    const def = schema._zod.def;\n    // The runtime inspects what the inner produced, not what it was given: a catch can turn a defined input into undefined, a default an absent one into a value.\n    const innerOutput = generateCheck(doc, ctx, def.innerType, accessor);\n    const outputVar = newVar(ctx);\n    doc.write(`const ${outputVar} = ${innerOutput};`);\n    doc.write(`if (${outputVar} === undefined) return INVALID;`);\n    return outputVar;\n}", True, True, value_1030, True)
                        value_1032 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_1033 = local_t2p_l794_27b0d47a26_3
                        value_1034 = _Cell(value_1033)
                        value_1035 = local_t2p_l795_04ea3e215e_4
                        value_1036 = _Cell(value_1035)
                        value_1037 = local_t2p_l796_5bc983b448_5
                        value_1038 = _Cell(value_1037)
                        value_1039 = local_t2p_l797_4bfa0013d6_6
                        value_1040 = _Cell(value_1039)
                        value_1041 = _Vector([value_1034, value_1036, value_1038, value_1040], 4)
                        local_t2p_l861_4b34706d3a_1041 = _Cell(value_1041)
                        value_1043 = local_t2p_l861_4b34706d3a_1041
                        value_1044 = value_1043
                        value_1045 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1031, value_1032, value_1044, "generateNonOptionalCheck", True, True)
                        local_t2p_l862_a313879781_1045 = value_1045
                        value_1047 = local_t2p_l804_35ac0914a3_26
                        value_1048 = local_t2p_l862_a313879781_1045
                        value_1049 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1047, value_1048, True)
                        value_1050 = local_t2p_l862_a313879781_1045
                        value_1051 = value_1050
                        value_1052 = value_1051
                        value_1053 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_1053, True)
                    value_1028()
                else:
                    pass
                value_1054 = local_t2p_l809_89e6ac0d34_97
                value_1055 = value_1054 <= 24
                if value_1055:
                    def value_1056():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        def value_1057():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn____npm_cache_packages_e149b34141797f1bdf_3e2d5c0d18(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_1057()
                            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_3e2d5c0d18, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_3e2d5c0d18), (state, ))
                        value_1058 = value_1057()
                        value_1059 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:63719", "generateTupleCheck", 4.0, "function generateTupleCheck(doc, ctx, schema, accessor) {\n    const def = schema._zod.def;\n    const items = def.items;\n    const rest = def.rest;\n    doc.write(`if (!Array.isArray(${accessor})) return INVALID;`);\n    // Mirror the runtime's getTupleOptStart: find the first index where every subsequent slot accepts `undefined` (i.e. is optional on input). Anything shorter than this is too_small; trailing absent slots are legal.\n    const optinStart = getTupleOptStart(items, \"optin\");\n    const optoutStart = getTupleOptStart(items, \"optout\");\n    // Length bounds\n    if (rest) {\n        // With rest: minimum length is the last required input slot\n        doc.write(`if (${accessor}.length < ${optinStart}) return INVALID;`);\n    }\n    else {\n        // No rest: input must be in [optinStart, items.length]\n        doc.write(`if (${accessor}.length < ${optinStart} || ${accessor}.length > ${items.length}) return INVALID;`);\n    }\n    // Build the output in assignment order so absent optional-output tail slots can truncate while default/prefault slots still fill missing positions.\n    const outputVar = newVar(ctx);\n    doc.write(`const ${outputVar} = [];`);\n    // Validate and collect each fixed item\n    for (let i = 0; i < items.length; i++) {\n        const itemSchema = items[i];\n        if (i >= optoutStart) {\n            doc.write(`if (${outputVar}.length === ${i}) {`);\n            doc.indented((d) => {\n                d.write(`if (${i} < ${accessor}.length) {`);\n                d.indented((d2) => {\n                    const elemVar = newVar(ctx);\n                    d2.write(`const ${elemVar} = ${accessor}[${i}];`);\n                    const elemOutput = compileChild(d2, ctx, itemSchema, elemVar);\n                    d2.write(`${outputVar}[${i}] = ${elemOutput};`);\n                });\n                d.write(`} else {`);\n                d.indented((d2) => {\n                    // Middle rung: absence supplies nothing in its place, so truncate rather than running the item on `undefined` and keeping what it invents. Mirrors the leading gate in `handleTupleResults`.\n                    if (dropsWhenAbsent(itemSchema)) {\n                        d2.write(`${outputVar}.length = ${i};`);\n                        return;\n                    }\n                    const elemVar = newVar(ctx);\n                    const branchVar = newVar(ctx);\n                    d2.write(`const ${elemVar} = undefined;`);\n                    d2.write(`const ${branchVar} = (() => {`);\n                    d2.indented((d3) => {\n                        const elemOutput = compileChild(d3, ctx, itemSchema, elemVar);\n                        d3.write(`return ${elemOutput};`);\n                    });\n                    d2.write(`})();`);\n                    d2.write(`if (${branchVar} === INVALID || ${branchVar} === undefined) ${outputVar}.length = ${i};`);\n                    d2.write(`else ${outputVar}[${i}] = ${branchVar};`);\n                });\n                d.write(`}`);\n            });\n            doc.write(`}`);\n        }\n        else {\n            const elemVar = newVar(ctx);\n            doc.write(`const ${elemVar} = ${accessor}[${i}];`);\n            const elemOutput = compileChild(doc, ctx, itemSchema, elemVar);\n            doc.write(`${outputVar}[${i}] = ${elemOutput};`);\n        }\n    }\n    // Validate and collect rest elements if present\n    if (rest) {\n        const iVar = newVar(ctx);\n        const elemVar = newVar(ctx);\n        doc.write(`for (let ${iVar} = ${items.length}; ${iVar} < ${accessor}.length; ${iVar}++) {`);\n        doc.indented((d) => {\n            d.write(`const ${elemVar} = ${accessor}[${iVar}];`);\n            const elemOutput = compileChild(d, ctx, rest, elemVar);\n            d.write(`${outputVar}[${iVar}] = ${elemOutput};`);\n        });\n        doc.write(`}`);\n    }\n    return outputVar;\n}", True, True, value_1058, True)
                        value_1060 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_1061 = local_t2p_l794_27b0d47a26_3
                        value_1062 = _Cell(value_1061)
                        value_1063 = local_t2p_l795_04ea3e215e_4
                        value_1064 = _Cell(value_1063)
                        value_1065 = local_t2p_l796_5bc983b448_5
                        value_1066 = _Cell(value_1065)
                        value_1067 = local_t2p_l797_4bfa0013d6_6
                        value_1068 = _Cell(value_1067)
                        value_1069 = _Vector([value_1062, value_1064, value_1066, value_1068], 4)
                        local_t2p_l863_185c50f04b_1069 = _Cell(value_1069)
                        value_1071 = local_t2p_l863_185c50f04b_1069
                        value_1072 = value_1071
                        value_1073 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1059, value_1060, value_1072, "generateTupleCheck", True, True)
                        local_t2p_l864_9b48ecaf9c_1073 = value_1073
                        value_1075 = local_t2p_l804_35ac0914a3_26
                        value_1076 = local_t2p_l864_9b48ecaf9c_1073
                        value_1077 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1075, value_1076, True)
                        value_1078 = local_t2p_l864_9b48ecaf9c_1073
                        value_1079 = value_1078
                        value_1080 = value_1079
                        value_1081 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_1081, True)
                    value_1056()
                else:
                    pass
                value_1082 = local_t2p_l809_89e6ac0d34_97
                value_1083 = value_1082 <= 25
                if value_1083:
                    def value_1084():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        def value_1085():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_04a6ac09e2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_1085()
                            return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_04a6ac09e2, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_04a6ac09e2), (state, ))
                        value_1086 = value_1085()
                        value_1087 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:67990", "generateUnionCheck", 4.0, "function generateUnionCheck(doc, ctx, schema, accessor) {\n    const def = schema._zod.def;\n    const options = def.options;\n    if (def.discriminator) {\n        return generateDiscriminatedUnionCheck(doc, ctx, def, accessor);\n    }\n    // z.xor requires *exactly one* option to match. Match-counting in the fast path is only sound if every branch is exactly as strict as the runtime — any falsely-rejecting branch silently turns a multi-match rejection into an accept. Force the runtime for this rare combinator.\n    if (def.inclusive === false) {\n        throw new ZodCompileUnsupportedError(\"exclusive unions (z.xor)\");\n    }\n    if (options.length === 0) {\n        doc.write(\"return INVALID;\");\n        return accessor;\n    }\n    if (options.length === 1) {\n        return generateCheck(doc, ctx, options[0], accessor);\n    }\n    // Check if all options are bare literals - use Set optimization. A literal option carrying checks (e.g. .refine) must take the general path or the Set would accept values its checks reject.\n    const allLiterals = options.every((opt) => opt._zod.def.type === \"literal\" && !opt._zod.def.checks?.length);\n    if (allLiterals) {\n        const values = new Set(options.flatMap((opt) => opt._zod.def.values));\n        const valuesConst = addConstant(ctx, values);\n        doc.write(`if (!${valuesConst}.has(${accessor})) return INVALID;`);\n        return accessor;\n    }\n    // General case: try each option until one succeeds Use IIFEs that return the output or INVALID\n    const outputVar = newVar(ctx);\n    doc.write(`let ${outputVar};`);\n    for (let i = 0; i < options.length; i++) {\n        const opt = options[i];\n        if (i === 0) {\n            doc.write(`${outputVar} = (() => {`);\n        }\n        else {\n            doc.write(`if (${outputVar} === INVALID) ${outputVar} = (() => {`);\n        }\n        doc.indented((d) => {\n            // Generate check inside IIFE - returns INVALID on failure\n            const branchOutput = generateCheck(d, ctx, opt, accessor);\n            d.write(`return ${branchOutput};`);\n        });\n        doc.write(`})();`);\n    }\n    doc.write(`if (${outputVar} === INVALID) return INVALID;`);\n    return outputVar;\n}", True, True, value_1086, True)
                        value_1088 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_1089 = local_t2p_l794_27b0d47a26_3
                        value_1090 = _Cell(value_1089)
                        value_1091 = local_t2p_l795_04ea3e215e_4
                        value_1092 = _Cell(value_1091)
                        value_1093 = local_t2p_l796_5bc983b448_5
                        value_1094 = _Cell(value_1093)
                        value_1095 = local_t2p_l797_4bfa0013d6_6
                        value_1096 = _Cell(value_1095)
                        value_1097 = _Vector([value_1090, value_1092, value_1094, value_1096], 4)
                        local_t2p_l865_9958778c42_1097 = _Cell(value_1097)
                        value_1099 = local_t2p_l865_9958778c42_1097
                        value_1100 = value_1099
                        value_1101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1087, value_1088, value_1100, "generateUnionCheck", True, True)
                        local_t2p_l866_cb98f1d38d_1101 = value_1101
                        value_1103 = local_t2p_l804_35ac0914a3_26
                        value_1104 = local_t2p_l866_cb98f1d38d_1101
                        value_1105 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1103, value_1104, True)
                        value_1106 = local_t2p_l866_cb98f1d38d_1101
                        value_1107 = value_1106
                        value_1108 = value_1107
                        value_1109 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_1109, True)
                    value_1084()
                else:
                    pass
                value_1110 = local_t2p_l809_89e6ac0d34_97
                value_1111 = value_1110 <= 26
                if value_1111:
                    def value_1112():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        def value_1113():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_973f78d226(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_1113()
                            return _Function(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_973f78d226, invoke, clone, state._function_code(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_973f78d226), (state, ))
                        value_1114 = value_1113()
                        value_1115 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:72679", "generateIntersectionCheck", 4.0, "function generateIntersectionCheck(doc, ctx, schema, accessor) {\n    const def = schema._zod.def;\n    // An unmergeable merge, and a child failing before the merge is even reached, both return INVALID for a case the interpreter answers with a throw.\n    ctx.definite = false;\n    const leftOutput = compileChild(doc, ctx, def.left, accessor);\n    const rightOutput = compileChild(doc, ctx, def.right, accessor);\n    // Hoist the runtime merge helper so recursive object/array merge semantics stay in one place. If the merge is invalid, return INVALID and let the runtime fallback construct canonical errors.\n    const mergeConst = addConstant(ctx, mergeValues);\n    const mergedVar = newVar(ctx);\n    doc.write(`const ${mergedVar} = ${mergeConst}(${leftOutput}, ${rightOutput});`);\n    doc.write(`if (!${mergedVar}.valid) return INVALID;`);\n    return `${mergedVar}.data`;\n}", True, True, value_1114, True)
                        value_1116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_1117 = local_t2p_l794_27b0d47a26_3
                        value_1118 = _Cell(value_1117)
                        value_1119 = local_t2p_l795_04ea3e215e_4
                        value_1120 = _Cell(value_1119)
                        value_1121 = local_t2p_l796_5bc983b448_5
                        value_1122 = _Cell(value_1121)
                        value_1123 = local_t2p_l797_4bfa0013d6_6
                        value_1124 = _Cell(value_1123)
                        value_1125 = _Vector([value_1118, value_1120, value_1122, value_1124], 4)
                        local_t2p_l867_d5f4830ac0_1125 = _Cell(value_1125)
                        value_1127 = local_t2p_l867_d5f4830ac0_1125
                        value_1128 = value_1127
                        value_1129 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1115, value_1116, value_1128, "generateIntersectionCheck", True, True)
                        local_t2p_l868_2819ecb2dc_1129 = value_1129
                        value_1131 = local_t2p_l804_35ac0914a3_26
                        value_1132 = local_t2p_l868_2819ecb2dc_1129
                        value_1133 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1131, value_1132, True)
                        value_1134 = local_t2p_l868_2819ecb2dc_1129
                        value_1135 = value_1134
                        value_1136 = value_1135
                        value_1137 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_1137, True)
                    value_1112()
                else:
                    pass
                value_1138 = local_t2p_l809_89e6ac0d34_97
                value_1139 = value_1138 <= 27
                if value_1139:
                    def value_1140():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        def value_1141():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_2580b90038(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_1141()
                            return _Function(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_2580b90038, invoke, clone, state._function_code(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_2580b90038), (state, ))
                        value_1142 = value_1141()
                        value_1143 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:73554", "generateRecordCheck", 4.0, "function generateRecordCheck(doc, ctx, schema, accessor) {\n    const def = schema._zod.def;\n    // Use util.isPlainObject (rejects Date, Map, Set, class instances, etc.) to match runtime behavior. Hoisted call instead of inline so this stays a single source of truth with the runtime parser.\n    const isPlainObjectConst = addConstant(ctx, util.isPlainObject);\n    doc.write(`if (!${isPlainObjectConst}(${accessor})) return INVALID;`);\n    const outputVar = newVar(ctx);\n    const kVar = newVar(ctx);\n    const valVar = newVar(ctx);\n    doc.write(`const ${outputVar} = {};`);\n    // Exhaustive record. The runtime gates this on `values && !def.partial`, since z.partialRecord keeps its value set but makes every key optional; a loose record passes unrecognized keys through, which the per-key scan cannot express.\n    const recordDef = def;\n    const keyValues = recordDef.partial ? undefined : def.keyType._zod.values;\n    if (keyValues) {\n        const inputKeys = [];\n        for (const key of keyValues) {\n            if (!(typeof key === \"string\" || typeof key === \"number\" || typeof key === \"symbol\")) {\n                throw new ZodCompileUnsupportedError(`record key value ${String(key)}`);\n            }\n            const inputKey = typeof key === \"number\" ? key.toString() : key;\n            if (inputKey === \"__proto__\") {\n                // `out[\"__proto__\"] = v` would hit the prototype setter on the output.\n                throw new ZodCompileUnsupportedError('record key \"__proto__\"');\n            }\n            inputKeys.push(inputKey);\n            const keyConst = addConstant(ctx, key);\n            const outKey = generateCheck(doc, ctx, def.keyType, keyConst);\n            // Read the property once. Passing the raw expression let compileChild validate one read while the output write performed a second, so a getter could hand back a value nothing had checked.\n            const valueVar = newVar(ctx);\n            doc.write(`const ${valueVar} = ${accessor}[${literalPropertyKey(ctx, inputKey)}];`);\n            const valOutput = compileChild(doc, ctx, def.valueType, valueVar);\n            doc.write(`${outputVar}[${outKey}] = ${valOutput};`);\n        }\n        // `mode: \"loose\"` changes only what happens to unrecognized keys, so it belongs here rather than the per-present-key scan. Passing them through matches the runtime, which skips `__proto__`.\n        const knownKeysConst = addConstant(ctx, new Set(inputKeys));\n        doc.write(`for (const ${kVar} in ${accessor}) {`);\n        doc.indented((d) => {\n            d.write(`if (${knownKeysConst}.has(${kVar})) continue;`);\n            if (recordDef.mode === \"loose\") {\n                d.write(`if (${kVar} !== \"__proto__\") ${outputVar}[${kVar}] = ${accessor}[${kVar}];`);\n            }\n            else {\n                d.write(`return INVALID;`);\n            }\n        });\n        doc.write(`}`);\n        return outputVar;\n    }\n    // The bare-string shortcut below only tests `typeof key === \"string\"`, so it\n    // is correct exclusively for a `z.string()` carrying nothing else. A string\n    // *format* lives on the def rather than in `checks` — `z.record(z.email(), …)`\n    // reads as a plain string here — and coercion rewrites the key, so both have\n    // to take the general path or the shortcut accepts keys the runtime rejects.\n    const keyDef = def.keyType._zod.def;\n    const keyIsBareString = keyDef.type === \"string\" && keyDef.format === undefined && !keyDef.coerce && (keyDef.checks?.length ?? 0) === 0;\n    if (!keyIsBareString) {\n        // A key schema with no value set is a constraint every key must satisfy\n        // (`z.email()`, `z.string().min(3)`, `z.number()`, a template literal).\n        // The runtime runs it against each own enumerable key and writes the value\n        // under the key it produced, so compile it once and call it per key.\n        const isLoose = def.mode === \"loose\";\n        // the key compiles in its own context, so carry its verdict out: a key schema that can answer INVALID undecidably makes this validator undecidable too\n        const keyFn = compileFn(def.keyType);\n        if (keyFn.definite === false)\n            ctx.definite = false;\n        const keyFast = addConstant(ctx, keyFn);\n        const numericConst = addConstant(ctx, regexes.number);\n        const outKeyVar = newVar(ctx);\n        // the body runs once per string key and once per symbol key, since a key schema can accept symbols\n        emitOwnKeys(doc, ctx, accessor, kVar, (d) => {\n            d.write(`let ${outKeyVar} = ${keyFast}(${kVar});`);\n            // Numeric-string retry, mirroring the runtime: a key the schema rejects as a string is tried again as a number, so z.record(z.number(), …) matches the numeric keys JavaScript stringified on the way in.\n            d.write(`if (${outKeyVar} === INVALID && typeof ${kVar} === \"string\" && ${numericConst}.test(${kVar})) ${outKeyVar} = ${keyFast}(Number(${kVar}));`);\n            if (isLoose) {\n                // A loose record keeps a key its schema rejects, copying the value across unvalidated rather than failing the parse.\n                d.write(`if (${outKeyVar} === INVALID) { ${outputVar}[${kVar}] = ${accessor}[${kVar}]; continue; }`);\n            }\n            else {\n                d.write(`if (${outKeyVar} === INVALID) return INVALID;`);\n            }\n            // The guard above tested the input key, but the schema can normalize an ordinary key into __proto__; re-check the one actually written under.\n            d.write(`if (${outKeyVar} === \"__proto__\") continue;`);\n            // Read once: the raw expression would be evaluated again by the output write below, so an accessor could return an unvalidated second value.\n            const valueVar = newVar(ctx);\n            d.write(`const ${valueVar} = ${accessor}[${kVar}];`);\n            const valOutput = compileChild(d, ctx, def.valueType, valueVar);\n            d.write(`${outputVar}[${outKeyVar}] = ${valOutput};`);\n        });\n        return outputVar;\n    }\n    // Plain z.string() keys: every own enumerable string key's value is validated, and an own enumerable symbol key fails the string key schema, as it does in the runtime's Reflect.ownKeys walk.\n    emitOwnKeys(doc, ctx, accessor, kVar, (d) => {\n        d.write(`const ${valVar} = ${accessor}[${kVar}];`);\n        const valOutput = compileChild(d, ctx, def.valueType, valVar);\n        d.write(`${outputVar}[${kVar}] = ${valOutput};`);\n    }, `return INVALID;`);\n    return outputVar;\n}", True, True, value_1142, True)
                        value_1144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_1145 = local_t2p_l794_27b0d47a26_3
                        value_1146 = _Cell(value_1145)
                        value_1147 = local_t2p_l795_04ea3e215e_4
                        value_1148 = _Cell(value_1147)
                        value_1149 = local_t2p_l796_5bc983b448_5
                        value_1150 = _Cell(value_1149)
                        value_1151 = local_t2p_l797_4bfa0013d6_6
                        value_1152 = _Cell(value_1151)
                        value_1153 = _Vector([value_1146, value_1148, value_1150, value_1152], 4)
                        local_t2p_l869_068c6b426f_1153 = _Cell(value_1153)
                        value_1155 = local_t2p_l869_068c6b426f_1153
                        value_1156 = value_1155
                        value_1157 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1143, value_1144, value_1156, "generateRecordCheck", True, True)
                        local_t2p_l870_1c97df3b8c_1157 = value_1157
                        value_1159 = local_t2p_l804_35ac0914a3_26
                        value_1160 = local_t2p_l870_1c97df3b8c_1157
                        value_1161 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1159, value_1160, True)
                        value_1162 = local_t2p_l870_1c97df3b8c_1157
                        value_1163 = value_1162
                        value_1164 = value_1163
                        value_1165 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_1165, True)
                    value_1140()
                else:
                    pass
                value_1166 = local_t2p_l809_89e6ac0d34_97
                value_1167 = value_1166 <= 28
                if value_1167:
                    def value_1168():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        def value_1169():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_ffbe78d6f837.fn____npm_cache_packages_e149b34141797f1bdf_390fcccadc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_1169()
                            return _Function(unit_ffbe78d6f837.fn____npm_cache_packages_e149b34141797f1bdf_390fcccadc, invoke, clone, state._function_code(unit_ffbe78d6f837.fn____npm_cache_packages_e149b34141797f1bdf_390fcccadc), (state, ))
                        value_1170 = value_1169()
                        value_1171 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:82061", "generateMapCheck", 4.0, "function generateMapCheck(doc, ctx, schema, accessor) {\n    const def = schema._zod.def;\n    doc.write(`if (!(${accessor} instanceof Map)) return INVALID;`);\n    generateSizeGate(doc, schema, `${accessor}.size`);\n    const outputVar = newVar(ctx);\n    const kVar = newVar(ctx);\n    const valVar = newVar(ctx);\n    doc.write(`const ${outputVar} = new Map();`);\n    doc.write(`for (const [${kVar}, ${valVar}] of ${accessor}) {`);\n    doc.indented((d) => {\n        const keyOutput = generateCheck(d, ctx, def.keyType, kVar);\n        const valOutput = generateCheck(d, ctx, def.valueType, valVar);\n        d.write(`${outputVar}.set(${keyOutput}, ${valOutput});`);\n    });\n    doc.write(`}`);\n    return outputVar;\n}", True, True, value_1170, True)
                        value_1172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_1173 = local_t2p_l794_27b0d47a26_3
                        value_1174 = _Cell(value_1173)
                        value_1175 = local_t2p_l795_04ea3e215e_4
                        value_1176 = _Cell(value_1175)
                        value_1177 = local_t2p_l796_5bc983b448_5
                        value_1178 = _Cell(value_1177)
                        value_1179 = local_t2p_l797_4bfa0013d6_6
                        value_1180 = _Cell(value_1179)
                        value_1181 = _Vector([value_1174, value_1176, value_1178, value_1180], 4)
                        local_t2p_l871_93477ab4a2_1181 = _Cell(value_1181)
                        value_1183 = local_t2p_l871_93477ab4a2_1181
                        value_1184 = value_1183
                        value_1185 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1171, value_1172, value_1184, "generateMapCheck", True, True)
                        local_t2p_l872_b37558516d_1185 = value_1185
                        value_1187 = local_t2p_l804_35ac0914a3_26
                        value_1188 = local_t2p_l872_b37558516d_1185
                        value_1189 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1187, value_1188, True)
                        value_1190 = local_t2p_l872_b37558516d_1185
                        value_1191 = value_1190
                        value_1192 = value_1191
                        value_1193 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_1193, True)
                    value_1168()
                else:
                    pass
                value_1194 = local_t2p_l809_89e6ac0d34_97
                value_1195 = value_1194 <= 29
                if value_1195:
                    def value_1196():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        def value_1197():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_20d5a04e0279.fn____npm_cache_packages_e149b34141797f1bdf_aa07c31c9e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_1197()
                            return _Function(unit_20d5a04e0279.fn____npm_cache_packages_e149b34141797f1bdf_aa07c31c9e, invoke, clone, state._function_code(unit_20d5a04e0279.fn____npm_cache_packages_e149b34141797f1bdf_aa07c31c9e), (state, ))
                        value_1198 = value_1197()
                        value_1199 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:82773", "generateSetCheck", 4.0, "function generateSetCheck(doc, ctx, schema, accessor) {\n    const def = schema._zod.def;\n    doc.write(`if (!(${accessor} instanceof Set)) return INVALID;`);\n    generateSizeGate(doc, schema, `${accessor}.size`);\n    const outputVar = newVar(ctx);\n    const valVar = newVar(ctx);\n    doc.write(`const ${outputVar} = new Set();`);\n    doc.write(`for (const ${valVar} of ${accessor}) {`);\n    doc.indented((d) => {\n        const valOutput = generateCheck(d, ctx, def.valueType, valVar);\n        d.write(`${outputVar}.add(${valOutput});`);\n    });\n    doc.write(`}`);\n    return outputVar;\n}", True, True, value_1198, True)
                        value_1200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_1201 = local_t2p_l794_27b0d47a26_3
                        value_1202 = _Cell(value_1201)
                        value_1203 = local_t2p_l795_04ea3e215e_4
                        value_1204 = _Cell(value_1203)
                        value_1205 = local_t2p_l796_5bc983b448_5
                        value_1206 = _Cell(value_1205)
                        value_1207 = local_t2p_l797_4bfa0013d6_6
                        value_1208 = _Cell(value_1207)
                        value_1209 = _Vector([value_1202, value_1204, value_1206, value_1208], 4)
                        local_t2p_l873_0f0d041dcc_1209 = _Cell(value_1209)
                        value_1211 = local_t2p_l873_0f0d041dcc_1209
                        value_1212 = value_1211
                        value_1213 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1199, value_1200, value_1212, "generateSetCheck", True, True)
                        local_t2p_l874_6b05b47c9c_1213 = value_1213
                        value_1215 = local_t2p_l804_35ac0914a3_26
                        value_1216 = local_t2p_l874_6b05b47c9c_1213
                        value_1217 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1215, value_1216, True)
                        value_1218 = local_t2p_l874_6b05b47c9c_1213
                        value_1219 = value_1218
                        value_1220 = value_1219
                        value_1221 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_1221, True)
                    value_1196()
                else:
                    pass
                value_1222 = local_t2p_l809_89e6ac0d34_97
                value_1223 = value_1222 <= 30
                if value_1223:
                    def value_1224():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        def value_1225():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_e3ba3ae83e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_1225()
                            return _Function(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_e3ba3ae83e, invoke, clone, state._function_code(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_e3ba3ae83e), (state, ))
                        value_1226 = value_1225()
                        value_1227 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:83362", "generateFileCheck", 2.0, "function generateFileCheck(doc, accessor) {\n    // Runtime $ZodFile is a bare `instanceof File`, including the implicit global lookup. The previous duck-typed fallback accepted arbitrary {name, size} objects in File-less environments — behavior the runtime never had.\n    doc.write(`if (!(${accessor} instanceof File)) return INVALID;`);\n    return accessor;\n}", True, True, value_1226, True)
                        value_1228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_1229 = local_t2p_l794_27b0d47a26_3
                        value_1230 = _Cell(value_1229)
                        value_1231 = local_t2p_l797_4bfa0013d6_6
                        value_1232 = _Cell(value_1231)
                        value_1233 = _Vector([value_1230, value_1232], 2)
                        local_t2p_l875_a1e9e482e6_1233 = _Cell(value_1233)
                        value_1235 = local_t2p_l875_a1e9e482e6_1233
                        value_1236 = value_1235
                        value_1237 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1227, value_1228, value_1236, "generateFileCheck", True, True)
                        local_t2p_l876_47a0f54ff9_1237 = value_1237
                        value_1239 = local_t2p_l804_35ac0914a3_26
                        value_1240 = local_t2p_l876_47a0f54ff9_1237
                        value_1241 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1239, value_1240, True)
                        value_1242 = local_t2p_l876_47a0f54ff9_1237
                        value_1243 = value_1242
                        value_1244 = value_1243
                        value_1245 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_1245, True)
                    value_1224()
                else:
                    pass
                value_1246 = local_t2p_l809_89e6ac0d34_97
                value_1247 = value_1246 <= 31
                if value_1247:
                    def value_1248():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        def value_1249():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_6e56b03e3c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_1249()
                            return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_6e56b03e3c, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_6e56b03e3c), (state, ))
                        value_1250 = value_1249()
                        value_1251 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:83725", "generateTemplateLiteralCheck", 4.0, "function generateTemplateLiteralCheck(doc, ctx, schema, accessor) {\n    doc.write(`if (typeof ${accessor} !== \"string\") return INVALID;`);\n    // Template literal schemas have a pre-computed pattern in _zod.pattern\n    const pattern = schema._zod.pattern;\n    if (pattern) {\n        const patternConst = addConstant(ctx, pattern);\n        doc.write(`${patternConst}.lastIndex = 0;`);\n        doc.write(`if (!${patternConst}.test(${accessor})) return INVALID;`);\n    }\n    return accessor;\n}", True, True, value_1250, True)
                        value_1252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_1253 = local_t2p_l794_27b0d47a26_3
                        value_1254 = _Cell(value_1253)
                        value_1255 = local_t2p_l795_04ea3e215e_4
                        value_1256 = _Cell(value_1255)
                        value_1257 = local_t2p_l796_5bc983b448_5
                        value_1258 = _Cell(value_1257)
                        value_1259 = local_t2p_l797_4bfa0013d6_6
                        value_1260 = _Cell(value_1259)
                        value_1261 = _Vector([value_1254, value_1256, value_1258, value_1260], 4)
                        local_t2p_l877_419d30831f_1261 = _Cell(value_1261)
                        value_1263 = local_t2p_l877_419d30831f_1261
                        value_1264 = value_1263
                        value_1265 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1251, value_1252, value_1264, "generateTemplateLiteralCheck", True, True)
                        local_t2p_l878_8a378dbd45_1265 = value_1265
                        value_1267 = local_t2p_l804_35ac0914a3_26
                        value_1268 = local_t2p_l878_8a378dbd45_1265
                        value_1269 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1267, value_1268, True)
                        value_1270 = local_t2p_l878_8a378dbd45_1265
                        value_1271 = value_1270
                        value_1272 = value_1271
                        value_1273 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_1273, True)
                    value_1248()
                else:
                    pass
                value_1274 = local_t2p_l809_89e6ac0d34_97
                value_1275 = value_1274 <= 32
                if value_1275:
                    def value_1276():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        def value_1277():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_de894f4ee5(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_1277()
                            return _Function(unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_de894f4ee5, invoke, clone, state._function_code(unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_de894f4ee5), (state, ))
                        value_1278 = value_1277()
                        value_1279 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:84216", "generateLazyCheck", 4.0, "function generateLazyCheck(doc, ctx, schema, accessor) {\n    // For lazy schemas, we use a cached parser that falls back to runtime Zod parsing This handles recursive schemas correctly by avoiding infinite compilation loops\n    const def = schema._zod.def;\n    const getterConst = addUserConstant(ctx, def.getter);\n    const cacheConst = addConstant(ctx, { parser: null });\n    doc.write(`if (!${cacheConst}.parser) {`);\n    doc.indented((d) => {\n        d.write(`const inner = ${getterConst}();`);\n        d.write(`${cacheConst}.parser = function(input) {`);\n        d.indented((d2) => {\n            // Use runtime Zod parsing - this correctly handles recursive schemas Pass an empty ctx like runtimeRun does — runtime parsers read ctx.skipChecks/ctx.direction unconditionally and crash on undefined.\n            d2.write(`const result = inner._zod.run({ value: input, issues: [] }, {});`);\n            d2.write(`return result.issues.length === 0 ? result.value : INVALID;`);\n        });\n        d.write(`};`);\n    });\n    doc.write(`}`);\n    const outputVar = newVar(ctx);\n    doc.write(`const ${outputVar} = ${cacheConst}.parser(${accessor});`);\n    doc.write(`if (${outputVar} === INVALID) return INVALID;`);\n    return outputVar;\n}", True, True, value_1278, True)
                        value_1280 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_1281 = local_t2p_l794_27b0d47a26_3
                        value_1282 = _Cell(value_1281)
                        value_1283 = local_t2p_l795_04ea3e215e_4
                        value_1284 = _Cell(value_1283)
                        value_1285 = local_t2p_l796_5bc983b448_5
                        value_1286 = _Cell(value_1285)
                        value_1287 = local_t2p_l797_4bfa0013d6_6
                        value_1288 = _Cell(value_1287)
                        value_1289 = _Vector([value_1282, value_1284, value_1286, value_1288], 4)
                        local_t2p_l879_00509f165a_1289 = _Cell(value_1289)
                        value_1291 = local_t2p_l879_00509f165a_1289
                        value_1292 = value_1291
                        value_1293 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1279, value_1280, value_1292, "generateLazyCheck", True, True)
                        local_t2p_l880_52670afae0_1293 = value_1293
                        value_1295 = local_t2p_l804_35ac0914a3_26
                        value_1296 = local_t2p_l880_52670afae0_1293
                        value_1297 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1295, value_1296, True)
                        value_1298 = local_t2p_l880_52670afae0_1293
                        value_1299 = value_1298
                        value_1300 = value_1299
                        value_1301 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_1301, True)
                    value_1276()
                else:
                    pass
                value_1302 = local_t2p_l809_89e6ac0d34_97
                value_1303 = value_1302 <= 33
                if value_1303:
                    def value_1304():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        def value_1305():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_014d640ced(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_1305()
                            return _Function(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_014d640ced, invoke, clone, state._function_code(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_014d640ced), (state, ))
                        value_1306 = value_1305()
                        value_1307 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:85455", "generatePipeCheck", 4.0, "function generatePipeCheck(doc, ctx, schema, accessor) {\n    const def = schema._zod.def;\n    // Validate input type first\n    const inputOutput = generateCheck(doc, ctx, def.in, accessor);\n    if (def.transform) {\n        // Apply transform and validate output. The transform may read its second `payload` argument (codec transforms like z.stringbool() push issues there) so wrap the call in a helper that spoofs a payload. Pushed issues signal INVALID and the wrapper falls back to the runtime, and a plain function handing back a promise answers INVALID too — union parity, but not a decidable rejection at the top level.\n        if (isAsyncFunction(def.transform)) {\n            throw new ZodCompileAsyncError(\"z.compile: async transforms in pipes are not supported\");\n        }\n        const transformFn = def.transform;\n        const helperFn = (value) => {\n            // `addIssue` has to be here: a transform reporting through it is reporting, not failing. Without it the call threw a TypeError that the old catch swallowed into a fallback, so every ctx.addIssue transform quietly lost its fast path and the real error was never visible.\n            const fakePayload = { value, issues: [], addIssue: pushIssue };\n            // A throw is deliberately not caught. The interpreter lets one propagate out of the whole parse; swallowing it into INVALID turned a thrown error into a merely-rejected union branch, so a later branch answered instead.\n            const result = transformFn(value, fakePayload);\n            if (result instanceof Promise)\n                return INVALID;\n            return fakePayload.issues.length === 0 ? result : INVALID;\n        };\n        const helperConst = addUserConstant(ctx, helperFn);\n        const transformedVar = newVar(ctx);\n        doc.write(`const ${transformedVar} = ${helperConst}(${inputOutput});`);\n        doc.write(`if (${transformedVar} === INVALID) return INVALID;`);\n        return generateCheck(doc, ctx, def.out, transformedVar);\n    }\n    else {\n        // No transform - validate output type on same value\n        return generateCheck(doc, ctx, def.out, inputOutput);\n    }\n}", True, True, value_1306, True)
                        value_1308 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_1309 = local_t2p_l794_27b0d47a26_3
                        value_1310 = _Cell(value_1309)
                        value_1311 = local_t2p_l795_04ea3e215e_4
                        value_1312 = _Cell(value_1311)
                        value_1313 = local_t2p_l796_5bc983b448_5
                        value_1314 = _Cell(value_1313)
                        value_1315 = local_t2p_l797_4bfa0013d6_6
                        value_1316 = _Cell(value_1315)
                        value_1317 = _Vector([value_1310, value_1312, value_1314, value_1316], 4)
                        local_t2p_l881_b4a7eb71be_1317 = _Cell(value_1317)
                        value_1319 = local_t2p_l881_b4a7eb71be_1317
                        value_1320 = value_1319
                        value_1321 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1307, value_1308, value_1320, "generatePipeCheck", True, True)
                        local_t2p_l882_9d551eadc5_1321 = value_1321
                        value_1323 = local_t2p_l804_35ac0914a3_26
                        value_1324 = local_t2p_l882_9d551eadc5_1321
                        value_1325 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1323, value_1324, True)
                        value_1326 = local_t2p_l882_9d551eadc5_1321
                        value_1327 = value_1326
                        value_1328 = value_1327
                        value_1329 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_1329, True)
                    value_1304()
                else:
                    pass
                value_1330 = local_t2p_l809_89e6ac0d34_97
                value_1331 = value_1330 <= 34
                if value_1331:
                    def value_1332():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        def value_1333():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_a629dcdca9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_1333()
                            return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_a629dcdca9, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_a629dcdca9), (state, ))
                        value_1334 = value_1333()
                        value_1335 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:87782", "generateCustomCheck", 4.0, "function generateCustomCheck(doc, ctx, schema, accessor) {\n    const def = schema._zod.def;\n    if (def.fn) {\n        // Check for async function\n        if (isAsyncFunction(def.fn)) {\n            throw new ZodCompileAsyncError(\"z.compile: async custom predicates are not supported\");\n        }\n        // Custom schema with a predicate function (e.g. z.instanceof). `isAsyncFunction` above is syntactic, so a plain function returning a promise reaches here, and a promise is truthy — it would read as a pass where the interpreter throws.\n        const fnConst = addUserConstant(ctx, def.fn);\n        const throwAsyncConst = addConstant(ctx, throwAsync);\n        const resVar = newVar(ctx);\n        doc.write(`const ${resVar} = ${fnConst}(${accessor});`);\n        doc.write(`if (${resVar} instanceof Promise) ${throwAsyncConst}();`);\n        doc.write(`if (!${resVar}) return INVALID;`);\n    }\n    else {\n        throw new ZodCompileUnsupportedError(\"custom schema without a predicate function\");\n    }\n    return accessor;\n}", True, True, value_1334, True)
                        value_1336 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_1337 = local_t2p_l794_27b0d47a26_3
                        value_1338 = _Cell(value_1337)
                        value_1339 = local_t2p_l795_04ea3e215e_4
                        value_1340 = _Cell(value_1339)
                        value_1341 = local_t2p_l796_5bc983b448_5
                        value_1342 = _Cell(value_1341)
                        value_1343 = local_t2p_l797_4bfa0013d6_6
                        value_1344 = _Cell(value_1343)
                        value_1345 = _Vector([value_1338, value_1340, value_1342, value_1344], 4)
                        local_t2p_l883_04753322ef_1345 = _Cell(value_1345)
                        value_1347 = local_t2p_l883_04753322ef_1345
                        value_1348 = value_1347
                        value_1349 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1335, value_1336, value_1348, "generateCustomCheck", True, True)
                        local_t2p_l884_c044311f5f_1349 = value_1349
                        value_1351 = local_t2p_l804_35ac0914a3_26
                        value_1352 = local_t2p_l884_c044311f5f_1349
                        value_1353 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1351, value_1352, True)
                        value_1354 = local_t2p_l884_c044311f5f_1349
                        value_1355 = value_1354
                        value_1356 = value_1355
                        value_1357 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_1357, True)
                    value_1332()
                else:
                    pass
                value_1358 = local_t2p_l809_89e6ac0d34_97
                value_1359 = value_1358 <= 35
                if value_1359:
                    def value_1360():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        def value_1361():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_ffbe78d6f837.fn____npm_cache_packages_e149b34141797f1bdf_586256fd78(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_1361()
                            return _Function(unit_ffbe78d6f837.fn____npm_cache_packages_e149b34141797f1bdf_586256fd78, invoke, clone, state._function_code(unit_ffbe78d6f837.fn____npm_cache_packages_e149b34141797f1bdf_586256fd78), (state, ))
                        value_1362 = value_1361()
                        value_1363 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:90787", "generateTransformCheck", 4.0, "function generateTransformCheck(doc, ctx, schema, accessor) {\n    const def = schema._zod.def;\n    if (def.transform) {\n        // Check for async transform\n        if (isAsyncFunction(def.transform)) {\n            throw new ZodCompileAsyncError(\"z.compile: async transforms are not supported\");\n        }\n        // Create a helper that runs the transform and returns the result or INVALID on error\n        const transformFn = def.transform;\n        const helperFn = (value) => {\n            const fakePayload = { value, issues: [], addIssue: pushIssue };\n            // As in the pipe helper: a throw propagates, because the interpreter lets it out of the whole parse rather than treating it as a failed branch.\n            const result = transformFn(value, fakePayload);\n            if (result instanceof Promise)\n                return INVALID;\n            return fakePayload.issues.length === 0 ? result : INVALID;\n        };\n        const helperConst = addUserConstant(ctx, helperFn);\n        const outputVar = newVar(ctx);\n        doc.write(`const ${outputVar} = ${helperConst}(${accessor});`);\n        doc.write(`if (${outputVar} === INVALID) return INVALID;`);\n        return outputVar;\n    }\n    return accessor;\n}", True, True, value_1362, True)
                        value_1364 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_1365 = local_t2p_l794_27b0d47a26_3
                        value_1366 = _Cell(value_1365)
                        value_1367 = local_t2p_l795_04ea3e215e_4
                        value_1368 = _Cell(value_1367)
                        value_1369 = local_t2p_l796_5bc983b448_5
                        value_1370 = _Cell(value_1369)
                        value_1371 = local_t2p_l797_4bfa0013d6_6
                        value_1372 = _Cell(value_1371)
                        value_1373 = _Vector([value_1366, value_1368, value_1370, value_1372], 4)
                        local_t2p_l885_4a798794b6_1373 = _Cell(value_1373)
                        value_1375 = local_t2p_l885_4a798794b6_1373
                        value_1376 = value_1375
                        value_1377 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1363, value_1364, value_1376, "generateTransformCheck", True, True)
                        local_t2p_l886_1e2d09f06c_1377 = value_1377
                        value_1379 = local_t2p_l804_35ac0914a3_26
                        value_1380 = local_t2p_l886_1e2d09f06c_1377
                        value_1381 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1379, value_1380, True)
                        value_1382 = local_t2p_l886_1e2d09f06c_1377
                        value_1383 = value_1382
                        value_1384 = value_1383
                        value_1385 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_1385, True)
                    value_1360()
                else:
                    pass
                value_1386 = local_t2p_l809_89e6ac0d34_97
                value_1387 = value_1386 <= 36
                if value_1387:
                    def value_1388():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        def value_1389():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_d6a6f057fd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_1389()
                            return _Function(unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_d6a6f057fd, invoke, clone, state._function_code(unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_d6a6f057fd), (state, ))
                        value_1390 = value_1389()
                        value_1391 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:89530", "generateCatchCheck", 4.0, "function generateCatchCheck(doc, ctx, schema, accessor) {\n    const def = schema._zod.def;\n    // An untagged catchValue is a user callback, and one reading `ctx.error` needs the caller's per-parse error map. Catch *succeeds*, so a wrong message there is unobservable — refuse at codegen, and not islandable either, since `runtimeRun` has no context to hand it.\n    if (!def.catchValue[util.CONSTANT_CATCH]) {\n        throw new ZodCompileUnsupportedError(\"catch with a callback (only a constant catch value compiles)\", false);\n    }\n    const outputVar = newVar(ctx);\n    doc.write(`let ${outputVar} = (() => {`);\n    doc.indented((d) => {\n        const innerOut = compileChild(d, ctx, def.innerType, accessor);\n        d.write(`return ${innerOut};`);\n    });\n    doc.write(`})();`);\n    const innerConst = addConstant(ctx, def.innerType);\n    const catchConst = addUserConstant(ctx, def.catchValue);\n    const catchHelperConst = addConstant(ctx, runtimeCatch);\n    doc.write(`if (${outputVar} === INVALID) {`);\n    doc.indented((d) => {\n        d.write(`${outputVar} = ${catchHelperConst}(${innerConst}, ${catchConst}, ${accessor});`);\n        d.write(`if (${outputVar} === INVALID) return INVALID;`);\n    });\n    doc.write(`}`);\n    return outputVar;\n}", True, True, value_1390, True)
                        value_1392 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_1393 = local_t2p_l794_27b0d47a26_3
                        value_1394 = _Cell(value_1393)
                        value_1395 = local_t2p_l795_04ea3e215e_4
                        value_1396 = _Cell(value_1395)
                        value_1397 = local_t2p_l796_5bc983b448_5
                        value_1398 = _Cell(value_1397)
                        value_1399 = local_t2p_l797_4bfa0013d6_6
                        value_1400 = _Cell(value_1399)
                        value_1401 = _Vector([value_1394, value_1396, value_1398, value_1400], 4)
                        local_t2p_l887_cde8f3ad78_1401 = _Cell(value_1401)
                        value_1403 = local_t2p_l887_cde8f3ad78_1401
                        value_1404 = value_1403
                        value_1405 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1391, value_1392, value_1404, "generateCatchCheck", True, True)
                        local_t2p_l888_2e85d73c00_1405 = value_1405
                        value_1407 = local_t2p_l804_35ac0914a3_26
                        value_1408 = local_t2p_l888_2e85d73c00_1405
                        value_1409 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1407, value_1408, True)
                        value_1410 = local_t2p_l888_2e85d73c00_1405
                        value_1411 = value_1410
                        value_1412 = value_1411
                        value_1413 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                        raise _Thrown("_exception_c4b5d64af4dd8d", value_1413, True)
                    value_1388()
                else:
                    pass
                value_1414 = local_t2p_l809_89e6ac0d34_97
                value_1415 = value_1414 <= 37
                if value_1415:
                    def value_1416():
                        nonlocal local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, local_t2p_l809_89e6ac0d34_97
                        value_1417 = local_t2p_l802_ff0ab0d4d6_22
                        value_1418 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1417, True)
                        value_1419 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_1420 = value_1419
                        value_1421 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb
                        value_1421 = value_1421._value if not value_1421._state else value_1421.get()
                        value_1422 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1421, "ZodCompileUnsupportedError", True)
                        value_1423 = "schema type "
                        value_1424 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1423,))
                        value_1425 = local_t2p_l802_ff0ab0d4d6_22
                        value_1426 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1425, True)
                        value_1427 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_1426, True)
                        value_1428 = ""
                        value_1429 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1428,))
                        value_1430 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_1427, value_1429, True)
                        value_1431 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_1424, value_1430, True)
                        value_1432 = _Cell(value_1431)
                        value_1433 = _Vector([value_1432], 1)
                        local_t2p_l889_49782b2e23_1433 = _Cell(value_1433)
                        value_1435 = local_t2p_l889_49782b2e23_1433
                        value_1436 = value_1435
                        value_1437 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_1422, value_1436, True)
                        raise _Thrown("_exception_e18b50ad06c684", value_1437, True)
                    value_1416()
                else:
                    pass
            except _Thrown as value_100:
                if value_100.type_key == "_exception_c4b5d64af4dd8d":
                    local_t2p_l890_81eec5714b_1437 = _Cell(value_100.value)
                else:
                    raise
        except BaseException as value_100:
            value_99 = value_100
        if not isinstance(value_99, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_99):
                    pass
            except BaseException as value_100:
                value_99 = value_100
        if value_99 is not None:
            raise value_99
        value_1439 = local_t2p_l804_35ac0914a3_26
        value_1440 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1439, True)
        value_1441 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_1442 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_1440, value_1441, True)
        value_1443 = value_1442
        value_1444 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1443,))
        value_1445 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_1444, True)
        if value_1445:
            value_1446 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            raise _Return(value_1446)
        else:
            pass
        def value_1447():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_ffbe78d6f837.fn____npm_cache_packages_e149b34141797f1bdf_3fe36cf388(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1447()
            return _Function(unit_ffbe78d6f837.fn____npm_cache_packages_e149b34141797f1bdf_3fe36cf388, invoke, clone, state._function_code(unit_ffbe78d6f837.fn____npm_cache_packages_e149b34141797f1bdf_3fe36cf388), (state, ))
        value_1448 = value_1447()
        value_1449 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:13030", "generateChecks", 4.0, "function generateChecks(doc, ctx, schema, accessor) {\n    const schemaChecks = schema._zod.def.checks;\n    if (!schemaChecks || schemaChecks.length === 0)\n        return accessor;\n    // Track current accessor - may change if overwrite checks are encountered\n    let currentAccessor = accessor;\n    for (const check of schemaChecks) {\n        const def = check._zod.def;\n        // A custom `when` skips a check the fast path always runs; the one auto-defaulted on size/length classes matches its bail-on-first-failure.\n        if (def.when && !WHEN_DEFAULTED_CHECKS.has(def.check)) {\n            throw new ZodCompileUnsupportedError(`check with a custom \"when\" condition`);\n        }\n        switch (def.check) {\n            case \"greater_than\":\n                generateGreaterThanCheck(doc, ctx, def, currentAccessor);\n                break;\n            case \"less_than\":\n                generateLessThanCheck(doc, ctx, def, currentAccessor);\n                break;\n            case \"multiple_of\":\n                generateMultipleOfCheck(doc, ctx, def, currentAccessor);\n                break;\n            case \"number_format\":\n                generateNumberFormatCheck(doc, def, currentAccessor);\n                break;\n            case \"min_length\": {\n                const min = numericOperand(def.minimum, \"min_length\");\n                const len = codePointLengthVar(doc, ctx, currentAccessor, `${currentAccessor}.length >= ${min} && ${currentAccessor}.length < ${def.minimum * 2}`);\n                doc.write(`if (${len} < ${min}) return INVALID;`);\n                break;\n            }\n            case \"max_length\": {\n                const max = numericOperand(def.maximum, \"max_length\");\n                const len = codePointLengthVar(doc, ctx, currentAccessor, `${currentAccessor}.length > ${max}`);\n                doc.write(`if (${len} > ${max}) return INVALID;`);\n                break;\n            }\n            case \"length_equals\": {\n                const exact = numericOperand(def.length, \"length_equals\");\n                const len = codePointLengthVar(doc, ctx, currentAccessor, `${currentAccessor}.length >= ${exact} && ${currentAccessor}.length <= ${def.length * 2}`);\n                doc.write(`if (${len} !== ${exact}) return INVALID;`);\n                break;\n            }\n            case \"min_size\":\n                doc.write(`if (${currentAccessor}.size < ${numericOperand(def.minimum, \"min_size\")}) return INVALID;`);\n                break;\n            case \"max_size\":\n                doc.write(`if (${currentAccessor}.size > ${numericOperand(def.maximum, \"max_size\")}) return INVALID;`);\n                break;\n            case \"size_equals\":\n                doc.write(`if (${currentAccessor}.size !== ${numericOperand(def.size, \"size_equals\")}) return INVALID;`);\n                break;\n            case \"string_format\":\n                currentAccessor = generateStringFormatCheck(doc, ctx, def, currentAccessor);\n                break;\n            case \"custom\":\n                currentAccessor = generateCustomRefineCheck(doc, ctx, check, currentAccessor);\n                break;\n            case \"bigint_format\":\n                generateBigIntFormatCheck(doc, def, currentAccessor);\n                break;\n            case \"mime_type\":\n                generateMimeTypeCheck(doc, ctx, def, currentAccessor);\n                break;\n            case \"property\":\n                generatePropertyCheck(doc, ctx, def, currentAccessor);\n                break;\n            case \"properties\":\n                generatePropertiesChecks(doc, ctx, def, currentAccessor);\n                break;\n            case \"overwrite\": {\n                // Overwrite transforms the value - create new variable for transformed result\n                const newAccessor = newVar(ctx);\n                generateOverwriteCheck(doc, ctx, check, currentAccessor, newAccessor);\n                currentAccessor = newAccessor;\n                break;\n            }\n            default: {\n                void def;\n                throw new ZodCompileUnsupportedError(`check type ${def.check}`);\n            }\n        }\n    }\n    return currentAccessor;\n}", True, True, value_1448, True)
        value_1450 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_1451 = local_t2p_l794_27b0d47a26_3
        value_1452 = _Cell(value_1451)
        value_1453 = local_t2p_l795_04ea3e215e_4
        value_1454 = _Cell(value_1453)
        value_1455 = local_t2p_l796_5bc983b448_5
        value_1456 = _Cell(value_1455)
        value_1457 = local_t2p_l804_35ac0914a3_26
        value_1458 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1457, True)
        value_1459 = _Cell(value_1458)
        value_1460 = _Vector([value_1452, value_1454, value_1456, value_1459], 4)
        local_t2p_l891_d1382abcb2_1460 = _Cell(value_1460)
        value_1462 = local_t2p_l891_d1382abcb2_1460
        value_1463 = value_1462
        value_1464 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_1449, value_1450, value_1463, "generateChecks", True, True)
        raise _Return(value_1464)
        value_1465 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_1465)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3b985261ee = False
def fn____npm_cache_packages_e149b34141797f1bdf_3b985261ee(state, local_t2p_l2454_9eb3b13c12_0, local_t2p_l2455_fb9c441385_1, local_t2p_l2456_4cc45a7726_2, local_t2p_l2457_9f6f6f6ea3_3, local_t2p_l2458_3038aeeae7_4, local_t2p_l2459_fbdadc2596_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3b985261ee"
    if not _by_value:
        local_t2p_l2454_9eb3b13c12_0 = local_t2p_l2454_9eb3b13c12_0._value if not local_t2p_l2454_9eb3b13c12_0._state else local_t2p_l2454_9eb3b13c12_0.get()
        local_t2p_l2455_fb9c441385_1 = local_t2p_l2455_fb9c441385_1._value if not local_t2p_l2455_fb9c441385_1._state else local_t2p_l2455_fb9c441385_1.get()
        local_t2p_l2456_4cc45a7726_2 = local_t2p_l2456_4cc45a7726_2._value if not local_t2p_l2456_4cc45a7726_2._state else local_t2p_l2456_4cc45a7726_2.get()
        local_t2p_l2457_9f6f6f6ea3_3 = local_t2p_l2457_9f6f6f6ea3_3._value if not local_t2p_l2457_9f6f6f6ea3_3._state else local_t2p_l2457_9f6f6f6ea3_3.get()
        local_t2p_l2459_fbdadc2596_5 = local_t2p_l2459_fbdadc2596_5._value if not local_t2p_l2459_fbdadc2596_5._state else local_t2p_l2459_fbdadc2596_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b985261ee, unit_51fda80c043a, unit_67ea2f6cc884
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b985261ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b985261ee = True
    try:
        value_7 = local_t2p_l2454_9eb3b13c12_0
        value_8 = local_t2p_l2455_fb9c441385_1
        value_9 = local_t2p_l2459_fbdadc2596_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2456_4cc45a7726_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2457_9f6f6f6ea3_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l2459_fbdadc2596_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l2459_fbdadc2596_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_e248500872(state, value_7, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_74d48eb310 = False
def fn____npm_cache_packages_e149b34141797f1bdf_74d48eb310(state, local_t2p_l2560_5c25be2b10_0, local_t2p_l2561_a57989ca00_1, local_t2p_l2562_38437dc815_2, local_t2p_l2563_945700f8cb_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_74d48eb310"
    if not _by_value:
        local_t2p_l2560_5c25be2b10_0 = local_t2p_l2560_5c25be2b10_0._value if not local_t2p_l2560_5c25be2b10_0._state else local_t2p_l2560_5c25be2b10_0.get()
        local_t2p_l2561_a57989ca00_1 = local_t2p_l2561_a57989ca00_1._value if not local_t2p_l2561_a57989ca00_1._state else local_t2p_l2561_a57989ca00_1.get()
        local_t2p_l2563_945700f8cb_3 = local_t2p_l2563_945700f8cb_3._value if not local_t2p_l2563_945700f8cb_3._state else local_t2p_l2563_945700f8cb_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_74d48eb310, unit_51fda80c043a, unit_67ea2f6cc884
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_74d48eb310:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_74d48eb310 = True
    try:
        value_5 = local_t2p_l2561_a57989ca00_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2563_945700f8cb_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2560_5c25be2b10_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2563_945700f8cb_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2563_945700f8cb_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_8d154d09f7(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6d18ae090b = False
def fn____npm_cache_packages_e149b34141797f1bdf_6d18ae090b(state, local_t2p_l2564_b16b5e73f4_0, local_t2p_l2565_90f0dea003_1, local_t2p_l2566_a0bd36453a_2, local_t2p_l2567_2b1d7feea3_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6d18ae090b"
    if not _by_value:
        local_t2p_l2564_b16b5e73f4_0 = local_t2p_l2564_b16b5e73f4_0._value if not local_t2p_l2564_b16b5e73f4_0._state else local_t2p_l2564_b16b5e73f4_0.get()
        local_t2p_l2565_90f0dea003_1 = local_t2p_l2565_90f0dea003_1._value if not local_t2p_l2565_90f0dea003_1._state else local_t2p_l2565_90f0dea003_1.get()
        local_t2p_l2567_2b1d7feea3_3 = local_t2p_l2567_2b1d7feea3_3._value if not local_t2p_l2567_2b1d7feea3_3._state else local_t2p_l2567_2b1d7feea3_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d18ae090b, unit_e96060603661
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d18ae090b:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_8 as unit_e96060603661
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d18ae090b = True
    try:
        value_5 = local_t2p_l2565_90f0dea003_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2567_2b1d7feea3_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2564_b16b5e73f4_0
        value_10 = _Cell(value_9)
        value_11 = unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_a5d39e8631(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3e2d5c0d18 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3e2d5c0d18(state, local_t2p_l2636_043cf7a3dc_0, local_t2p_l2637_e1b25702c3_1, local_t2p_l2638_aeecc47dc1_2, local_t2p_l2639_5ac30c922b_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3e2d5c0d18"
    if not _by_value:
        local_t2p_l2636_043cf7a3dc_0 = local_t2p_l2636_043cf7a3dc_0._value if not local_t2p_l2636_043cf7a3dc_0._state else local_t2p_l2636_043cf7a3dc_0.get()
        local_t2p_l2637_e1b25702c3_1 = local_t2p_l2637_e1b25702c3_1._value if not local_t2p_l2637_e1b25702c3_1._state else local_t2p_l2637_e1b25702c3_1.get()
        local_t2p_l2639_5ac30c922b_3 = local_t2p_l2639_5ac30c922b_3._value if not local_t2p_l2639_5ac30c922b_3._state else local_t2p_l2639_5ac30c922b_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e2d5c0d18, unit_3096248fcb8f, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e2d5c0d18:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_5 as unit_3096248fcb8f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e2d5c0d18 = True
    try:
        value_5 = local_t2p_l2637_e1b25702c3_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2639_5ac30c922b_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2636_043cf7a3dc_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2639_5ac30c922b_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2639_5ac30c922b_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l2639_5ac30c922b_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l2639_5ac30c922b_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d00d9d65a7(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e6f56cb600 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e6f56cb600(state, local_t2p_l2648_5156f2e91c_0, local_t2p_l2649_3240fbff18_1, local_t2p_l2650_281953fed8_2, local_t2p_l2651_f2b469e316_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e6f56cb600"
    if not _by_value:
        local_t2p_l2648_5156f2e91c_0 = local_t2p_l2648_5156f2e91c_0._value if not local_t2p_l2648_5156f2e91c_0._state else local_t2p_l2648_5156f2e91c_0.get()
        local_t2p_l2649_3240fbff18_1 = local_t2p_l2649_3240fbff18_1._value if not local_t2p_l2649_3240fbff18_1._state else local_t2p_l2649_3240fbff18_1.get()
        local_t2p_l2651_f2b469e316_3 = local_t2p_l2651_f2b469e316_3._value if not local_t2p_l2651_f2b469e316_3._state else local_t2p_l2651_f2b469e316_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e6f56cb600, unit_51fda80c043a, unit_71e806ae5b9b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e6f56cb600:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_4 as unit_71e806ae5b9b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e6f56cb600 = True
    try:
        value_5 = local_t2p_l2649_3240fbff18_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2651_f2b469e316_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2648_5156f2e91c_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2651_f2b469e316_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2651_f2b469e316_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l2651_f2b469e316_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l2651_f2b469e316_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_868dba25d9(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_04203510da = False
def fn____npm_cache_packages_e149b34141797f1bdf_04203510da(state, local_t2p_l2735_c034ba3038_0, local_t2p_l2736_cb9a03fa13_1, local_t2p_l2737_844783ef6a_2, local_t2p_l2738_8852c151a6_3, local_t2p_l2739_4a749b00f8_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_04203510da"
    if not _by_value:
        local_t2p_l2735_c034ba3038_0 = local_t2p_l2735_c034ba3038_0._value if not local_t2p_l2735_c034ba3038_0._state else local_t2p_l2735_c034ba3038_0.get()
        local_t2p_l2739_4a749b00f8_4 = local_t2p_l2739_4a749b00f8_4._value if not local_t2p_l2739_4a749b00f8_4._state else local_t2p_l2739_4a749b00f8_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_04203510da, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_04203510da:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_04203510da = True
    try:
        value_6 = local_t2p_l2739_4a749b00f8_4
        value_7 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_6, True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = "symbol"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_9, value_11, True)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
        if value_15:
            value_17 = "["
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
            value_19 = local_t2p_l2735_c034ba3038_0
            value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_19, True)
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_22 = local_t2p_l2739_4a749b00f8_4
            value_23 = _Cell(value_22)
            value_24 = _Vector([value_23], 1)
            local_t2p_l2740_876a097b68_24 = _Cell(value_24)
            value_26 = local_t2p_l2740_876a097b68_24
            value_27 = value_26
            value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_20, value_21, value_27, "keyExpr", True, True)
            value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_28, True)
            value_30 = "]"
            value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
            value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_29, value_31, True)
            value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_18, value_32, True)
            value_16 = value_33
        else:
            value_34 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
            value_34 = value_34._value if not value_34._state else value_34.get()
            value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_34, True)
            local_t2p_l2741_3ccf936f28_35 = value_35
            value_37 = local_t2p_l2741_3ccf936f28_35
            value_38 = "esc"
            value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
            value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_37, value_39, True)
            local_t2p_l2742_38df97f94f_40 = value_40
            value_42 = local_t2p_l2741_3ccf936f28_35
            value_43 = local_t2p_l2742_38df97f94f_40
            value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_42, value_43, True)
            local_t2p_l2743_d8c6c99868_44 = value_44
            value_46 = local_t2p_l2743_d8c6c99868_44
            value_47 = local_t2p_l2741_3ccf936f28_35
            value_48 = local_t2p_l2742_38df97f94f_40
            value_49 = local_t2p_l2739_4a749b00f8_4
            value_50 = _Cell(value_49)
            value_51 = _Vector([value_50], 1)
            local_t2p_l2744_9172d369a0_51 = _Cell(value_51)
            value_53 = local_t2p_l2744_9172d369a0_51
            value_54 = value_53
            value_55 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_46, value_47, value_48, value_54, True)
            value_56 = value_55
            value_16 = value_56
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8c8890bd34 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8c8890bd34(state, local_t2p_l2745_c3a590ed24_0, local_t2p_l2746_7441c9b066_1, local_t2p_l2747_90802e0a88_2, local_t2p_l2748_e8f13c4662_3, local_t2p_l2749_60afa86d19_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8c8890bd34"
    if not _by_value:
        local_t2p_l2745_c3a590ed24_0 = local_t2p_l2745_c3a590ed24_0._value if not local_t2p_l2745_c3a590ed24_0._state else local_t2p_l2745_c3a590ed24_0.get()
        local_t2p_l2746_7441c9b066_1 = local_t2p_l2746_7441c9b066_1._value if not local_t2p_l2746_7441c9b066_1._state else local_t2p_l2746_7441c9b066_1.get()
        local_t2p_l2747_90802e0a88_2 = local_t2p_l2747_90802e0a88_2._value if not local_t2p_l2747_90802e0a88_2._state else local_t2p_l2747_90802e0a88_2.get()
        local_t2p_l2749_60afa86d19_4 = local_t2p_l2749_60afa86d19_4._value if not local_t2p_l2749_60afa86d19_4._state else local_t2p_l2749_60afa86d19_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c8890bd34, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c8890bd34:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c8890bd34 = True
    try:
        value_6 = local_t2p_l2745_c3a590ed24_0
        value_7 = local_t2p_l2749_60afa86d19_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2746_7441c9b066_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2747_90802e0a88_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2749_60afa86d19_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = fn____npm_cache_packages_e149b34141797f1bdf_04203510da(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_142463df74 = False
def fn____npm_cache_packages_e149b34141797f1bdf_142463df74(state, local_t2p_l3073_c6859974d5_0, local_t2p_l3074_088d5522ce_1, local_t2p_l3075_6087d86eba_2, local_t2p_l3076_2d7ffab9e3_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_142463df74"
    if not _by_value:
        local_t2p_l3073_c6859974d5_0 = local_t2p_l3073_c6859974d5_0._value if not local_t2p_l3073_c6859974d5_0._state else local_t2p_l3073_c6859974d5_0.get()
        local_t2p_l3074_088d5522ce_1 = local_t2p_l3074_088d5522ce_1._value if not local_t2p_l3074_088d5522ce_1._state else local_t2p_l3074_088d5522ce_1.get()
        local_t2p_l3076_2d7ffab9e3_3 = local_t2p_l3076_2d7ffab9e3_3._value if not local_t2p_l3076_2d7ffab9e3_3._state else local_t2p_l3076_2d7ffab9e3_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_142463df74, unit_3096248fcb8f, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_142463df74:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_5 as unit_3096248fcb8f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_142463df74 = True
    try:
        value_5 = local_t2p_l3074_088d5522ce_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l3076_2d7ffab9e3_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l3073_c6859974d5_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l3076_2d7ffab9e3_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l3076_2d7ffab9e3_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l3076_2d7ffab9e3_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_cec20be3a3(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1e88d89784 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1e88d89784(state, local_t2p_l3137_373920fb86_0, local_t2p_l3138_40c572acc3_1, local_t2p_l3139_1c128a7f5b_2, local_t2p_l3140_e1b1d42ad3_3, local_t2p_l3141_d6bdd36336_4, local_t2p_l3142_26e6b42e41_5, local_t2p_l3143_0c6658a7c8_6, local_t2p_l3144_61af49c519_7, local_t2p_l3145_8fe8ab4370_8, local_t2p_l3146_dd96ffb509_9, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1e88d89784"
    if not _by_value:
        local_t2p_l3137_373920fb86_0 = local_t2p_l3137_373920fb86_0._value if not local_t2p_l3137_373920fb86_0._state else local_t2p_l3137_373920fb86_0.get()
        local_t2p_l3138_40c572acc3_1 = local_t2p_l3138_40c572acc3_1._value if not local_t2p_l3138_40c572acc3_1._state else local_t2p_l3138_40c572acc3_1.get()
        local_t2p_l3139_1c128a7f5b_2 = local_t2p_l3139_1c128a7f5b_2._value if not local_t2p_l3139_1c128a7f5b_2._state else local_t2p_l3139_1c128a7f5b_2.get()
        local_t2p_l3140_e1b1d42ad3_3 = local_t2p_l3140_e1b1d42ad3_3._value if not local_t2p_l3140_e1b1d42ad3_3._state else local_t2p_l3140_e1b1d42ad3_3.get()
        local_t2p_l3141_d6bdd36336_4 = local_t2p_l3141_d6bdd36336_4._value if not local_t2p_l3141_d6bdd36336_4._state else local_t2p_l3141_d6bdd36336_4.get()
        local_t2p_l3142_26e6b42e41_5 = local_t2p_l3142_26e6b42e41_5._value if not local_t2p_l3142_26e6b42e41_5._state else local_t2p_l3142_26e6b42e41_5.get()
        local_t2p_l3146_dd96ffb509_9 = local_t2p_l3146_dd96ffb509_9._value if not local_t2p_l3146_dd96ffb509_9._state else local_t2p_l3146_dd96ffb509_9.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1e88d89784, unit_51fda80c043a, unit_67ea2f6cc884, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1e88d89784:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1e88d89784 = True
    try:
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "innerOutput", False, True)
        local_t2p_l3147_4b245c88ca_11 = value_11
        value_13 = local_t2p_l3147_4b245c88ca_11
        def value_14():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_14()
            return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d), (state, ))
        value_15 = value_14()
        value_16 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:34243", "generateCheck", 4.0, "function generateCheck(doc, ctx, schema, accessor, needsValue = true) {\n    const def = schema._zod.def;\n    const type = def.type;\n    // A coercing schema would compile to the bare type test and reject what it should convert; inside a union that reads as a rejected branch, so refuse at codegen.\n    if (def.coerce) {\n        throw new ZodCompileUnsupportedError(`coercion (z.coerce.${type}())`);\n    }\n    // A node builds its output when its caller reads one, or when it carries checks of its own, since a check reads what was built. One polarity for the whole walk: this is what the node does, and it is what its children are told they need.\n    const buildsValue = needsValue || !!def.checks?.length;\n    let typeAccessor;\n    switch (type) {\n        case \"string\":\n            typeAccessor = generateStringCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"number\":\n            typeAccessor = generateNumberCheck(doc, schema, accessor);\n            break;\n        case \"boolean\":\n            typeAccessor = generateBooleanCheck(doc, accessor);\n            break;\n        case \"bigint\":\n            typeAccessor = generateBigIntCheck(doc, schema, accessor);\n            break;\n        case \"symbol\":\n            typeAccessor = generateSymbolCheck(doc, accessor);\n            break;\n        case \"undefined\":\n            typeAccessor = generateUndefinedCheck(doc, accessor);\n            break;\n        case \"null\":\n            typeAccessor = generateNullCheck(doc, accessor);\n            break;\n        case \"any\":\n        case \"unknown\":\n            // No check needed - pass through\n            typeAccessor = accessor;\n            break;\n        case \"never\":\n            doc.write(\"return INVALID;\");\n            typeAccessor = accessor;\n            break;\n        case \"void\":\n            typeAccessor = generateVoidCheck(doc, accessor);\n            break;\n        case \"nan\":\n            typeAccessor = generateNaNCheck(doc, accessor);\n            break;\n        case \"date\":\n            typeAccessor = generateDateCheck(doc, accessor);\n            break;\n        case \"object\":\n            typeAccessor = generateObjectCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"optional\":\n            typeAccessor = generateOptionalCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"nullable\":\n            typeAccessor = generateNullableCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"array\":\n            typeAccessor = generateArrayCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"literal\":\n            typeAccessor = generateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"enum\":\n            typeAccessor = generateEnumCheck(doc, ctx, schema, accessor);\n            break;\n        case \"readonly\": {\n            const innerOut = generateWrapperCheck(doc, ctx, schema, accessor);\n            // Runtime freezes the parsed value (schemas.ts handleReadonlyResult).\n            const frozenVar = newVar(ctx);\n            doc.write(`const ${frozenVar} = Object.freeze(${innerOut});`);\n            typeAccessor = frozenVar;\n            break;\n        }\n        case \"success\":\n            // Runtime output is `issues.length === 0`. The fast path only reaches\n            // here when the inner check passed (failure returns INVALID and the\n            // runtime fallback reproduces the inner issues), so the output is\n            // always `true`.\n            generateWrapperCheck(doc, ctx, schema, accessor);\n            typeAccessor = \"true\";\n            break;\n        case \"default\":\n        case \"prefault\":\n            typeAccessor = generateDefaultCheck(doc, ctx, schema, accessor);\n            break;\n        case \"nonoptional\":\n            typeAccessor = generateNonOptionalCheck(doc, ctx, schema, accessor);\n            break;\n        case \"tuple\":\n            typeAccessor = generateTupleCheck(doc, ctx, schema, accessor);\n            break;\n        case \"union\":\n            typeAccessor = generateUnionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"intersection\":\n            typeAccessor = generateIntersectionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"record\":\n            typeAccessor = generateRecordCheck(doc, ctx, schema, accessor);\n            break;\n        case \"map\":\n            typeAccessor = generateMapCheck(doc, ctx, schema, accessor);\n            break;\n        case \"set\":\n            typeAccessor = generateSetCheck(doc, ctx, schema, accessor);\n            break;\n        case \"file\":\n            typeAccessor = generateFileCheck(doc, accessor);\n            break;\n        case \"template_literal\":\n            typeAccessor = generateTemplateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"lazy\":\n            typeAccessor = generateLazyCheck(doc, ctx, schema, accessor);\n            break;\n        case \"pipe\":\n            typeAccessor = generatePipeCheck(doc, ctx, schema, accessor);\n            break;\n        case \"custom\":\n            typeAccessor = generateCustomCheck(doc, ctx, schema, accessor);\n            break;\n        case \"transform\":\n            typeAccessor = generateTransformCheck(doc, ctx, schema, accessor);\n            break;\n        case \"catch\":\n            typeAccessor = generateCatchCheck(doc, ctx, schema, accessor);\n            break;\n        default: {\n            void type;\n            throw new ZodCompileUnsupportedError(`schema type ${type}`);\n        }\n    }\n    // a node that built nothing has no checks to run: not building requires an empty check list\n    if (typeAccessor === null)\n        return null;\n    // Generate checks after the type-specific validation (may transform value)\n    return generateChecks(doc, ctx, schema, typeAccessor);\n}", True, True, value_15, True)
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_18 = local_t2p_l3146_dd96ffb509_9
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l3137_373920fb86_0
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l3139_1c128a7f5b_2
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22, True)
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "innerType", True)
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l3138_40c572acc3_1
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_19, value_21, value_25, value_27], 4)
        local_t2p_l3148_6f6045b7e7_28 = _Cell(value_28)
        value_30 = local_t2p_l3148_6f6045b7e7_28
        value_31 = value_30
        value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_16, value_17, value_31, "generateCheck", True, True)
        value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_32, True)
        value_34 = local_t2p_l3146_dd96ffb509_9
        local_t2p_l3149_b822c2e052_34 = value_34
        value_36 = local_t2p_l3149_b822c2e052_34
        value_37 = "write"
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
        value_39 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_36, value_38, True)
        local_t2p_l3150_e6c8b2b259_39 = value_39
        value_41 = local_t2p_l3149_b822c2e052_34
        value_42 = local_t2p_l3150_e6c8b2b259_39
        value_43 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_41, value_42, True)
        local_t2p_l3151_dfbaa1d4ad_43 = value_43
        value_45 = local_t2p_l3151_dfbaa1d4ad_43
        value_46 = local_t2p_l3149_b822c2e052_34
        value_47 = local_t2p_l3150_e6c8b2b259_39
        value_48 = ""
        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
        value_50 = local_t2p_l3140_e1b1d42ad3_3
        value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50, True)
        value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_51, True)
        value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_49, value_52, True)
        value_54 = " = "
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
        value_56 = local_t2p_l3147_4b245c88ca_11
        value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56, True)
        value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_57, True)
        value_59 = " === undefined ? "
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
        value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_58, value_60, True)
        value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_55, value_61, True)
        value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_53, value_62, True)
        value_64 = local_t2p_l3142_26e6b42e41_5
        value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_64, True)
        value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_65, True)
        value_67 = "("
        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
        value_69 = local_t2p_l3141_d6bdd36336_4
        value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_69, True)
        value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_70, True)
        value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_68, value_71, True)
        value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_66, value_72, True)
        value_74 = "()) : "
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
        value_76 = local_t2p_l3147_4b245c88ca_11
        value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_76, True)
        value_78 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_77, True)
        value_79 = ";"
        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
        value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_78, value_80, True)
        value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_75, value_81, True)
        value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_73, value_82, True)
        value_84 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_63, value_83, True)
        value_85 = _Cell(value_84)
        value_86 = _Vector([value_85], 1)
        local_t2p_l3152_f7d00e373d_86 = _Cell(value_86)
        value_88 = local_t2p_l3152_f7d00e373d_86
        value_89 = value_88
        value_90 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_45, value_46, value_47, value_89, True)
        value_91 = value_90
        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_92
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3cc0930ab8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3cc0930ab8(state, local_t2p_l3185_a63379f993_0, local_t2p_l3186_8ceb180a2d_1, local_t2p_l3187_dca8c4f939_2, local_t2p_l3188_4fe2df96cb_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3cc0930ab8"
    if not _by_value:
        local_t2p_l3185_a63379f993_0 = local_t2p_l3185_a63379f993_0._value if not local_t2p_l3185_a63379f993_0._state else local_t2p_l3185_a63379f993_0.get()
        local_t2p_l3186_8ceb180a2d_1 = local_t2p_l3186_8ceb180a2d_1._value if not local_t2p_l3186_8ceb180a2d_1._state else local_t2p_l3186_8ceb180a2d_1.get()
        local_t2p_l3188_4fe2df96cb_3 = local_t2p_l3188_4fe2df96cb_3._value if not local_t2p_l3188_4fe2df96cb_3._state else local_t2p_l3188_4fe2df96cb_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3cc0930ab8, unit_51fda80c043a, unit_e96060603661
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3cc0930ab8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_8 as unit_e96060603661
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3cc0930ab8 = True
    try:
        value_5 = local_t2p_l3186_8ceb180a2d_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l3188_4fe2df96cb_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l3185_a63379f993_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l3188_4fe2df96cb_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l3188_4fe2df96cb_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_e03ecda2a7(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cca4cebb4d = False
def fn____npm_cache_packages_e149b34141797f1bdf_cca4cebb4d(state, local_t2p_l3370_96cb4c03b2_0, local_t2p_l3371_166bbca1dc_1, local_t2p_l3372_531656af22_2, local_t2p_l3373_b24b03fb94_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cca4cebb4d"
    if not _by_value:
        local_t2p_l3373_b24b03fb94_3 = local_t2p_l3373_b24b03fb94_3._value if not local_t2p_l3373_b24b03fb94_3._state else local_t2p_l3373_b24b03fb94_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cca4cebb4d, unit_a3f5c78ce292
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cca4cebb4d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cca4cebb4d = True
    try:
        value_5 = local_t2p_l3373_b24b03fb94_3
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "_zod", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "def", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "values", True)
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_413df212d8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_413df212d8(state, local_t2p_l3592_c1b0930991_0, local_t2p_l3593_4711776dfb_1, local_t2p_l3594_412c319140_2, local_t2p_l3595_342de6727a_3, local_t2p_l3596_87c73fa29a_4, local_t2p_l3597_e50f116729_5, local_t2p_l3598_14812506e4_6, local_t2p_l3599_59742fc62b_7, local_t2p_l3600_79c229dcbd_8, local_t2p_l3601_edaa1b7a5f_9, local_t2p_l3602_9795715b15_10, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_413df212d8"
    if not _by_value:
        local_t2p_l3592_c1b0930991_0 = local_t2p_l3592_c1b0930991_0._value if not local_t2p_l3592_c1b0930991_0._state else local_t2p_l3592_c1b0930991_0.get()
        local_t2p_l3593_4711776dfb_1 = local_t2p_l3593_4711776dfb_1._value if not local_t2p_l3593_4711776dfb_1._state else local_t2p_l3593_4711776dfb_1.get()
        local_t2p_l3594_412c319140_2 = local_t2p_l3594_412c319140_2._value if not local_t2p_l3594_412c319140_2._state else local_t2p_l3594_412c319140_2.get()
        local_t2p_l3595_342de6727a_3 = local_t2p_l3595_342de6727a_3._value if not local_t2p_l3595_342de6727a_3._state else local_t2p_l3595_342de6727a_3.get()
        local_t2p_l3596_87c73fa29a_4 = local_t2p_l3596_87c73fa29a_4._value if not local_t2p_l3596_87c73fa29a_4._state else local_t2p_l3596_87c73fa29a_4.get()
        local_t2p_l3597_e50f116729_5 = local_t2p_l3597_e50f116729_5._value if not local_t2p_l3597_e50f116729_5._state else local_t2p_l3597_e50f116729_5.get()
        local_t2p_l3598_14812506e4_6 = local_t2p_l3598_14812506e4_6._value if not local_t2p_l3598_14812506e4_6._state else local_t2p_l3598_14812506e4_6.get()
        local_t2p_l3602_9795715b15_10 = local_t2p_l3602_9795715b15_10._value if not local_t2p_l3602_9795715b15_10._state else local_t2p_l3602_9795715b15_10.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_413df212d8, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_413df212d8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_413df212d8 = True
    try:
        value_12 = local_t2p_l3602_9795715b15_10
        local_t2p_l3603_6881214490_12 = value_12
        value_14 = local_t2p_l3603_6881214490_12
        value_15 = "write"
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_14, value_16, True)
        local_t2p_l3604_10eed67a87_17 = value_17
        value_19 = local_t2p_l3603_6881214490_12
        value_20 = local_t2p_l3604_10eed67a87_17
        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_19, value_20, True)
        local_t2p_l3605_e887d6a94f_21 = value_21
        value_23 = local_t2p_l3605_e887d6a94f_21
        value_24 = local_t2p_l3603_6881214490_12
        value_25 = local_t2p_l3604_10eed67a87_17
        value_26 = "const "
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
        value_28 = local_t2p_l3593_4711776dfb_1
        value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_28, True)
        value_30 = " = "
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_29, value_31, True)
        value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_27, value_32, True)
        value_34 = local_t2p_l3597_e50f116729_5
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34, True)
        value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_35, True)
        value_37 = "["
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
        value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_36, value_38, True)
        value_40 = local_t2p_l3598_14812506e4_6
        value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_40, True)
        value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_41, True)
        value_43 = "];"
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
        value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_42, value_44, True)
        value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_39, value_45, True)
        value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_33, value_46, True)
        value_48 = _Cell(value_47)
        value_49 = _Vector([value_48], 1)
        local_t2p_l3606_b4cf7dac01_49 = _Cell(value_49)
        value_51 = local_t2p_l3606_b4cf7dac01_49
        value_52 = value_51
        value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_23, value_24, value_25, value_52, True)
        value_54 = value_53
        value_55 = local_t2p_l3602_9795715b15_10
        local_t2p_l3607_937cb7ac0a_55 = value_55
        value_57 = local_t2p_l3607_937cb7ac0a_55
        value_58 = "write"
        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
        value_60 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_57, value_59, True)
        local_t2p_l3608_f134c9349f_60 = value_60
        value_62 = local_t2p_l3607_937cb7ac0a_55
        value_63 = local_t2p_l3608_f134c9349f_60
        value_64 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_62, value_63, True)
        local_t2p_l3609_e91a0c825a_64 = value_64
        value_66 = local_t2p_l3609_e91a0c825a_64
        value_67 = local_t2p_l3607_937cb7ac0a_55
        value_68 = local_t2p_l3608_f134c9349f_60
        value_69 = "if (!"
        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
        value_71 = local_t2p_l3596_87c73fa29a_4
        value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71, True)
        value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_72, True)
        value_74 = ".call("
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
        value_76 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_73, value_75, True)
        value_77 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_70, value_76, True)
        value_78 = local_t2p_l3592_c1b0930991_0
        value_79 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_78, True)
        value_80 = ", "
        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_80,))
        value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_79, value_81, True)
        value_83 = local_t2p_l3593_4711776dfb_1
        value_84 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_83, True)
        value_85 = ")) continue;"
        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
        value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_84, value_86, True)
        value_88 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_82, value_87, True)
        value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_77, value_88, True)
        value_90 = _Cell(value_89)
        value_91 = _Vector([value_90], 1)
        local_t2p_l3610_62dade459a_91 = _Cell(value_91)
        value_93 = local_t2p_l3610_62dade459a_91
        value_94 = value_93
        value_95 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_66, value_67, value_68, value_94, True)
        value_96 = value_95
        value_97 = local_t2p_l3595_342de6727a_3
        value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_97, True)
        if value_98:
            value_99 = local_t2p_l3602_9795715b15_10
            local_t2p_l3611_5ec9bcf85d_99 = value_99
            value_101 = local_t2p_l3611_5ec9bcf85d_99
            value_102 = "write"
            value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_102,))
            value_104 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_101, value_103, True)
            local_t2p_l3612_339e56eea8_104 = value_104
            value_106 = local_t2p_l3611_5ec9bcf85d_99
            value_107 = local_t2p_l3612_339e56eea8_104
            value_108 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_106, value_107, True)
            local_t2p_l3613_08e2632442_108 = value_108
            value_110 = local_t2p_l3613_08e2632442_108
            value_111 = local_t2p_l3611_5ec9bcf85d_99
            value_112 = local_t2p_l3612_339e56eea8_104
            value_113 = local_t2p_l3595_342de6727a_3
            value_114 = _Cell(value_113)
            value_115 = _Vector([value_114], 1)
            local_t2p_l3614_5a9ae36de9_115 = _Cell(value_115)
            value_117 = local_t2p_l3614_5a9ae36de9_115
            value_118 = value_117
            value_119 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_110, value_111, value_112, value_118, True)
            value_120 = value_119
        else:
            value_121 = local_t2p_l3594_412c319140_2
            value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_123 = local_t2p_l3602_9795715b15_10
            value_124 = _Cell(value_123)
            value_125 = _Vector([value_124], 1)
            local_t2p_l3615_762fe5fef4_125 = _Cell(value_125)
            value_127 = local_t2p_l3615_762fe5fef4_125
            value_128 = value_127
            value_129 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_121, value_122, value_128, "body", True, True)
        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_130
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_797dcee460 = False
def fn____npm_cache_packages_e149b34141797f1bdf_797dcee460(state, local_t2p_l3758_ab56c9a8a7_0, local_t2p_l3759_f5007a57a2_1, local_t2p_l3760_4c1e7364e8_2, local_t2p_l3761_411e1eb87f_3, local_t2p_l3762_ab3a624ebd_4, local_t2p_l3763_1a13a39a73_5, local_t2p_l3764_7c9ce907e3_6, local_t2p_l3765_b28ac7dcf4_7, local_t2p_l3766_2c9d3d8f82_8, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_797dcee460"
    if not _by_value:
        local_t2p_l3758_ab56c9a8a7_0 = local_t2p_l3758_ab56c9a8a7_0._value if not local_t2p_l3758_ab56c9a8a7_0._state else local_t2p_l3758_ab56c9a8a7_0.get()
        local_t2p_l3759_f5007a57a2_1 = local_t2p_l3759_f5007a57a2_1._value if not local_t2p_l3759_f5007a57a2_1._state else local_t2p_l3759_f5007a57a2_1.get()
        local_t2p_l3760_4c1e7364e8_2 = local_t2p_l3760_4c1e7364e8_2._value if not local_t2p_l3760_4c1e7364e8_2._state else local_t2p_l3760_4c1e7364e8_2.get()
        local_t2p_l3761_411e1eb87f_3 = local_t2p_l3761_411e1eb87f_3._value if not local_t2p_l3761_411e1eb87f_3._state else local_t2p_l3761_411e1eb87f_3.get()
        local_t2p_l3762_ab3a624ebd_4 = local_t2p_l3762_ab3a624ebd_4._value if not local_t2p_l3762_ab3a624ebd_4._state else local_t2p_l3762_ab3a624ebd_4.get()
        local_t2p_l3766_2c9d3d8f82_8 = local_t2p_l3766_2c9d3d8f82_8._value if not local_t2p_l3766_2c9d3d8f82_8._state else local_t2p_l3766_2c9d3d8f82_8.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_797dcee460, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_797dcee460:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_797dcee460 = True
    try:
        value_10 = local_t2p_l3766_2c9d3d8f82_8
        local_t2p_l3767_b7d83a01b8_10 = value_10
        value_12 = local_t2p_l3767_b7d83a01b8_10
        value_13 = "write"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_14, True)
        local_t2p_l3768_6715e27a3d_15 = value_15
        value_17 = local_t2p_l3767_b7d83a01b8_10
        value_18 = local_t2p_l3768_6715e27a3d_15
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_18, True)
        local_t2p_l3769_6b22329368_19 = value_19
        value_21 = local_t2p_l3769_6b22329368_19
        value_22 = local_t2p_l3767_b7d83a01b8_10
        value_23 = local_t2p_l3768_6715e27a3d_15
        value_24 = ""
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        value_26 = local_t2p_l3759_f5007a57a2_1
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_26, True)
        value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_27, True)
        value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_25, value_28, True)
        value_30 = " = "
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = local_t2p_l3762_ab3a624ebd_4
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32, True)
        value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_33, True)
        value_35 = "("
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
        value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_34, value_36, True)
        value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_31, value_37, True)
        value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_29, value_38, True)
        value_40 = local_t2p_l3760_4c1e7364e8_2
        value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_40, True)
        value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_41, True)
        value_43 = ", "
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
        value_45 = local_t2p_l3761_411e1eb87f_3
        value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_45, True)
        value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_46, True)
        value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_44, value_47, True)
        value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_42, value_48, True)
        value_50 = ", "
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
        value_52 = local_t2p_l3758_ab56c9a8a7_0
        value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_52, True)
        value_54 = ");"
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
        value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_53, value_55, True)
        value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_51, value_56, True)
        value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_49, value_57, True)
        value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_39, value_58, True)
        value_60 = _Cell(value_59)
        value_61 = _Vector([value_60], 1)
        local_t2p_l3770_548f13b218_61 = _Cell(value_61)
        value_63 = local_t2p_l3770_548f13b218_61
        value_64 = value_63
        value_65 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_21, value_22, value_23, value_64, True)
        value_66 = value_65
        value_67 = local_t2p_l3766_2c9d3d8f82_8
        local_t2p_l3771_11c297e8ba_67 = value_67
        value_69 = local_t2p_l3771_11c297e8ba_67
        value_70 = "write"
        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_70,))
        value_72 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_69, value_71, True)
        local_t2p_l3772_b90f084d91_72 = value_72
        value_74 = local_t2p_l3771_11c297e8ba_67
        value_75 = local_t2p_l3772_b90f084d91_72
        value_76 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_74, value_75, True)
        local_t2p_l3773_fc636313f6_76 = value_76
        value_78 = local_t2p_l3773_fc636313f6_76
        value_79 = local_t2p_l3771_11c297e8ba_67
        value_80 = local_t2p_l3772_b90f084d91_72
        value_81 = "if ("
        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
        value_83 = local_t2p_l3759_f5007a57a2_1
        value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_83, True)
        value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_84, True)
        value_86 = " === INVALID) return INVALID;"
        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
        value_88 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_85, value_87, True)
        value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_82, value_88, True)
        value_90 = _Cell(value_89)
        value_91 = _Vector([value_90], 1)
        local_t2p_l3774_ac82cef098_91 = _Cell(value_91)
        value_93 = local_t2p_l3774_ac82cef098_91
        value_94 = value_93
        value_95 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_78, value_79, value_80, value_94, True)
        value_96 = value_95
        value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_97
        return None
    except _Return as returned:
        return returned.value
