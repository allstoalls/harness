# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_chunk_react_virtual_mjs_t2p_module_body__91cce860f3 = False
def fn_chunk_react_virtual_mjs_t2p_module_body__91cce860f3(state) -> None:
    "Generated function: fn_chunk_react_virtual_mjs_t2p_module_body__91cce860f3"
    global _linked_fn_chunk_react_virtual_mjs_t2p_module_body__91cce860f3, unit_8e3a9c397fa9, unit_e42c445a551a
    if not _linked_fn_chunk_react_virtual_mjs_t2p_module_body__91cce860f3:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_6 as unit_8e3a9c397fa9
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_b as unit_e42c445a551a
        _linked_fn_chunk_react_virtual_mjs_t2p_module_body__91cce860f3 = True
    try:
        value_1 = unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_top_1____dba3f616ee(state)
        local_t2p_l7_cf2c831fd4_1 = value_1
        value_3 = unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_top_35917____7a3084a9ce(state)
        local_t2p_l8_73d7c64049_3 = value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_33381____4e4a14866a = False
def fn_chunk_react_virtual_mjs_t2p_fn_33381____4e4a14866a(state, local_t2p_l318_9016ab678c_0, local_t2p_l319_55f9447d0a_1, local_t2p_l320_011cf9de93_2, local_t2p_l321_fbd27d887b_3, local_t2p_l322_de35ee4485_4, local_t2p_l323_ed570822ba_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_33381____4e4a14866a"
    if not _by_value:
        local_t2p_l318_9016ab678c_0 = local_t2p_l318_9016ab678c_0._value if not local_t2p_l318_9016ab678c_0._state else local_t2p_l318_9016ab678c_0.get()
        local_t2p_l319_55f9447d0a_1 = local_t2p_l319_55f9447d0a_1._value if not local_t2p_l319_55f9447d0a_1._state else local_t2p_l319_55f9447d0a_1.get()
        local_t2p_l323_ed570822ba_5 = local_t2p_l323_ed570822ba_5._value if not local_t2p_l323_ed570822ba_5._state else local_t2p_l323_ed570822ba_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_33381____4e4a14866a, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_33381____4e4a14866a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_33381____4e4a14866a = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "state", False, True)
        local_t2p_l324_b4cf9a5979_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "horizontal", False, True)
        local_t2p_l325_70cef00322_9 = value_9
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "useTransform", False, True)
        local_t2p_l326_c078a6d1d4_11 = value_11
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "posAxis", False, True)
        local_t2p_l327_e6eb69a503_13 = value_13
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "scrollMargin", False, True)
        local_t2p_l328_670452ffce_15 = value_15
        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "items", False, True)
        local_t2p_l329_66e44cccec_17 = value_17
        value_19 = local_t2p_l324_b4cf9a5979_7
        value_20 = local_t2p_l318_9016ab678c_0
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20, True)
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "current", True)
        value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_22, True)
        value_24 = local_t2p_l324_b4cf9a5979_7
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24, True)
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "enabled", True)
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_26, True)
        value_28 = not (value_27)
        value_29 = value_28
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_29,))
        local_t2p_l330_a7a556d2e6_30 = value_30
        value_32 = local_t2p_l330_a7a556d2e6_30
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_32, True)
        if value_33:
            value_35 = local_t2p_l330_a7a556d2e6_30
            value_34 = value_35
        else:
            value_36 = local_t2p_l324_b4cf9a5979_7
            value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36, True)
            value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, "container", True)
            value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_38, True)
            value_40 = not (value_39)
            value_41 = value_40
            value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_41,))
            value_34 = value_42
        value_43 = value_34
        value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_43, True)
        if value_44:
            value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            raise _Return(value_45)
        else:
            pass
        value_46 = local_t2p_l319_55f9447d0a_1
        value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46, True)
        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_49 = local_t2p_l323_ed570822ba_5
        value_50 = _Cell(value_49)
        value_51 = _Vector([value_50], 1)
        local_t2p_l331_04a0b96ad3_51 = _Cell(value_51)
        value_53 = local_t2p_l331_04a0b96ad3_51
        value_54 = value_53
        value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_47, value_48, value_54, "applyContainerSize", True, True)
        value_56 = local_t2p_l325_70cef00322_9
        value_57 = local_t2p_l323_ed570822ba_5
        value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_57, "options", True)
        value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_58, "horizontal", True)
        value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_59, True)
        value_61 = not (value_60)
        value_62 = value_61
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_62,))
        value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_63, True)
        value_65 = not (value_64)
        value_66 = value_65
        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_66,))
        value_68 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_56, value_67, True)
        value_69 = local_t2p_l326_c078a6d1d4_11
        value_70 = local_t2p_l324_b4cf9a5979_7
        value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_70, True)
        value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_71, "mode", True)
        value_73 = "transform"
        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
        value_75 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_72, value_74, True)
        value_76 = value_75
        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_76,))
        value_78 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_69, value_77, True)
        value_79 = local_t2p_l327_e6eb69a503_13
        value_80 = local_t2p_l325_70cef00322_9
        value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_80, True)
        value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_81, True)
        if value_82:
            value_84 = "left"
            value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
            value_83 = value_85
        else:
            value_86 = "top"
            value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
            value_83 = value_87
        value_88 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_79, value_83, True)
        value_89 = local_t2p_l328_670452ffce_15
        value_90 = local_t2p_l323_ed570822ba_5
        value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_90, "options", True)
        value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_91, "scrollMargin", True)
        value_93 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_89, value_92, True)
        value_94 = local_t2p_l329_66e44cccec_17
        value_95 = local_t2p_l323_ed570822ba_5
        local_t2p_l332_2e8e5cea2c_95 = value_95
        value_97 = local_t2p_l332_2e8e5cea2c_95
        value_98 = "getVirtualItems"
        value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_98,))
        value_100 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_97, value_99, True)
        local_t2p_l333_c4a0bbdee7_100 = value_100
        value_102 = local_t2p_l332_2e8e5cea2c_95
        value_103 = local_t2p_l333_c4a0bbdee7_100
        value_104 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_102, value_103, True)
        local_t2p_l334_b526001ead_104 = value_104
        value_106 = local_t2p_l334_b526001ead_104
        value_107 = local_t2p_l332_2e8e5cea2c_95
        value_108 = local_t2p_l333_c4a0bbdee7_100
        value_109 = _Vector([], 0)
        local_t2p_l335_a902c26e78_109 = _Cell(value_109)
        value_111 = local_t2p_l335_a902c26e78_109
        value_112 = value_111
        value_113 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_106, value_107, value_108, value_112, True)
        value_114 = value_113
        value_115 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_94, value_114, True)
        value_116 = local_t2p_l329_66e44cccec_17
        value_117 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_116, True)
        value_118 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_117, True)
        local_t2p_l336_38fbb941ca_118 = value_118
        value_120 = local_t2p_l336_38fbb941ca_118
        value_121 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_120, 0.0, True)
        local_t2p_l337_e2a8cb9c5b_121 = value_121
        value_123 = None
        try:
            try:
                while True:
                    value_125 = local_t2p_l337_e2a8cb9c5b_121
                    value_126 = value_125 >= 0.0
                    value_127 = value_126
                    if not value_127:
                        break
                    try:
                        def value_128():
                            nonlocal local_t2p_l318_9016ab678c_0, local_t2p_l319_55f9447d0a_1, local_t2p_l323_ed570822ba_5, local_t2p_l337_e2a8cb9c5b_121
                            value_129 = local_t2p_l336_38fbb941ca_118
                            value_130 = local_t2p_l337_e2a8cb9c5b_121
                            value_131 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_129, value_130, True)
                            local_t2p_l338_73e917c1d2_131 = value_131
                            value_133 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "next", False, True)
                            local_t2p_l339_697156627f_133 = value_133
                            value_135 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "el", False, True)
                            local_t2p_l340_8671252379_135 = value_135
                            value_137 = local_t2p_l339_697156627f_133
                            value_138 = local_t2p_l338_73e917c1d2_131
                            value_139 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_138, "start", True)
                            value_140 = local_t2p_l328_670452ffce_15
                            value_141 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_140, True)
                            value_142 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_139, value_141, True)
                            value_143 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_137, value_142, True)
                            value_144 = local_t2p_l340_8671252379_135
                            value_145 = local_t2p_l323_ed570822ba_5
                            value_146 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_145, "elementsCache", True)
                            local_t2p_l341_e05c5baa67_146 = value_146
                            value_148 = local_t2p_l341_e05c5baa67_146
                            value_149 = "get"
                            value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_149,))
                            value_151 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_148, value_150, True)
                            local_t2p_l342_b343c6b969_151 = value_151
                            value_153 = local_t2p_l341_e05c5baa67_146
                            value_154 = local_t2p_l342_b343c6b969_151
                            value_155 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_153, value_154, True)
                            local_t2p_l343_a5205c3b57_155 = value_155
                            value_157 = local_t2p_l343_a5205c3b57_155
                            value_158 = local_t2p_l341_e05c5baa67_146
                            value_159 = local_t2p_l342_b343c6b969_151
                            value_160 = local_t2p_l338_73e917c1d2_131
                            value_161 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_160, "key", True)
                            value_162 = _Cell(value_161)
                            value_163 = _Vector([value_162], 1)
                            local_t2p_l344_14dfc5db96_163 = _Cell(value_163)
                            value_165 = local_t2p_l344_14dfc5db96_163
                            value_166 = value_165
                            value_167 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_157, value_158, value_159, value_166, True)
                            value_168 = value_167
                            value_169 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_144, value_168, True)
                            value_170 = local_t2p_l340_8671252379_135
                            value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_170, True)
                            value_172 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_171, True)
                            value_173 = not (value_172)
                            value_174 = value_173
                            value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_174,))
                            value_176 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_175, True)
                            if value_176:
                                raise _Continue()
                            else:
                                pass
                            value_177 = local_t2p_l324_b4cf9a5979_7
                            value_178 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_177, True)
                            value_179 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_178, "lastPositions", True)
                            local_t2p_l345_3f7dd99a61_179 = value_179
                            value_181 = local_t2p_l345_3f7dd99a61_179
                            value_182 = "get"
                            value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_182,))
                            value_184 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_181, value_183, True)
                            local_t2p_l346_6915abd1f2_184 = value_184
                            value_186 = local_t2p_l345_3f7dd99a61_179
                            value_187 = local_t2p_l346_6915abd1f2_184
                            value_188 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_186, value_187, True)
                            local_t2p_l347_8684e3be51_188 = value_188
                            value_190 = local_t2p_l347_8684e3be51_188
                            value_191 = local_t2p_l345_3f7dd99a61_179
                            value_192 = local_t2p_l346_6915abd1f2_184
                            value_193 = local_t2p_l340_8671252379_135
                            value_194 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_193, True)
                            value_195 = _Cell(value_194)
                            value_196 = _Vector([value_195], 1)
                            local_t2p_l348_5ae7dcd2e8_196 = _Cell(value_196)
                            value_198 = local_t2p_l348_5ae7dcd2e8_196
                            value_199 = value_198
                            value_200 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_190, value_191, value_192, value_199, True)
                            value_201 = value_200
                            value_202 = local_t2p_l339_697156627f_133
                            value_203 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_202, True)
                            value_204 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_201, value_203, True)
                            value_205 = value_204
                            value_206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_205,))
                            value_207 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_206, True)
                            if value_207:
                                raise _Continue()
                            else:
                                pass
                            value_208 = local_t2p_l324_b4cf9a5979_7
                            value_209 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_208, True)
                            value_210 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_209, "lastPositions", True)
                            local_t2p_l349_5e2d6d5316_210 = value_210
                            value_212 = local_t2p_l349_5e2d6d5316_210
                            value_213 = "set"
                            value_214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_213,))
                            value_215 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_212, value_214, True)
                            local_t2p_l350_8dda48208b_215 = value_215
                            value_217 = local_t2p_l349_5e2d6d5316_210
                            value_218 = local_t2p_l350_8dda48208b_215
                            value_219 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_217, value_218, True)
                            local_t2p_l351_b2d5fd1391_219 = value_219
                            value_221 = local_t2p_l351_b2d5fd1391_219
                            value_222 = local_t2p_l349_5e2d6d5316_210
                            value_223 = local_t2p_l350_8dda48208b_215
                            value_224 = local_t2p_l340_8671252379_135
                            value_225 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_224, True)
                            value_226 = _Cell(value_225)
                            value_227 = local_t2p_l339_697156627f_133
                            value_228 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_227, True)
                            value_229 = _Cell(value_228)
                            value_230 = _Vector([value_226, value_229], 2)
                            local_t2p_l352_a99d0414e6_230 = _Cell(value_230)
                            value_232 = local_t2p_l352_a99d0414e6_230
                            value_233 = value_232
                            value_234 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_221, value_222, value_223, value_233, True)
                            value_235 = value_234
                            value_236 = local_t2p_l326_c078a6d1d4_11
                            value_237 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_236, True)
                            value_238 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_237, True)
                            if value_238:
                                value_239 = local_t2p_l340_8671252379_135
                                value_240 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_239, True)
                                value_241 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_240, "style", True)
                                local_t2p_l353_e7ab0aad91_241 = value_241
                                value_243 = "transform"
                                value_244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_243,))
                                local_t2p_l354_3cc7795cc5_244 = value_244
                                value_246 = local_t2p_l325_70cef00322_9
                                value_247 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_246, True)
                                value_248 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_247, True)
                                if value_248:
                                    value_250 = "translate3d("
                                    value_251 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_250,))
                                    value_252 = local_t2p_l339_697156627f_133
                                    value_253 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_252, True)
                                    value_254 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_253, True)
                                    value_255 = "px, 0, 0)"
                                    value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_255,))
                                    value_257 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_254, value_256, True)
                                    value_258 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_251, value_257, True)
                                    value_249 = value_258
                                else:
                                    value_259 = "translate3d(0, "
                                    value_260 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_259,))
                                    value_261 = local_t2p_l339_697156627f_133
                                    value_262 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_261, True)
                                    value_263 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_262, True)
                                    value_264 = "px, 0)"
                                    value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_264,))
                                    value_266 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_263, value_265, True)
                                    value_267 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_260, value_266, True)
                                    value_249 = value_267
                                local_t2p_l355_f589554cb5_267 = value_249
                                value_269 = local_t2p_l353_e7ab0aad91_241
                                value_270 = local_t2p_l354_3cc7795cc5_244
                                value_271 = local_t2p_l355_f589554cb5_267
                                value_272 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_269, value_270, value_271, True, True)
                                value_273 = local_t2p_l355_f589554cb5_267
                                value_274 = value_273
                                value_275 = value_274
                            else:
                                value_276 = local_t2p_l340_8671252379_135
                                value_277 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_276, True)
                                value_278 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_277, "style", True)
                                local_t2p_l356_bd67c8ae33_278 = value_278
                                value_280 = local_t2p_l327_e6eb69a503_13
                                value_281 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_280, True)
                                local_t2p_l357_942e417ea2_281 = value_281
                                value_283 = ""
                                value_284 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_283,))
                                value_285 = local_t2p_l339_697156627f_133
                                value_286 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_285, True)
                                value_287 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_286, True)
                                value_288 = "px"
                                value_289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_288,))
                                value_290 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_287, value_289, True)
                                value_291 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_284, value_290, True)
                                local_t2p_l358_0a0b7adb78_291 = value_291
                                value_293 = local_t2p_l356_bd67c8ae33_278
                                value_294 = local_t2p_l357_942e417ea2_281
                                value_295 = local_t2p_l358_0a0b7adb78_291
                                value_296 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_293, value_294, value_295, True, True)
                                value_297 = local_t2p_l358_0a0b7adb78_291
                                value_298 = value_297
                                value_299 = value_298
                        value_128()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_300():
                            nonlocal local_t2p_l318_9016ab678c_0, local_t2p_l319_55f9447d0a_1, local_t2p_l323_ed570822ba_5, local_t2p_l337_e2a8cb9c5b_121
                            value_301 = local_t2p_l336_38fbb941ca_118
                            value_302 = local_t2p_l337_e2a8cb9c5b_121
                            value_303 = value_302 + 1.0
                            value_304 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_301, value_303, True)
                            local_t2p_l337_e2a8cb9c5b_121 = value_304
                        value_300()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_124:
                if value_124.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l359_4d42653e51_304 = _Cell(value_124.value)
                    value_306 = None
                    try:
                        try:
                            def value_308():
                                nonlocal local_t2p_l318_9016ab678c_0, local_t2p_l319_55f9447d0a_1, local_t2p_l323_ed570822ba_5, local_t2p_l337_e2a8cb9c5b_121
                                value_309 = local_t2p_l336_38fbb941ca_118
                                value_310 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_309, True)
                            value_308()
                        except _Thrown as value_307:
                            if value_307.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l360_0fb3d2e78f_310 = _Cell(value_307.value)
                            else:
                                raise
                    except BaseException as value_307:
                        value_306 = value_307
                    if not isinstance(value_306, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_306):
                                pass
                        except BaseException as value_307:
                            value_306 = value_307
                    if value_306 is not None:
                        raise value_306
                    value_312 = local_t2p_l359_4d42653e51_304._value if not local_t2p_l359_4d42653e51_304._state else local_t2p_l359_4d42653e51_304.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_312, True)
                else:
                    raise
        except BaseException as value_124:
            value_123 = value_124
        if not isinstance(value_123, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_123):
                    value_313 = local_t2p_l336_38fbb941ca_118
                    value_314 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_313, True)
            except BaseException as value_124:
                value_123 = value_124
        if value_123 is not None:
            raise value_123
        value_315 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_315)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_34779___c00af248b1 = False
