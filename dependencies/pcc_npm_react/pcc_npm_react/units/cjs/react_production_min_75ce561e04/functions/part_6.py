# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_react._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_react import _values as _storage
_linked_fn____tagcompiler_target_npm_catalog_eviden_1fcf7d485c = False
def fn____tagcompiler_target_npm_catalog_eviden_1fcf7d485c(state, local_t2p_l44202_29314ba287_0, local_t2p_l44203_ab2ab1cf45_1, local_t2p_l44204_4e57267542_2, local_t2p_l44205_01a57c55d1_3):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_1fcf7d485c"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_1fcf7d485c, unit_8bbb157562b1, unit_be1e21d1ef0d, unit_d79bc5f7d0bd
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_1fcf7d485c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____tagcompiler_target_npm_catalog_eviden_1fcf7d485c = True
    with state._heap.frame(state, (local_t2p_l44202_29314ba287_0, local_t2p_l44203_ab2ab1cf45_1, local_t2p_l44204_4e57267542_2, local_t2p_l44205_01a57c55d1_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_25 = _Cell("Error")
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(True)
                _roots.operands[-1].append(value_26)
                value_27 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_a06d144843(state, value_25, value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                with _roots.heap.scope_context:
                    try:
                        value_31 = "act(...) is not supported in production builds of React."
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_31,))
                        value_33 = _Cell(value_32)
                        value_34 = _Vector([value_33], 1)
                        local_t2p_l44208_041b4338aa_34 = _roots.bind(_Cell(value_34))
                    finally:
                        _roots.heap.poll()
                    value_36 = _roots.keep(local_t2p_l44208_041b4338aa_34)
                    value_37 = _roots.keep(value_36)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = _Cell("Error")
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(True)
                _roots.operands[-1].append(value_40)
                value_41 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_28, value_30, value_38, value_39, value_40)
                _roots.operands[-1].append(value_41)
                raise _Thrown("_exception_37f69ecb266d05", value_41, True)
            with _roots.heap.statement_context:
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_42)
                raise _Return(value_42)
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_fcdd7d9563 = False
def fn____tagcompiler_target_npm_catalog_eviden_fcdd7d9563(state, local_t2p_l44253_9ec9bfa272_0, local_t2p_l44254_b3849dc895_1, local_t2p_l44255_dabe0bb10c_2, local_t2p_l44256_3c88ff80c1_3, local_t2p_l44257_ee64d08b76_4, local_t2p_l44258_3e57818ddf_5):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_fcdd7d9563"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_fcdd7d9563, unit_232313f05355, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_fcdd7d9563:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_fcdd7d9563 = True
    with state._heap.frame(state, (local_t2p_l44253_9ec9bfa272_0, local_t2p_l44254_b3849dc895_1, local_t2p_l44255_dabe0bb10c_2, local_t2p_l44256_3c88ff80c1_3, local_t2p_l44257_ee64d08b76_4, local_t2p_l44258_3e57818ddf_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = _Cell("a")
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(True)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l44259_0deace393f_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = local_t2p_l44259_0deace393f_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_12, value_14)
            with _roots.heap.statement_context:
                value_16 = _Cell("b")
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(True)
                _roots.operands[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_16, value_17)
                _roots.operands[-1].append(value_18)
                local_t2p_l44260_ff324af1eb_18 = _roots.bind(_Cell(value_18))
            with _roots.heap.statement_context:
                value_20 = local_t2p_l44260_ff324af1eb_18.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_21, value_23)
            with _roots.heap.statement_context:
                value_29 = local_t2p_l44259_0deace393f_9.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = local_t2p_l44257_ee64d08b76_4.get()
                _roots.operands[-1].append(value_31)
                value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_30, value_33)
            with _roots.heap.statement_context:
                value_35 = local_t2p_l44260_ff324af1eb_18.get()
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l44258_3e57818ddf_5.get()
                _roots.operands[-1].append(value_37)
                value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_36, value_39)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_61 = "object"
                                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_61,))
                                _roots.operands[-1].append(value_62)
                                value_63 = _Cell(value_62)
                                _roots.operands[-1].append(value_63)
                                value_64 = local_t2p_l44259_0deace393f_9.get()
                                _roots.operands[-1].append(value_64)
                                value_65 = _Cell(value_64)
                                _roots.operands[-1].append(value_65)
                                value_66 = _Cell("a")
                                _roots.operands[-1].append(value_66)
                                value_67 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_65, value_66)
                                _roots.operands[-1].append(value_67)
                                value_68 = _Cell(value_67)
                                _roots.operands[-1].append(value_68)
                                value_69 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_68)
                                value_70 = value_69
                                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_70,))
                                _roots.operands[-1].append(value_71)
                                value_72 = _Cell(value_71)
                                _roots.operands[-1].append(value_72)
                                value_73 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_63, value_72)
                                value_74 = _roots.keep(not (value_73))
                                value_75 = value_74
                                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_75,))
                                _roots.operands[-1].append(value_76)
                                local_t2p_l44263_7ed2504cd1_76 = _roots.bind(_Cell(value_76))
                            value_78 = local_t2p_l44263_7ed2504cd1_76.get()
                            _roots.operands[-1].append(value_78)
                            value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                            _roots.operands[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _roots.operands[-1].append(value_80)
                            value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_80)
                            if value_81:
                                value_83 = "function"
                                value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_83,))
                                _roots.operands[-1].append(value_84)
                                value_85 = _Cell(value_84)
                                _roots.operands[-1].append(value_85)
                                value_86 = local_t2p_l44259_0deace393f_9.get()
                                _roots.operands[-1].append(value_86)
                                value_87 = _Cell(value_86)
                                _roots.operands[-1].append(value_87)
                                value_88 = _Cell("a")
                                _roots.operands[-1].append(value_88)
                                value_89 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_87, value_88)
                                _roots.operands[-1].append(value_89)
                                value_90 = _Cell(value_89)
                                _roots.operands[-1].append(value_90)
                                value_91 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_90)
                                value_92 = value_91
                                value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_92,))
                                _roots.operands[-1].append(value_93)
                                value_94 = _Cell(value_93)
                                _roots.operands[-1].append(value_94)
                                value_95 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_85, value_94)
                                value_96 = _roots.keep(not (value_95))
                                value_97 = value_96
                                value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_97,))
                                _roots.operands[-1].append(value_98)
                                value_82 = value_98
                            else:
                                value_99 = local_t2p_l44263_7ed2504cd1_76.get()
                                _roots.operands[-1].append(value_99)
                                value_100 = _storage._copy_37f69ecb266d05(value_99, False)
                                _roots.operands[-1].append(value_100)
                                value_82 = value_100
                            value_101 = _roots.keep(value_82)
                        local_t2p_l44264_19964dc819_101 = _roots.bind(_Cell(value_101))
                    value_103 = local_t2p_l44264_19964dc819_101.get()
                    _roots.operands[-1].append(value_103)
                    value_104 = _storage._copy_37f69ecb266d05(value_103, False)
                    _roots.operands[-1].append(value_104)
                    value_105 = _Cell(value_104)
                    _roots.operands[-1].append(value_105)
                    value_106 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_105)
                    if value_106:
                        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                        _roots.operands[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _roots.operands[-1].append(value_109)
                        value_110 = local_t2p_l44259_0deace393f_9.get()
                        _roots.operands[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _roots.operands[-1].append(value_111)
                        value_112 = _Cell("a")
                        _roots.operands[-1].append(value_112)
                        value_113 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_111, value_112)
                        _roots.operands[-1].append(value_113)
                        value_114 = _Cell(value_113)
                        _roots.operands[-1].append(value_114)
                        value_115 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsLooseEqual_90196____81f8c70472(state, value_109, value_114)
                        value_116 = _roots.keep(not (value_115))
                        value_117 = value_116
                        value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_117,))
                        _roots.operands[-1].append(value_118)
                        value_107 = value_118
                    else:
                        value_119 = local_t2p_l44264_19964dc819_101.get()
                        _roots.operands[-1].append(value_119)
                        value_120 = _storage._copy_37f69ecb266d05(value_119, False)
                        _roots.operands[-1].append(value_120)
                        value_107 = value_120
                    value_121 = _roots.keep(value_107)
                value_122 = _Cell(value_121)
                _roots.operands[-1].append(value_122)
                value_123 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_122)
                if value_123:
                    with _roots.heap.statement_context:
                        value_124 = _Cell("Error")
                        _roots.operands[-1].append(value_124)
                        value_125 = _Cell(True)
                        _roots.operands[-1].append(value_125)
                        value_126 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_a06d144843(state, value_124, value_125)
                        _roots.operands[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _roots.operands[-1].append(value_127)
                        value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _roots.operands[-1].append(value_129)
                        with _roots.heap.scope_context:
                            try:
                                value_130 = "setState(...): takes an object of state variables to update or a function which returns an object of state variables."
                                value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_130,))
                                value_132 = _Cell(value_131)
                                value_133 = _Vector([value_132], 1)
                                local_t2p_l44265_4c64aba43b_133 = _roots.bind(_Cell(value_133))
                            finally:
                                _roots.heap.poll()
                            value_135 = _roots.keep(local_t2p_l44265_4c64aba43b_133)
                            value_136 = _roots.keep(value_135)
                        value_137 = _Cell(value_136)
                        _roots.operands[-1].append(value_137)
                        value_138 = _Cell("Error")
                        _roots.operands[-1].append(value_138)
                        value_139 = _Cell(True)
                        _roots.operands[-1].append(value_139)
                        value_140 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_127, value_129, value_137, value_138, value_139)
                        _roots.operands[-1].append(value_140)
                        raise _Thrown("_exception_37f69ecb266d05", value_140, True)
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_141 = local_t2p_l44256_3c88ff80c1_3.get()
                        _roots.operands[-1].append(value_141)
                        value_142 = _storage._copy_37f69ecb266d05(value_141, False)
                        _roots.operands[-1].append(value_142)
                        value_143 = _Cell(value_142)
                        _roots.operands[-1].append(value_143)
                        value_144 = _Cell("updater")
                        _roots.operands[-1].append(value_144)
                        value_145 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_143, value_144)
                        _roots.operands[-1].append(value_145)
                        local_t2p_l44266_475c29003b_145 = _roots.bind(_Cell(value_145))
                    with _roots.heap.statement_context:
                        value_147 = local_t2p_l44266_475c29003b_145.get()
                        _roots.operands[-1].append(value_147)
                        value_148 = _storage._copy_37f69ecb266d05(value_147, False)
                        _roots.operands[-1].append(value_148)
                        value_149 = _Cell(value_148)
                        _roots.operands[-1].append(value_149)
                        value_150 = "enqueueSetState"
                        value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_150,))
                        _roots.operands[-1].append(value_151)
                        value_152 = _Cell(value_151)
                        _roots.operands[-1].append(value_152)
                        value_153 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_149, value_152)
                        _roots.operands[-1].append(value_153)
                        local_t2p_l44267_219fd87dab_153 = _roots.bind(_Cell(value_153))
                    with _roots.heap.statement_context:
                        value_155 = local_t2p_l44266_475c29003b_145.get()
                        _roots.operands[-1].append(value_155)
                        value_156 = _storage._copy_37f69ecb266d05(value_155, False)
                        _roots.operands[-1].append(value_156)
                        value_157 = _Cell(value_156)
                        _roots.operands[-1].append(value_157)
                        value_158 = local_t2p_l44267_219fd87dab_153.get()
                        _roots.operands[-1].append(value_158)
                        value_159 = _storage._copy_37f69ecb266d05(value_158, False)
                        _roots.operands[-1].append(value_159)
                        value_160 = _Cell(value_159)
                        _roots.operands[-1].append(value_160)
                        value_161 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_157, value_160)
                        _roots.operands[-1].append(value_161)
                        local_t2p_l44268_53c26628b6_161 = _roots.bind(_Cell(value_161))
                    value_163 = local_t2p_l44268_53c26628b6_161.get()
                    _roots.operands[-1].append(value_163)
                    value_164 = _storage._copy_37f69ecb266d05(value_163, False)
                    _roots.operands[-1].append(value_164)
                    value_165 = _Cell(value_164)
                    _roots.operands[-1].append(value_165)
                    value_166 = local_t2p_l44266_475c29003b_145.get()
                    _roots.operands[-1].append(value_166)
                    value_167 = _storage._copy_37f69ecb266d05(value_166, False)
                    _roots.operands[-1].append(value_167)
                    value_168 = _Cell(value_167)
                    _roots.operands[-1].append(value_168)
                    value_169 = local_t2p_l44267_219fd87dab_153.get()
                    _roots.operands[-1].append(value_169)
                    value_170 = _storage._copy_37f69ecb266d05(value_169, False)
                    _roots.operands[-1].append(value_170)
                    value_171 = _Cell(value_170)
                    _roots.operands[-1].append(value_171)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_172 = local_t2p_l44256_3c88ff80c1_3.get()
                            _roots.operands[-1].append(value_172)
                            value_173 = _storage._copy_37f69ecb266d05(value_172, False)
                            _roots.operands[-1].append(value_173)
                            value_174 = _Cell(value_173)
                            _roots.operands[-1].append(value_174)
                            value_175 = local_t2p_l44259_0deace393f_9.get()
                            _roots.operands[-1].append(value_175)
                            value_176 = _Cell(value_175)
                            _roots.operands[-1].append(value_176)
                            value_177 = _Cell("a")
                            _roots.operands[-1].append(value_177)
                            value_178 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_176, value_177)
                            _roots.operands[-1].append(value_178)
                            value_179 = _Cell(value_178)
                            _roots.operands[-1].append(value_179)
                            value_180 = local_t2p_l44260_ff324af1eb_18.get()
                            _roots.operands[-1].append(value_180)
                            value_181 = _Cell(value_180)
                            _roots.operands[-1].append(value_181)
                            value_182 = _Cell("b")
                            _roots.operands[-1].append(value_182)
                            value_183 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_181, value_182)
                            _roots.operands[-1].append(value_183)
                            value_184 = _Cell(value_183)
                            _roots.operands[-1].append(value_184)
                            value_185 = "setState"
                            value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_185,))
                            _roots.operands[-1].append(value_186)
                            value_187 = _Cell(value_186)
                            _roots.operands[-1].append(value_187)
                            value_188 = _roots.keep(_Vector([value_174, value_179, value_184, value_187], 4))
                            local_t2p_l44269_536fe9487b_188 = _roots.bind(_Cell(value_188))
                        value_190 = _roots.keep(local_t2p_l44269_536fe9487b_188)
                        value_191 = _roots.keep(value_190)
                    value_192 = _Cell(value_191)
                    _roots.operands[-1].append(value_192)
                    value_193 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_165, value_168, value_171, value_192)
                    _roots.operands[-1].append(value_193)
                    value_194 = _roots.keep(value_193)
            with _roots.heap.statement_context:
                value_195 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_195)
                raise _Return(value_195)
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_18984e12e3 = False
def fn____tagcompiler_target_npm_catalog_eviden_18984e12e3(state, local_t2p_l44545_d0ef8d1bc7_0, local_t2p_l44546_1642548ef2_1, local_t2p_l44547_3b7a8319b4_2, local_t2p_l44548_97703e81da_3, local_t2p_l44549_e12bb7bfd2_4, local_t2p_l44550_2b5c6fb81c_5, local_t2p_l44551_d3a31134e0_6):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_18984e12e3"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_18984e12e3, unit_51fda80c043a, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_18984e12e3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_18984e12e3 = True
    with state._heap.frame(state, (local_t2p_l44545_d0ef8d1bc7_0, local_t2p_l44546_1642548ef2_1, local_t2p_l44547_3b7a8319b4_2, local_t2p_l44548_97703e81da_3, local_t2p_l44549_e12bb7bfd2_4, local_t2p_l44550_2b5c6fb81c_5, local_t2p_l44551_d3a31134e0_6,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_8 = _Cell("a")
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(True)
                _roots.operands[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l44552_cc1aaab030_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l44552_cc1aaab030_10.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_13, value_15)
            with _roots.heap.statement_context:
                value_21 = local_t2p_l44552_cc1aaab030_10.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l44551_d3a31134e0_6.get()
                _roots.operands[-1].append(value_23)
                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_22, value_25)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_45 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                        _roots.operands[-1].append(value_45)
                        local_t2p_l44555_2e4a2d35c9_45 = _roots.bind(_Cell(value_45))
                    with _roots.heap.statement_context:
                        value_47 = local_t2p_l44555_2e4a2d35c9_45.get()
                        _roots.operands[-1].append(value_47)
                        value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                        _roots.operands[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _roots.operands[-1].append(value_49)
                        value_50 = _Cell("$$typeof")
                        _roots.operands[-1].append(value_50)
                        value_51 = local_t2p_l44545_d0ef8d1bc7_0.get()
                        _roots.operands[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _roots.operands[-1].append(value_52)
                        value_53 = _Cell("y")
                        _roots.operands[-1].append(value_53)
                        value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_52, value_53)
                        _roots.operands[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _roots.operands[-1].append(value_55)
                        value_56 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_49, value_50, value_55)
                    with _roots.heap.statement_context:
                        value_57 = local_t2p_l44555_2e4a2d35c9_45.get()
                        _roots.operands[-1].append(value_57)
                        value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                        _roots.operands[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _roots.operands[-1].append(value_59)
                        value_60 = _Cell("_payload")
                        _roots.operands[-1].append(value_60)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_61 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                _roots.operands[-1].append(value_61)
                                local_t2p_l44556_acfedd9a53_61 = _roots.bind(_Cell(value_61))
                            with _roots.heap.statement_context:
                                value_63 = local_t2p_l44556_acfedd9a53_61.get()
                                _roots.operands[-1].append(value_63)
                                value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                                _roots.operands[-1].append(value_64)
                                value_65 = _Cell(value_64)
                                _roots.operands[-1].append(value_65)
                                value_66 = _Cell("_status")
                                _roots.operands[-1].append(value_66)
                                value_67 = 1.0
                                value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_67,))
                                _roots.operands[-1].append(value_68)
                                value_69 = _Cell(value_68)
                                _roots.operands[-1].append(value_69)
                                value_70 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_69)
                                value_71 = _roots.keep(-(value_70))
                                value_72 = value_71
                                value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_72,))
                                _roots.operands[-1].append(value_73)
                                value_74 = _Cell(value_73)
                                _roots.operands[-1].append(value_74)
                                value_75 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_65, value_66, value_74)
                            with _roots.heap.statement_context:
                                value_76 = local_t2p_l44556_acfedd9a53_61.get()
                                _roots.operands[-1].append(value_76)
                                value_77 = _storage._copy_37f69ecb266d05(value_76, False)
                                _roots.operands[-1].append(value_77)
                                value_78 = _Cell(value_77)
                                _roots.operands[-1].append(value_78)
                                value_79 = _Cell("_result")
                                _roots.operands[-1].append(value_79)
                                value_80 = local_t2p_l44552_cc1aaab030_10.get()
                                _roots.operands[-1].append(value_80)
                                value_81 = _Cell(value_80)
                                _roots.operands[-1].append(value_81)
                                value_82 = _Cell("a")
                                _roots.operands[-1].append(value_82)
                                value_83 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_81, value_82)
                                _roots.operands[-1].append(value_83)
                                value_84 = _Cell(value_83)
                                _roots.operands[-1].append(value_84)
                                value_85 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_78, value_79, value_84)
                            value_86 = local_t2p_l44556_acfedd9a53_61.get()
                            _roots.operands[-1].append(value_86)
                            value_87 = _storage._copy_37f69ecb266d05(value_86, False)
                            _roots.operands[-1].append(value_87)
                            value_88 = _roots.keep(value_87)
                        value_89 = _Cell(value_88)
                        _roots.operands[-1].append(value_89)
                        value_90 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_59, value_60, value_89)
                    with _roots.heap.statement_context:
                        value_91 = local_t2p_l44555_2e4a2d35c9_45.get()
                        _roots.operands[-1].append(value_91)
                        value_92 = _storage._copy_37f69ecb266d05(value_91, False)
                        _roots.operands[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _roots.operands[-1].append(value_93)
                        value_94 = _Cell("_init")
                        _roots.operands[-1].append(value_94)
                        value_95 = local_t2p_l44546_1642548ef2_1.get()
                        _roots.operands[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _roots.operands[-1].append(value_96)
                        value_97 = _Cell("T")
                        _roots.operands[-1].append(value_97)
                        value_98 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_96, value_97)
                        _roots.operands[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _roots.operands[-1].append(value_99)
                        value_100 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_93, value_94, value_99)
                    value_101 = local_t2p_l44555_2e4a2d35c9_45.get()
                    _roots.operands[-1].append(value_101)
                    value_102 = _storage._copy_37f69ecb266d05(value_101, False)
                    _roots.operands[-1].append(value_102)
                    value_103 = _roots.keep(value_102)
                _roots.operands[0].append(value_103)
                return value_103
            try:
                value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_104)
                return value_104
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_2094feaf42 = False
def fn____tagcompiler_target_npm_catalog_eviden_2094feaf42(state, local_t2p_l44762_98882790a0_0, local_t2p_l44763_fac46ab9c1_1, local_t2p_l44764_835f739692_2, local_t2p_l44765_4bc220eeeb_3, local_t2p_l44766_539021bb2c_4):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_2094feaf42"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_2094feaf42, unit_09eb61e0a42c, unit_978244ecfe9e
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_2094feaf42:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_b as unit_09eb61e0a42c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn____tagcompiler_target_npm_catalog_eviden_2094feaf42 = True
    with state._heap.frame(state, (local_t2p_l44762_98882790a0_0, local_t2p_l44763_fac46ab9c1_1, local_t2p_l44764_835f739692_2, local_t2p_l44765_4bc220eeeb_3, local_t2p_l44766_539021bb2c_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l44762_98882790a0_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l44766_539021bb2c_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l44763_fac46ab9c1_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l44764_835f739692_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l44765_4bc220eeeb_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l44766_539021bb2c_4.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(0.0)
                _roots.operands[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_20, value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l44766_539021bb2c_4.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(1.0)
                _roots.operands[-1].append(value_26)
                value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_25, value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_09eb61e0a42c.fn____tagcompiler_target_npm_catalog_eviden_376c41a47d(state, value_7, value_9, value_12, value_15, value_18, value_23, value_28)
                _roots.operands[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_d2311b24a2 = False
def fn____tagcompiler_target_npm_catalog_eviden_d2311b24a2(state, local_t2p_l44845_c78ba5f8d0_0, local_t2p_l44846_4b683919a8_1, local_t2p_l44847_ff3ce2ba86_2, local_t2p_l44848_930104067b_3, local_t2p_l44849_19c8f66306_4, local_t2p_l44850_0a6631f474_5, local_t2p_l44851_d7d89b5c66_6, local_t2p_l44852_601dab6684_7):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_d2311b24a2"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_d2311b24a2, unit_232313f05355, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_d2311b24a2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_d2311b24a2 = True
    with state._heap.frame(state, (local_t2p_l44845_c78ba5f8d0_0, local_t2p_l44846_4b683919a8_1, local_t2p_l44847_ff3ce2ba86_2, local_t2p_l44848_930104067b_3, local_t2p_l44849_19c8f66306_4, local_t2p_l44850_0a6631f474_5, local_t2p_l44851_d7d89b5c66_6, local_t2p_l44852_601dab6684_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = _Cell("a")
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(True)
                _roots.operands[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_9, value_10)
                _roots.operands[-1].append(value_11)
                local_t2p_l44853_c7598ca0cf_11 = _roots.bind(_Cell(value_11))
            with _roots.heap.statement_context:
                value_13 = local_t2p_l44853_c7598ca0cf_11.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_14, value_16)
            with _roots.heap.statement_context:
                value_18 = _Cell("b")
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(True)
                _roots.operands[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_18, value_19)
                _roots.operands[-1].append(value_20)
                local_t2p_l44854_6c6ad1899d_20 = _roots.bind(_Cell(value_20))
            with _roots.heap.statement_context:
                value_22 = local_t2p_l44854_6c6ad1899d_20.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_23, value_25)
            with _roots.heap.statement_context:
                value_27 = _Cell("e")
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(True)
                _roots.operands[-1].append(value_28)
                value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_27, value_28)
                _roots.operands[-1].append(value_29)
                local_t2p_l44855_da6b14e98d_29 = _roots.bind(_Cell(value_29))
            with _roots.heap.statement_context:
                value_31 = local_t2p_l44855_da6b14e98d_29.get()
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_32, value_34)
            with _roots.heap.statement_context:
                value_40 = local_t2p_l44853_c7598ca0cf_11.get()
                _roots.operands[-1].append(value_40)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = local_t2p_l44850_0a6631f474_5.get()
                _roots.operands[-1].append(value_42)
                value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_41, value_44)
            with _roots.heap.statement_context:
                value_46 = local_t2p_l44854_6c6ad1899d_20.get()
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = local_t2p_l44851_d7d89b5c66_6.get()
                _roots.operands[-1].append(value_48)
                value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_47, value_50)
            with _roots.heap.statement_context:
                value_52 = local_t2p_l44855_da6b14e98d_29.get()
                _roots.operands[-1].append(value_52)
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = local_t2p_l44852_601dab6684_7.get()
                _roots.operands[-1].append(value_54)
                value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                _roots.operands[-1].append(value_55)
                value_56 = _Cell(value_55)
                _roots.operands[-1].append(value_56)
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_53, value_56)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_80 = local_t2p_l44845_c78ba5f8d0_0.get()
                        _roots.operands[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _roots.operands[-1].append(value_81)
                        value_82 = _Cell("U")
                        _roots.operands[-1].append(value_82)
                        value_83 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_81, value_82)
                        _roots.operands[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _roots.operands[-1].append(value_84)
                        value_85 = _Cell("current")
                        _roots.operands[-1].append(value_85)
                        value_86 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_84, value_85)
                        _roots.operands[-1].append(value_86)
                        local_t2p_l44858_cd26317661_86 = _roots.bind(_Cell(value_86))
                    with _roots.heap.statement_context:
                        value_88 = local_t2p_l44858_cd26317661_86.get()
                        _roots.operands[-1].append(value_88)
                        value_89 = _storage._copy_37f69ecb266d05(value_88, False)
                        _roots.operands[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _roots.operands[-1].append(value_90)
                        value_91 = "useSyncExternalStore"
                        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_91,))
                        _roots.operands[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _roots.operands[-1].append(value_93)
                        value_94 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_90, value_93)
                        _roots.operands[-1].append(value_94)
                        local_t2p_l44859_a59ed6fafe_94 = _roots.bind(_Cell(value_94))
                    with _roots.heap.statement_context:
                        value_96 = local_t2p_l44858_cd26317661_86.get()
                        _roots.operands[-1].append(value_96)
                        value_97 = _storage._copy_37f69ecb266d05(value_96, False)
                        _roots.operands[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _roots.operands[-1].append(value_98)
                        value_99 = local_t2p_l44859_a59ed6fafe_94.get()
                        _roots.operands[-1].append(value_99)
                        value_100 = _storage._copy_37f69ecb266d05(value_99, False)
                        _roots.operands[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _roots.operands[-1].append(value_101)
                        value_102 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_98, value_101)
                        _roots.operands[-1].append(value_102)
                        local_t2p_l44860_9d9d52d6d1_102 = _roots.bind(_Cell(value_102))
                    value_104 = local_t2p_l44860_9d9d52d6d1_102.get()
                    _roots.operands[-1].append(value_104)
                    value_105 = _storage._copy_37f69ecb266d05(value_104, False)
                    _roots.operands[-1].append(value_105)
                    value_106 = _Cell(value_105)
                    _roots.operands[-1].append(value_106)
                    value_107 = local_t2p_l44858_cd26317661_86.get()
                    _roots.operands[-1].append(value_107)
                    value_108 = _storage._copy_37f69ecb266d05(value_107, False)
                    _roots.operands[-1].append(value_108)
                    value_109 = _Cell(value_108)
                    _roots.operands[-1].append(value_109)
                    value_110 = local_t2p_l44859_a59ed6fafe_94.get()
                    _roots.operands[-1].append(value_110)
                    value_111 = _storage._copy_37f69ecb266d05(value_110, False)
                    _roots.operands[-1].append(value_111)
                    value_112 = _Cell(value_111)
                    _roots.operands[-1].append(value_112)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_113 = local_t2p_l44853_c7598ca0cf_11.get()
                            _roots.operands[-1].append(value_113)
                            value_114 = _Cell(value_113)
                            _roots.operands[-1].append(value_114)
                            value_115 = _Cell("a")
                            _roots.operands[-1].append(value_115)
                            value_116 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_114, value_115)
                            _roots.operands[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _roots.operands[-1].append(value_117)
                            value_118 = local_t2p_l44854_6c6ad1899d_20.get()
                            _roots.operands[-1].append(value_118)
                            value_119 = _Cell(value_118)
                            _roots.operands[-1].append(value_119)
                            value_120 = _Cell("b")
                            _roots.operands[-1].append(value_120)
                            value_121 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_119, value_120)
                            _roots.operands[-1].append(value_121)
                            value_122 = _Cell(value_121)
                            _roots.operands[-1].append(value_122)
                            value_123 = local_t2p_l44855_da6b14e98d_29.get()
                            _roots.operands[-1].append(value_123)
                            value_124 = _Cell(value_123)
                            _roots.operands[-1].append(value_124)
                            value_125 = _Cell("e")
                            _roots.operands[-1].append(value_125)
                            value_126 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_124, value_125)
                            _roots.operands[-1].append(value_126)
                            value_127 = _Cell(value_126)
                            _roots.operands[-1].append(value_127)
                            value_128 = _roots.keep(_Vector([value_117, value_122, value_127], 3))
                            local_t2p_l44861_0d07dfb7f9_128 = _roots.bind(_Cell(value_128))
                        value_130 = _roots.keep(local_t2p_l44861_0d07dfb7f9_128)
                        value_131 = _roots.keep(value_130)
                    value_132 = _Cell(value_131)
                    _roots.operands[-1].append(value_132)
                    value_133 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_106, value_109, value_112, value_132)
                    _roots.operands[-1].append(value_133)
                    value_134 = _roots.keep(value_133)
                _roots.operands[0].append(value_134)
                return value_134
            try:
                value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_135)
                return value_135
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value
