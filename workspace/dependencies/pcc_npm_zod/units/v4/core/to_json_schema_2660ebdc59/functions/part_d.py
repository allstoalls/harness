# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_38028331e4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_38028331e4(state, local_t2p_l325_70cef00322_0, local_t2p_l326_c078a6d1d4_1, local_t2p_l327_e6eb69a503_2, local_t2p_l328_670452ffce_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_38028331e4"
    if not _by_value:
        local_t2p_l328_670452ffce_3 = local_t2p_l328_670452ffce_3._value if not local_t2p_l328_670452ffce_3._state else local_t2p_l328_670452ffce_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_38028331e4, unit_1cd8e40752bf, unit_232313f05355, unit_27fa1200fdb8, unit_316a08267009, unit_32323df03657, unit_3a82fba7b74a, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_d9bfb981a530, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_38028331e4:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_3 as unit_316a08267009
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_8 as unit_32323df03657
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_1 as unit_3a82fba7b74a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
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
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_f as unit_d9bfb981a530
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_38028331e4 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "objects", False, True)
        local_t2p_l329_66e44cccec_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "properties", False, True)
        local_t2p_l330_a7a556d2e6_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "required", False, True)
        local_t2p_l331_04a0b96ad3_9 = value_9
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "folded", False, True)
        local_t2p_l332_2e8e5cea2c_11 = value_11
        value_13 = local_t2p_l329_66e44cccec_5
        value_14 = _Vector([], 0)
        local_t2p_l333_c4a0bbdee7_14 = _Cell(value_14)
        value_16 = local_t2p_l333_c4a0bbdee7_14
        value_17 = value_16
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_17, True)
        value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_18, True)
        value_20 = local_t2p_l328_670452ffce_3
        value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_20, True)
        local_t2p_l334_b526001ead_21 = value_21
        value_23 = local_t2p_l334_b526001ead_21
        value_24 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_23, 0.0, True)
        local_t2p_l335_a902c26e78_24 = value_24
        value_26 = None
        try:
            try:
                while True:
                    value_28 = local_t2p_l335_a902c26e78_24
                    value_29 = value_28 >= 0.0
                    value_30 = value_29
                    if not value_30:
                        break
                    try:
                        def value_31():
                            nonlocal local_t2p_l328_670452ffce_3, local_t2p_l335_a902c26e78_24
                            value_32 = local_t2p_l334_b526001ead_21
                            value_33 = local_t2p_l335_a902c26e78_24
                            value_34 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_32, value_33, True)
                            local_t2p_l336_38fbb941ca_34 = value_34
                            value_36 = local_t2p_l336_38fbb941ca_34
                            value_37 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_36, True)
                            value_38 = value_37
                            value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
                            value_40 = "object"
                            value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
                            value_42 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_39, value_41, True)
                            value_43 = not (value_42)
                            value_44 = value_43
                            value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_44,))
                            local_t2p_l337_e2a8cb9c5b_45 = value_45
                            value_47 = local_t2p_l337_e2a8cb9c5b_45
                            value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_47, True)
                            if value_48:
                                value_50 = local_t2p_l337_e2a8cb9c5b_45
                                value_49 = value_50
                            else:
                                value_51 = local_t2p_l336_38fbb941ca_34
                                value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_51, "type", True)
                                value_53 = "object"
                                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
                                value_55 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_52, value_54, True)
                                value_56 = not (value_55)
                                value_57 = value_56
                                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_57,))
                                value_49 = value_58
                            value_59 = value_49
                            value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_59, True)
                            if value_60:
                                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                raise _Return(value_61)
                            else:
                                pass
                            value_62 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
                            local_t2p_l338_73e917c1d2_62 = value_62
                            value_64 = local_t2p_l336_38fbb941ca_34
                            value_65 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d(state, value_64, True)
                            local_t2p_l339_697156627f_65 = value_65
                            while True:
                                value_67 = local_t2p_l339_697156627f_65
                                value_68 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac(state, value_67, True)
                                value_69 = value_68
                                if not value_69:
                                    break
                                try:
                                    value_70 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
                                    local_t2p_l340_8671252379_70 = value_70
                                    value_72 = local_t2p_l340_8671252379_70
                                    value_73 = local_t2p_l339_697156627f_65
                                    value_74 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2(state, value_73, True)
                                    value_75 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_72, value_74, True)
                                    value_76 = state.global____npm_cache_packages_e149b34141797f1bdf_bf4161540c
                                    value_76 = value_76._value if not value_76._state else value_76.get()
                                    value_77 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_76, "FOLDABLE_KEYS", True)
                                    local_t2p_l341_e05c5baa67_77 = value_77
                                    value_79 = local_t2p_l341_e05c5baa67_77
                                    value_80 = "has"
                                    value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_80,))
                                    value_82 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_79, value_81, True)
                                    local_t2p_l342_b343c6b969_82 = value_82
                                    value_84 = local_t2p_l341_e05c5baa67_77
                                    value_85 = local_t2p_l342_b343c6b969_82
                                    value_86 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_84, value_85, True)
                                    local_t2p_l343_a5205c3b57_86 = value_86
                                    value_88 = local_t2p_l343_a5205c3b57_86
                                    value_89 = local_t2p_l341_e05c5baa67_77
                                    value_90 = local_t2p_l342_b343c6b969_82
                                    value_91 = local_t2p_l340_8671252379_70
                                    value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_91, True)
                                    value_93 = _Cell(value_92)
                                    value_94 = _Vector([value_93], 1)
                                    local_t2p_l344_14dfc5db96_94 = _Cell(value_94)
                                    value_96 = local_t2p_l344_14dfc5db96_94
                                    value_97 = value_96
                                    value_98 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_88, value_89, value_90, value_97, True)
                                    value_99 = value_98
                                    value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_99, True)
                                    value_101 = not (value_100)
                                    value_102 = value_101
                                    value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_102,))
                                    value_104 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_103, True)
                                    if value_104:
                                        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                        raise _Return(value_105)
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
                            value_106 = local_t2p_l329_66e44cccec_5
                            value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_106, True)
                            local_t2p_l345_3f7dd99a61_107 = value_107
                            value_109 = local_t2p_l345_3f7dd99a61_107
                            value_110 = "push"
                            value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_110,))
                            value_112 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_109, value_111, True)
                            local_t2p_l346_6915abd1f2_112 = value_112
                            value_114 = local_t2p_l345_3f7dd99a61_107
                            value_115 = local_t2p_l346_6915abd1f2_112
                            value_116 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_114, value_115, True)
                            local_t2p_l347_8684e3be51_116 = value_116
                            value_118 = local_t2p_l347_8684e3be51_116
                            value_119 = local_t2p_l345_3f7dd99a61_107
                            value_120 = local_t2p_l346_6915abd1f2_112
                            value_121 = local_t2p_l336_38fbb941ca_34
                            value_122 = _Cell(value_121)
                            value_123 = _Vector([value_122], 1)
                            local_t2p_l348_5ae7dcd2e8_123 = _Cell(value_123)
                            value_125 = local_t2p_l348_5ae7dcd2e8_123
                            value_126 = value_125
                            value_127 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_118, value_119, value_120, value_126, True)
                            value_128 = value_127
                        value_31()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_129():
                            nonlocal local_t2p_l328_670452ffce_3, local_t2p_l335_a902c26e78_24
                            value_130 = local_t2p_l334_b526001ead_21
                            value_131 = local_t2p_l335_a902c26e78_24
                            value_132 = value_131 + 1.0
                            value_133 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_130, value_132, True)
                            local_t2p_l335_a902c26e78_24 = value_133
                        value_129()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_27:
                if value_27.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l349_5e2d6d5316_133 = _Cell(value_27.value)
                    value_135 = None
                    try:
                        try:
                            def value_137():
                                nonlocal local_t2p_l328_670452ffce_3, local_t2p_l335_a902c26e78_24
                                value_138 = local_t2p_l334_b526001ead_21
                                value_139 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_138, True)
                            value_137()
                        except _Thrown as value_136:
                            if value_136.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l350_8dda48208b_139 = _Cell(value_136.value)
                            else:
                                raise
                    except BaseException as value_136:
                        value_135 = value_136
                    if not isinstance(value_135, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_135):
                                pass
                        except BaseException as value_136:
                            value_135 = value_136
                    if value_135 is not None:
                        raise value_135
                    value_141 = local_t2p_l349_5e2d6d5316_133._value if not local_t2p_l349_5e2d6d5316_133._state else local_t2p_l349_5e2d6d5316_133.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_141, True)
                else:
                    raise
        except BaseException as value_27:
            value_26 = value_27
        if not isinstance(value_26, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_26):
                    value_142 = local_t2p_l334_b526001ead_21
                    value_143 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_142, True)
            except BaseException as value_27:
                value_26 = value_27
        if value_26 is not None:
            raise value_26
        value_144 = local_t2p_l330_a7a556d2e6_7
        value_145 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l351_b2d5fd1391_145 = value_145
        value_147 = local_t2p_l351_b2d5fd1391_145
        value_148 = value_147
        value_149 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_144, value_148, True)
        value_150 = local_t2p_l331_04a0b96ad3_9
        value_151 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
        value_152 = _Vector([], 0)
        local_t2p_l352_a99d0414e6_152 = _Cell(value_152)
        value_154 = local_t2p_l352_a99d0414e6_152
        value_155 = value_154
        value_156 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_151, value_155, True)
        value_157 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_150, value_156, True)
        value_158 = local_t2p_l329_66e44cccec_5
        value_159 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_158, True)
        value_160 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_159, True)
        local_t2p_l353_e7ab0aad91_160 = value_160
        value_162 = local_t2p_l353_e7ab0aad91_160
        value_163 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_162, 0.0, True)
        local_t2p_l354_3cc7795cc5_163 = value_163
        value_165 = None
        try:
            try:
                while True:
                    value_167 = local_t2p_l354_3cc7795cc5_163
                    value_168 = value_167 >= 0.0
                    value_169 = value_168
                    if not value_169:
                        break
                    try:
                        def value_170():
                            nonlocal local_t2p_l328_670452ffce_3, local_t2p_l354_3cc7795cc5_163
                            value_171 = local_t2p_l353_e7ab0aad91_160
                            value_172 = local_t2p_l354_3cc7795cc5_163
                            value_173 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_171, value_172, True)
                            local_t2p_l355_f589554cb5_173 = value_173
                            value_175 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
                            local_t2p_l356_bd67c8ae33_175 = value_175
                            value_177 = local_t2p_l355_f589554cb5_173
                            value_178 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_177, "properties", True)
                            value_179 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d(state, value_178, True)
                            local_t2p_l357_942e417ea2_179 = value_179
                            while True:
                                value_181 = local_t2p_l357_942e417ea2_179
                                value_182 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac(state, value_181, True)
                                value_183 = value_182
                                if not value_183:
                                    break
                                try:
                                    value_184 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
                                    local_t2p_l358_0a0b7adb78_184 = value_184
                                    value_186 = local_t2p_l358_0a0b7adb78_184
                                    value_187 = local_t2p_l357_942e417ea2_179
                                    value_188 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2(state, value_187, True)
                                    value_189 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_186, value_188, True)
                                    value_190 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "parts", False, True)
                                    local_t2p_l359_4d42653e51_190 = value_190
                                    value_192 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "merged", False, True)
                                    local_t2p_l360_0fb3d2e78f_192 = value_192
                                    value_194 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                                    value_195 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_194, "prototype", True)
                                    value_196 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_195, "hasOwnProperty", True)
                                    local_t2p_l361_5f6d7b4964_196 = value_196
                                    value_198 = local_t2p_l361_5f6d7b4964_196
                                    value_199 = "call"
                                    value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_199,))
                                    value_201 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_198, value_200, True)
                                    local_t2p_l362_879b73cb89_201 = value_201
                                    value_203 = local_t2p_l361_5f6d7b4964_196
                                    value_204 = local_t2p_l362_879b73cb89_201
                                    value_205 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_203, value_204, True)
                                    local_t2p_l363_609a962c3d_205 = value_205
                                    value_207 = local_t2p_l363_609a962c3d_205
                                    value_208 = local_t2p_l361_5f6d7b4964_196
                                    value_209 = local_t2p_l362_879b73cb89_201
                                    value_210 = local_t2p_l330_a7a556d2e6_7
                                    value_211 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_210, True)
                                    value_212 = _Cell(value_211)
                                    value_213 = local_t2p_l358_0a0b7adb78_184
                                    value_214 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_213, True)
                                    value_215 = _Cell(value_214)
                                    value_216 = _Vector([value_212, value_215], 2)
                                    local_t2p_l364_986e6144f4_216 = _Cell(value_216)
                                    value_218 = local_t2p_l364_986e6144f4_216
                                    value_219 = value_218
                                    value_220 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_207, value_208, value_209, value_219, True)
                                    value_221 = value_220
                                    value_222 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_221, True)
                                    if value_222:
                                        raise _Continue()
                                    else:
                                        pass
                                    value_223 = local_t2p_l359_4d42653e51_190
                                    value_224 = _Vector([], 0)
                                    local_t2p_l365_dc11485d25_224 = _Cell(value_224)
                                    value_226 = local_t2p_l365_dc11485d25_224
                                    value_227 = value_226
                                    value_228 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_227, True)
                                    value_229 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_223, value_228, True)
                                    value_230 = local_t2p_l329_66e44cccec_5
                                    value_231 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_230, True)
                                    value_232 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_231, True)
                                    local_t2p_l366_a68c10f84e_232 = value_232
                                    value_234 = local_t2p_l366_a68c10f84e_232
                                    value_235 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_234, 0.0, True)
                                    local_t2p_l367_14d9630820_235 = value_235
                                    value_237 = None
                                    try:
                                        try:
                                            def value_239():
                                                nonlocal local_t2p_l328_670452ffce_3, local_t2p_l354_3cc7795cc5_163, local_t2p_l367_14d9630820_235
                                                while True:
                                                    value_240 = local_t2p_l367_14d9630820_235
                                                    value_241 = value_240 >= 0.0
                                                    value_242 = value_241
                                                    if not value_242:
                                                        break
                                                    try:
                                                        value_243 = local_t2p_l366_a68c10f84e_232
                                                        value_244 = local_t2p_l367_14d9630820_235
                                                        value_245 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_243, value_244, True)
                                                        local_t2p_l368_362cc58a57_245 = value_245
                                                        value_247 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "part", False, True)
                                                        local_t2p_l369_94f30f14f9_247 = value_247
                                                        value_249 = local_t2p_l369_94f30f14f9_247
                                                        value_250 = local_t2p_l368_362cc58a57_245
                                                        value_251 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_250, "properties", True)
                                                        local_t2p_l370_2b87c65c33_251 = value_251
                                                        value_253 = local_t2p_l370_2b87c65c33_251
                                                        value_254 = value_253.tag
                                                        value_255 = value_254 == 0
                                                        value_256 = value_255
                                                        if not value_255:
                                                            value_257 = local_t2p_l370_2b87c65c33_251
                                                            value_258 = value_257.tag
                                                            value_259 = value_258 == 1
                                                            value_256 = value_259
                                                        if value_256:
                                                            value_261 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            value_260 = value_261
                                                        else:
                                                            value_262 = local_t2p_l370_2b87c65c33_251
                                                            value_263 = local_t2p_l358_0a0b7adb78_184
                                                            value_264 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_263, True)
                                                            value_265 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_262, value_264, True)
                                                            value_260 = value_265
                                                        value_266 = value_260
                                                        local_t2p_l371_6ecd3c440e_266 = value_266
                                                        value_268 = local_t2p_l371_6ecd3c440e_266
                                                        value_269 = value_268.tag
                                                        value_270 = value_269 == 0
                                                        value_271 = value_270
                                                        if not value_270:
                                                            value_272 = local_t2p_l371_6ecd3c440e_266
                                                            value_273 = value_272.tag
                                                            value_274 = value_273 == 1
                                                            value_271 = value_274
                                                        if value_271:
                                                            def value_276():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_316a08267009.fn____npm_cache_packages_e149b34141797f1bdf_1b7fe99d5b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_276()
                                                                return _Function(unit_316a08267009.fn____npm_cache_packages_e149b34141797f1bdf_1b7fe99d5b, invoke, clone, state._function_code(unit_316a08267009.fn____npm_cache_packages_e149b34141797f1bdf_1b7fe99d5b), (state, ))
                                                            value_277 = value_276()
                                                            value_278 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:12802", "undeclaredConstraint", 1.0, "function undeclaredConstraint(member) {\n    const extra = member.additionalProperties;\n    if (extra === undefined || extra === false || typeof extra !== \"object\" || extra === null)\n        return null;\n    return Object.keys(extra).length ? extra : null;\n}", True, True, value_277, True)
                                                            value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            value_280 = local_t2p_l368_362cc58a57_245
                                                            value_281 = _Cell(value_280)
                                                            value_282 = _Vector([value_281], 1)
                                                            local_t2p_l372_e9c71ca793_282 = _Cell(value_282)
                                                            value_284 = local_t2p_l372_e9c71ca793_282
                                                            value_285 = value_284
                                                            value_286 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_278, value_279, value_285, "undeclaredConstraint", True, True)
                                                            value_275 = value_286
                                                        else:
                                                            value_287 = local_t2p_l371_6ecd3c440e_266
                                                            value_275 = value_287
                                                        value_288 = value_275
                                                        value_289 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_249, value_288, True)
                                                        value_290 = local_t2p_l369_94f30f14f9_247
                                                        value_291 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_290, True)
                                                        value_292 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                        value_293 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_291, value_292, True)
                                                        value_294 = value_293
                                                        value_295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_294,))
                                                        local_t2p_l373_fd1ef3ff75_295 = value_295
                                                        value_297 = local_t2p_l373_fd1ef3ff75_295
                                                        value_298 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_297, True)
                                                        if value_298:
                                                            value_300 = local_t2p_l373_fd1ef3ff75_295
                                                            value_299 = value_300
                                                        else:
                                                            value_301 = local_t2p_l369_94f30f14f9_247
                                                            value_302 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_301, True)
                                                            value_303 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
                                                            value_304 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_302, value_303, True)
                                                            value_305 = value_304
                                                            value_306 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_305,))
                                                            value_299 = value_306
                                                        value_307 = value_299
                                                        value_308 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_307, True)
                                                        if value_308:
                                                            raise _Continue()
                                                        else:
                                                            pass
                                                        value_309 = local_t2p_l359_4d42653e51_190
                                                        value_310 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_309, True)
                                                        local_t2p_l374_9ec5c4477e_310 = value_310
                                                        value_312 = local_t2p_l374_9ec5c4477e_310
                                                        value_313 = "some"
                                                        value_314 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_313,))
                                                        value_315 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_312, value_314, True)
                                                        local_t2p_l375_d66d67585e_315 = value_315
                                                        value_317 = local_t2p_l374_9ec5c4477e_310
                                                        value_318 = local_t2p_l375_d66d67585e_315
                                                        value_319 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_317, value_318, True)
                                                        local_t2p_l376_fb16f85676_319 = value_319
                                                        value_321 = local_t2p_l376_fb16f85676_319
                                                        value_322 = local_t2p_l374_9ec5c4477e_310
                                                        value_323 = local_t2p_l375_d66d67585e_315
                                                        value_324 = local_t2p_l369_94f30f14f9_247
                                                        value_325 = _Cell(value_324)
                                                        def value_326(capture0):
                                                            def invoke(argument1, argument2, argument3, argument4):
                                                                return unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f83b3c6e22(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                            def clone():
                                                                value_327 = capture0._value if not capture0._state else capture0.get()
                                                                value_328 = _Cell(value_327)
                                                                return value_326(value_328)
                                                            return _Function(unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f83b3c6e22, invoke, clone, state._function_code(unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f83b3c6e22), (state, capture0,))
                                                        value_329 = value_326(value_325)
                                                        value_330 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(seen) => JSON.stringify(seen) === JSON.stringify(part)", False, True, value_329, True)
                                                        value_331 = _Cell(value_330)
                                                        value_332 = _Vector([value_331], 1)
                                                        local_t2p_l377_3c3776ac74_332 = _Cell(value_332)
                                                        value_334 = local_t2p_l377_3c3776ac74_332
                                                        value_335 = value_334
                                                        value_336 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_321, value_322, value_323, value_335, True)
                                                        value_337 = value_336
                                                        value_338 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_337, True)
                                                        value_339 = not (value_338)
                                                        value_340 = value_339
                                                        value_341 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_340,))
                                                        value_342 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_341, True)
                                                        if value_342:
                                                            value_343 = local_t2p_l359_4d42653e51_190
                                                            value_344 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_343, True)
                                                            local_t2p_l378_4cbf8bf8ea_344 = value_344
                                                            value_346 = local_t2p_l378_4cbf8bf8ea_344
                                                            value_347 = "push"
                                                            value_348 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_347,))
                                                            value_349 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_346, value_348, True)
                                                            local_t2p_l379_bc5cb47596_349 = value_349
                                                            value_351 = local_t2p_l378_4cbf8bf8ea_344
                                                            value_352 = local_t2p_l379_bc5cb47596_349
                                                            value_353 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_351, value_352, True)
                                                            local_t2p_l380_2a14d53fa9_353 = value_353
                                                            value_355 = local_t2p_l380_2a14d53fa9_353
                                                            value_356 = local_t2p_l378_4cbf8bf8ea_344
                                                            value_357 = local_t2p_l379_bc5cb47596_349
                                                            value_358 = local_t2p_l369_94f30f14f9_247
                                                            value_359 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_358, True)
                                                            value_360 = _Cell(value_359)
                                                            value_361 = _Vector([value_360], 1)
                                                            local_t2p_l381_1f63369ed3_361 = _Cell(value_361)
                                                            value_363 = local_t2p_l381_1f63369ed3_361
                                                            value_364 = value_363
                                                            value_365 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_355, value_356, value_357, value_364, True)
                                                            value_366 = value_365
                                                        else:
                                                            pass
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        value_367 = local_t2p_l366_a68c10f84e_232
                                                        value_368 = local_t2p_l367_14d9630820_235
                                                        value_369 = value_368 + 1.0
                                                        value_370 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_367, value_369, True)
                                                        local_t2p_l367_14d9630820_235 = value_370
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                            value_239()
                                        except _Thrown as value_238:
                                            if value_238.type_key == "_exception_e18b50ad06c684":
                                                local_t2p_l382_eec980ca0d_370 = _Cell(value_238.value)
                                                value_372 = None
                                                try:
                                                    try:
                                                        def value_374():
                                                            nonlocal local_t2p_l328_670452ffce_3, local_t2p_l354_3cc7795cc5_163, local_t2p_l367_14d9630820_235
                                                            value_375 = local_t2p_l366_a68c10f84e_232
                                                            value_376 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_375, True)
                                                        value_374()
                                                    except _Thrown as value_373:
                                                        if value_373.type_key == "_exception_e18b50ad06c684":
                                                            local_t2p_l383_c3ad26a57c_376 = _Cell(value_373.value)
                                                        else:
                                                            raise
                                                except BaseException as value_373:
                                                    value_372 = value_373
                                                if not isinstance(value_372, (_Exit, _Abort)):
                                                    try:
                                                        with _Unwinding(state, value_372):
                                                            pass
                                                    except BaseException as value_373:
                                                        value_372 = value_373
                                                if value_372 is not None:
                                                    raise value_372
                                                value_378 = local_t2p_l382_eec980ca0d_370._value if not local_t2p_l382_eec980ca0d_370._state else local_t2p_l382_eec980ca0d_370.get()
                                                raise _Thrown("_exception_e18b50ad06c684", value_378, True)
                                            else:
                                                raise
                                    except BaseException as value_238:
                                        value_237 = value_238
                                    if not isinstance(value_237, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_237):
                                                def value_379():
                                                    nonlocal local_t2p_l328_670452ffce_3, local_t2p_l354_3cc7795cc5_163, local_t2p_l367_14d9630820_235
                                                    value_380 = local_t2p_l366_a68c10f84e_232
                                                    value_381 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_380, True)
                                                value_379()
                                        except BaseException as value_238:
                                            value_237 = value_238
                                    if value_237 is not None:
                                        raise value_237
                                    value_382 = local_t2p_l360_0fb3d2e78f_192
                                    value_383 = local_t2p_l359_4d42653e51_190
                                    value_384 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_383, True)
                                    value_385 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_384, "length", True)
                                    value_386 = 1.0
                                    value_387 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_386,))
                                    value_388 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_385, value_387, True)
                                    value_389 = value_388
                                    value_390 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_389,))
                                    value_391 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_390, True)
                                    if value_391:
                                        value_393 = local_t2p_l359_4d42653e51_190
                                        value_394 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_393, True)
                                        value_395 = 0.0
                                        value_396 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_395,))
                                        value_397 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_394, value_396, True)
                                        value_392 = value_397
                                    else:
                                        def value_398():
                                            def invoke(argument0, argument1, argument2, argument3):
                                                return unit_3a82fba7b74a.fn____npm_cache_packages_e149b34141797f1bdf_4e19576038(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                            def clone():
                                                return value_398()
                                            return _Function(unit_3a82fba7b74a.fn____npm_cache_packages_e149b34141797f1bdf_4e19576038, invoke, clone, state._function_code(unit_3a82fba7b74a.fn____npm_cache_packages_e149b34141797f1bdf_4e19576038), (state, ))
                                        value_399 = value_398()
                                        value_400 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:13220", "foldObjects", 1.0, "function foldObjects(members) {\n    const objects = [];\n    for (const member of members) {\n        // A boolean subschema is legal JSON Schema and carries no keywords to fold.\n        if (typeof member !== \"object\" || member.type !== \"object\")\n            return null;\n        for (const key in member) {\n            if (!FOLDABLE_KEYS.has(key))\n                return null;\n        }\n        objects.push(member);\n    }\n    const properties = {};\n    const required = new Set();\n    for (const object of objects) {\n        for (const key in object.properties) {\n            // `in` would report a `__proto__` key as already present via the prototype chain and skip it.\n            if (Object.prototype.hasOwnProperty.call(properties, key))\n                continue;\n            // Every member constrains this key: the ones that declare it say how, and a `catchall` member constrains it too even though it does not name it. The key has to satisfy all of them, which is the same intersection one level down.\n            const parts = [];\n            for (const other of objects) {\n                const part = other.properties?.[key] ?? undeclaredConstraint(other);\n                if (part === null || part === undefined)\n                    continue;\n                if (!parts.some((seen) => JSON.stringify(seen) === JSON.stringify(part)))\n                    parts.push(part);\n            }\n            const merged = parts.length === 1\n                ? parts[0]\n                : (foldObjects(parts) ?? { allOf: parts });\n            assignProp(properties, key, merged);\n        }\n        for (const key of object.required ?? [])\n            required.add(key);\n    }\n    const folded = { type: \"object\", properties };\n    if (required.size)\n        folded.required = [...required];\n    // A key no member declares is rejected only when every member rejects it, so the fold is closed only when every member is. Otherwise it carries whatever the `catchall` members demand of such a key.\n    if (objects.every((object) => object.additionalProperties === false)) {\n        folded.additionalProperties = false;\n    }\n    else {\n        const constraints = [];\n        for (const object of objects) {\n            const constraint = undeclaredConstraint(object);\n            if (constraint && !constraints.some((seen) => JSON.stringify(seen) === JSON.stringify(constraint)))\n                constraints.push(constraint);\n        }\n        if (constraints.length === 1)\n            folded.additionalProperties = constraints[0];\n        else if (constraints.length > 1)\n            folded.additionalProperties = { allOf: constraints };\n    }\n    return folded;\n}", True, True, value_399, True)
                                        value_401 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        def value_402():
                                            nonlocal local_t2p_l328_670452ffce_3, local_t2p_l354_3cc7795cc5_163
                                            value_403 = local_t2p_l359_4d42653e51_190
                                            value_404 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_403, True)
                                            value_405 = _Cell(value_404)
                                            value_406 = _Vector([value_405], 1)
                                            local_t2p_l384_0b8bfe78f7_406 = _Cell(value_406)
                                            value_408 = local_t2p_l384_0b8bfe78f7_406
                                            value_409 = value_408
                                            return value_409
                                        value_410 = value_402()
                                        value_411 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_400, value_401, value_410, "foldObjects", True, True)
                                        local_t2p_l385_56d5c46ce1_411 = value_411
                                        value_413 = local_t2p_l385_56d5c46ce1_411
                                        value_414 = value_413.tag
                                        value_415 = value_414 == 0
                                        value_416 = value_415
                                        if not value_415:
                                            value_417 = local_t2p_l385_56d5c46ce1_411
                                            value_418 = value_417.tag
                                            value_419 = value_418 == 1
                                            value_416 = value_419
                                        if value_416:
                                            def value_421():
                                                nonlocal local_t2p_l328_670452ffce_3, local_t2p_l354_3cc7795cc5_163
                                                value_422 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                                local_t2p_l386_24bcf44e94_422 = value_422
                                                value_424 = local_t2p_l386_24bcf44e94_422
                                                value_425 = local_t2p_l359_4d42653e51_190
                                                value_426 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_425, True)
                                                value_427 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_424, "allOf", value_426, True)
                                                value_428 = local_t2p_l386_24bcf44e94_422
                                                value_429 = value_428
                                                return value_429
                                            value_430 = value_421()
                                            value_420 = value_430
                                        else:
                                            value_431 = local_t2p_l385_56d5c46ce1_411
                                            value_420 = value_431
                                        value_432 = value_420
                                        value_392 = value_432
                                    value_433 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_382, value_392, True)
                                    value_434 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
                                    value_434 = value_434._value if not value_434._state else value_434.get()
                                    value_435 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_434, "assignProp", "assignProp", True)
                                    value_436 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    value_437 = local_t2p_l330_a7a556d2e6_7
                                    value_438 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_437, True)
                                    value_439 = _Cell(value_438)
                                    value_440 = local_t2p_l358_0a0b7adb78_184
                                    value_441 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_440, True)
                                    value_442 = _Cell(value_441)
                                    value_443 = local_t2p_l360_0fb3d2e78f_192
                                    value_444 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_443, True)
                                    value_445 = _Cell(value_444)
                                    value_446 = _Vector([value_439, value_442, value_445], 3)
                                    local_t2p_l387_4172b1a838_446 = _Cell(value_446)
                                    value_448 = local_t2p_l387_4172b1a838_446
                                    value_449 = value_448
                                    value_450 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_435, value_436, value_449, "assignProp", True, True)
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
                            value_451 = local_t2p_l355_f589554cb5_173
                            value_452 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_451, "required", True)
                            local_t2p_l388_6f31287587_452 = value_452
                            value_454 = local_t2p_l388_6f31287587_452
                            value_455 = value_454.tag
                            value_456 = value_455 == 0
                            value_457 = value_456
                            if not value_456:
                                value_458 = local_t2p_l388_6f31287587_452
                                value_459 = value_458.tag
                                value_460 = value_459 == 1
                                value_457 = value_460
                            if value_457:
                                value_462 = _Vector([], 0)
                                local_t2p_l389_3da7494dc8_462 = _Cell(value_462)
                                value_464 = local_t2p_l389_3da7494dc8_462
                                value_465 = value_464
                                value_466 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_465, True)
                                value_461 = value_466
                            else:
                                value_467 = local_t2p_l388_6f31287587_452
                                value_461 = value_467
                            value_468 = value_461
                            value_469 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_468, True)
                            local_t2p_l390_a7b6cdc305_469 = value_469
                            value_471 = local_t2p_l390_a7b6cdc305_469
                            value_472 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_471, 0.0, True)
                            local_t2p_l391_0a6d4143c5_472 = value_472
                            value_474 = None
                            try:
                                try:
                                    while True:
                                        value_476 = local_t2p_l391_0a6d4143c5_472
                                        value_477 = value_476 >= 0.0
                                        value_478 = value_477
                                        if not value_478:
                                            break
                                        try:
                                            value_479 = local_t2p_l390_a7b6cdc305_469
                                            value_480 = local_t2p_l391_0a6d4143c5_472
                                            value_481 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_479, value_480, True)
                                            local_t2p_l392_0156687b58_481 = value_481
                                            def value_483():
                                                nonlocal local_t2p_l328_670452ffce_3, local_t2p_l354_3cc7795cc5_163, local_t2p_l391_0a6d4143c5_472
                                                value_484 = local_t2p_l331_04a0b96ad3_9
                                                value_485 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_484, True)
                                                local_t2p_l393_684f42a4bb_485 = value_485
                                                value_487 = local_t2p_l393_684f42a4bb_485
                                                value_488 = "add"
                                                value_489 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_488,))
                                                value_490 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_487, value_489, True)
                                                local_t2p_l394_ee865972b1_490 = value_490
                                                value_492 = local_t2p_l393_684f42a4bb_485
                                                value_493 = local_t2p_l394_ee865972b1_490
                                                value_494 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_492, value_493, True)
                                                local_t2p_l395_a63f6b0a08_494 = value_494
                                                value_496 = local_t2p_l395_a63f6b0a08_494
                                                value_497 = local_t2p_l393_684f42a4bb_485
                                                value_498 = local_t2p_l394_ee865972b1_490
                                                value_499 = local_t2p_l392_0156687b58_481
                                                value_500 = _Cell(value_499)
                                                value_501 = _Vector([value_500], 1)
                                                local_t2p_l396_9ca710b6bd_501 = _Cell(value_501)
                                                value_503 = local_t2p_l396_9ca710b6bd_501
                                                value_504 = value_503
                                                value_505 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_496, value_497, value_498, value_504, True)
                                                value_506 = value_505
                                                return value_506
                                            value_507 = value_483()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            value_508 = local_t2p_l390_a7b6cdc305_469
                                            value_509 = local_t2p_l391_0a6d4143c5_472
                                            value_510 = value_509 + 1.0
                                            value_511 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_508, value_510, True)
                                            local_t2p_l391_0a6d4143c5_472 = value_511
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                                except _Thrown as value_475:
                                    if value_475.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l397_42544d1d8d_511 = _Cell(value_475.value)
                                        value_513 = None
                                        try:
                                            try:
                                                def value_515():
                                                    nonlocal local_t2p_l328_670452ffce_3, local_t2p_l354_3cc7795cc5_163, local_t2p_l391_0a6d4143c5_472
                                                    value_516 = local_t2p_l390_a7b6cdc305_469
                                                    value_517 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_516, True)
                                                value_515()
                                            except _Thrown as value_514:
                                                if value_514.type_key == "_exception_e18b50ad06c684":
                                                    local_t2p_l398_6356d2a8f4_517 = _Cell(value_514.value)
                                                else:
                                                    raise
                                        except BaseException as value_514:
                                            value_513 = value_514
                                        if not isinstance(value_513, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_513):
                                                    pass
                                            except BaseException as value_514:
                                                value_513 = value_514
                                        if value_513 is not None:
                                            raise value_513
                                        value_519 = local_t2p_l397_42544d1d8d_511._value if not local_t2p_l397_42544d1d8d_511._state else local_t2p_l397_42544d1d8d_511.get()
                                        raise _Thrown("_exception_e18b50ad06c684", value_519, True)
                                    else:
                                        raise
                            except BaseException as value_475:
                                value_474 = value_475
                            if not isinstance(value_474, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_474):
                                        value_520 = local_t2p_l390_a7b6cdc305_469
                                        value_521 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_520, True)
                                except BaseException as value_475:
                                    value_474 = value_475
                            if value_474 is not None:
                                raise value_474
                        value_170()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_522():
                            nonlocal local_t2p_l328_670452ffce_3, local_t2p_l354_3cc7795cc5_163
                            value_523 = local_t2p_l353_e7ab0aad91_160
                            value_524 = local_t2p_l354_3cc7795cc5_163
                            value_525 = value_524 + 1.0
                            value_526 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_523, value_525, True)
                            local_t2p_l354_3cc7795cc5_163 = value_526
                        value_522()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_166:
                if value_166.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l399_3667e9a70a_526 = _Cell(value_166.value)
                    value_528 = None
                    try:
                        try:
                            def value_530():
                                nonlocal local_t2p_l328_670452ffce_3, local_t2p_l354_3cc7795cc5_163
                                value_531 = local_t2p_l353_e7ab0aad91_160
                                value_532 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_531, True)
                            value_530()
                        except _Thrown as value_529:
                            if value_529.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l400_502dc902b0_532 = _Cell(value_529.value)
                            else:
                                raise
                    except BaseException as value_529:
                        value_528 = value_529
                    if not isinstance(value_528, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_528):
                                pass
                        except BaseException as value_529:
                            value_528 = value_529
                    if value_528 is not None:
                        raise value_528
                    value_534 = local_t2p_l399_3667e9a70a_526._value if not local_t2p_l399_3667e9a70a_526._state else local_t2p_l399_3667e9a70a_526.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_534, True)
                else:
                    raise
        except BaseException as value_166:
            value_165 = value_166
        if not isinstance(value_165, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_165):
                    value_535 = local_t2p_l353_e7ab0aad91_160
                    value_536 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_535, True)
            except BaseException as value_166:
                value_165 = value_166
        if value_165 is not None:
            raise value_165
        value_537 = local_t2p_l332_2e8e5cea2c_11
        value_538 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l401_708029a851_538 = value_538
        value_540 = local_t2p_l401_708029a851_538
        value_541 = "object"
        value_542 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_541,))
        value_543 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_540, "type", value_542, True)
        value_544 = local_t2p_l401_708029a851_538
        value_545 = local_t2p_l330_a7a556d2e6_7
        value_546 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_545, True)
        value_547 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_544, "properties", value_546, True)
        value_548 = local_t2p_l401_708029a851_538
        value_549 = value_548
        value_550 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_537, value_549, True)
        value_551 = local_t2p_l331_04a0b96ad3_9
        value_552 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_551, True)
        value_553 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_552, "size", True)
        value_554 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_553, True)
        if value_554:
            value_555 = local_t2p_l332_2e8e5cea2c_11
            value_556 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_555, True)
            local_t2p_l402_f15f260e94_556 = value_556
            value_558 = "required"
            value_559 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_558,))
            local_t2p_l403_6b35d8057f_559 = value_559
            value_561 = _Vector([], 0)
            local_t2p_l404_5f22ac6c13_561 = _Cell(value_561)
            value_563 = local_t2p_l404_5f22ac6c13_561
            value_564 = local_t2p_l331_04a0b96ad3_9
            value_565 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_564, True)
            value_566 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_563, value_565, True)
            value_567 = local_t2p_l404_5f22ac6c13_561
            value_568 = value_567
            value_569 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_568, True)
            local_t2p_l405_1e5446f27f_569 = value_569
            value_571 = local_t2p_l402_f15f260e94_556
            value_572 = local_t2p_l403_6b35d8057f_559
            value_573 = local_t2p_l405_1e5446f27f_569
            value_574 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_571, value_572, value_573, True, True)
            value_575 = local_t2p_l405_1e5446f27f_569
            value_576 = value_575
            value_577 = value_576
        else:
            pass
        value_578 = local_t2p_l329_66e44cccec_5
        value_579 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_578, True)
        local_t2p_l406_d8306e591d_579 = value_579
        value_581 = local_t2p_l406_d8306e591d_579
        value_582 = "every"
        value_583 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_582,))
        value_584 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_581, value_583, True)
        local_t2p_l407_abe4c55afc_584 = value_584
        value_586 = local_t2p_l406_d8306e591d_579
        value_587 = local_t2p_l407_abe4c55afc_584
        value_588 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_586, value_587, True)
        local_t2p_l408_0278637f05_588 = value_588
        value_590 = local_t2p_l408_0278637f05_588
        value_591 = local_t2p_l406_d8306e591d_579
        value_592 = local_t2p_l407_abe4c55afc_584
        def value_593():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_e29b9ca5a9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_593()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_e29b9ca5a9, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_e29b9ca5a9), (state, ))
        value_594 = value_593()
        value_595 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(object) => object.additionalProperties === false", False, True, value_594, True)
        value_596 = _Cell(value_595)
        value_597 = _Vector([value_596], 1)
        local_t2p_l409_9f61996219_597 = _Cell(value_597)
        value_599 = local_t2p_l409_9f61996219_597
        value_600 = value_599
        value_601 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_590, value_591, value_592, value_600, True)
        value_602 = value_601
        value_603 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_602, True)
        if value_603:
            value_604 = local_t2p_l332_2e8e5cea2c_11
            value_605 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_604, True)
            local_t2p_l410_988862de5b_605 = value_605
            value_607 = "additionalProperties"
            value_608 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_607,))
            local_t2p_l411_d1da75cbbd_608 = value_608
            value_610 = False
            value_611 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_610,))
            local_t2p_l412_d6f2a82f83_611 = value_611
            value_613 = local_t2p_l410_988862de5b_605
            value_614 = local_t2p_l411_d1da75cbbd_608
            value_615 = local_t2p_l412_d6f2a82f83_611
            value_616 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_613, value_614, value_615, True, True)
            value_617 = local_t2p_l412_d6f2a82f83_611
            value_618 = value_617
            value_619 = value_618
        else:
            value_620 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "constraints", False, True)
            local_t2p_l413_db0194291d_620 = value_620
            value_622 = local_t2p_l413_db0194291d_620
            value_623 = _Vector([], 0)
            local_t2p_l414_2e85eb511f_623 = _Cell(value_623)
            value_625 = local_t2p_l414_2e85eb511f_623
            value_626 = value_625
            value_627 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_626, True)
            value_628 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_622, value_627, True)
            value_629 = local_t2p_l329_66e44cccec_5
            value_630 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_629, True)
            value_631 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_630, True)
            local_t2p_l415_301f0c8f2d_631 = value_631
            value_633 = local_t2p_l415_301f0c8f2d_631
            value_634 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_633, 0.0, True)
            local_t2p_l416_80449e707c_634 = value_634
            value_636 = None
            try:
                try:
                    def value_638():
                        nonlocal local_t2p_l328_670452ffce_3, local_t2p_l416_80449e707c_634
                        while True:
                            value_639 = local_t2p_l416_80449e707c_634
                            value_640 = value_639 >= 0.0
                            value_641 = value_640
                            if not value_641:
                                break
                            try:
                                value_642 = local_t2p_l415_301f0c8f2d_631
                                value_643 = local_t2p_l416_80449e707c_634
                                value_644 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_642, value_643, True)
                                local_t2p_l417_d86c330bbb_644 = value_644
                                value_646 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "constraint", False, True)
                                local_t2p_l418_86f5d81ddc_646 = value_646
                                value_648 = local_t2p_l418_86f5d81ddc_646
                                def value_649():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_316a08267009.fn____npm_cache_packages_e149b34141797f1bdf_1b7fe99d5b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_649()
                                    return _Function(unit_316a08267009.fn____npm_cache_packages_e149b34141797f1bdf_1b7fe99d5b, invoke, clone, state._function_code(unit_316a08267009.fn____npm_cache_packages_e149b34141797f1bdf_1b7fe99d5b), (state, ))
                                value_650 = value_649()
                                value_651 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:12802", "undeclaredConstraint", 1.0, "function undeclaredConstraint(member) {\n    const extra = member.additionalProperties;\n    if (extra === undefined || extra === false || typeof extra !== \"object\" || extra === null)\n        return null;\n    return Object.keys(extra).length ? extra : null;\n}", True, True, value_650, True)
                                value_652 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_653 = local_t2p_l417_d86c330bbb_644
                                value_654 = _Cell(value_653)
                                value_655 = _Vector([value_654], 1)
                                local_t2p_l419_2e543eb58d_655 = _Cell(value_655)
                                value_657 = local_t2p_l419_2e543eb58d_655
                                value_658 = value_657
                                value_659 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_651, value_652, value_658, "undeclaredConstraint", True, True)
                                value_660 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_648, value_659, True)
                                value_661 = local_t2p_l418_86f5d81ddc_646
                                value_662 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_661, True)
                                local_t2p_l420_2323411c5e_662 = value_662
                                value_664 = local_t2p_l420_2323411c5e_662
                                value_665 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_664, True)
                                if value_665:
                                    value_667 = local_t2p_l413_db0194291d_620
                                    value_668 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_667, True)
                                    local_t2p_l421_8683cd7679_668 = value_668
                                    value_670 = local_t2p_l421_8683cd7679_668
                                    value_671 = "some"
                                    value_672 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_671,))
                                    value_673 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_670, value_672, True)
                                    local_t2p_l422_e0d8907585_673 = value_673
                                    value_675 = local_t2p_l421_8683cd7679_668
                                    value_676 = local_t2p_l422_e0d8907585_673
                                    value_677 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_675, value_676, True)
                                    local_t2p_l423_fc274b76e1_677 = value_677
                                    value_679 = local_t2p_l423_fc274b76e1_677
                                    value_680 = local_t2p_l421_8683cd7679_668
                                    value_681 = local_t2p_l422_e0d8907585_673
                                    value_682 = local_t2p_l418_86f5d81ddc_646
                                    value_683 = _Cell(value_682)
                                    def value_684(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_ab58d58384(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_685 = capture0._value if not capture0._state else capture0.get()
                                            value_686 = _Cell(value_685)
                                            return value_684(value_686)
                                        return _Function(unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_ab58d58384, invoke, clone, state._function_code(unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_ab58d58384), (state, capture0,))
                                    value_687 = value_684(value_683)
                                    value_688 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(seen) => JSON.stringify(seen) === JSON.stringify(constraint)", False, True, value_687, True)
                                    value_689 = _Cell(value_688)
                                    value_690 = _Vector([value_689], 1)
                                    local_t2p_l424_7b20a309d4_690 = _Cell(value_690)
                                    value_692 = local_t2p_l424_7b20a309d4_690
                                    value_693 = value_692
                                    value_694 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_679, value_680, value_681, value_693, True)
                                    value_695 = value_694
                                    value_696 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_695, True)
                                    value_697 = not (value_696)
                                    value_698 = value_697
                                    value_699 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_698,))
                                    value_666 = value_699
                                else:
                                    value_700 = local_t2p_l420_2323411c5e_662
                                    value_666 = value_700
                                value_701 = value_666
                                value_702 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_701, True)
                                if value_702:
                                    value_703 = local_t2p_l413_db0194291d_620
                                    value_704 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_703, True)
                                    local_t2p_l425_ecf64a3b95_704 = value_704
                                    value_706 = local_t2p_l425_ecf64a3b95_704
                                    value_707 = "push"
                                    value_708 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_707,))
                                    value_709 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_706, value_708, True)
                                    local_t2p_l426_7af04a8f4d_709 = value_709
                                    value_711 = local_t2p_l425_ecf64a3b95_704
                                    value_712 = local_t2p_l426_7af04a8f4d_709
                                    value_713 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_711, value_712, True)
                                    local_t2p_l427_7597dba74e_713 = value_713
                                    value_715 = local_t2p_l427_7597dba74e_713
                                    value_716 = local_t2p_l425_ecf64a3b95_704
                                    value_717 = local_t2p_l426_7af04a8f4d_709
                                    value_718 = local_t2p_l418_86f5d81ddc_646
                                    value_719 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_718, True)
                                    value_720 = _Cell(value_719)
                                    value_721 = _Vector([value_720], 1)
                                    local_t2p_l428_bb839307d8_721 = _Cell(value_721)
                                    value_723 = local_t2p_l428_bb839307d8_721
                                    value_724 = value_723
                                    value_725 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_715, value_716, value_717, value_724, True)
                                    value_726 = value_725
                                else:
                                    pass
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                value_727 = local_t2p_l415_301f0c8f2d_631
                                value_728 = local_t2p_l416_80449e707c_634
                                value_729 = value_728 + 1.0
                                value_730 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_727, value_729, True)
                                local_t2p_l416_80449e707c_634 = value_730
                            except _Continue:
                                continue
                            except _Break:
                                break
                    value_638()
                except _Thrown as value_637:
                    if value_637.type_key == "_exception_e18b50ad06c684":
                        local_t2p_l429_566fb868c4_730 = _Cell(value_637.value)
                        value_732 = None
                        try:
                            try:
                                def value_734():
                                    nonlocal local_t2p_l328_670452ffce_3, local_t2p_l416_80449e707c_634
                                    value_735 = local_t2p_l415_301f0c8f2d_631
                                    value_736 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_735, True)
                                value_734()
                            except _Thrown as value_733:
                                if value_733.type_key == "_exception_e18b50ad06c684":
                                    local_t2p_l430_688a88d892_736 = _Cell(value_733.value)
                                else:
                                    raise
                        except BaseException as value_733:
                            value_732 = value_733
                        if not isinstance(value_732, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_732):
                                    pass
                            except BaseException as value_733:
                                value_732 = value_733
                        if value_732 is not None:
                            raise value_732
                        value_738 = local_t2p_l429_566fb868c4_730._value if not local_t2p_l429_566fb868c4_730._state else local_t2p_l429_566fb868c4_730.get()
                        raise _Thrown("_exception_e18b50ad06c684", value_738, True)
                    else:
                        raise
            except BaseException as value_637:
                value_636 = value_637
            if not isinstance(value_636, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_636):
                        def value_739():
                            nonlocal local_t2p_l328_670452ffce_3, local_t2p_l416_80449e707c_634
                            value_740 = local_t2p_l415_301f0c8f2d_631
                            value_741 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_740, True)
                        value_739()
                except BaseException as value_637:
                    value_636 = value_637
            if value_636 is not None:
                raise value_636
            value_742 = local_t2p_l413_db0194291d_620
            value_743 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_742, True)
            value_744 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_743, "length", True)
            value_745 = 1.0
            value_746 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_745,))
            value_747 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_744, value_746, True)
            value_748 = value_747
            value_749 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_748,))
            value_750 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_749, True)
            if value_750:
                value_751 = local_t2p_l332_2e8e5cea2c_11
                value_752 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_751, True)
                local_t2p_l431_a3c7a6ae7b_752 = value_752
                value_754 = "additionalProperties"
                value_755 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_754,))
                local_t2p_l432_a407c87dff_755 = value_755
                def value_757():
                    nonlocal local_t2p_l328_670452ffce_3
                    value_758 = local_t2p_l413_db0194291d_620
                    value_759 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_758, True)
                    value_760 = 0.0
                    value_761 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_760,))
                    value_762 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_759, value_761, True)
                    local_t2p_l433_9754cc4ce1_762 = value_762
                    value_764 = local_t2p_l431_a3c7a6ae7b_752
                    value_765 = local_t2p_l432_a407c87dff_755
                    value_766 = local_t2p_l433_9754cc4ce1_762
                    value_767 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_764, value_765, value_766, True, True)
                    value_768 = local_t2p_l433_9754cc4ce1_762
                    value_769 = value_768
                    return value_769
                value_770 = value_757()
                value_771 = value_770
            else:
                value_772 = local_t2p_l413_db0194291d_620
                value_773 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_772, True)
                value_774 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_773, "length", True)
                value_775 = 1.0
                value_776 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_775,))
                value_777 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_774, value_776, "Gt", True)
                value_778 = value_777
                value_779 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_778,))
                value_780 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_779, True)
                if value_780:
                    def value_781():
                        nonlocal local_t2p_l328_670452ffce_3
                        value_782 = local_t2p_l332_2e8e5cea2c_11
                        value_783 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_782, True)
                        local_t2p_l434_82ee72bd7a_783 = value_783
                        value_785 = "additionalProperties"
                        value_786 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_785,))
                        local_t2p_l435_db9aa165d2_786 = value_786
                        value_788 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        local_t2p_l436_f9299e6a57_788 = value_788
                        value_790 = local_t2p_l436_f9299e6a57_788
                        value_791 = local_t2p_l413_db0194291d_620
                        value_792 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_791, True)
                        value_793 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_790, "allOf", value_792, True)
                        value_794 = local_t2p_l436_f9299e6a57_788
                        value_795 = value_794
                        local_t2p_l437_889804e607_795 = value_795
                        value_797 = local_t2p_l434_82ee72bd7a_783
                        value_798 = local_t2p_l435_db9aa165d2_786
                        value_799 = local_t2p_l437_889804e607_795
                        value_800 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_797, value_798, value_799, True, True)
                        value_801 = local_t2p_l437_889804e607_795
                        value_802 = value_801
                        value_803 = value_802
                    value_781()
                else:
                    pass
        value_804 = local_t2p_l332_2e8e5cea2c_11
        value_805 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_804, True)
        raise _Return(value_805)
        value_806 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_806)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e29b9ca5a9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e29b9ca5a9(state, local_t2p_l879_00509f165a_0, local_t2p_l880_52670afae0_1, local_t2p_l881_b4a7eb71be_2, local_t2p_l882_9d551eadc5_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e29b9ca5a9"
    if not _by_value:
        local_t2p_l879_00509f165a_0 = local_t2p_l879_00509f165a_0._value if not local_t2p_l879_00509f165a_0._state else local_t2p_l879_00509f165a_0.get()
        local_t2p_l880_52670afae0_1 = local_t2p_l880_52670afae0_1._value if not local_t2p_l880_52670afae0_1._state else local_t2p_l880_52670afae0_1.get()
        local_t2p_l882_9d551eadc5_3 = local_t2p_l882_9d551eadc5_3._value if not local_t2p_l882_9d551eadc5_3._state else local_t2p_l882_9d551eadc5_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e29b9ca5a9, unit_316a08267009, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e29b9ca5a9:
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_3 as unit_316a08267009
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e29b9ca5a9 = True
    try:
        value_5 = local_t2p_l882_9d551eadc5_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l879_00509f165a_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l880_52670afae0_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l882_9d551eadc5_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_316a08267009.fn____npm_cache_packages_e149b34141797f1bdf_ce024ea04b(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7e7a960980 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7e7a960980(state, local_t2p_l1071_f0f9021633_0, local_t2p_l1072_381d99d455_1, local_t2p_l1073_d3f4cd62d8_2, local_t2p_l1074_a84142884e_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7e7a960980"
    if not _by_value:
        local_t2p_l1071_f0f9021633_0 = local_t2p_l1071_f0f9021633_0._value if not local_t2p_l1071_f0f9021633_0._state else local_t2p_l1071_f0f9021633_0.get()
        local_t2p_l1072_381d99d455_1 = local_t2p_l1072_381d99d455_1._value if not local_t2p_l1072_381d99d455_1._state else local_t2p_l1072_381d99d455_1.get()
        local_t2p_l1074_a84142884e_3 = local_t2p_l1074_a84142884e_3._value if not local_t2p_l1074_a84142884e_3._state else local_t2p_l1074_a84142884e_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7e7a960980, unit_32323df03657, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7e7a960980:
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_8 as unit_32323df03657
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7e7a960980 = True
    try:
        value_5 = local_t2p_l1072_381d99d455_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1074_a84142884e_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1071_f0f9021633_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1074_a84142884e_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_8ba0d72fe5(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3aff6f6c58 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3aff6f6c58(state, local_t2p_l1109_d7d3661532_0, local_t2p_l1110_fb1984120f_1, local_t2p_l1111_d7942d751b_2, local_t2p_l1112_37cf3d75dc_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3aff6f6c58"
    if not _by_value:
        local_t2p_l1109_d7d3661532_0 = local_t2p_l1109_d7d3661532_0._value if not local_t2p_l1109_d7d3661532_0._state else local_t2p_l1109_d7d3661532_0.get()
        local_t2p_l1110_fb1984120f_1 = local_t2p_l1110_fb1984120f_1._value if not local_t2p_l1110_fb1984120f_1._state else local_t2p_l1110_fb1984120f_1.get()
        local_t2p_l1112_37cf3d75dc_3 = local_t2p_l1112_37cf3d75dc_3._value if not local_t2p_l1112_37cf3d75dc_3._state else local_t2p_l1112_37cf3d75dc_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3aff6f6c58, unit_51fda80c043a, unit_b4498f1e517c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3aff6f6c58:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_7 as unit_b4498f1e517c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3aff6f6c58 = True
    try:
        value_5 = local_t2p_l1112_37cf3d75dc_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1109_d7d3661532_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1110_fb1984120f_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1112_37cf3d75dc_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1112_37cf3d75dc_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_43b8cb20b5(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4880293f98 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4880293f98(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4880293f98"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4880293f98, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4880293f98:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4880293f98 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "FOLDABLE_KEYS", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