def fn_chunk_react_virtual_mjs_t2p_call_34779___c00af248b1(state, local_t2p_l454_5c168e2a85_0, local_t2p_l455_0676711305_1, local_t2p_l456_b9221b7e47_2, local_t2p_l457_5c93c63624_3, local_t2p_l458_738c2d6f83_4, local_t2p_l459_f025a8fe43_5, local_t2p_l460_9b507ad7c4_6, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_34779___c00af248b1"
    if not _by_value:
        local_t2p_l454_5c168e2a85_0 = local_t2p_l454_5c168e2a85_0._value if not local_t2p_l454_5c168e2a85_0._state else local_t2p_l454_5c168e2a85_0.get()
        local_t2p_l455_0676711305_1 = local_t2p_l455_0676711305_1._value if not local_t2p_l455_0676711305_1._state else local_t2p_l455_0676711305_1.get()
        local_t2p_l456_b9221b7e47_2 = local_t2p_l456_b9221b7e47_2._value if not local_t2p_l456_b9221b7e47_2._state else local_t2p_l456_b9221b7e47_2.get()
        local_t2p_l457_5c93c63624_3 = local_t2p_l457_5c93c63624_3._value if not local_t2p_l457_5c93c63624_3._state else local_t2p_l457_5c93c63624_3.get()
        local_t2p_l458_738c2d6f83_4 = local_t2p_l458_738c2d6f83_4._value if not local_t2p_l458_738c2d6f83_4._state else local_t2p_l458_738c2d6f83_4.get()
        local_t2p_l460_9b507ad7c4_6 = local_t2p_l460_9b507ad7c4_6._value if not local_t2p_l460_9b507ad7c4_6._state else local_t2p_l460_9b507ad7c4_6.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_34779___c00af248b1, unit_7ec2e00a4d29
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_34779___c00af248b1:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_2 as unit_7ec2e00a4d29
        _linked_fn_chunk_react_virtual_mjs_t2p_call_34779___c00af248b1 = True
    try:
        value_8 = local_t2p_l454_5c168e2a85_0
        value_9 = local_t2p_l455_0676711305_1
        value_10 = local_t2p_l456_b9221b7e47_2
        value_11 = local_t2p_l460_9b507ad7c4_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l457_5c93c63624_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l458_738c2d6f83_4
        value_16 = _Cell(value_15)
        value_17 = unit_7ec2e00a4d29.fn_chunk_react_virtual_mjs_t2p_fn_34779____196f88105b(state, value_8, value_9, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_1654____6cea7b3faa = False
def fn_chunk_react_virtual_mjs_t2p_fn_1654____6cea7b3faa(state, local_t2p_l650_18d74559bc_0, local_t2p_l651_34cfb1359f_1, local_t2p_l652_5894f26a25_2, local_t2p_l653_07b27e793e_3, local_t2p_l654_678a640f03_4, local_t2p_l655_353af15445_5, local_t2p_l656_cd98ff9fb5_6, local_t2p_l657_7d4f4a1a81_7, local_t2p_l658_63d3135f75_8, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_1654____6cea7b3faa"
    if not _by_value:
        local_t2p_l650_18d74559bc_0 = local_t2p_l650_18d74559bc_0._value if not local_t2p_l650_18d74559bc_0._state else local_t2p_l650_18d74559bc_0.get()
        local_t2p_l651_34cfb1359f_1 = local_t2p_l651_34cfb1359f_1._value if not local_t2p_l651_34cfb1359f_1._state else local_t2p_l651_34cfb1359f_1.get()
        local_t2p_l652_5894f26a25_2 = local_t2p_l652_5894f26a25_2._value if not local_t2p_l652_5894f26a25_2._state else local_t2p_l652_5894f26a25_2.get()
        local_t2p_l653_07b27e793e_3 = local_t2p_l653_07b27e793e_3._value if not local_t2p_l653_07b27e793e_3._state else local_t2p_l653_07b27e793e_3.get()
        local_t2p_l657_7d4f4a1a81_7 = local_t2p_l657_7d4f4a1a81_7._value if not local_t2p_l657_7d4f4a1a81_7._state else local_t2p_l657_7d4f4a1a81_7.get()
        local_t2p_l658_63d3135f75_8 = local_t2p_l658_63d3135f75_8._value if not local_t2p_l658_63d3135f75_8._state else local_t2p_l658_63d3135f75_8.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_1654____6cea7b3faa, unit_408a44ecdc23, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_1654____6cea7b3faa:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_4 as unit_408a44ecdc23
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_1654____6cea7b3faa = True
    try:
        value_10 = local_t2p_l650_18d74559bc_0
        local_t2p_l659_baca5b472a_10 = value_10
        value_12 = local_t2p_l659_baca5b472a_10
        value_13 = "clearTimeout"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_14, True)
        local_t2p_l660_4f8a1c8e3f_15 = value_15
        value_17 = local_t2p_l659_baca5b472a_10
        value_18 = local_t2p_l660_4f8a1c8e3f_15
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_18, True)
        local_t2p_l661_e945fede9b_19 = value_19
        value_21 = local_t2p_l661_e945fede9b_19
        value_22 = local_t2p_l659_baca5b472a_10
        value_23 = local_t2p_l660_4f8a1c8e3f_15
        value_24 = local_t2p_l653_07b27e793e_3
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24, True)
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_26], 1)
        local_t2p_l662_a458eb8ed8_27 = _Cell(value_27)
        value_29 = local_t2p_l662_a458eb8ed8_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_21, value_22, value_23, value_30, True)
        value_32 = value_31
        value_33 = local_t2p_l650_18d74559bc_0
        local_t2p_l663_97fcd78a94_33 = value_33
        value_35 = local_t2p_l663_97fcd78a94_33
        value_36 = "setTimeout"
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
        value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_35, value_37, True)
        local_t2p_l664_0e5f0726fa_38 = value_38
        value_40 = local_t2p_l663_97fcd78a94_33
        value_41 = local_t2p_l664_0e5f0726fa_38
        value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_40, value_41, True)
        local_t2p_l665_f03452befc_42 = value_42
        value_44 = local_t2p_l665_f03452befc_42
        value_45 = local_t2p_l663_97fcd78a94_33
        value_46 = local_t2p_l664_0e5f0726fa_38
        value_47 = local_t2p_l657_7d4f4a1a81_7
        value_48 = _Cell(value_47)
        value_49 = local_t2p_l651_34cfb1359f_1
        value_50 = _Cell(value_49)
        value_51 = local_t2p_l658_63d3135f75_8
        value_52 = _Cell(value_51)
        def value_53(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_1743____30f0d2e10a(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_54 = capture0._value if not capture0._state else capture0.get()
                value_55 = _storage._copy_e18b50ad06c684(value_54, True)
                value_56 = _Cell(value_55)
                value_57 = capture1._value if not capture1._state else capture1.get()
                value_58 = _storage._copy_e18b50ad06c684(value_57, True)
                value_59 = _Cell(value_58)
                value_60 = capture2._value if not capture2._state else capture2.get()
                value_61 = _storage._copy_e18b50ad06c684(value_60, True)
                value_62 = _Cell(value_61)
                return value_53(value_56, value_59, value_62)
            return _Function(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_1743____30f0d2e10a, invoke, clone, state._function_code(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_1743____30f0d2e10a), (state, capture0, capture1, capture2,))
        value_63 = value_53(value_48, value_50, value_52)
        value_64 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>fn.apply(this,args)", False, True, value_63, True)
        value_65 = _Cell(value_64)
        value_66 = local_t2p_l652_5894f26a25_2
        value_67 = _Cell(value_66)
        value_68 = _Vector([value_65, value_67], 2)
        local_t2p_l666_e16dd55cc3_68 = _Cell(value_68)
        value_70 = local_t2p_l666_e16dd55cc3_68
        value_71 = value_70
        value_72 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_44, value_45, value_46, value_71, True)
        value_73 = value_72
        local_t2p_l667_78a377b956_73 = value_73
        value_75 = local_t2p_l653_07b27e793e_3
        value_76 = local_t2p_l667_78a377b956_73
        value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_75, value_76, True)
        value_78 = local_t2p_l667_78a377b956_73
        value_79 = value_78
        value_80 = value_79
        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_81
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_1654____80bb844bbc = False
def fn_chunk_react_virtual_mjs_t2p_call_1654____80bb844bbc(state, local_t2p_l668_105b601752_0, local_t2p_l669_b5eb9cb06d_1, local_t2p_l670_82db0306ec_2, local_t2p_l671_de96e09137_3, local_t2p_l672_cebd02ed0f_4, local_t2p_l673_c96414d41c_5, local_t2p_l674_d1ce2788bf_6, local_t2p_l675_4094721b58_7, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_1654____80bb844bbc"
    if not _by_value:
        local_t2p_l668_105b601752_0 = local_t2p_l668_105b601752_0._value if not local_t2p_l668_105b601752_0._state else local_t2p_l668_105b601752_0.get()
        local_t2p_l669_b5eb9cb06d_1 = local_t2p_l669_b5eb9cb06d_1._value if not local_t2p_l669_b5eb9cb06d_1._state else local_t2p_l669_b5eb9cb06d_1.get()
        local_t2p_l670_82db0306ec_2 = local_t2p_l670_82db0306ec_2._value if not local_t2p_l670_82db0306ec_2._state else local_t2p_l670_82db0306ec_2.get()
        local_t2p_l671_de96e09137_3 = local_t2p_l671_de96e09137_3._value if not local_t2p_l671_de96e09137_3._state else local_t2p_l671_de96e09137_3.get()
        local_t2p_l672_cebd02ed0f_4 = local_t2p_l672_cebd02ed0f_4._value if not local_t2p_l672_cebd02ed0f_4._state else local_t2p_l672_cebd02ed0f_4.get()
        local_t2p_l673_c96414d41c_5 = local_t2p_l673_c96414d41c_5._value if not local_t2p_l673_c96414d41c_5._state else local_t2p_l673_c96414d41c_5.get()
        local_t2p_l674_d1ce2788bf_6 = local_t2p_l674_d1ce2788bf_6._value if not local_t2p_l674_d1ce2788bf_6._state else local_t2p_l674_d1ce2788bf_6.get()
        local_t2p_l675_4094721b58_7 = local_t2p_l675_4094721b58_7._value if not local_t2p_l675_4094721b58_7._state else local_t2p_l675_4094721b58_7.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_1654____80bb844bbc, unit_51fda80c043a
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_1654____80bb844bbc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_virtual_mjs_t2p_call_1654____80bb844bbc = True
    try:
        value_9 = local_t2p_l668_105b601752_0
        value_10 = local_t2p_l669_b5eb9cb06d_1
        value_11 = local_t2p_l670_82db0306ec_2
        value_12 = local_t2p_l671_de96e09137_3
        value_13 = local_t2p_l675_4094721b58_7
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l672_cebd02ed0f_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l673_c96414d41c_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l674_d1ce2788bf_6
        value_20 = local_t2p_l675_4094721b58_7
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArgsFrom_102281____0784c8bac6(state, value_20, 0.0, True)
        value_22 = fn_chunk_react_virtual_mjs_t2p_fn_1654____6cea7b3faa(state, value_9, value_10, value_11, value_12, value_14, value_16, value_18, value_19, value_21, True)
        return value_22
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_1780____e80d216aa1 = False
def fn_chunk_react_virtual_mjs_t2p_fn_1780____e80d216aa1(state, local_t2p_l676_0cbaeab165_0, local_t2p_l677_94601467aa_1, local_t2p_l678_6c87c6a3ff_2, local_t2p_l679_59386d15de_3, local_t2p_l680_60d4bff0cf_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_1780____e80d216aa1"
    if not _by_value:
        local_t2p_l676_0cbaeab165_0 = local_t2p_l676_0cbaeab165_0._value if not local_t2p_l676_0cbaeab165_0._state else local_t2p_l676_0cbaeab165_0.get()
        local_t2p_l677_94601467aa_1 = local_t2p_l677_94601467aa_1._value if not local_t2p_l677_94601467aa_1._state else local_t2p_l677_94601467aa_1.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_1780____e80d216aa1, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_1780____e80d216aa1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_1780____e80d216aa1 = True
    try:
        value_6 = local_t2p_l676_0cbaeab165_0
        local_t2p_l681_68a5fc9c41_6 = value_6
        value_8 = local_t2p_l681_68a5fc9c41_6
        value_9 = "clearTimeout"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l682_ba80ab6d2f_11 = value_11
        value_13 = local_t2p_l681_68a5fc9c41_6
        value_14 = local_t2p_l682_ba80ab6d2f_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l683_80b808841d_15 = value_15
        value_17 = local_t2p_l683_80b808841d_15
        value_18 = local_t2p_l681_68a5fc9c41_6
        value_19 = local_t2p_l682_ba80ab6d2f_11
        value_20 = local_t2p_l677_94601467aa_1
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20, True)
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l684_6b13b4dad6_23 = _Cell(value_23)
        value_25 = local_t2p_l684_6b13b4dad6_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_26, True)
        value_28 = value_27
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_29
        return None
    except _Return as returned:
        return returned.value

