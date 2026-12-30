# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_34506e30a5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_34506e30a5(state, local_t2p_l245_2dbae27358_0, local_t2p_l246_0cb76d6b74_1, local_t2p_l247_8ba40fafca_2, local_t2p_l248_babe08786a_3, local_t2p_l249_fdaedc4341_4, local_t2p_l250_56655f14ae_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_34506e30a5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_34506e30a5, unit_232313f05355, unit_27fa1200fdb8, unit_3d0c4d3b503e, unit_5f1acd6a945c, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_34506e30a5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_34506e30a5 = True
    with state._heap.frame(state, (local_t2p_l245_2dbae27358_0, local_t2p_l246_0cb76d6b74_1, local_t2p_l247_8ba40fafca_2, local_t2p_l248_babe08786a_3, local_t2p_l249_fdaedc4341_4, local_t2p_l250_56655f14ae_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("isMultiple")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l251_ee109d0e5e_9 = value_9
                _roots.scopes[-1].append(local_t2p_l251_ee109d0e5e_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l250_56655f14ae_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("value")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_15)
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l246_0cb76d6b74_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("value")
                _stmt_stack[-1].append(value_22)
                value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_24)
                value_26 = value_25
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_19, value_28)
                value_30 = not (value_29)
                value_31 = value_30
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_33)
                if value_34:
                    _stmt_stack.append([])
                    try:
                        value_35 = _Cell("Error")
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(True)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_35, value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        with _roots.heap.scope_context:
                            try:
                                value_39 = "Cannot mix number and bigint in multiple_of check."
                                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
                                value_41 = _Cell(value_40)
                                value_42 = _Vector([value_41], 1)
                                local_t2p_l252_8ef0626be3_42 = _roots.bind(_Cell(value_42))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_44 = _roots.keep(local_t2p_l252_8ef0626be3_42)
                            value_45 = value_44
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_38, value_46)
                        _stmt_stack[-1].append(value_47)
                        raise _Thrown("_exception_e18b50ad06c684", value_47, True)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = local_t2p_l251_ee109d0e5e_9
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l250_56655f14ae_5.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell("value")
                _stmt_stack[-1].append(value_52)
                value_53 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_51, value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_54)
                value_56 = value_55
                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = "bigint"
                value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_58, value_61)
                value_63 = value_62
                value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_63,))
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_65)
                if value_66:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_68 = local_t2p_l246_0cb76d6b74_1.get()
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell("value")
                            _stmt_stack[-1].append(value_70)
                            value_71 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_69, value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell("BigInt")
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell(True)
                            _stmt_stack[-1].append(value_74)
                            value_75 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_73, value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            with _roots.heap.scope_context:
                                try:
                                    value_79 = 0.0
                                    value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_79,))
                                    value_81 = _Cell(value_80)
                                    value_82 = _Vector([value_81], 1)
                                    local_t2p_l253_976a7ba71d_82 = _roots.bind(_Cell(value_82))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_84 = _roots.keep(local_t2p_l253_976a7ba71d_82)
                                value_85 = value_84
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = _Cell("BigInt")
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(True)
                            _stmt_stack[-1].append(value_88)
                            value_89 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_76, value_78, value_86, value_87, value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_72, value_90)
                            value_92 = not (value_91)
                            value_93 = value_92
                            value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_93,))
                            _stmt_stack[-1].append(value_94)
                            local_t2p_l254_9eb1c5a67d_94 = value_94
                            _roots.scopes[-1].append(local_t2p_l254_9eb1c5a67d_94)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_96 = local_t2p_l254_9eb1c5a67d_94
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_97)
                        if value_98:
                            value_100 = local_t2p_l250_56655f14ae_5.get()
                            _stmt_stack[-1].append(value_100)
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = _Cell("value")
                            _stmt_stack[-1].append(value_102)
                            value_103 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_101, value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = local_t2p_l246_0cb76d6b74_1.get()
                            _stmt_stack[-1].append(value_105)
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = _Cell("value")
                            _stmt_stack[-1].append(value_107)
                            value_108 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_106, value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = _Cell(value_108)
                            _stmt_stack[-1].append(value_109)
                            value_110 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsRemainder_367313____e39256b185(state, value_104, value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = _Cell("BigInt")
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell(True)
                            _stmt_stack[-1].append(value_113)
                            value_114 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_112, value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            with _roots.heap.scope_context:
                                try:
                                    value_118 = 0.0
                                    value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_118,))
                                    value_120 = _Cell(value_119)
                                    value_121 = _Vector([value_120], 1)
                                    local_t2p_l255_f3b5395029_121 = _roots.bind(_Cell(value_121))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_123 = _roots.keep(local_t2p_l255_f3b5395029_121)
                                value_124 = value_123
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = _Cell("BigInt")
                            _stmt_stack[-1].append(value_126)
                            value_127 = _Cell(True)
                            _stmt_stack[-1].append(value_127)
                            value_128 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_115, value_117, value_125, value_126, value_127)
                            _stmt_stack[-1].append(value_128)
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_111, value_129)
                            value_131 = value_130
                            value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_131,))
                            _stmt_stack[-1].append(value_132)
                            value_99 = value_132
                        else:
                            value_133 = local_t2p_l254_9eb1c5a67d_94
                            value_99 = value_133
                        value_134 = _roots.keep(value_99)
                    value_67 = value_134
                else:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_135 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                            _stmt_stack[-1].append(value_135)
                            value_136 = _Cell(value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_136)
                            _stmt_stack[-1].append(value_137)
                            local_t2p_l256_f6bd75e590_137 = value_137
                            _roots.scopes[-1].append(local_t2p_l256_f6bd75e590_137)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_139 = local_t2p_l256_f6bd75e590_137
                            value_140 = _Cell(value_139)
                            _stmt_stack[-1].append(value_140)
                            value_141 = "floatSafeRemainder"
                            value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_141,))
                            _stmt_stack[-1].append(value_142)
                            value_143 = _Cell(value_142)
                            _stmt_stack[-1].append(value_143)
                            value_144 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_140, value_143)
                            _stmt_stack[-1].append(value_144)
                            local_t2p_l257_5f50f1db47_144 = value_144
                            _roots.scopes[-1].append(local_t2p_l257_5f50f1db47_144)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_146 = local_t2p_l256_f6bd75e590_137
                            value_147 = _Cell(value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = local_t2p_l257_5f50f1db47_144
                            value_149 = _Cell(value_148)
                            _stmt_stack[-1].append(value_149)
                            value_150 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_147, value_149)
                            _stmt_stack[-1].append(value_150)
                            local_t2p_l258_e93f55970c_150 = value_150
                            _roots.scopes[-1].append(local_t2p_l258_e93f55970c_150)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_152 = local_t2p_l258_e93f55970c_150
                        value_153 = _Cell(value_152)
                        _stmt_stack[-1].append(value_153)
                        value_154 = local_t2p_l256_f6bd75e590_137
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        value_156 = local_t2p_l257_5f50f1db47_144
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_158 = local_t2p_l250_56655f14ae_5.get()
                                _stmt_stack[-1].append(value_158)
                                value_159 = _Cell(value_158)
                                _stmt_stack[-1].append(value_159)
                                value_160 = _Cell("value")
                                _stmt_stack[-1].append(value_160)
                                value_161 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_159, value_160)
                                _stmt_stack[-1].append(value_161)
                                value_162 = _Cell(value_161)
                                _stmt_stack[-1].append(value_162)
                                value_163 = local_t2p_l246_0cb76d6b74_1.get()
                                _stmt_stack[-1].append(value_163)
                                value_164 = _Cell(value_163)
                                _stmt_stack[-1].append(value_164)
                                value_165 = _Cell("value")
                                _stmt_stack[-1].append(value_165)
                                value_166 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_164, value_165)
                                _stmt_stack[-1].append(value_166)
                                value_167 = _Cell(value_166)
                                _stmt_stack[-1].append(value_167)
                                value_168 = _roots.keep(_Vector([value_162, value_167], 2))
                                local_t2p_l259_a965fa378c_168 = _roots.bind(_Cell(value_168))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_170 = _roots.keep(local_t2p_l259_a965fa378c_168)
                            value_171 = value_170
                        value_172 = _Cell(value_171)
                        _stmt_stack[-1].append(value_172)
                        value_173 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_153, value_155, value_157, value_172)
                        _stmt_stack[-1].append(value_173)
                        value_174 = value_173
                    value_175 = _Cell(value_174)
                    _stmt_stack[-1].append(value_175)
                    value_176 = 0.0
                    value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_176,))
                    _stmt_stack[-1].append(value_177)
                    value_178 = _Cell(value_177)
                    _stmt_stack[-1].append(value_178)
                    value_179 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_175, value_178)
                    value_180 = value_179
                    value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_180,))
                    _stmt_stack[-1].append(value_181)
                    value_67 = value_181
                value_182 = _Cell(value_67)
                _stmt_stack[-1].append(value_182)
                value_183 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_49, value_182)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_184 = local_t2p_l251_ee109d0e5e_9
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_185)
                _stmt_stack[-1].append(value_186)
                value_187 = _Cell(value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_187)
                if value_188:
                    _stmt_stack.append([])
                    try:
                        value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_189)
                        raise _Return(value_189)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_190 = local_t2p_l250_56655f14ae_5.get()
                        _stmt_stack[-1].append(value_190)
                        value_191 = _Cell(value_190)
                        _stmt_stack[-1].append(value_191)
                        value_192 = _Cell("issues")
                        _stmt_stack[-1].append(value_192)
                        value_193 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_191, value_192)
                        _stmt_stack[-1].append(value_193)
                        local_t2p_l260_14554628c3_193 = value_193
                        _roots.scopes[-1].append(local_t2p_l260_14554628c3_193)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_195 = local_t2p_l260_14554628c3_193
                        value_196 = _Cell(value_195)
                        _stmt_stack[-1].append(value_196)
                        value_197 = "push"
                        value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_197,))
                        _stmt_stack[-1].append(value_198)
                        value_199 = _Cell(value_198)
                        _stmt_stack[-1].append(value_199)
                        value_200 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_196, value_199)
                        _stmt_stack[-1].append(value_200)
                        local_t2p_l261_2cf8e99793_200 = value_200
                        _roots.scopes[-1].append(local_t2p_l261_2cf8e99793_200)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_202 = local_t2p_l260_14554628c3_193
                        value_203 = _Cell(value_202)
                        _stmt_stack[-1].append(value_203)
                        value_204 = local_t2p_l261_2cf8e99793_200
                        value_205 = _Cell(value_204)
                        _stmt_stack[-1].append(value_205)
                        value_206 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_203, value_205)
                        _stmt_stack[-1].append(value_206)
                        local_t2p_l262_1a84a42345_206 = value_206
                        _roots.scopes[-1].append(local_t2p_l262_1a84a42345_206)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_208 = local_t2p_l262_1a84a42345_206
                    value_209 = _Cell(value_208)
                    _stmt_stack[-1].append(value_209)
                    value_210 = local_t2p_l260_14554628c3_193
                    value_211 = _Cell(value_210)
                    _stmt_stack[-1].append(value_211)
                    value_212 = local_t2p_l261_2cf8e99793_200
                    value_213 = _Cell(value_212)
                    _stmt_stack[-1].append(value_213)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_214 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_214)
                                    local_t2p_l263_8a9df07565_214 = value_214
                                    _roots.scopes[-1].append(local_t2p_l263_8a9df07565_214)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_216 = local_t2p_l263_8a9df07565_214
                                    value_217 = _Cell(value_216)
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = _Cell("origin")
                                    _stmt_stack[-1].append(value_218)
                                    value_219 = local_t2p_l250_56655f14ae_5.get()
                                    _stmt_stack[-1].append(value_219)
                                    value_220 = _Cell(value_219)
                                    _stmt_stack[-1].append(value_220)
                                    value_221 = _Cell("value")
                                    _stmt_stack[-1].append(value_221)
                                    value_222 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_220, value_221)
                                    _stmt_stack[-1].append(value_222)
                                    value_223 = _Cell(value_222)
                                    _stmt_stack[-1].append(value_223)
                                    value_224 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_223)
                                    value_225 = value_224
                                    value_226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_225,))
                                    _stmt_stack[-1].append(value_226)
                                    value_227 = _Cell(value_226)
                                    _stmt_stack[-1].append(value_227)
                                    value_228 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_217, value_218, value_227)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_229 = local_t2p_l263_8a9df07565_214
                                    value_230 = _Cell(value_229)
                                    _stmt_stack[-1].append(value_230)
                                    value_231 = _Cell("code")
                                    _stmt_stack[-1].append(value_231)
                                    value_232 = "not_multiple_of"
                                    value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_232,))
                                    _stmt_stack[-1].append(value_233)
                                    value_234 = _Cell(value_233)
                                    _stmt_stack[-1].append(value_234)
                                    value_235 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_230, value_231, value_234)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_236 = local_t2p_l263_8a9df07565_214
                                    value_237 = _Cell(value_236)
                                    _stmt_stack[-1].append(value_237)
                                    value_238 = _Cell("divisor")
                                    _stmt_stack[-1].append(value_238)
                                    value_239 = local_t2p_l246_0cb76d6b74_1.get()
                                    _stmt_stack[-1].append(value_239)
                                    value_240 = _Cell(value_239)
                                    _stmt_stack[-1].append(value_240)
                                    value_241 = _Cell("value")
                                    _stmt_stack[-1].append(value_241)
                                    value_242 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_240, value_241)
                                    _stmt_stack[-1].append(value_242)
                                    value_243 = _Cell(value_242)
                                    _stmt_stack[-1].append(value_243)
                                    value_244 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_237, value_238, value_243)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_245 = local_t2p_l263_8a9df07565_214
                                    value_246 = _Cell(value_245)
                                    _stmt_stack[-1].append(value_246)
                                    value_247 = _Cell("input")
                                    _stmt_stack[-1].append(value_247)
                                    value_248 = local_t2p_l250_56655f14ae_5.get()
                                    _stmt_stack[-1].append(value_248)
                                    value_249 = _Cell(value_248)
                                    _stmt_stack[-1].append(value_249)
                                    value_250 = _Cell("value")
                                    _stmt_stack[-1].append(value_250)
                                    value_251 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_249, value_250)
                                    _stmt_stack[-1].append(value_251)
                                    value_252 = _Cell(value_251)
                                    _stmt_stack[-1].append(value_252)
                                    value_253 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_246, value_247, value_252)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_254 = local_t2p_l263_8a9df07565_214
                                    value_255 = _Cell(value_254)
                                    _stmt_stack[-1].append(value_255)
                                    value_256 = _Cell("inst")
                                    _stmt_stack[-1].append(value_256)
                                    value_257 = local_t2p_l245_2dbae27358_0.get()
                                    _stmt_stack[-1].append(value_257)
                                    value_258 = _Cell(value_257)
                                    _stmt_stack[-1].append(value_258)
                                    value_259 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_255, value_256, value_258)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_260 = local_t2p_l263_8a9df07565_214
                                    value_261 = _Cell(value_260)
                                    _stmt_stack[-1].append(value_261)
                                    value_262 = _Cell("continue")
                                    _stmt_stack[-1].append(value_262)
                                    value_263 = local_t2p_l246_0cb76d6b74_1.get()
                                    _stmt_stack[-1].append(value_263)
                                    value_264 = _Cell(value_263)
                                    _stmt_stack[-1].append(value_264)
                                    value_265 = _Cell("abort")
                                    _stmt_stack[-1].append(value_265)
                                    value_266 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_264, value_265)
                                    _stmt_stack[-1].append(value_266)
                                    value_267 = _Cell(value_266)
                                    _stmt_stack[-1].append(value_267)
                                    value_268 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_267)
                                    value_269 = not (value_268)
                                    value_270 = value_269
                                    value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_270,))
                                    _stmt_stack[-1].append(value_271)
                                    value_272 = _Cell(value_271)
                                    _stmt_stack[-1].append(value_272)
                                    value_273 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_261, value_262, value_272)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_274 = local_t2p_l263_8a9df07565_214
                                value_275 = value_274
                            value_276 = _Cell(value_275)
                            _stmt_stack[-1].append(value_276)
                            value_277 = _roots.keep(_Vector([value_276], 1))
                            local_t2p_l264_f5e4a8caf5_277 = _roots.bind(_Cell(value_277))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_279 = _roots.keep(local_t2p_l264_f5e4a8caf5_277)
                        value_280 = value_279
                    value_281 = _Cell(value_280)
                    _stmt_stack[-1].append(value_281)
                    value_282 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_209, value_211, value_213, value_281)
                    _stmt_stack[-1].append(value_282)
                    value_283 = value_282
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_284 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_284)
                raise _Return(value_284)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_46a28455cb = False
