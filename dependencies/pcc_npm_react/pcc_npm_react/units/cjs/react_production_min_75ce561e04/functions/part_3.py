# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_react._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_react import _values as _storage
_linked_fn____tagcompiler_target_npm_catalog_eviden_2485d04bbe = False
def fn____tagcompiler_target_npm_catalog_eviden_2485d04bbe(state, local_t2p_l44134_683a12424d_0, local_t2p_l44135_48da25b64d_1, local_t2p_l44136_db739e00cb_2, local_t2p_l44137_3e503e46ca_3, local_t2p_l44138_e4cea50b71_4, local_t2p_l44139_9d2ada02f2_5):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_2485d04bbe"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_2485d04bbe, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_2485d04bbe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_2485d04bbe = True
    with state._heap.frame(state, (local_t2p_l44134_683a12424d_0, local_t2p_l44135_48da25b64d_1, local_t2p_l44136_db739e00cb_2, local_t2p_l44137_3e503e46ca_3, local_t2p_l44138_e4cea50b71_4, local_t2p_l44139_9d2ada02f2_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = _Cell("b")
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(True)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l44140_87e645a287_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = local_t2p_l44140_87e645a287_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_12, value_14)
            with _roots.heap.statement_context:
                value_20 = local_t2p_l44140_87e645a287_9.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l44139_9d2ada02f2_5.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_21, value_24)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_44 = 0.0
                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_44,))
                        _roots.operands[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _roots.operands[-1].append(value_46)
                        value_47 = local_t2p_l44134_683a12424d_0.get()
                        _roots.operands[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _roots.operands[-1].append(value_48)
                        value_49 = _Cell("a")
                        _roots.operands[-1].append(value_49)
                        value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_48, value_49)
                        _roots.operands[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _roots.operands[-1].append(value_51)
                        value_52 = _Cell("_status")
                        _roots.operands[-1].append(value_52)
                        value_53 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_51, value_52)
                        _roots.operands[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _roots.operands[-1].append(value_54)
                        value_55 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_46, value_54)
                        value_56 = value_55
                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_56,))
                        _roots.operands[-1].append(value_57)
                        local_t2p_l44143_f64b4fcf82_57 = _roots.bind(_Cell(value_57))
                    value_59 = local_t2p_l44143_f64b4fcf82_57.get()
                    _roots.operands[-1].append(value_59)
                    value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                    _roots.operands[-1].append(value_60)
                    value_61 = _Cell(value_60)
                    _roots.operands[-1].append(value_61)
                    value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_61)
                    if value_62:
                        value_64 = local_t2p_l44143_f64b4fcf82_57.get()
                        _roots.operands[-1].append(value_64)
                        value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                        _roots.operands[-1].append(value_65)
                        value_63 = value_65
                    else:
                        value_66 = 1.0
                        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_66,))
                        _roots.operands[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _roots.operands[-1].append(value_68)
                        value_69 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToNumber_263367____68074b9186(state, value_68)
                        value_70 = _roots.keep(-(value_69))
                        value_71 = value_70
                        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_71,))
                        _roots.operands[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _roots.operands[-1].append(value_73)
                        value_74 = local_t2p_l44134_683a12424d_0.get()
                        _roots.operands[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _roots.operands[-1].append(value_75)
                        value_76 = _Cell("a")
                        _roots.operands[-1].append(value_76)
                        value_77 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_75, value_76)
                        _roots.operands[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _roots.operands[-1].append(value_78)
                        value_79 = _Cell("_status")
                        _roots.operands[-1].append(value_79)
                        value_80 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_78, value_79)
                        _roots.operands[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _roots.operands[-1].append(value_81)
                        value_82 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_73, value_81)
                        value_83 = value_82
                        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_83,))
                        _roots.operands[-1].append(value_84)
                        value_63 = value_84
                    value_85 = _roots.keep(value_63)
                value_86 = _Cell(value_85)
                _roots.operands[-1].append(value_86)
                value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_86)
                if value_87:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_88 = local_t2p_l44134_683a12424d_0.get()
                                        _roots.operands[-1].append(value_88)
                                        value_89 = _Cell(value_88)
                                        _roots.operands[-1].append(value_89)
                                        value_90 = _Cell("a")
                                        _roots.operands[-1].append(value_90)
                                        value_91 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_89, value_90)
                                        _roots.operands[-1].append(value_91)
                                        local_t2p_l44144_1d9ed1012c_91 = _roots.bind(_Cell(value_91))
                                    try:
                                        value_93 = "_status"
                                        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_93,))
                                        local_t2p_l44145_11a54ecf5f_94 = _roots.bind(_Cell(value_94))
                                    finally:
                                        _roots.heap.poll()
                                    with _roots.heap.scope_context:
                                        try:
                                            value_96 = 1.0
                                            value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_96,))
                                            local_t2p_l44146_11684a3b22_97 = _roots.bind(_Cell(value_97))
                                        finally:
                                            _roots.heap.poll()
                                        with _roots.heap.statement_context:
                                            value_99 = local_t2p_l44144_1d9ed1012c_91.get()
                                            _roots.operands[-1].append(value_99)
                                            value_100 = _storage._copy_37f69ecb266d05(value_99, False)
                                            _roots.operands[-1].append(value_100)
                                            value_101 = _Cell(value_100)
                                            _roots.operands[-1].append(value_101)
                                            value_102 = local_t2p_l44145_11a54ecf5f_94.get()
                                            _roots.operands[-1].append(value_102)
                                            value_103 = _storage._copy_37f69ecb266d05(value_102, False)
                                            _roots.operands[-1].append(value_103)
                                            value_104 = _Cell(value_103)
                                            _roots.operands[-1].append(value_104)
                                            value_105 = local_t2p_l44146_11684a3b22_97.get()
                                            _roots.operands[-1].append(value_105)
                                            value_106 = _storage._copy_37f69ecb266d05(value_105, False)
                                            _roots.operands[-1].append(value_106)
                                            value_107 = _Cell(value_106)
                                            _roots.operands[-1].append(value_107)
                                            value_108 = _Cell(True)
                                            _roots.operands[-1].append(value_108)
                                            value_109 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_101, value_104, value_107, value_108)
                                        value_110 = local_t2p_l44146_11684a3b22_97.get()
                                        _roots.operands[-1].append(value_110)
                                        value_111 = _storage._copy_37f69ecb266d05(value_110, False)
                                        _roots.operands[-1].append(value_111)
                                        value_112 = _roots.keep(value_111)
                                    value_113 = _roots.keep(value_112)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_114 = local_t2p_l44134_683a12424d_0.get()
                                    _roots.operands[-1].append(value_114)
                                    value_115 = _Cell(value_114)
                                    _roots.operands[-1].append(value_115)
                                    value_116 = _Cell("a")
                                    _roots.operands[-1].append(value_116)
                                    value_117 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_115, value_116)
                                    _roots.operands[-1].append(value_117)
                                    local_t2p_l44147_9a0a3c0f5c_117 = _roots.bind(_Cell(value_117))
                                try:
                                    value_119 = "_result"
                                    value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_119,))
                                    local_t2p_l44148_9301edcf05_120 = _roots.bind(_Cell(value_120))
                                finally:
                                    _roots.heap.poll()
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_122 = local_t2p_l44140_87e645a287_9.get()
                                        _roots.operands[-1].append(value_122)
                                        value_123 = _Cell(value_122)
                                        _roots.operands[-1].append(value_123)
                                        value_124 = _Cell("b")
                                        _roots.operands[-1].append(value_124)
                                        value_125 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_123, value_124)
                                        _roots.operands[-1].append(value_125)
                                        local_t2p_l44149_1b4375c297_125 = _roots.bind(_Cell(value_125))
                                    with _roots.heap.statement_context:
                                        value_127 = local_t2p_l44147_9a0a3c0f5c_117.get()
                                        _roots.operands[-1].append(value_127)
                                        value_128 = _storage._copy_37f69ecb266d05(value_127, False)
                                        _roots.operands[-1].append(value_128)
                                        value_129 = _Cell(value_128)
                                        _roots.operands[-1].append(value_129)
                                        value_130 = local_t2p_l44148_9301edcf05_120.get()
                                        _roots.operands[-1].append(value_130)
                                        value_131 = _storage._copy_37f69ecb266d05(value_130, False)
                                        _roots.operands[-1].append(value_131)
                                        value_132 = _Cell(value_131)
                                        _roots.operands[-1].append(value_132)
                                        value_133 = local_t2p_l44149_1b4375c297_125.get()
                                        _roots.operands[-1].append(value_133)
                                        value_134 = _storage._copy_37f69ecb266d05(value_133, False)
                                        _roots.operands[-1].append(value_134)
                                        value_135 = _Cell(value_134)
                                        _roots.operands[-1].append(value_135)
                                        value_136 = _Cell(True)
                                        _roots.operands[-1].append(value_136)
                                        value_137 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_129, value_132, value_135, value_136)
                                    value_138 = local_t2p_l44149_1b4375c297_125.get()
                                    _roots.operands[-1].append(value_138)
                                    value_139 = _storage._copy_37f69ecb266d05(value_138, False)
                                    _roots.operands[-1].append(value_139)
                                    value_140 = _roots.keep(value_139)
                                value_141 = _roots.keep(value_140)
                            value_142 = _roots.keep(value_141)
                else:
                    pass
            try:
                value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_143)
                return value_143
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_ff406492d2 = False
def fn____tagcompiler_target_npm_catalog_eviden_ff406492d2(state, local_t2p_l44249_3983bcbbc5_0, local_t2p_l44250_46d8090396_1, local_t2p_l44251_cb9d034054_2, local_t2p_l44252_26348693e3_3):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_ff406492d2"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_ff406492d2, unit_1457432df676
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_ff406492d2:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_2 as unit_1457432df676
        _linked_fn____tagcompiler_target_npm_catalog_eviden_ff406492d2 = True
    with state._heap.frame(state, (local_t2p_l44249_3983bcbbc5_0, local_t2p_l44250_46d8090396_1, local_t2p_l44251_cb9d034054_2, local_t2p_l44252_26348693e3_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l44252_26348693e3_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l44249_3983bcbbc5_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l44250_46d8090396_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l44251_cb9d034054_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_1457432df676.fn____tagcompiler_target_npm_catalog_eviden_b2e3f6aad3(state, value_6, value_9, value_12, value_15)
                _roots.operands[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_26fd1fc161 = False
def fn____tagcompiler_target_npm_catalog_eviden_26fd1fc161(state, local_t2p_l44379_fce526e837_0, local_t2p_l44380_72b54fa183_1, local_t2p_l44381_a4baf02911_2, local_t2p_l44382_74571730c6_3, local_t2p_l44383_d2983ccc5a_4):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_26fd1fc161"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_26fd1fc161, unit_423c4fb4930d, unit_978244ecfe9e
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_26fd1fc161:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_1 as unit_423c4fb4930d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn____tagcompiler_target_npm_catalog_eviden_26fd1fc161 = True
    with state._heap.frame(state, (local_t2p_l44379_fce526e837_0, local_t2p_l44380_72b54fa183_1, local_t2p_l44381_a4baf02911_2, local_t2p_l44382_74571730c6_3, local_t2p_l44383_d2983ccc5a_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l44379_fce526e837_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l44383_d2983ccc5a_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l44380_72b54fa183_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l44381_a4baf02911_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l44382_74571730c6_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l44383_d2983ccc5a_4.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(0.0)
                _roots.operands[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_20, value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_423c4fb4930d.fn____tagcompiler_target_npm_catalog_eviden_c166d1ca41(state, value_7, value_9, value_12, value_15, value_18, value_23)
                _roots.operands[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_45f5665821 = False
def fn____tagcompiler_target_npm_catalog_eviden_45f5665821(state, local_t2p_l44598_e2ea947e63_0, local_t2p_l44599_4e704a815a_1, local_t2p_l44600_853e166df6_2, local_t2p_l44601_7d4d80f645_3, local_t2p_l44602_ab4bf688f0_4):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_45f5665821"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_45f5665821, unit_16b0b8b12fbf, unit_978244ecfe9e
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_45f5665821:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_d as unit_16b0b8b12fbf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn____tagcompiler_target_npm_catalog_eviden_45f5665821 = True
    with state._heap.frame(state, (local_t2p_l44598_e2ea947e63_0, local_t2p_l44599_4e704a815a_1, local_t2p_l44600_853e166df6_2, local_t2p_l44601_7d4d80f645_3, local_t2p_l44602_ab4bf688f0_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l44598_e2ea947e63_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l44602_ab4bf688f0_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l44599_4e704a815a_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l44600_853e166df6_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l44601_7d4d80f645_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l44602_ab4bf688f0_4.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(0.0)
                _roots.operands[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_20, value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_16b0b8b12fbf.fn____tagcompiler_target_npm_catalog_eviden_b7345e2c53(state, value_7, value_9, value_12, value_15, value_18, value_23)
                _roots.operands[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            return None
        except _Return as returned:
            return returned.value