def fn_chunk_react_virtual_mjs_t2p_call_1780____cf9297286a(state, local_t2p_l685_bed57af6b0_0, local_t2p_l686_92366ffb5a_1, local_t2p_l687_bc56bf406b_2, local_t2p_l688_493fa9e565_3, local_t2p_l689_b1b645e8d3_4, local_t2p_l690_e5fb00f723_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_1780____cf9297286a"
    if not _by_value:
        local_t2p_l685_bed57af6b0_0 = local_t2p_l685_bed57af6b0_0._value if not local_t2p_l685_bed57af6b0_0._state else local_t2p_l685_bed57af6b0_0.get()
        local_t2p_l686_92366ffb5a_1 = local_t2p_l686_92366ffb5a_1._value if not local_t2p_l686_92366ffb5a_1._state else local_t2p_l686_92366ffb5a_1.get()
        local_t2p_l687_bc56bf406b_2 = local_t2p_l687_bc56bf406b_2._value if not local_t2p_l687_bc56bf406b_2._state else local_t2p_l687_bc56bf406b_2.get()
        local_t2p_l688_493fa9e565_3 = local_t2p_l688_493fa9e565_3._value if not local_t2p_l688_493fa9e565_3._state else local_t2p_l688_493fa9e565_3.get()
        local_t2p_l690_e5fb00f723_5 = local_t2p_l690_e5fb00f723_5._value if not local_t2p_l690_e5fb00f723_5._state else local_t2p_l690_e5fb00f723_5.get()
    try:
        value_7 = local_t2p_l685_bed57af6b0_0
        value_8 = local_t2p_l686_92366ffb5a_1
        value_9 = local_t2p_l690_e5fb00f723_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l687_bc56bf406b_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l688_493fa9e565_3
        value_14 = _Cell(value_13)
        value_15 = fn_chunk_react_virtual_mjs_t2p_fn_1780____e80d216aa1(state, value_7, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_2184____74327b5010 = False
def fn_chunk_react_virtual_mjs_t2p_call_2184____74327b5010(state, local_t2p_l730_a369769739_0, local_t2p_l731_e461b371ea_1, local_t2p_l732_e28acc78b3_2, local_t2p_l733_6213e045f8_3, local_t2p_l734_5594816b35_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_2184____74327b5010"
    if not _by_value:
        local_t2p_l730_a369769739_0 = local_t2p_l730_a369769739_0._value if not local_t2p_l730_a369769739_0._state else local_t2p_l730_a369769739_0.get()
        local_t2p_l731_e461b371ea_1 = local_t2p_l731_e461b371ea_1._value if not local_t2p_l731_e461b371ea_1._state else local_t2p_l731_e461b371ea_1.get()
        local_t2p_l732_e28acc78b3_2 = local_t2p_l732_e28acc78b3_2._value if not local_t2p_l732_e28acc78b3_2._state else local_t2p_l732_e28acc78b3_2.get()
        local_t2p_l734_5594816b35_4 = local_t2p_l734_5594816b35_4._value if not local_t2p_l734_5594816b35_4._state else local_t2p_l734_5594816b35_4.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_2184____74327b5010, unit_e4a160effbf3
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_2184____74327b5010:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_a as unit_e4a160effbf3
        _linked_fn_chunk_react_virtual_mjs_t2p_call_2184____74327b5010 = True
    try:
        value_6 = local_t2p_l730_a369769739_0
        value_7 = local_t2p_l734_5594816b35_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l731_e461b371ea_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l732_e28acc78b3_2
        value_12 = _Cell(value_11)
        value_13 = unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_fn_2184____a9154b4d83(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_method_28660_491a441ac7 = False
def fn_chunk_react_virtual_mjs_t2p_method_28660_491a441ac7(state, local_t2p_l1254_322aa9bc6c_0, local_t2p_l1255_7c2e749da2_1, local_t2p_l1256_db7b8302ba_2, local_t2p_l1257_e4bec27cc2_3, local_t2p_l1258_ee2b8dadb8_4, local_t2p_l1259_a8d27df13c_5, local_t2p_l1260_54ede439a7_6, local_t2p_l1261_b8de300dd3_7, local_t2p_l1262_54f2257155_8, local_t2p_l1263_ded13b6c2a_9, local_t2p_l1264_205ab2dc4c_10, local_t2p_l1265_ed8f8ec145_11, local_t2p_l1266_4b898b4f34_12, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_method_28660_491a441ac7"
    if not _by_value:
        local_t2p_l1254_322aa9bc6c_0 = local_t2p_l1254_322aa9bc6c_0._value if not local_t2p_l1254_322aa9bc6c_0._state else local_t2p_l1254_322aa9bc6c_0.get()
        local_t2p_l1266_4b898b4f34_12 = local_t2p_l1266_4b898b4f34_12._value if not local_t2p_l1266_4b898b4f34_12._state else local_t2p_l1266_4b898b4f34_12.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_method_28660_491a441ac7, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f5afe0c4ff8d
    if not _linked_fn_chunk_react_virtual_mjs_t2p_method_28660_491a441ac7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_5 as unit_f5afe0c4ff8d
        _linked_fn_chunk_react_virtual_mjs_t2p_method_28660_491a441ac7 = True
    try:
        value_14 = local_t2p_l1266_4b898b4f34_12
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "targetWindow", True)
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15, True)
        value_17 = not (value_16)
        value_18 = value_17
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_19, True)
        if value_20:
            value_21 = local_t2p_l1266_4b898b4f34_12
            local_t2p_l1267_d33e6ac9cb_21 = value_21
            value_23 = "scrollState"
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
            local_t2p_l1268_099379b84d_24 = value_24
            value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            local_t2p_l1269_3d3f5a42c0_26 = value_26
            value_28 = local_t2p_l1267_d33e6ac9cb_21
            value_29 = local_t2p_l1268_099379b84d_24
            value_30 = local_t2p_l1269_3d3f5a42c0_26
            value_31 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_28, value_29, value_30, True, True)
            value_32 = local_t2p_l1269_3d3f5a42c0_26
            value_33 = value_32
            value_34 = value_33
            value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_35
        else:
            pass
        value_36 = local_t2p_l1266_4b898b4f34_12
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "rafId", True)
        value_38 = _Cell(value_37)
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_40 = _Cell(value_39)
        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_38, value_40)
        value_42 = not (value_41)
        value_43 = value_42
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_43,))
        value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_44, True)
        if value_45:
            value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_46
        else:
            pass
        value_47 = local_t2p_l1266_4b898b4f34_12
        local_t2p_l1270_8ea8a6f395_47 = value_47
        value_49 = "rafId"
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
        local_t2p_l1271_b9456dd8da_50 = value_50
        value_52 = local_t2p_l1266_4b898b4f34_12
        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_52, "targetWindow", True)
        local_t2p_l1272_9f2f24446b_53 = value_53
        value_55 = local_t2p_l1272_9f2f24446b_53
        value_56 = "requestAnimationFrame"
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
        value_58 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_55, value_57, True)
        local_t2p_l1273_f9a4ae6046_58 = value_58
        value_60 = local_t2p_l1272_9f2f24446b_53
        value_61 = local_t2p_l1273_f9a4ae6046_58
        value_62 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_60, value_61, True)
        local_t2p_l1274_8901729a71_62 = value_62
        value_64 = local_t2p_l1274_8901729a71_62
        value_65 = local_t2p_l1272_9f2f24446b_53
        value_66 = local_t2p_l1273_f9a4ae6046_58
        value_67 = local_t2p_l1254_322aa9bc6c_0
        value_68 = _Cell(value_67)
        value_69 = local_t2p_l1266_4b898b4f34_12
        value_70 = _Cell(value_69)
        def value_71(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_28816___b057674a0e(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_72 = capture0._value if not capture0._state else capture0.get()
                value_73 = _Cell(value_72)
                value_74 = capture1._value if not capture1._state else capture1.get()
                value_75 = _storage._copy_e18b50ad06c684(value_74, True)
                value_76 = _Cell(value_75)
                return value_71(value_73, value_76)
            return _Function(unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_28816___b057674a0e, invoke, clone, state._function_code(unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_28816___b057674a0e), (state, capture0, capture1,))
        value_77 = value_71(value_68, value_70)
        value_78 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{this.rafId=null;this.reconcileScroll()}", False, True, value_77, True)
        value_79 = _Cell(value_78)
        value_80 = _Vector([value_79], 1)
        local_t2p_l1275_9115866005_80 = _Cell(value_80)
        value_82 = local_t2p_l1275_9115866005_80
        value_83 = value_82
        value_84 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_64, value_65, value_66, value_83, True)
        value_85 = value_84
        local_t2p_l1276_43936b19d9_85 = value_85
        value_87 = local_t2p_l1270_8ea8a6f395_47
        value_88 = local_t2p_l1271_b9456dd8da_50
        value_89 = local_t2p_l1276_43936b19d9_85
        value_90 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_87, value_88, value_89, True, True)
        value_91 = local_t2p_l1276_43936b19d9_85
        value_92 = value_91
        value_93 = value_92
        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_94
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_method_28862_49555d78d2 = False
def fn_chunk_react_virtual_mjs_t2p_method_28862_49555d78d2(state, local_t2p_l1291_6c83bfb5c3_0, local_t2p_l1292_b7f473c893_1, local_t2p_l1293_d1227a5353_2, local_t2p_l1294_54ab7f0ac5_3, local_t2p_l1295_bfe53dcffb_4, local_t2p_l1296_9c730cf0af_5, local_t2p_l1297_92a6578337_6, local_t2p_l1298_908198bfe8_7, local_t2p_l1299_edf5fcfe9a_8, local_t2p_l1300_e1827f414e_9, local_t2p_l1301_92099740ff_10, local_t2p_l1302_fa0bc6be84_11, local_t2p_l1303_885e366366_12, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_method_28862_49555d78d2"
    if not _by_value:
        local_t2p_l1295_bfe53dcffb_4 = local_t2p_l1295_bfe53dcffb_4._value if not local_t2p_l1295_bfe53dcffb_4._state else local_t2p_l1295_bfe53dcffb_4.get()
        local_t2p_l1303_885e366366_12 = local_t2p_l1303_885e366366_12._value if not local_t2p_l1303_885e366366_12._state else local_t2p_l1303_885e366366_12.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_method_28862_49555d78d2, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_method_28862_49555d78d2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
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
        _linked_fn_chunk_react_virtual_mjs_t2p_method_28862_49555d78d2 = True
    try:
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "offsetInfo", False, True)
        local_t2p_l1304_72c49bd72d_14 = value_14
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "targetOffset", False, True)
        local_t2p_l1305_e2e8581b30_16 = value_16
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "STABLE_FRAMES", False, True)
        local_t2p_l1306_3a991e7162_18 = value_18
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "targetChanged", False, True)
        local_t2p_l1307_19d812566a_20 = value_20
        value_22 = local_t2p_l1303_885e366366_12
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "scrollState", True)
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_23, True)
        value_25 = not (value_24)
        value_26 = value_25
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_26,))
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_27, True)
        if value_28:
            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_29
        else:
            pass
        value_30 = local_t2p_l1303_885e366366_12
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, "scrollElement", True)
        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_31, True)
        value_33 = not (value_32)
        value_34 = value_33
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_34,))
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_35, True)
        if value_36:
            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_37
        else:
            pass
        value_38 = local_t2p_l1303_885e366366_12
        local_t2p_l1308_189a6aafe6_38 = value_38
        value_40 = local_t2p_l1308_189a6aafe6_38
        value_41 = "now"
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
        value_43 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_40, value_42, True)
        local_t2p_l1309_270e541cf8_43 = value_43
        value_45 = local_t2p_l1308_189a6aafe6_38
        value_46 = local_t2p_l1309_270e541cf8_43
        value_47 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_45, value_46, True)
        local_t2p_l1310_3613d8cd44_47 = value_47
        value_49 = local_t2p_l1310_3613d8cd44_47
        value_50 = local_t2p_l1308_189a6aafe6_38
        value_51 = local_t2p_l1309_270e541cf8_43
        value_52 = _Vector([], 0)
        local_t2p_l1311_97e8d11cca_52 = _Cell(value_52)
        value_54 = local_t2p_l1311_97e8d11cca_52
        value_55 = value_54
        value_56 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_49, value_50, value_51, value_55, True)
        value_57 = value_56
        value_58 = local_t2p_l1303_885e366366_12
        value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_58, "scrollState", True)
        value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_59, "startedAt", True)
        value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_57, value_60, True)
        value_62 = 5000.0
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_62,))
        value_64 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_61, value_63, "Gt", True)
        value_65 = value_64
        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_65,))
        value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_66, True)
        if value_67:
            value_68 = local_t2p_l1303_885e366366_12
            local_t2p_l1312_27ee713011_68 = value_68
            value_70 = "scrollState"
            value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_70,))
            local_t2p_l1313_2e9ecc8816_71 = value_71
            value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            local_t2p_l1314_037bf3f312_73 = value_73
            value_75 = local_t2p_l1312_27ee713011_68
            value_76 = local_t2p_l1313_2e9ecc8816_71
            value_77 = local_t2p_l1314_037bf3f312_73
            value_78 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_75, value_76, value_77, True, True)
            value_79 = local_t2p_l1314_037bf3f312_73
            value_80 = value_79
            value_81 = value_80
            value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_82
        else:
            pass
        value_83 = local_t2p_l1304_72c49bd72d_14
        value_84 = local_t2p_l1303_885e366366_12
        value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_84, "scrollState", True)
        value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_85, "index", True)
        value_87 = _Cell(value_86)
        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_89 = _Cell(value_88)
        value_90 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_87, value_89)
        value_91 = not (value_90)
        value_92 = value_91
        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_92,))
        value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_93, True)
        if value_94:
            value_96 = local_t2p_l1303_885e366366_12
            local_t2p_l1315_6d85839cc5_96 = value_96
            value_98 = local_t2p_l1315_6d85839cc5_96
            value_99 = "getOffsetForIndex"
            value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_99,))
            value_101 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_98, value_100, True)
            local_t2p_l1316_94b83c0777_101 = value_101
            value_103 = local_t2p_l1315_6d85839cc5_96
            value_104 = local_t2p_l1316_94b83c0777_101
            value_105 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_103, value_104, True)
            local_t2p_l1317_65ba9e4b78_105 = value_105
            value_107 = local_t2p_l1317_65ba9e4b78_105
            value_108 = local_t2p_l1315_6d85839cc5_96
            value_109 = local_t2p_l1316_94b83c0777_101
            value_110 = local_t2p_l1303_885e366366_12
            value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_110, "scrollState", True)
            value_112 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_111, "index", True)
            value_113 = _Cell(value_112)
            value_114 = local_t2p_l1303_885e366366_12
            value_115 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_114, "scrollState", True)
            value_116 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_115, "align", True)
            value_117 = _Cell(value_116)
            value_118 = _Vector([value_113, value_117], 2)
            local_t2p_l1318_7602cd944c_118 = _Cell(value_118)
            value_120 = local_t2p_l1318_7602cd944c_118
            value_121 = value_120
            value_122 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_107, value_108, value_109, value_121, True)
            value_123 = value_122
            value_95 = value_123
        else:
            value_124 = 0.0
            value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_124,))
            value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_127 = value_126
            value_95 = value_127
        value_128 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_83, value_95, True)
        value_129 = local_t2p_l1305_e2e8581b30_16
        value_130 = local_t2p_l1304_72c49bd72d_14
        value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_130, True)
        value_132 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_131, True)
        if value_132:
            value_134 = local_t2p_l1304_72c49bd72d_14
            value_135 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_134, True)
            value_136 = 0.0
            value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_136,))
            value_138 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_135, value_137, True)
            value_133 = value_138
        else:
            value_139 = local_t2p_l1303_885e366366_12
            value_140 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_139, "scrollState", True)
            value_141 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_140, "lastTargetOffset", True)
            value_133 = value_141
        value_142 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_129, value_133, True)
        value_143 = local_t2p_l1306_3a991e7162_18
        value_144 = 1.0
        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_144,))
        value_146 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_143, value_145, True)
        value_147 = local_t2p_l1307_19d812566a_20
        value_148 = local_t2p_l1305_e2e8581b30_16
        value_149 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_148, True)
        value_150 = local_t2p_l1303_885e366366_12
        value_151 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_150, "scrollState", True)
        value_152 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_151, "lastTargetOffset", True)
        value_153 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_149, value_152, True)
        value_154 = not (value_153)
        value_155 = value_154
        value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_155,))
        value_157 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_147, value_156, True)
        value_158 = local_t2p_l1307_19d812566a_20
        value_159 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_158, True)
        value_160 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_159, True)
        value_161 = not (value_160)
        value_162 = value_161
        value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_162,))
        local_t2p_l1319_8e6c12d567_163 = value_163
        value_165 = local_t2p_l1319_8e6c12d567_163
        value_166 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_165, True)
        if value_166:
            value_168 = local_t2p_l1295_bfe53dcffb_4
            value_169 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_168, True)
            value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_171 = local_t2p_l1305_e2e8581b30_16
            value_172 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_171, True)
            value_173 = _Cell(value_172)
            value_174 = local_t2p_l1303_885e366366_12
            local_t2p_l1320_0e63055124_174 = value_174
            value_176 = local_t2p_l1320_0e63055124_174
            value_177 = "getScrollOffset"
            value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_177,))
            value_179 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_176, value_178, True)
            local_t2p_l1321_25514f801d_179 = value_179
            value_181 = local_t2p_l1320_0e63055124_174
            value_182 = local_t2p_l1321_25514f801d_179
            value_183 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_181, value_182, True)
            local_t2p_l1322_756a391089_183 = value_183
            value_185 = local_t2p_l1322_756a391089_183
            value_186 = local_t2p_l1320_0e63055124_174
            value_187 = local_t2p_l1321_25514f801d_179
            value_188 = _Vector([], 0)
            local_t2p_l1323_d093f98300_188 = _Cell(value_188)
            value_190 = local_t2p_l1323_d093f98300_188
            value_191 = value_190
            value_192 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_185, value_186, value_187, value_191, True)
            value_193 = value_192
            value_194 = _Cell(value_193)
            value_195 = _Vector([value_173, value_194], 2)
            local_t2p_l1324_4e4b2a8f03_195 = _Cell(value_195)
            value_197 = local_t2p_l1324_4e4b2a8f03_195
            value_198 = value_197
            value_199 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_169, value_170, value_198, "approxEqual", True, True)
            value_167 = value_199
        else:
            value_200 = local_t2p_l1319_8e6c12d567_163
            value_167 = value_200
        value_201 = value_167
        value_202 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_201, True)
        if value_202:
            value_203 = local_t2p_l1303_885e366366_12
            value_204 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_203, "scrollState", True)
            local_t2p_l1325_1b71715160_204 = value_204
            value_206 = "stableFrames"
            value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_206,))
            local_t2p_l1326_d8536add1b_207 = value_207
            value_209 = local_t2p_l1325_1b71715160_204
            value_210 = local_t2p_l1326_d8536add1b_207
            value_211 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_209, value_210, True)
            value_212 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_211, True)
            local_t2p_l1327_535037eea0_212 = value_212
            value_214 = local_t2p_l1327_535037eea0_212
            value_215 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_214, 1.0, True)
            local_t2p_l1328_df27689e03_215 = value_215
            value_217 = local_t2p_l1325_1b71715160_204
            value_218 = local_t2p_l1326_d8536add1b_207
            value_219 = local_t2p_l1328_df27689e03_215
            value_220 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_217, value_218, value_219, True, True)
            value_221 = local_t2p_l1327_535037eea0_212
            value_222 = value_221
            value_223 = local_t2p_l1303_885e366366_12
            value_224 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_223, "scrollState", True)
            value_225 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_224, "stableFrames", True)
            value_226 = local_t2p_l1306_3a991e7162_18
            value_227 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_226, True)
            value_228 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_225, value_227, "Ge", True)
            value_229 = value_228
            value_230 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_229,))
            value_231 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_230, True)
            if value_231:
                value_232 = local_t2p_l1303_885e366366_12
                local_t2p_l1329_27b9b079a7_232 = value_232
                value_234 = local_t2p_l1329_27b9b079a7_232
                value_235 = "getScrollOffset"
                value_236 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_235,))
                value_237 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_234, value_236, True)
                local_t2p_l1330_c9453930cf_237 = value_237
                value_239 = local_t2p_l1329_27b9b079a7_232
                value_240 = local_t2p_l1330_c9453930cf_237
                value_241 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_239, value_240, True)
                local_t2p_l1331_4485f46601_241 = value_241
                value_243 = local_t2p_l1331_4485f46601_241
                value_244 = local_t2p_l1329_27b9b079a7_232
                value_245 = local_t2p_l1330_c9453930cf_237
                value_246 = _Vector([], 0)
                local_t2p_l1332_d3a753b02b_246 = _Cell(value_246)
                value_248 = local_t2p_l1332_d3a753b02b_246
                value_249 = value_248
                value_250 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_243, value_244, value_245, value_249, True)
                value_251 = value_250
                value_252 = local_t2p_l1305_e2e8581b30_16
                value_253 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_252, True)
                value_254 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_251, value_253, True)
                value_255 = not (value_254)
                value_256 = value_255
                value_257 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_256,))
                value_258 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_257, True)
                if value_258:
                    value_259 = local_t2p_l1303_885e366366_12
                    local_t2p_l1333_9295fcca58_259 = value_259
                    value_261 = local_t2p_l1333_9295fcca58_259
                    value_262 = "_scrollToOffset"
                    value_263 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_262,))
                    value_264 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_261, value_263, True)
                    local_t2p_l1334_c303ee934b_264 = value_264
                    value_266 = local_t2p_l1333_9295fcca58_259
                    value_267 = local_t2p_l1334_c303ee934b_264
                    value_268 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_266, value_267, True)
                    local_t2p_l1335_3202cb875a_268 = value_268
                    value_270 = local_t2p_l1335_3202cb875a_268
                    value_271 = local_t2p_l1333_9295fcca58_259
                    value_272 = local_t2p_l1334_c303ee934b_264
                    value_273 = local_t2p_l1305_e2e8581b30_16
                    value_274 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_273, True)
                    value_275 = _Cell(value_274)
                    value_276 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                    local_t2p_l1336_2c2947d66e_276 = value_276
                    value_278 = local_t2p_l1336_2c2947d66e_276
                    value_279 = 0.0
                    value_280 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_279,))
                    value_281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_282 = value_281
                    value_283 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_278, "adjustments", value_282, True)
                    value_284 = local_t2p_l1336_2c2947d66e_276
                    value_285 = "auto"
                    value_286 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_285,))
                    value_287 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_284, "behavior", value_286, True)
                    value_288 = local_t2p_l1336_2c2947d66e_276
                    value_289 = value_288
                    value_290 = _Cell(value_289)
                    value_291 = _Vector([value_275, value_290], 2)
                    local_t2p_l1337_2c99b6794c_291 = _Cell(value_291)
                    value_293 = local_t2p_l1337_2c99b6794c_291
                    value_294 = value_293
                    value_295 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_270, value_271, value_272, value_294, True)
                    value_296 = value_295
                else:
                    pass
                value_297 = local_t2p_l1303_885e366366_12
                local_t2p_l1338_7ba322e636_297 = value_297
                value_299 = "scrollState"
                value_300 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_299,))
                local_t2p_l1339_d829d05837_300 = value_300
                value_302 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                local_t2p_l1340_856eb1152f_302 = value_302
                value_304 = local_t2p_l1338_7ba322e636_297
                value_305 = local_t2p_l1339_d829d05837_300
                value_306 = local_t2p_l1340_856eb1152f_302
                value_307 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_304, value_305, value_306, True, True)
                value_308 = local_t2p_l1340_856eb1152f_302
                value_309 = value_308
                value_310 = value_309
                value_311 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                return value_311
            else:
                pass
        else:
            value_312 = local_t2p_l1303_885e366366_12
            value_313 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_312, "scrollState", True)
            local_t2p_l1341_bd7abc058d_313 = value_313
            value_315 = "stableFrames"
            value_316 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_315,))
            local_t2p_l1342_ce08cb95c6_316 = value_316
            value_318 = 0.0
            value_319 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_318,))
            local_t2p_l1343_5f626a2bcc_319 = value_319
            value_321 = local_t2p_l1341_bd7abc058d_313
            value_322 = local_t2p_l1342_ce08cb95c6_316
            value_323 = local_t2p_l1343_5f626a2bcc_319
            value_324 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_321, value_322, value_323, True, True)
            value_325 = local_t2p_l1343_5f626a2bcc_319
            value_326 = value_325
            value_327 = value_326
            value_328 = local_t2p_l1307_19d812566a_20
            value_329 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_328, True)
            value_330 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_329, True)
            if value_330:
                value_331 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "viewport", False, True)
                local_t2p_l1344_a1f778db97_331 = value_331
                value_333 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "distance", False, True)
                local_t2p_l1345_5857ac74f1_333 = value_333
                value_335 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "keepSmooth", False, True)
                local_t2p_l1346_ad29a86e6d_335 = value_335
                value_337 = local_t2p_l1344_a1f778db97_331
                value_338 = local_t2p_l1303_885e366366_12
                local_t2p_l1347_9a48aa4f2f_338 = value_338
                value_340 = local_t2p_l1347_9a48aa4f2f_338
                value_341 = "getSize"
                value_342 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_341,))
                value_343 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_340, value_342, True)
                local_t2p_l1348_742556e8e3_343 = value_343
                value_345 = local_t2p_l1347_9a48aa4f2f_338
                value_346 = local_t2p_l1348_742556e8e3_343
                value_347 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_345, value_346, True)
                local_t2p_l1349_ff749b0420_347 = value_347
                value_349 = local_t2p_l1349_ff749b0420_347
                value_350 = local_t2p_l1347_9a48aa4f2f_338
                value_351 = local_t2p_l1348_742556e8e3_343
                value_352 = _Vector([], 0)
                local_t2p_l1350_ddfdc68450_352 = _Cell(value_352)
                value_354 = local_t2p_l1350_ddfdc68450_352
                value_355 = value_354
                value_356 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_349, value_350, value_351, value_355, True)
                value_357 = value_356
                local_t2p_l1351_23c3010850_357 = value_357
                value_359 = local_t2p_l1351_23c3010850_357
                value_360 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_359, True)
                if value_360:
                    value_362 = local_t2p_l1351_23c3010850_357
                    value_361 = value_362
                else:
                    value_363 = 600.0
                    value_364 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_363,))
                    value_361 = value_364
                value_365 = value_361
                value_366 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_337, value_365, True)
                value_367 = local_t2p_l1345_5857ac74f1_333
                value_368 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Math", True, True)
                local_t2p_l1352_e7558644dc_368 = value_368
                value_370 = local_t2p_l1352_e7558644dc_368
                value_371 = "abs"
                value_372 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_371,))
                value_373 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_370, value_372, True)
                local_t2p_l1353_bd557e7b70_373 = value_373
                value_375 = local_t2p_l1352_e7558644dc_368
                value_376 = local_t2p_l1353_bd557e7b70_373
                value_377 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_375, value_376, True)
                local_t2p_l1354_a2d2b0bb8e_377 = value_377
                value_379 = local_t2p_l1354_a2d2b0bb8e_377
                value_380 = local_t2p_l1352_e7558644dc_368
                value_381 = local_t2p_l1353_bd557e7b70_373
                value_382 = local_t2p_l1305_e2e8581b30_16
                value_383 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_382, True)
                value_384 = local_t2p_l1303_885e366366_12
                local_t2p_l1355_cc238665f7_384 = value_384
                value_386 = local_t2p_l1355_cc238665f7_384
                value_387 = "getScrollOffset"
                value_388 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_387,))
                value_389 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_386, value_388, True)
                local_t2p_l1356_f950d85c5f_389 = value_389
                value_391 = local_t2p_l1355_cc238665f7_384
                value_392 = local_t2p_l1356_f950d85c5f_389
                value_393 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_391, value_392, True)
                local_t2p_l1357_64ca0be185_393 = value_393
                value_395 = local_t2p_l1357_64ca0be185_393
                value_396 = local_t2p_l1355_cc238665f7_384
                value_397 = local_t2p_l1356_f950d85c5f_389
                value_398 = _Vector([], 0)
                local_t2p_l1358_38189c236d_398 = _Cell(value_398)
                value_400 = local_t2p_l1358_38189c236d_398
                value_401 = value_400
                value_402 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_395, value_396, value_397, value_401, True)
                value_403 = value_402
                value_404 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_383, value_403, True)
                value_405 = _Cell(value_404)
                value_406 = _Vector([value_405], 1)
                local_t2p_l1359_dba9e304f4_406 = _Cell(value_406)
                value_408 = local_t2p_l1359_dba9e304f4_406
                value_409 = value_408
                value_410 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_379, value_380, value_381, value_409, True)
                value_411 = value_410
                value_412 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_367, value_411, True)
                value_413 = local_t2p_l1346_ad29a86e6d_335
                value_414 = local_t2p_l1303_885e366366_12
                value_415 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_414, "scrollState", True)
                value_416 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_415, "behavior", True)
                value_417 = "smooth"
                value_418 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_417,))
                value_419 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_416, value_418, True)
                value_420 = value_419
                value_421 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_420,))
                local_t2p_l1360_d60e91241d_421 = value_421
                value_423 = local_t2p_l1360_d60e91241d_421
                value_424 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_423, True)
                if value_424:
                    value_426 = local_t2p_l1345_5857ac74f1_333
                    value_427 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_426, True)
                    value_428 = local_t2p_l1344_a1f778db97_331
                    value_429 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_428, True)
                    value_430 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_427, value_429, "Gt", True)
                    value_431 = value_430
                    value_432 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_431,))
                    value_425 = value_432
                else:
                    value_433 = local_t2p_l1360_d60e91241d_421
                    value_425 = value_433
                value_434 = value_425
                value_435 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_413, value_434, True)
                value_436 = local_t2p_l1303_885e366366_12
                value_437 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_436, "scrollState", True)
                local_t2p_l1361_81e2d0bbaa_437 = value_437
                value_439 = "lastTargetOffset"
                value_440 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_439,))
                local_t2p_l1362_19ec6714a5_440 = value_440
                value_442 = local_t2p_l1305_e2e8581b30_16
                value_443 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_442, True)
                local_t2p_l1363_a1cdd80621_443 = value_443
                value_445 = local_t2p_l1361_81e2d0bbaa_437
                value_446 = local_t2p_l1362_19ec6714a5_440
                value_447 = local_t2p_l1363_a1cdd80621_443
                value_448 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_445, value_446, value_447, True, True)
                value_449 = local_t2p_l1363_a1cdd80621_443
                value_450 = value_449
                value_451 = value_450
                value_452 = local_t2p_l1346_ad29a86e6d_335
                value_453 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_452, True)
                value_454 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_453, True)
                value_455 = not (value_454)
                value_456 = value_455
                value_457 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_456,))
                value_458 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_457, True)
                if value_458:
                    value_459 = local_t2p_l1303_885e366366_12
                    value_460 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_459, "scrollState", True)
                    local_t2p_l1364_02d590daf2_460 = value_460
                    value_462 = "behavior"
                    value_463 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_462,))
                    local_t2p_l1365_b7974e2deb_463 = value_463
                    value_465 = "auto"
                    value_466 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_465,))
                    local_t2p_l1366_2ccc6e7158_466 = value_466
                    value_468 = local_t2p_l1364_02d590daf2_460
                    value_469 = local_t2p_l1365_b7974e2deb_463
                    value_470 = local_t2p_l1366_2ccc6e7158_466
                    value_471 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_468, value_469, value_470, True, True)
                    value_472 = local_t2p_l1366_2ccc6e7158_466
                    value_473 = value_472
                    value_474 = value_473
                else:
                    pass
                value_475 = local_t2p_l1303_885e366366_12
                local_t2p_l1367_ce48224e42_475 = value_475
                value_477 = local_t2p_l1367_ce48224e42_475
                value_478 = "_scrollToOffset"
                value_479 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_478,))
                value_480 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_477, value_479, True)
                local_t2p_l1368_9f37d3b063_480 = value_480
                value_482 = local_t2p_l1367_ce48224e42_475
                value_483 = local_t2p_l1368_9f37d3b063_480
                value_484 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_482, value_483, True)
                local_t2p_l1369_e6ab000651_484 = value_484
                value_486 = local_t2p_l1369_e6ab000651_484
                value_487 = local_t2p_l1367_ce48224e42_475
                value_488 = local_t2p_l1368_9f37d3b063_480
                value_489 = local_t2p_l1305_e2e8581b30_16
                value_490 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_489, True)
                value_491 = _Cell(value_490)
                value_492 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                local_t2p_l1370_e51ccdc48c_492 = value_492
                value_494 = local_t2p_l1370_e51ccdc48c_492
                value_495 = 0.0
                value_496 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_495,))
                value_497 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_498 = value_497
                value_499 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_494, "adjustments", value_498, True)
                value_500 = local_t2p_l1370_e51ccdc48c_492
                value_501 = local_t2p_l1346_ad29a86e6d_335
                value_502 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_501, True)
                value_503 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_502, True)
                if value_503:
                    value_505 = "smooth"
                    value_506 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_505,))
                    value_504 = value_506
                else:
                    value_507 = "auto"
                    value_508 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_507,))
                    value_504 = value_508
                value_509 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_500, "behavior", value_504, True)
                value_510 = local_t2p_l1370_e51ccdc48c_492
                value_511 = value_510
                value_512 = _Cell(value_511)
                value_513 = _Vector([value_491, value_512], 2)
                local_t2p_l1371_3aa010e72e_513 = _Cell(value_513)
                value_515 = local_t2p_l1371_3aa010e72e_513
                value_516 = value_515
                value_517 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_486, value_487, value_488, value_516, True)
                value_518 = value_517
            else:
                pass
        value_519 = local_t2p_l1303_885e366366_12
        local_t2p_l1372_b4130465be_519 = value_519
        value_521 = local_t2p_l1372_b4130465be_519
        value_522 = "scheduleScrollReconcile"
        value_523 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_522,))
        value_524 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_521, value_523, True)
        local_t2p_l1373_3dd7f02064_524 = value_524
        value_526 = local_t2p_l1372_b4130465be_519
        value_527 = local_t2p_l1373_3dd7f02064_524
        value_528 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_526, value_527, True)
        local_t2p_l1374_66dc219c2c_528 = value_528
        value_530 = local_t2p_l1374_66dc219c2c_528
        value_531 = local_t2p_l1372_b4130465be_519
        value_532 = local_t2p_l1373_3dd7f02064_524
        value_533 = _Vector([], 0)
        local_t2p_l1375_ec670c2adc_533 = _Cell(value_533)
        value_535 = local_t2p_l1375_ec670c2adc_533
        value_536 = value_535
        value_537 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_530, value_531, value_532, value_536, True)
        value_538 = value_537
        value_539 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_539
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_12992___e347d96c0c = False
def fn_chunk_react_virtual_mjs_t2p_call_12992___e347d96c0c(state, local_t2p_l2043_6d6c4dfcc7_0, local_t2p_l2044_452e0118f2_1, local_t2p_l2045_ad1b40c91f_2, local_t2p_l2046_ee3d8f2565_3, local_t2p_l2047_e24c85f04c_4, local_t2p_l2048_d7dbde51e2_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_12992___e347d96c0c"
    if not _by_value:
        local_t2p_l2043_6d6c4dfcc7_0 = local_t2p_l2043_6d6c4dfcc7_0._value if not local_t2p_l2043_6d6c4dfcc7_0._state else local_t2p_l2043_6d6c4dfcc7_0.get()
        local_t2p_l2044_452e0118f2_1 = local_t2p_l2044_452e0118f2_1._value if not local_t2p_l2044_452e0118f2_1._state else local_t2p_l2044_452e0118f2_1.get()
        local_t2p_l2045_ad1b40c91f_2 = local_t2p_l2045_ad1b40c91f_2._value if not local_t2p_l2045_ad1b40c91f_2._state else local_t2p_l2045_ad1b40c91f_2.get()
        local_t2p_l2046_ee3d8f2565_3 = local_t2p_l2046_ee3d8f2565_3._value if not local_t2p_l2046_ee3d8f2565_3._state else local_t2p_l2046_ee3d8f2565_3.get()
        local_t2p_l2048_d7dbde51e2_5 = local_t2p_l2048_d7dbde51e2_5._value if not local_t2p_l2048_d7dbde51e2_5._state else local_t2p_l2048_d7dbde51e2_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_12992___e347d96c0c, unit_408a44ecdc23
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_12992___e347d96c0c:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_4 as unit_408a44ecdc23
        _linked_fn_chunk_react_virtual_mjs_t2p_call_12992___e347d96c0c = True
    try:
        value_7 = local_t2p_l2043_6d6c4dfcc7_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2044_452e0118f2_1
        value_10 = local_t2p_l2048_d7dbde51e2_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l2045_ad1b40c91f_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l2046_ee3d8f2565_3
        value_15 = _Cell(value_14)
        value_16 = unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_fn_12992____b03c28d732(state, value_8, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_22999___e233dc7019 = False
def fn_chunk_react_virtual_mjs_t2p_call_22999___e233dc7019(state, local_t2p_l3040_8d4f556b85_0, local_t2p_l3041_22d1556d89_1, local_t2p_l3042_efd38612e3_2, local_t2p_l3043_9c24a53cc0_3, local_t2p_l3044_c0e9b8c411_4, local_t2p_l3045_dfdbda24a1_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_22999___e233dc7019"
    if not _by_value:
        local_t2p_l3040_8d4f556b85_0 = local_t2p_l3040_8d4f556b85_0._value if not local_t2p_l3040_8d4f556b85_0._state else local_t2p_l3040_8d4f556b85_0.get()
        local_t2p_l3041_22d1556d89_1 = local_t2p_l3041_22d1556d89_1._value if not local_t2p_l3041_22d1556d89_1._state else local_t2p_l3041_22d1556d89_1.get()
        local_t2p_l3042_efd38612e3_2 = local_t2p_l3042_efd38612e3_2._value if not local_t2p_l3042_efd38612e3_2._state else local_t2p_l3042_efd38612e3_2.get()
        local_t2p_l3043_9c24a53cc0_3 = local_t2p_l3043_9c24a53cc0_3._value if not local_t2p_l3043_9c24a53cc0_3._state else local_t2p_l3043_9c24a53cc0_3.get()
        local_t2p_l3045_dfdbda24a1_5 = local_t2p_l3045_dfdbda24a1_5._value if not local_t2p_l3045_dfdbda24a1_5._state else local_t2p_l3045_dfdbda24a1_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_22999___e233dc7019, unit_30ef3e2726d9
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_22999___e233dc7019:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_9 as unit_30ef3e2726d9
        _linked_fn_chunk_react_virtual_mjs_t2p_call_22999___e233dc7019 = True
    try:
        value_7 = local_t2p_l3040_8d4f556b85_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l3041_22d1556d89_1
        value_10 = local_t2p_l3045_dfdbda24a1_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l3042_efd38612e3_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l3043_9c24a53cc0_3
        value_15 = _Cell(value_14)
        value_16 = unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_fn_22999____b66c4599a9(state, value_8, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_23254___a360251024 = False
def fn_chunk_react_virtual_mjs_t2p_call_23254___a360251024(state, local_t2p_l3073_c6859974d5_0, local_t2p_l3074_088d5522ce_1, local_t2p_l3075_6087d86eba_2, local_t2p_l3076_2d7ffab9e3_3, local_t2p_l3077_38f4d7bd52_4, local_t2p_l3078_560962236a_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_23254___a360251024"
    if not _by_value:
        local_t2p_l3073_c6859974d5_0 = local_t2p_l3073_c6859974d5_0._value if not local_t2p_l3073_c6859974d5_0._state else local_t2p_l3073_c6859974d5_0.get()
        local_t2p_l3074_088d5522ce_1 = local_t2p_l3074_088d5522ce_1._value if not local_t2p_l3074_088d5522ce_1._state else local_t2p_l3074_088d5522ce_1.get()
        local_t2p_l3075_6087d86eba_2 = local_t2p_l3075_6087d86eba_2._value if not local_t2p_l3075_6087d86eba_2._state else local_t2p_l3075_6087d86eba_2.get()
        local_t2p_l3076_2d7ffab9e3_3 = local_t2p_l3076_2d7ffab9e3_3._value if not local_t2p_l3076_2d7ffab9e3_3._state else local_t2p_l3076_2d7ffab9e3_3.get()
        local_t2p_l3078_560962236a_5 = local_t2p_l3078_560962236a_5._value if not local_t2p_l3078_560962236a_5._state else local_t2p_l3078_560962236a_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_23254___a360251024, unit_8ce6fe68a7a5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_23254___a360251024:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_8 as unit_8ce6fe68a7a5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_23254___a360251024 = True
    try:
        value_7 = local_t2p_l3073_c6859974d5_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l3074_088d5522ce_1
        value_10 = local_t2p_l3078_560962236a_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l3075_6087d86eba_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l3076_2d7ffab9e3_3
        value_15 = _Cell(value_14)
        value_16 = unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_fn_23254____1ea0548407(state, value_8, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_27325____af943859f9 = False
def fn_chunk_react_virtual_mjs_t2p_fn_27325____af943859f9(state, local_t2p_l3498_c54e159bfa_0, local_t2p_l3499_8388715c64_1, local_t2p_l3500_b6a3384e51_2, local_t2p_l3501_7d55688a56_3, local_t2p_l3502_b90e8677f0_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_27325____af943859f9"
    if not _by_value:
        local_t2p_l3502_b90e8677f0_4 = local_t2p_l3502_b90e8677f0_4._value if not local_t2p_l3502_b90e8677f0_4._state else local_t2p_l3502_b90e8677f0_4.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_27325____af943859f9, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_27325____af943859f9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_27325____af943859f9 = True
    try:
        value_6 = local_t2p_l3502_b90e8677f0_4
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_6, value_7, True)
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
        return value_10
        return None
    except _Return as returned:
        return returned.value