def fn____npm_cache_packages_e149b34141797f1bdf_46a28455cb(state, local_t2p_l406_d8306e591d_0, local_t2p_l407_abe4c55afc_1, local_t2p_l408_0278637f05_2, local_t2p_l409_9f61996219_3, local_t2p_l410_988862de5b_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_46a28455cb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_46a28455cb, unit_27fa1200fdb8, unit_34334cf39871, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_cf0af30de88f, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_46a28455cb:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_f as unit_34334cf39871
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_46a28455cb = True
    with state._heap.frame(state, (local_t2p_l406_d8306e591d_0, local_t2p_l407_abe4c55afc_1, local_t2p_l408_0278637f05_2, local_t2p_l409_9f61996219_3, local_t2p_l410_988862de5b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("minimum")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l411_d1da75cbbd_8 = value_8
                _roots.scopes[-1].append(local_t2p_l411_d1da75cbbd_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = _Cell("maximum")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l412_d6f2a82f83_12 = value_12
                _roots.scopes[-1].append(local_t2p_l412_d6f2a82f83_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_14 = state.global____npm_cache_packages_e149b34141797f1bdf_60155db9a6.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("$ZodCheck")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_15, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l413_db0194291d_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l413_db0194291d_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l413_db0194291d_17
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = "init"
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_20, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l414_2e85eb511f_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l414_2e85eb511f_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l413_db0194291d_17
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l414_2e85eb511f_24
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_27, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l415_301f0c8f2d_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l415_301f0c8f2d_30)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = local_t2p_l415_301f0c8f2d_30
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = local_t2p_l413_db0194291d_17
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = local_t2p_l414_2e85eb511f_24
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    with _roots.heap.scope_context:
                        try:
                            value_38 = local_t2p_l409_9f61996219_3.get()
                            value_39 = _Cell(value_38)
                            value_40 = local_t2p_l410_988862de5b_4.get()
                            value_41 = _Cell(value_40)
                            value_42 = _Vector([value_39, value_41], 2)
                            local_t2p_l416_80449e707c_42 = _roots.bind(_Cell(value_42))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_44 = _roots.keep(local_t2p_l416_80449e707c_42)
                        value_45 = value_44
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_33, value_35, value_37, value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = value_47
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell("BIGINT_FORMAT_RANGES")
                _stmt_stack[-1].append(value_53)
                value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_52, value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l410_988862de5b_4.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("format")
                _stmt_stack[-1].append(value_58)
                value_59 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_57, value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_55, value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, value_62)
                _stmt_stack[-1].append(value_63)
                local_t2p_l417_d86c330bbb_63 = _roots.bind(_Cell(value_63))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_65 = local_t2p_l411_d1da75cbbd_8
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l418_86f5d81ddc_66 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_68 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_70 = local_t2p_l417_d86c330bbb_63.get()
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_71, value_72)
                                    _stmt_stack[-1].append(value_73)
                                    local_t2p_l418_86f5d81ddc_66.value = value_73
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_69:
                                if value_69.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l419_2e543eb58d_73 = _roots.bind(_Cell(value_69.value))
                                        with _roots.heap.statement_context:
                                            value_75 = None
                                            try:
                                                try:
                                                    def value_77():
                                                        with _roots.heap.statement_context:
                                                            value_78 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_80 = local_t2p_l417_d86c330bbb_63.get()
                                                                        _stmt_stack[-1].append(value_80)
                                                                        value_81 = _Cell(value_80)
                                                                        _stmt_stack[-1].append(value_81)
                                                                        value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_81)
                                                                except _Thrown as value_79:
                                                                    if value_79.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l420_2323411c5e_82 = _roots.bind(_Cell(value_79.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_79:
                                                                value_78 = value_79
                                                            if not isinstance(value_78, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_78):
                                                                        pass
                                                                except BaseException as value_79:
                                                                    value_78 = value_79
                                                            if value_78 is not None:
                                                                raise value_78
                                                    value_77()
                                                except _Thrown as value_76:
                                                    if value_76.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l421_8683cd7679_83 = _roots.bind(_Cell(value_76.value))
                                                    else:
                                                        raise
                                            except BaseException as value_76:
                                                value_75 = value_76
                                            if not isinstance(value_75, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_75):
                                                        pass
                                                except BaseException as value_76:
                                                    value_75 = value_76
                                            if value_75 is not None:
                                                raise value_75
                                        _stmt_stack.append([])
                                        try:
                                            value_85 = local_t2p_l419_2e543eb58d_73.get()
                                            _stmt_stack[-1].append(value_85)
                                            raise _Thrown("_exception_e18b50ad06c684", value_85, True)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                else:
                                    raise
                        except BaseException as value_69:
                            value_68 = value_69
                        if not isinstance(value_68, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_68):
                                    pass
                            except BaseException as value_69:
                                value_68 = value_69
                        if value_68 is not None:
                            raise value_68
                    value_86 = local_t2p_l418_86f5d81ddc_66.get()
                    _stmt_stack[-1].append(value_86)
                    value_87 = value_86
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_66, value_88)
            with _roots.heap.statement_context:
                value_90 = local_t2p_l412_d6f2a82f83_12
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l422_e0d8907585_91 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_93 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_95 = local_t2p_l417_d86c330bbb_63.get()
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_96, value_97)
                                    _stmt_stack[-1].append(value_98)
                                    local_t2p_l422_e0d8907585_91.value = value_98
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_94:
                                if value_94.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l423_fc274b76e1_98 = _roots.bind(_Cell(value_94.value))
                                        with _roots.heap.statement_context:
                                            value_100 = None
                                            try:
                                                try:
                                                    def value_102():
                                                        with _roots.heap.statement_context:
                                                            value_103 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_105 = local_t2p_l417_d86c330bbb_63.get()
                                                                        _stmt_stack[-1].append(value_105)
                                                                        value_106 = _Cell(value_105)
                                                                        _stmt_stack[-1].append(value_106)
                                                                        value_107 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_106)
                                                                except _Thrown as value_104:
                                                                    if value_104.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l424_7b20a309d4_107 = _roots.bind(_Cell(value_104.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_104:
                                                                value_103 = value_104
                                                            if not isinstance(value_103, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_103):
                                                                        pass
                                                                except BaseException as value_104:
                                                                    value_103 = value_104
                                                            if value_103 is not None:
                                                                raise value_103
                                                    value_102()
                                                except _Thrown as value_101:
                                                    if value_101.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l425_ecf64a3b95_108 = _roots.bind(_Cell(value_101.value))
                                                    else:
                                                        raise
                                            except BaseException as value_101:
                                                value_100 = value_101
                                            if not isinstance(value_100, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_100):
                                                        pass
                                                except BaseException as value_101:
                                                    value_100 = value_101
                                            if value_100 is not None:
                                                raise value_100
                                        _stmt_stack.append([])
                                        try:
                                            value_110 = local_t2p_l423_fc274b76e1_98.get()
                                            _stmt_stack[-1].append(value_110)
                                            raise _Thrown("_exception_e18b50ad06c684", value_110, True)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                else:
                                    raise
                        except BaseException as value_94:
                            value_93 = value_94
                        if not isinstance(value_93, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_93):
                                    pass
                            except BaseException as value_94:
                                value_93 = value_94
                        if value_93 is not None:
                            raise value_93
                    value_111 = local_t2p_l422_e0d8907585_91.get()
                    _stmt_stack[-1].append(value_111)
                    value_112 = value_111
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_91, value_113)
            _stmt_stack.append([])
            try:
                value_115 = local_t2p_l417_d86c330bbb_63.get()
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(2.0)
                _stmt_stack[-1].append(value_117)
                value_118 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d(state, value_116, value_117)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_119 = local_t2p_l409_9f61996219_3.get()
                        _stmt_stack[-1].append(value_119)
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell("_zod")
                        _stmt_stack[-1].append(value_121)
                        value_122 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_120, value_121)
                        _stmt_stack[-1].append(value_122)
                        local_t2p_l426_7af04a8f4d_122 = value_122
                        _roots.scopes[-1].append(local_t2p_l426_7af04a8f4d_122)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_124 = "check"
                        value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_124,))
                        local_t2p_l427_7597dba74e_125 = value_125
                        _roots.scopes[-1].append(local_t2p_l427_7597dba74e_125)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_127 = _Cell("")
                            _stmt_stack[-1].append(value_127)
                            value_128 = _Cell(1.0)
                            _stmt_stack[-1].append(value_128)
                            value_129 = _Cell("(payload) => {\n        const input = payload.value;\n        if (input < minimum) {\n            payload.issues.push({\n                origin: \"bigint\",\n                input,\n                code: \"too_small\",\n                minimum: minimum,\n                inclusive: true,\n                inst,\n                continue: !def.abort,\n            });\n        }\n        if (input > maximum) {\n            payload.issues.push({\n                origin: \"bigint\",\n                input,\n                code: \"too_big\",\n                maximum,\n                inclusive: true,\n                inst,\n                continue: !def.abort,\n            });\n        }\n    }")
                            _stmt_stack[-1].append(value_129)
                            value_130 = _Cell(False)
                            _stmt_stack[-1].append(value_130)
                            value_131 = _Cell(True)
                            _stmt_stack[-1].append(value_131)
                            value_132 = local_t2p_l409_9f61996219_3.get()
                            _stmt_stack[-1].append(value_132)
                            value_133 = _Cell(value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = local_t2p_l410_988862de5b_4.get()
                            _stmt_stack[-1].append(value_134)
                            value_135 = _Cell(value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = local_t2p_l411_d1da75cbbd_8
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = local_t2p_l412_d6f2a82f83_12
                            value_139 = _Cell(value_138)
                            _stmt_stack[-1].append(value_139)
                            def value_140(capture0, capture1, capture2, capture3):
                                def invoke(argument4, argument5, argument6, argument7):
                                    return unit_34334cf39871.fn____npm_cache_packages_e149b34141797f1bdf_bdbc0a17fb(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                def clone():
                                    value_141 = capture0.get()
                                    value_142 = _storage._copy_e18b50ad06c684(value_141, True)
                                    value_143 = _Cell(value_142)
                                    value_144 = capture1.get()
                                    value_145 = _storage._copy_e18b50ad06c684(value_144, True)
                                    value_146 = _Cell(value_145)
                                    value_147 = capture2.get()
                                    value_148 = _Cell(value_147)
                                    value_149 = capture3.get()
                                    value_150 = _Cell(value_149)
                                    return value_140(value_143, value_146, value_148, value_150)
                                return _Function(unit_34334cf39871.fn____npm_cache_packages_e149b34141797f1bdf_bdbc0a17fb, invoke, clone, state._function_code(unit_34334cf39871.fn____npm_cache_packages_e149b34141797f1bdf_bdbc0a17fb), (state, capture0, capture1, capture2, capture3,))
                            value_151 = _roots.keep(value_140(value_133, value_135, value_137, value_139))
                            value_152 = _Cell(value_151)
                            _stmt_stack[-1].append(value_152)
                            value_153 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_127, value_128, value_129, value_130, value_131, value_152)
                            _stmt_stack[-1].append(value_153)
                            local_t2p_l428_bb839307d8_153 = value_153
                            _roots.scopes[-1].append(local_t2p_l428_bb839307d8_153)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_155 = local_t2p_l426_7af04a8f4d_122
                            value_156 = _Cell(value_155)
                            _stmt_stack[-1].append(value_156)
                            value_157 = local_t2p_l427_7597dba74e_125
                            value_158 = _Cell(value_157)
                            _stmt_stack[-1].append(value_158)
                            value_159 = local_t2p_l428_bb839307d8_153
                            value_160 = _Cell(value_159)
                            _stmt_stack[-1].append(value_160)
                            value_161 = _Cell(True)
                            _stmt_stack[-1].append(value_161)
                            value_162 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_156, value_158, value_160, value_161)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_163 = local_t2p_l428_bb839307d8_153
                        value_164 = value_163
                    value_165 = _roots.keep(value_164)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_166)
                raise _Return(value_166)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ac6c080965 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ac6c080965(state, local_t2p_l763_8a8c0ae1d2_0, local_t2p_l764_cc48d4c60a_1, local_t2p_l765_375e29e749_2, local_t2p_l766_b9767ceb6a_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ac6c080965"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ac6c080965, unit_782ed6e3d340
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ac6c080965:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_5 as unit_782ed6e3d340
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ac6c080965 = True
    with state._heap.frame(state, (local_t2p_l763_8a8c0ae1d2_0, local_t2p_l764_cc48d4c60a_1, local_t2p_l765_375e29e749_2, local_t2p_l766_b9767ceb6a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l766_b9767ceb6a_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l763_8a8c0ae1d2_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l764_cc48d4c60a_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_782ed6e3d340.fn____npm_cache_packages_e149b34141797f1bdf_58a890bdbc(state, value_6, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7b4600e388 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7b4600e388(state, local_t2p_l814_96e50a172b_0, local_t2p_l815_2b5c5f8886_1, local_t2p_l816_7a38bb7514_2, local_t2p_l817_3c945fe32a_3, local_t2p_l818_9c61db4393_4, local_t2p_l819_ac1b72ef0e_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7b4600e388"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7b4600e388, unit_c5fed1039dd5, unit_fe3700ffc78b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7b4600e388:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_9 as unit_fe3700ffc78b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7b4600e388 = True
    with state._heap.frame(state, (local_t2p_l814_96e50a172b_0, local_t2p_l815_2b5c5f8886_1, local_t2p_l816_7a38bb7514_2, local_t2p_l817_3c945fe32a_3, local_t2p_l818_9c61db4393_4, local_t2p_l819_ac1b72ef0e_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l814_96e50a172b_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l815_2b5c5f8886_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l819_ac1b72ef0e_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l816_7a38bb7514_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l817_3c945fe32a_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l819_ac1b72ef0e_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fe3700ffc78b.fn____npm_cache_packages_e149b34141797f1bdf_67d14847ba(state, value_8, value_10, value_12, value_14, value_16, value_21)
                _stmt_stack[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0fc43b1294 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0fc43b1294(state, local_t2p_l979_34bd622c05_0, local_t2p_l980_a8ab78fe8b_1, local_t2p_l981_fdcc19d9fb_2, local_t2p_l982_9f3ce3e41f_3, local_t2p_l983_a39571ced0_4, local_t2p_l984_4cbc439eff_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0fc43b1294"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0fc43b1294, unit_782ed6e3d340, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0fc43b1294:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_5 as unit_782ed6e3d340
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0fc43b1294 = True
    with state._heap.frame(state, (local_t2p_l979_34bd622c05_0, local_t2p_l980_a8ab78fe8b_1, local_t2p_l981_fdcc19d9fb_2, local_t2p_l982_9f3ce3e41f_3, local_t2p_l983_a39571ced0_4, local_t2p_l984_4cbc439eff_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l979_34bd622c05_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l980_a8ab78fe8b_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l984_4cbc439eff_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l981_fdcc19d9fb_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l982_9f3ce3e41f_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l984_4cbc439eff_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_782ed6e3d340.fn____npm_cache_packages_e149b34141797f1bdf_c43b29e8e7(state, value_8, value_10, value_12, value_14, value_16, value_21)
                _stmt_stack[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2f97a4b9b1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2f97a4b9b1(state, local_t2p_l1015_0e45ce844a_0, local_t2p_l1016_c31e294762_1, local_t2p_l1017_9476119c8e_2, local_t2p_l1018_14cb2ba68c_3, local_t2p_l1019_ac9ed1027f_4, local_t2p_l1020_1030a3f7bd_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2f97a4b9b1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2f97a4b9b1, unit_19a025ef17d0, unit_232313f05355, unit_8bbb157562b1, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2f97a4b9b1:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_d as unit_19a025ef17d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2f97a4b9b1 = True
    with state._heap.frame(state, (local_t2p_l1015_0e45ce844a_0, local_t2p_l1016_c31e294762_1, local_t2p_l1017_9476119c8e_2, local_t2p_l1018_14cb2ba68c_3, local_t2p_l1019_ac9ed1027f_4, local_t2p_l1020_1030a3f7bd_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_checks_js:16546")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("handleCheckPropertyResult")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(3.0)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("function handleCheckPropertyResult(result, payload, property) {\n    if (result.issues.length) {\n        payload.issues.push(...util.prefixIssues(property, result.issues));\n    }\n}")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                def value_13():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_19a025ef17d0.fn____npm_cache_packages_e149b34141797f1bdf_b2ed4a8946(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_13()
                    return _Function(unit_19a025ef17d0.fn____npm_cache_packages_e149b34141797f1bdf_b2ed4a8946, invoke, clone, state._function_code(unit_19a025ef17d0.fn____npm_cache_packages_e149b34141797f1bdf_b2ed4a8946), (state, ))
                value_14 = _roots.keep(value_13())
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_7, value_8, value_9, value_10, value_11, value_12, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l1020_1030a3f7bd_5.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l1016_c31e294762_1.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l1015_0e45ce844a_0.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("property")
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_25, value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _roots.keep(_Vector([value_21, value_23, value_28], 3))
                        local_t2p_l1021_4bcb4f8976_29 = _roots.bind(_Cell(value_29))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_31 = _roots.keep(local_t2p_l1021_4bcb4f8976_29)
                    value_32 = value_31
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("handleCheckPropertyResult")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(True)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_17, value_19, value_33, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                _roots.operands[0].append(value_36)
                return value_36
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dd14691245 = False
def fn____npm_cache_packages_e149b34141797f1bdf_dd14691245(state, local_t2p_l1063_0832bcb60b_0, local_t2p_l1064_86bb99a3f7_1, local_t2p_l1065_b6437e2bdf_2, local_t2p_l1066_a9cef2f0ee_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dd14691245"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dd14691245, unit_c145ccf070f2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dd14691245:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_b as unit_c145ccf070f2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dd14691245 = True
    with state._heap.frame(state, (local_t2p_l1063_0832bcb60b_0, local_t2p_l1064_86bb99a3f7_1, local_t2p_l1065_b6437e2bdf_2, local_t2p_l1066_a9cef2f0ee_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1066_a9cef2f0ee_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1063_0832bcb60b_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1064_86bb99a3f7_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1066_a9cef2f0ee_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1066_a9cef2f0ee_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_c145ccf070f2.fn____npm_cache_packages_e149b34141797f1bdf_0bb9e73834(state, value_6, value_8, value_10, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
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
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodCheckBigIntFormat")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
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
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodCheckMaxSize")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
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
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodCheckOverwrite")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
