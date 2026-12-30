# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_414efc48d3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_414efc48d3(state, local_t2p_l76_7abea40ec6_0, local_t2p_l77_93acd82ba8_1, local_t2p_l78_74f2c69a00_2, local_t2p_l79_e582939d8a_3, local_t2p_l80_57d75c6e32_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_414efc48d3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_414efc48d3, unit_232313f05355, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e027055a89dc, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_414efc48d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_1 as unit_e027055a89dc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_414efc48d3 = True
    with state._heap.frame(state, (local_t2p_l76_7abea40ec6_0, local_t2p_l77_93acd82ba8_1, local_t2p_l78_74f2c69a00_2, local_t2p_l79_e582939d8a_3, local_t2p_l80_57d75c6e32_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("type")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l81_ac80d6242e_8 = value_8
                _roots.scopes[-1].append(local_t2p_l81_ac80d6242e_8)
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
                value_10 = local_t2p_l79_e582939d8a_3.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_11, value_13)
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_17)
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = "z"
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                        _stmt_stack[-1].append(value_20)
                        raise _Return(value_20)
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
                value_21 = local_t2p_l81_ac80d6242e_8
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l79_e582939d8a_3.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_24)
                value_26 = value_25
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_28)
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
                value_30 = local_t2p_l81_ac80d6242e_8
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = "object"
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_33, value_36)
                value_38 = not (value_37)
                value_39 = value_38
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_39,))
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_41)
                if value_42:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_43 = _Cell("raw")
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(False)
                            _stmt_stack[-1].append(value_44)
                            value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_43, value_44)
                            _stmt_stack[-1].append(value_45)
                            local_t2p_l82_620cd159b2_45 = value_45
                            _roots.scopes[-1].append(local_t2p_l82_620cd159b2_45)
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
                                    value_47 = local_t2p_l81_ac80d6242e_8
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = "number"
                                    value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_50, value_53)
                                    value_55 = value_54
                                    value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_55,))
                                    _stmt_stack[-1].append(value_56)
                                    local_t2p_l83_8862fa430a_56 = value_56
                                    _roots.scopes[-1].append(local_t2p_l83_8862fa430a_56)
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
                                value_58 = local_t2p_l83_8862fa430a_56
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_59)
                                if value_60:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_62 = _Cell("Number")
                                            _stmt_stack[-1].append(value_62)
                                            value_63 = _Cell(True)
                                            _stmt_stack[-1].append(value_63)
                                            value_64 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_62, value_63)
                                            _stmt_stack[-1].append(value_64)
                                            local_t2p_l84_b80febd6a6_64 = value_64
                                            _roots.scopes[-1].append(local_t2p_l84_b80febd6a6_64)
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
                                            value_66 = local_t2p_l84_b80febd6a6_64
                                            value_67 = _Cell(value_66)
                                            _stmt_stack[-1].append(value_67)
                                            value_68 = "isNaN"
                                            value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                                            _stmt_stack[-1].append(value_69)
                                            value_70 = _Cell(value_69)
                                            _stmt_stack[-1].append(value_70)
                                            value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_67, value_70)
                                            _stmt_stack[-1].append(value_71)
                                            local_t2p_l85_d19e62c43f_71 = value_71
                                            _roots.scopes[-1].append(local_t2p_l85_d19e62c43f_71)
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
                                            value_73 = local_t2p_l84_b80febd6a6_64
                                            value_74 = _Cell(value_73)
                                            _stmt_stack[-1].append(value_74)
                                            value_75 = local_t2p_l85_d19e62c43f_71
                                            value_76 = _Cell(value_75)
                                            _stmt_stack[-1].append(value_76)
                                            value_77 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_74, value_76)
                                            _stmt_stack[-1].append(value_77)
                                            local_t2p_l86_e42fdd540d_77 = value_77
                                            _roots.scopes[-1].append(local_t2p_l86_e42fdd540d_77)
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
                                        value_79 = local_t2p_l86_e42fdd540d_77
                                        value_80 = _Cell(value_79)
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = local_t2p_l84_b80febd6a6_64
                                        value_82 = _Cell(value_81)
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = local_t2p_l85_d19e62c43f_71
                                        value_84 = _Cell(value_83)
                                        _stmt_stack[-1].append(value_84)
                                        def value_85():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_86 = local_t2p_l79_e582939d8a_3.get()
                                                    value_87 = _Cell(value_86)
                                                    value_88 = _Vector([value_87], 1)
                                                    local_t2p_l87_b8501ed3b0_88 = _roots.bind(_Cell(value_88))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_90 = _roots.keep(local_t2p_l87_b8501ed3b0_88)
                                                value_91 = value_90
                                            return value_91
                                        value_92 = _roots.keep(value_85())
                                        value_93 = _Cell(value_92)
                                        _stmt_stack[-1].append(value_93)
                                        value_94 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_80, value_82, value_84, value_93)
                                        _stmt_stack[-1].append(value_94)
                                        value_95 = value_94
                                    value_61 = value_95
                                else:
                                    value_96 = local_t2p_l83_8862fa430a_56
                                    value_61 = value_96
                                value_97 = _roots.keep(value_61)
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_98)
                            if value_99:
                                _stmt_stack.append([])
                                try:
                                    value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                    _stmt_stack[-1].append(value_100)
                                    raise _Return(value_100)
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
                            value_101 = local_t2p_l82_620cd159b2_45
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = _Cell("String")
                            _stmt_stack[-1].append(value_103)
                            value_104 = _Cell(True)
                            _stmt_stack[-1].append(value_104)
                            value_105 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_103, value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            with _roots.heap.scope_context:
                                try:
                                    value_109 = local_t2p_l79_e582939d8a_3.get()
                                    value_110 = _Cell(value_109)
                                    value_111 = _Vector([value_110], 1)
                                    local_t2p_l88_53a4f681e3_111 = _roots.bind(_Cell(value_111))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_113 = _roots.keep(local_t2p_l88_53a4f681e3_111)
                                value_114 = value_113
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = _Cell("String")
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(True)
                            _stmt_stack[-1].append(value_117)
                            value_118 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_106, value_108, value_115, value_116, value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_102, value_119)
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
                            value_121 = ""
                            value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_121,))
                            _stmt_stack[-1].append(value_122)
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = local_t2p_l81_ac80d6242e_8
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_125)
                            _stmt_stack[-1].append(value_126)
                            value_127 = _Cell(value_126)
                            _stmt_stack[-1].append(value_127)
                            value_128 = 0.0
                            value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_128,))
                            _stmt_stack[-1].append(value_129)
                            value_130 = _Cell(value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_127, value_130)
                            _stmt_stack[-1].append(value_131)
                            value_132 = _Cell(value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = ""
                            value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_135,))
                            _stmt_stack[-1].append(value_136)
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_134, value_137)
                            _stmt_stack[-1].append(value_138)
                            value_139 = _Cell(value_138)
                            _stmt_stack[-1].append(value_139)
                            value_140 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_123, value_139)
                            _stmt_stack[-1].append(value_140)
                            value_141 = _Cell(value_140)
                            _stmt_stack[-1].append(value_141)
                            value_142 = local_t2p_l82_620cd159b2_45
                            value_143 = _Cell(value_142)
                            _stmt_stack[-1].append(value_143)
                            value_144 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = _Cell(value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = _Cell("length")
                            _stmt_stack[-1].append(value_146)
                            value_147 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_145, value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = _Cell(value_147)
                            _stmt_stack[-1].append(value_148)
                            value_149 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_148)
                            _stmt_stack[-1].append(value_149)
                            value_150 = _Cell(value_149)
                            _stmt_stack[-1].append(value_150)
                            value_151 = ":"
                            value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_151,))
                            _stmt_stack[-1].append(value_152)
                            value_153 = _Cell(value_152)
                            _stmt_stack[-1].append(value_153)
                            value_154 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_150, value_153)
                            _stmt_stack[-1].append(value_154)
                            value_155 = _Cell(value_154)
                            _stmt_stack[-1].append(value_155)
                            value_156 = local_t2p_l82_620cd159b2_45
                            value_157 = _Cell(value_156)
                            _stmt_stack[-1].append(value_157)
                            value_158 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_157)
                            _stmt_stack[-1].append(value_158)
                            value_159 = _Cell(value_158)
                            _stmt_stack[-1].append(value_159)
                            value_160 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_159)
                            _stmt_stack[-1].append(value_160)
                            value_161 = _Cell(value_160)
                            _stmt_stack[-1].append(value_161)
                            value_162 = ""
                            value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_162,))
                            _stmt_stack[-1].append(value_163)
                            value_164 = _Cell(value_163)
                            _stmt_stack[-1].append(value_164)
                            value_165 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_161, value_164)
                            _stmt_stack[-1].append(value_165)
                            value_166 = _Cell(value_165)
                            _stmt_stack[-1].append(value_166)
                            value_167 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_155, value_166)
                            _stmt_stack[-1].append(value_167)
                            value_168 = _Cell(value_167)
                            _stmt_stack[-1].append(value_168)
                            value_169 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_141, value_168)
                            _stmt_stack[-1].append(value_169)
                            raise _Return(value_169)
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
                    try:
                        value_170 = local_t2p_l80_57d75c6e32_4.get()
                        local_t2p_l89_8ab40717a2_170 = value_170
                        _roots.scopes[-1].append(local_t2p_l89_8ab40717a2_170)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_172 = local_t2p_l89_8ab40717a2_170
                        value_173 = _Cell(value_172)
                        _stmt_stack[-1].append(value_173)
                        value_174 = "has"
                        value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_174,))
                        _stmt_stack[-1].append(value_175)
                        value_176 = _Cell(value_175)
                        _stmt_stack[-1].append(value_176)
                        value_177 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_173, value_176)
                        _stmt_stack[-1].append(value_177)
                        local_t2p_l90_7eadb0def4_177 = value_177
                        _roots.scopes[-1].append(local_t2p_l90_7eadb0def4_177)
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
                        value_179 = local_t2p_l89_8ab40717a2_170
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        value_181 = local_t2p_l90_7eadb0def4_177
                        value_182 = _Cell(value_181)
                        _stmt_stack[-1].append(value_182)
                        value_183 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_180, value_182)
                        _stmt_stack[-1].append(value_183)
                        local_t2p_l91_73f9084c56_183 = value_183
                        _roots.scopes[-1].append(local_t2p_l91_73f9084c56_183)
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
                    value_185 = local_t2p_l91_73f9084c56_183
                    value_186 = _Cell(value_185)
                    _stmt_stack[-1].append(value_186)
                    value_187 = local_t2p_l89_8ab40717a2_170
                    value_188 = _Cell(value_187)
                    _stmt_stack[-1].append(value_188)
                    value_189 = local_t2p_l90_7eadb0def4_177
                    value_190 = _Cell(value_189)
                    _stmt_stack[-1].append(value_190)
                    with _roots.heap.scope_context:
                        try:
                            value_191 = local_t2p_l79_e582939d8a_3.get()
                            value_192 = _Cell(value_191)
                            value_193 = _Vector([value_192], 1)
                            local_t2p_l92_887e886a3b_193 = _roots.bind(_Cell(value_193))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_195 = _roots.keep(local_t2p_l92_887e886a3b_193)
                        value_196 = value_195
                    value_197 = _Cell(value_196)
                    _stmt_stack[-1].append(value_197)
                    value_198 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_186, value_188, value_190, value_197)
                    _stmt_stack[-1].append(value_198)
                    value_199 = value_198
                value_200 = _Cell(value_199)
                _stmt_stack[-1].append(value_200)
                value_201 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_200)
                if value_201:
                    _stmt_stack.append([])
                    try:
                        value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_202)
                        raise _Return(value_202)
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
                    try:
                        value_203 = local_t2p_l80_57d75c6e32_4.get()
                        local_t2p_l93_bae8f70828_203 = value_203
                        _roots.scopes[-1].append(local_t2p_l93_bae8f70828_203)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_205 = local_t2p_l93_bae8f70828_203
                        value_206 = _Cell(value_205)
                        _stmt_stack[-1].append(value_206)
                        value_207 = "add"
                        value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_207,))
                        _stmt_stack[-1].append(value_208)
                        value_209 = _Cell(value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_206, value_209)
                        _stmt_stack[-1].append(value_210)
                        local_t2p_l94_457d2acd90_210 = value_210
                        _roots.scopes[-1].append(local_t2p_l94_457d2acd90_210)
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
                        value_212 = local_t2p_l93_bae8f70828_203
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = local_t2p_l94_457d2acd90_210
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        value_216 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_213, value_215)
                        _stmt_stack[-1].append(value_216)
                        local_t2p_l95_83189293b8_216 = value_216
                        _roots.scopes[-1].append(local_t2p_l95_83189293b8_216)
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
                    value_218 = local_t2p_l95_83189293b8_216
                    value_219 = _Cell(value_218)
                    _stmt_stack[-1].append(value_219)
                    value_220 = local_t2p_l93_bae8f70828_203
                    value_221 = _Cell(value_220)
                    _stmt_stack[-1].append(value_221)
                    value_222 = local_t2p_l94_457d2acd90_210
                    value_223 = _Cell(value_222)
                    _stmt_stack[-1].append(value_223)
                    with _roots.heap.scope_context:
                        try:
                            value_224 = local_t2p_l79_e582939d8a_3.get()
                            value_225 = _Cell(value_224)
                            value_226 = _Vector([value_225], 1)
                            local_t2p_l96_15cb31a92e_226 = _roots.bind(_Cell(value_226))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_228 = _roots.keep(local_t2p_l96_15cb31a92e_226)
                        value_229 = value_228
                    value_230 = _Cell(value_229)
                    _stmt_stack[-1].append(value_230)
                    value_231 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_219, value_221, value_223, value_230)
                    _stmt_stack[-1].append(value_231)
                    value_232 = value_231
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
                value_233 = None
                try:
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_235 = _Cell("keys")
                                _stmt_stack[-1].append(value_235)
                                value_236 = _Cell(False)
                                _stmt_stack[-1].append(value_236)
                                value_237 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_235, value_236)
                                _stmt_stack[-1].append(value_237)
                                local_t2p_l97_710aa6b62f_237 = value_237
                                _roots.scopes[-1].append(local_t2p_l97_710aa6b62f_237)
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
                                value_239 = _Cell("parts")
                                _stmt_stack[-1].append(value_239)
                                value_240 = _Cell(False)
                                _stmt_stack[-1].append(value_240)
                                value_241 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_239, value_240)
                                _stmt_stack[-1].append(value_241)
                                local_t2p_l98_fb80d8a83a_241 = _roots.bind(_Cell(value_241))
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
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_243 = _Cell("Array")
                                        _stmt_stack[-1].append(value_243)
                                        value_244 = _Cell(True)
                                        _stmt_stack[-1].append(value_244)
                                        value_245 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_243, value_244)
                                        _stmt_stack[-1].append(value_245)
                                        local_t2p_l99_92f082e013_245 = value_245
                                        _roots.scopes[-1].append(local_t2p_l99_92f082e013_245)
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
                                        value_247 = local_t2p_l99_92f082e013_245
                                        value_248 = _Cell(value_247)
                                        _stmt_stack[-1].append(value_248)
                                        value_249 = "isArray"
                                        value_250 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_249,))
                                        _stmt_stack[-1].append(value_250)
                                        value_251 = _Cell(value_250)
                                        _stmt_stack[-1].append(value_251)
                                        value_252 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_248, value_251)
                                        _stmt_stack[-1].append(value_252)
                                        local_t2p_l100_b145b592de_252 = value_252
                                        _roots.scopes[-1].append(local_t2p_l100_b145b592de_252)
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
                                        value_254 = local_t2p_l99_92f082e013_245
                                        value_255 = _Cell(value_254)
                                        _stmt_stack[-1].append(value_255)
                                        value_256 = local_t2p_l100_b145b592de_252
                                        value_257 = _Cell(value_256)
                                        _stmt_stack[-1].append(value_257)
                                        value_258 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_255, value_257)
                                        _stmt_stack[-1].append(value_258)
                                        local_t2p_l101_11840e347f_258 = value_258
                                        _roots.scopes[-1].append(local_t2p_l101_11840e347f_258)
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
                                    value_260 = local_t2p_l101_11840e347f_258
                                    value_261 = _Cell(value_260)
                                    _stmt_stack[-1].append(value_261)
                                    value_262 = local_t2p_l99_92f082e013_245
                                    value_263 = _Cell(value_262)
                                    _stmt_stack[-1].append(value_263)
                                    value_264 = local_t2p_l100_b145b592de_252
                                    value_265 = _Cell(value_264)
                                    _stmt_stack[-1].append(value_265)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_266 = local_t2p_l79_e582939d8a_3.get()
                                            value_267 = _Cell(value_266)
                                            value_268 = _Vector([value_267], 1)
                                            local_t2p_l102_cfdbf1cea5_268 = _roots.bind(_Cell(value_268))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_270 = _roots.keep(local_t2p_l102_cfdbf1cea5_268)
                                        value_271 = value_270
                                    value_272 = _Cell(value_271)
                                    _stmt_stack[-1].append(value_272)
                                    value_273 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_261, value_263, value_265, value_272)
                                    _stmt_stack[-1].append(value_273)
                                    value_274 = value_273
                                value_275 = _Cell(value_274)
                                _stmt_stack[-1].append(value_275)
                                value_276 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_275)
                                if value_276:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_277 = _Cell("parts")
                                            _stmt_stack[-1].append(value_277)
                                            value_278 = _Cell(False)
                                            _stmt_stack[-1].append(value_278)
                                            value_279 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_277, value_278)
                                            _stmt_stack[-1].append(value_279)
                                            local_t2p_l103_c6600a5705_279 = _roots.bind(_Cell(value_279))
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
                                            value_281 = local_t2p_l103_c6600a5705_279.get()
                                            _stmt_stack[-1].append(value_281)
                                            value_282 = _Cell(value_281)
                                            _stmt_stack[-1].append(value_282)
                                            def value_283():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_284 = _Vector([], 0)
                                                        local_t2p_l104_7e36effbcb_284 = _roots.bind(_Cell(value_284))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_286 = _roots.keep(local_t2p_l104_7e36effbcb_284)
                                                    value_287 = value_286
                                                return value_287
                                            value_288 = _roots.keep(value_283())
                                            value_289 = _Cell(value_288)
                                            _stmt_stack[-1].append(value_289)
                                            value_290 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_289)
                                            _stmt_stack[-1].append(value_290)
                                            value_291 = _Cell(value_290)
                                            _stmt_stack[-1].append(value_291)
                                            value_292 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_282, value_291)
                                        with _roots.heap.statement_context:
                                            def value_293():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_294 = local_t2p_l79_e582939d8a_3.get()
                                                        _stmt_stack[-1].append(value_294)
                                                        value_295 = _Cell(value_294)
                                                        _stmt_stack[-1].append(value_295)
                                                        value_296 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_295)
                                                        _stmt_stack[-1].append(value_296)
                                                        local_t2p_l105_94afa48e74_296 = value_296
                                                        _roots.scopes[-1].append(local_t2p_l105_94afa48e74_296)
                                                    with _roots.heap.statement_context:
                                                        value_298 = local_t2p_l105_94afa48e74_296
                                                        value_299 = _Cell(value_298)
                                                        _stmt_stack[-1].append(value_299)
                                                        value_300 = _Cell(0.0)
                                                        _stmt_stack[-1].append(value_300)
                                                        value_301 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_299, value_300)
                                                        local_t2p_l106_ce297db04e_301 = value_301
                                                    with _roots.heap.statement_context:
                                                        value_303 = None
                                                        try:
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    while True:
                                                                        try:
                                                                            value_305 = local_t2p_l106_ce297db04e_301
                                                                            value_306 = value_305 >= 0.0
                                                                            value_307 = value_306
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        if not value_307:
                                                                            break
                                                                        try:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_308 = local_t2p_l105_94afa48e74_296
                                                                                    value_309 = _Cell(value_308)
                                                                                    _stmt_stack[-1].append(value_309)
                                                                                    value_310 = local_t2p_l106_ce297db04e_301
                                                                                    value_311 = _Cell(value_310)
                                                                                    _stmt_stack[-1].append(value_311)
                                                                                    value_312 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_309, value_311)
                                                                                    _stmt_stack[-1].append(value_312)
                                                                                    local_t2p_l107_4e12ac27c8_312 = value_312
                                                                                    _roots.scopes[-1].append(local_t2p_l107_4e12ac27c8_312)
                                                                                with _roots.heap.statement_context:
                                                                                    value_314 = _Cell("key")
                                                                                    _stmt_stack[-1].append(value_314)
                                                                                    value_315 = _Cell(False)
                                                                                    _stmt_stack[-1].append(value_315)
                                                                                    value_316 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_314, value_315)
                                                                                    _stmt_stack[-1].append(value_316)
                                                                                    local_t2p_l108_d9cd7b3475_316 = _roots.bind(_Cell(value_316))
                                                                                with _roots.heap.statement_context:
                                                                                    value_318 = local_t2p_l108_d9cd7b3475_316.get()
                                                                                    _stmt_stack[-1].append(value_318)
                                                                                    value_319 = _Cell(value_318)
                                                                                    _stmt_stack[-1].append(value_319)
                                                                                    value_320 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:6138")
                                                                                    _stmt_stack[-1].append(value_320)
                                                                                    value_321 = _Cell("canonicalKey")
                                                                                    _stmt_stack[-1].append(value_321)
                                                                                    value_322 = _Cell(2.0)
                                                                                    _stmt_stack[-1].append(value_322)
                                                                                    value_323 = _Cell("function canonicalKey(value, seen) {\n    if (value === null)\n        return \"z\";\n    const type = typeof value;\n    if (type !== \"object\") {\n        if (type === \"number\" && Number.isNaN(value))\n            return null;\n        const raw = String(value);\n        return `${type[0]}${raw.length}:${raw}`;\n    }\n    if (seen.has(value))\n        return null;\n    seen.add(value);\n    try {\n        if (Array.isArray(value)) {\n            const parts = [];\n            for (const item of value) {\n                const key = canonicalKey(item, seen);\n                if (key === null)\n                    return null;\n                parts.push(key);\n            }\n            return `a${parts.length}:[${parts.join(\",\")}]`;\n        }\n        const keys = Object.keys(value).sort();\n        const parts = [];\n        for (const k of keys) {\n            const key = canonicalKey(value[k], seen);\n            if (key === null)\n                return null;\n            parts.push(`${k.length}:${k}=${key}`);\n        }\n        return `o${parts.length}:{${parts.join(\",\")}}`;\n    }\n    finally {\n        seen.delete(value);\n    }\n}")
                                                                                    _stmt_stack[-1].append(value_323)
                                                                                    value_324 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_324)
                                                                                    value_325 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_325)
                                                                                    def value_326():
                                                                                        def invoke(argument0, argument1, argument2, argument3):
                                                                                            return unit_e027055a89dc.fn____npm_cache_packages_e149b34141797f1bdf_a35a2c82f8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                                        def clone():
                                                                                            return value_326()
                                                                                        return _Function(unit_e027055a89dc.fn____npm_cache_packages_e149b34141797f1bdf_a35a2c82f8, invoke, clone, state._function_code(unit_e027055a89dc.fn____npm_cache_packages_e149b34141797f1bdf_a35a2c82f8), (state, ))
                                                                                    value_327 = _roots.keep(value_326())
                                                                                    value_328 = _Cell(value_327)
                                                                                    _stmt_stack[-1].append(value_328)
                                                                                    value_329 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_320, value_321, value_322, value_323, value_324, value_325, value_328)
                                                                                    _stmt_stack[-1].append(value_329)
                                                                                    value_330 = _Cell(value_329)
                                                                                    _stmt_stack[-1].append(value_330)
                                                                                    value_331 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                    _stmt_stack[-1].append(value_331)
                                                                                    value_332 = _Cell(value_331)
                                                                                    _stmt_stack[-1].append(value_332)
                                                                                    with _roots.heap.scope_context:
                                                                                        try:
                                                                                            value_333 = local_t2p_l107_4e12ac27c8_312
                                                                                            value_334 = _Cell(value_333)
                                                                                            value_335 = local_t2p_l80_57d75c6e32_4.get()
                                                                                            value_336 = _Cell(value_335)
                                                                                            value_337 = _Vector([value_334, value_336], 2)
                                                                                            local_t2p_l109_9cb708f1bd_337 = _roots.bind(_Cell(value_337))
                                                                                        finally:
                                                                                            if _stmt_heap.tables:
                                                                                                _stmt_heap.work += 1
                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                    _stmt_heap.collect()
                                                                                        value_339 = _roots.keep(local_t2p_l109_9cb708f1bd_337)
                                                                                        value_340 = value_339
                                                                                    value_341 = _Cell(value_340)
                                                                                    _stmt_stack[-1].append(value_341)
                                                                                    value_342 = _Cell("canonicalKey")
                                                                                    _stmt_stack[-1].append(value_342)
                                                                                    value_343 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_343)
                                                                                    value_344 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_330, value_332, value_341, value_342, value_343)
                                                                                    _stmt_stack[-1].append(value_344)
                                                                                    value_345 = _Cell(value_344)
                                                                                    _stmt_stack[-1].append(value_345)
                                                                                    value_346 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_319, value_345)
                                                                                with _roots.heap.statement_context:
                                                                                    value_347 = local_t2p_l108_d9cd7b3475_316.get()
                                                                                    _stmt_stack[-1].append(value_347)
                                                                                    value_348 = _Cell(value_347)
                                                                                    _stmt_stack[-1].append(value_348)
                                                                                    value_349 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_348)
                                                                                    _stmt_stack[-1].append(value_349)
                                                                                    value_350 = _Cell(value_349)
                                                                                    _stmt_stack[-1].append(value_350)
                                                                                    value_351 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                                    _stmt_stack[-1].append(value_351)
                                                                                    value_352 = _Cell(value_351)
                                                                                    _stmt_stack[-1].append(value_352)
                                                                                    value_353 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_350, value_352)
                                                                                    value_354 = value_353
                                                                                    value_355 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_354,))
                                                                                    _stmt_stack[-1].append(value_355)
                                                                                    value_356 = _Cell(value_355)
                                                                                    _stmt_stack[-1].append(value_356)
                                                                                    value_357 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_356)
                                                                                    if value_357:
                                                                                        def value_358():
                                                                                            nonlocal local_t2p_l106_ce297db04e_301
                                                                                            with _roots.heap.statement_context:
                                                                                                value_359 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                                                _stmt_stack[-1].append(value_359)
                                                                                                raise _Return(value_359)
                                                                                        value_358()
                                                                                    else:
                                                                                        pass
                                                                                with _roots.heap.statement_context:
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_360 = local_t2p_l103_c6600a5705_279.get()
                                                                                            _stmt_stack[-1].append(value_360)
                                                                                            value_361 = _Cell(value_360)
                                                                                            _stmt_stack[-1].append(value_361)
                                                                                            value_362 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_361)
                                                                                            _stmt_stack[-1].append(value_362)
                                                                                            local_t2p_l110_ea352cdc7a_362 = value_362
                                                                                            _roots.scopes[-1].append(local_t2p_l110_ea352cdc7a_362)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_364 = local_t2p_l110_ea352cdc7a_362
                                                                                            value_365 = _Cell(value_364)
                                                                                            _stmt_stack[-1].append(value_365)
                                                                                            value_366 = "push"
                                                                                            value_367 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_366,))
                                                                                            _stmt_stack[-1].append(value_367)
                                                                                            value_368 = _Cell(value_367)
                                                                                            _stmt_stack[-1].append(value_368)
                                                                                            value_369 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_365, value_368)
                                                                                            _stmt_stack[-1].append(value_369)
                                                                                            local_t2p_l111_90fcc95819_369 = value_369
                                                                                            _roots.scopes[-1].append(local_t2p_l111_90fcc95819_369)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_371 = local_t2p_l110_ea352cdc7a_362
                                                                                            value_372 = _Cell(value_371)
                                                                                            _stmt_stack[-1].append(value_372)
                                                                                            value_373 = local_t2p_l111_90fcc95819_369
                                                                                            value_374 = _Cell(value_373)
                                                                                            _stmt_stack[-1].append(value_374)
                                                                                            value_375 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_372, value_374)
                                                                                            _stmt_stack[-1].append(value_375)
                                                                                            local_t2p_l112_d2555c70f0_375 = value_375
                                                                                            _roots.scopes[-1].append(local_t2p_l112_d2555c70f0_375)
                                                                                        value_377 = local_t2p_l112_d2555c70f0_375
                                                                                        value_378 = _Cell(value_377)
                                                                                        _stmt_stack[-1].append(value_378)
                                                                                        value_379 = local_t2p_l110_ea352cdc7a_362
                                                                                        value_380 = _Cell(value_379)
                                                                                        _stmt_stack[-1].append(value_380)
                                                                                        value_381 = local_t2p_l111_90fcc95819_369
                                                                                        value_382 = _Cell(value_381)
                                                                                        _stmt_stack[-1].append(value_382)
                                                                                        def value_383():
                                                                                            nonlocal local_t2p_l106_ce297db04e_301
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_384 = local_t2p_l108_d9cd7b3475_316.get()
                                                                                                    _stmt_stack[-1].append(value_384)
                                                                                                    value_385 = _Cell(value_384)
                                                                                                    _stmt_stack[-1].append(value_385)
                                                                                                    value_386 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_385)
                                                                                                    _stmt_stack[-1].append(value_386)
                                                                                                    value_387 = _Cell(value_386)
                                                                                                    _stmt_stack[-1].append(value_387)
                                                                                                    value_388 = _roots.keep(_Vector([value_387], 1))
                                                                                                    local_t2p_l113_2af19f2002_388 = _roots.bind(_Cell(value_388))
                                                                                                value_390 = _roots.keep(local_t2p_l113_2af19f2002_388)
                                                                                                value_391 = value_390
                                                                                            return value_391
                                                                                        value_392 = _roots.keep(value_383())
                                                                                        value_393 = _Cell(value_392)
                                                                                        _stmt_stack[-1].append(value_393)
                                                                                        value_394 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_378, value_380, value_382, value_393)
                                                                                        _stmt_stack[-1].append(value_394)
                                                                                        value_395 = value_394
                                                                        except _Continue:
                                                                            pass
                                                                        except _Break:
                                                                            break
                                                                        try:
                                                                            with _roots.heap.statement_context:
                                                                                value_396 = local_t2p_l105_94afa48e74_296
                                                                                value_397 = _Cell(value_396)
                                                                                _stmt_stack[-1].append(value_397)
                                                                                value_398 = local_t2p_l106_ce297db04e_301
                                                                                value_399 = value_398 + 1.0
                                                                                value_400 = _Cell(value_399)
                                                                                _stmt_stack[-1].append(value_400)
                                                                                value_401 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_397, value_400)
                                                                                local_t2p_l106_ce297db04e_301 = value_401
                                                                        except _Continue:
                                                                            continue
                                                                        except _Break:
                                                                            break
                                                            except _Thrown as value_304:
                                                                if value_304.type_key == "_exception_e18b50ad06c684":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l114_c1b047f1d0_401 = _roots.bind(_Cell(value_304.value))
                                                                        with _roots.heap.statement_context:
                                                                            value_403 = None
                                                                            try:
                                                                                try:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_405 = local_t2p_l105_94afa48e74_296
                                                                                        value_406 = _Cell(value_405)
                                                                                        _stmt_stack[-1].append(value_406)
                                                                                        value_407 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_406)
                                                                                except _Thrown as value_404:
                                                                                    if value_404.type_key == "_exception_e18b50ad06c684":
                                                                                        with _roots.heap.scope_context:
                                                                                            local_t2p_l115_7d3eede67d_407 = _roots.bind(_Cell(value_404.value))
                                                                                    else:
                                                                                        raise
                                                                            except BaseException as value_404:
                                                                                value_403 = value_404
                                                                            if not isinstance(value_403, (_Exit, _Abort)):
                                                                                try:
                                                                                    with _Unwinding(state, value_403):
                                                                                        pass
                                                                                except BaseException as value_404:
                                                                                    value_403 = value_404
                                                                            if value_403 is not None:
                                                                                raise value_403
                                                                        with _roots.heap.statement_context:
                                                                            value_409 = local_t2p_l114_c1b047f1d0_401.get()
                                                                            _stmt_stack[-1].append(value_409)
                                                                            raise _Thrown("_exception_e18b50ad06c684", value_409, True)
                                                                else:
                                                                    raise
                                                        except BaseException as value_304:
                                                            value_303 = value_304
                                                        if not isinstance(value_303, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_303):
                                                                    with _roots.heap.statement_context:
                                                                        value_410 = local_t2p_l105_94afa48e74_296
                                                                        value_411 = _Cell(value_410)
                                                                        _stmt_stack[-1].append(value_411)
                                                                        value_412 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_411)
                                                            except BaseException as value_304:
                                                                value_303 = value_304
                                                        if value_303 is not None:
                                                            raise value_303
                                            value_293()
                                        with _roots.heap.statement_context:
                                            value_413 = "a"
                                            value_414 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_413,))
                                            _stmt_stack[-1].append(value_414)
                                            value_415 = _Cell(value_414)
                                            _stmt_stack[-1].append(value_415)
                                            value_416 = local_t2p_l103_c6600a5705_279.get()
                                            _stmt_stack[-1].append(value_416)
                                            value_417 = _Cell(value_416)
                                            _stmt_stack[-1].append(value_417)
                                            value_418 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_417)
                                            _stmt_stack[-1].append(value_418)
                                            value_419 = _Cell(value_418)
                                            _stmt_stack[-1].append(value_419)
                                            value_420 = _Cell("length")
                                            _stmt_stack[-1].append(value_420)
                                            value_421 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_419, value_420)
                                            _stmt_stack[-1].append(value_421)
                                            value_422 = _Cell(value_421)
                                            _stmt_stack[-1].append(value_422)
                                            value_423 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_422)
                                            _stmt_stack[-1].append(value_423)
                                            value_424 = _Cell(value_423)
                                            _stmt_stack[-1].append(value_424)
                                            value_425 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_415, value_424)
                                            _stmt_stack[-1].append(value_425)
                                            value_426 = _Cell(value_425)
                                            _stmt_stack[-1].append(value_426)
                                            value_427 = ":["
                                            value_428 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_427,))
                                            _stmt_stack[-1].append(value_428)
                                            value_429 = _Cell(value_428)
                                            _stmt_stack[-1].append(value_429)
                                            def value_430():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_431 = local_t2p_l103_c6600a5705_279.get()
                                                        _stmt_stack[-1].append(value_431)
                                                        value_432 = _Cell(value_431)
                                                        _stmt_stack[-1].append(value_432)
                                                        value_433 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_432)
                                                        _stmt_stack[-1].append(value_433)
                                                        local_t2p_l116_1b5eaeac14_433 = value_433
                                                        _roots.scopes[-1].append(local_t2p_l116_1b5eaeac14_433)
                                                    with _roots.heap.statement_context:
                                                        value_435 = local_t2p_l116_1b5eaeac14_433
                                                        value_436 = _Cell(value_435)
                                                        _stmt_stack[-1].append(value_436)
                                                        value_437 = "join"
                                                        value_438 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_437,))
                                                        _stmt_stack[-1].append(value_438)
                                                        value_439 = _Cell(value_438)
                                                        _stmt_stack[-1].append(value_439)
                                                        value_440 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_436, value_439)
                                                        _stmt_stack[-1].append(value_440)
                                                        local_t2p_l117_eddef7ff3e_440 = value_440
                                                        _roots.scopes[-1].append(local_t2p_l117_eddef7ff3e_440)
                                                    with _roots.heap.statement_context:
                                                        value_442 = local_t2p_l116_1b5eaeac14_433
                                                        value_443 = _Cell(value_442)
                                                        _stmt_stack[-1].append(value_443)
                                                        value_444 = local_t2p_l117_eddef7ff3e_440
                                                        value_445 = _Cell(value_444)
                                                        _stmt_stack[-1].append(value_445)
                                                        value_446 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_443, value_445)
                                                        _stmt_stack[-1].append(value_446)
                                                        local_t2p_l118_0f6ac37989_446 = value_446
                                                        _roots.scopes[-1].append(local_t2p_l118_0f6ac37989_446)
                                                    value_448 = local_t2p_l118_0f6ac37989_446
                                                    value_449 = _Cell(value_448)
                                                    _stmt_stack[-1].append(value_449)
                                                    value_450 = local_t2p_l116_1b5eaeac14_433
                                                    value_451 = _Cell(value_450)
                                                    _stmt_stack[-1].append(value_451)
                                                    value_452 = local_t2p_l117_eddef7ff3e_440
                                                    value_453 = _Cell(value_452)
                                                    _stmt_stack[-1].append(value_453)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_454 = ","
                                                            value_455 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_454,))
                                                            value_456 = _Cell(value_455)
                                                            value_457 = _Vector([value_456], 1)
                                                            local_t2p_l119_ee62bc8e3f_457 = _roots.bind(_Cell(value_457))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_459 = _roots.keep(local_t2p_l119_ee62bc8e3f_457)
                                                        value_460 = value_459
                                                    value_461 = _Cell(value_460)
                                                    _stmt_stack[-1].append(value_461)
                                                    value_462 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_449, value_451, value_453, value_461)
                                                    _stmt_stack[-1].append(value_462)
                                                    value_463 = value_462
                                                return value_463
                                            value_464 = _roots.keep(value_430())
                                            value_465 = _Cell(value_464)
                                            _stmt_stack[-1].append(value_465)
                                            value_466 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_465)
                                            _stmt_stack[-1].append(value_466)
                                            value_467 = _Cell(value_466)
                                            _stmt_stack[-1].append(value_467)
                                            value_468 = "]"
                                            value_469 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_468,))
                                            _stmt_stack[-1].append(value_469)
                                            value_470 = _Cell(value_469)
                                            _stmt_stack[-1].append(value_470)
                                            value_471 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_467, value_470)
                                            _stmt_stack[-1].append(value_471)
                                            value_472 = _Cell(value_471)
                                            _stmt_stack[-1].append(value_472)
                                            value_473 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_429, value_472)
                                            _stmt_stack[-1].append(value_473)
                                            value_474 = _Cell(value_473)
                                            _stmt_stack[-1].append(value_474)
                                            value_475 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_426, value_474)
                                            _stmt_stack[-1].append(value_475)
                                            raise _Return(value_475)
                                else:
                                    pass
                            with _roots.heap.statement_context:
                                value_476 = local_t2p_l97_710aa6b62f_237
                                value_477 = _Cell(value_476)
                                _stmt_stack[-1].append(value_477)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_478():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_479 = _Cell("Object")
                                                    _stmt_stack[-1].append(value_479)
                                                    value_480 = _Cell(True)
                                                    _stmt_stack[-1].append(value_480)
                                                    value_481 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_479, value_480)
                                                    _stmt_stack[-1].append(value_481)
                                                    local_t2p_l120_83e9545801_481 = value_481
                                                    _roots.scopes[-1].append(local_t2p_l120_83e9545801_481)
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
                                                    value_483 = local_t2p_l120_83e9545801_481
                                                    value_484 = _Cell(value_483)
                                                    _stmt_stack[-1].append(value_484)
                                                    value_485 = "keys"
                                                    value_486 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_485,))
                                                    _stmt_stack[-1].append(value_486)
                                                    value_487 = _Cell(value_486)
                                                    _stmt_stack[-1].append(value_487)
                                                    value_488 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_484, value_487)
                                                    _stmt_stack[-1].append(value_488)
                                                    local_t2p_l121_e79894b9e9_488 = value_488
                                                    _roots.scopes[-1].append(local_t2p_l121_e79894b9e9_488)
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
                                                    value_490 = local_t2p_l120_83e9545801_481
                                                    value_491 = _Cell(value_490)
                                                    _stmt_stack[-1].append(value_491)
                                                    value_492 = local_t2p_l121_e79894b9e9_488
                                                    value_493 = _Cell(value_492)
                                                    _stmt_stack[-1].append(value_493)
                                                    value_494 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_491, value_493)
                                                    _stmt_stack[-1].append(value_494)
                                                    local_t2p_l122_6062ad4e09_494 = value_494
                                                    _roots.scopes[-1].append(local_t2p_l122_6062ad4e09_494)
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
                                                value_496 = local_t2p_l122_6062ad4e09_494
                                                value_497 = _Cell(value_496)
                                                _stmt_stack[-1].append(value_497)
                                                value_498 = local_t2p_l120_83e9545801_481
                                                value_499 = _Cell(value_498)
                                                _stmt_stack[-1].append(value_499)
                                                value_500 = local_t2p_l121_e79894b9e9_488
                                                value_501 = _Cell(value_500)
                                                _stmt_stack[-1].append(value_501)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_502 = local_t2p_l79_e582939d8a_3.get()
                                                        value_503 = _Cell(value_502)
                                                        value_504 = _Vector([value_503], 1)
                                                        local_t2p_l123_b768544202_504 = _roots.bind(_Cell(value_504))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_506 = _roots.keep(local_t2p_l123_b768544202_504)
                                                    value_507 = value_506
                                                value_508 = _Cell(value_507)
                                                _stmt_stack[-1].append(value_508)
                                                value_509 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_497, value_499, value_501, value_508)
                                                _stmt_stack[-1].append(value_509)
                                                value_510 = value_509
                                            return value_510
                                        value_511 = _roots.keep(value_478())
                                        local_t2p_l124_90f030d837_511 = value_511
                                        _roots.scopes[-1].append(local_t2p_l124_90f030d837_511)
                                    _stmt_stack.append([])
                                    try:
                                        value_513 = local_t2p_l124_90f030d837_511
                                        value_514 = _Cell(value_513)
                                        _stmt_stack[-1].append(value_514)
                                        value_515 = "sort"
                                        value_516 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_515,))
                                        _stmt_stack[-1].append(value_516)
                                        value_517 = _Cell(value_516)
                                        _stmt_stack[-1].append(value_517)
                                        value_518 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_514, value_517)
                                        _stmt_stack[-1].append(value_518)
                                        local_t2p_l125_dfc203f750_518 = value_518
                                        _roots.scopes[-1].append(local_t2p_l125_dfc203f750_518)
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
                                        value_520 = local_t2p_l124_90f030d837_511
                                        value_521 = _Cell(value_520)
                                        _stmt_stack[-1].append(value_521)
                                        value_522 = local_t2p_l125_dfc203f750_518
                                        value_523 = _Cell(value_522)
                                        _stmt_stack[-1].append(value_523)
                                        value_524 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_521, value_523)
                                        _stmt_stack[-1].append(value_524)
                                        local_t2p_l126_a538c967b7_524 = value_524
                                        _roots.scopes[-1].append(local_t2p_l126_a538c967b7_524)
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
                                    value_526 = local_t2p_l126_a538c967b7_524
                                    value_527 = _Cell(value_526)
                                    _stmt_stack[-1].append(value_527)
                                    value_528 = local_t2p_l124_90f030d837_511
                                    value_529 = _Cell(value_528)
                                    _stmt_stack[-1].append(value_529)
                                    value_530 = local_t2p_l125_dfc203f750_518
                                    value_531 = _Cell(value_530)
                                    _stmt_stack[-1].append(value_531)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_532 = _Vector([], 0)
                                            local_t2p_l127_ca7e0756c7_532 = _roots.bind(_Cell(value_532))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_534 = _roots.keep(local_t2p_l127_ca7e0756c7_532)
                                        value_535 = value_534
                                    value_536 = _Cell(value_535)
                                    _stmt_stack[-1].append(value_536)
                                    value_537 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_527, value_529, value_531, value_536)
                                    _stmt_stack[-1].append(value_537)
                                    value_538 = value_537
                                value_539 = _Cell(value_538)
                                _stmt_stack[-1].append(value_539)
                                value_540 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_477, value_539)
                            _stmt_stack.append([])
                            try:
                                value_541 = local_t2p_l98_fb80d8a83a_241.get()
                                _stmt_stack[-1].append(value_541)
                                value_542 = _Cell(value_541)
                                _stmt_stack[-1].append(value_542)
                                with _roots.heap.scope_context:
                                    try:
                                        value_543 = _Vector([], 0)
                                        local_t2p_l128_3a025aedb1_543 = _roots.bind(_Cell(value_543))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_545 = _roots.keep(local_t2p_l128_3a025aedb1_543)
                                    value_546 = value_545
                                value_547 = _Cell(value_546)
                                _stmt_stack[-1].append(value_547)
                                value_548 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_547)
                                _stmt_stack[-1].append(value_548)
                                value_549 = _Cell(value_548)
                                _stmt_stack[-1].append(value_549)
                                value_550 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_542, value_549)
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
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_551 = local_t2p_l97_710aa6b62f_237
                                        value_552 = _Cell(value_551)
                                        _stmt_stack[-1].append(value_552)
                                        value_553 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_552)
                                        _stmt_stack[-1].append(value_553)
                                        value_554 = _Cell(value_553)
                                        _stmt_stack[-1].append(value_554)
                                        value_555 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_554)
                                        _stmt_stack[-1].append(value_555)
                                        local_t2p_l129_56603719a4_555 = _roots.bind(_Cell(value_555))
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
                                        value_557 = local_t2p_l129_56603719a4_555.get()
                                        _stmt_stack[-1].append(value_557)
                                        value_558 = _Cell(value_557)
                                        _stmt_stack[-1].append(value_558)
                                        value_559 = _Cell(0.0)
                                        _stmt_stack[-1].append(value_559)
                                        value_560 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_558, value_559)
                                        local_t2p_l130_57da4bd172_560 = value_560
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
                                        value_562 = None
                                        try:
                                            try:
                                                def value_564():
                                                    nonlocal local_t2p_l130_57da4bd172_560
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_565 = local_t2p_l130_57da4bd172_560
                                                                value_566 = value_565 >= 0.0
                                                                value_567 = value_566
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_567:
                                                                break
                                                            try:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_568 = local_t2p_l129_56603719a4_555.get()
                                                                        _stmt_stack[-1].append(value_568)
                                                                        value_569 = _Cell(value_568)
                                                                        _stmt_stack[-1].append(value_569)
                                                                        value_570 = local_t2p_l130_57da4bd172_560
                                                                        value_571 = _Cell(value_570)
                                                                        _stmt_stack[-1].append(value_571)
                                                                        value_572 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_569, value_571)
                                                                        _stmt_stack[-1].append(value_572)
                                                                        value_573 = _Cell(value_572)
                                                                        _stmt_stack[-1].append(value_573)
                                                                        value_574 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_133429__48b354e19b(state, value_573)
                                                                        local_t2p_l131_8161343142_574 = value_574
                                                                    with _roots.heap.statement_context:
                                                                        value_576 = _Cell("key")
                                                                        _stmt_stack[-1].append(value_576)
                                                                        value_577 = _Cell(False)
                                                                        _stmt_stack[-1].append(value_577)
                                                                        value_578 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_576, value_577)
                                                                        _stmt_stack[-1].append(value_578)
                                                                        local_t2p_l132_5f21fb8a24_578 = value_578
                                                                        _roots.scopes[-1].append(local_t2p_l132_5f21fb8a24_578)
                                                                    with _roots.heap.statement_context:
                                                                        value_580 = local_t2p_l132_5f21fb8a24_578
                                                                        value_581 = _Cell(value_580)
                                                                        _stmt_stack[-1].append(value_581)
                                                                        value_582 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:6138")
                                                                        _stmt_stack[-1].append(value_582)
                                                                        value_583 = _Cell("canonicalKey")
                                                                        _stmt_stack[-1].append(value_583)
                                                                        value_584 = _Cell(2.0)
                                                                        _stmt_stack[-1].append(value_584)
                                                                        value_585 = _Cell("function canonicalKey(value, seen) {\n    if (value === null)\n        return \"z\";\n    const type = typeof value;\n    if (type !== \"object\") {\n        if (type === \"number\" && Number.isNaN(value))\n            return null;\n        const raw = String(value);\n        return `${type[0]}${raw.length}:${raw}`;\n    }\n    if (seen.has(value))\n        return null;\n    seen.add(value);\n    try {\n        if (Array.isArray(value)) {\n            const parts = [];\n            for (const item of value) {\n                const key = canonicalKey(item, seen);\n                if (key === null)\n                    return null;\n                parts.push(key);\n            }\n            return `a${parts.length}:[${parts.join(\",\")}]`;\n        }\n        const keys = Object.keys(value).sort();\n        const parts = [];\n        for (const k of keys) {\n            const key = canonicalKey(value[k], seen);\n            if (key === null)\n                return null;\n            parts.push(`${k.length}:${k}=${key}`);\n        }\n        return `o${parts.length}:{${parts.join(\",\")}}`;\n    }\n    finally {\n        seen.delete(value);\n    }\n}")
                                                                        _stmt_stack[-1].append(value_585)
                                                                        value_586 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_586)
                                                                        value_587 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_587)
                                                                        def value_588():
                                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                                return unit_e027055a89dc.fn____npm_cache_packages_e149b34141797f1bdf_a35a2c82f8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                            def clone():
                                                                                return value_588()
                                                                            return _Function(unit_e027055a89dc.fn____npm_cache_packages_e149b34141797f1bdf_a35a2c82f8, invoke, clone, state._function_code(unit_e027055a89dc.fn____npm_cache_packages_e149b34141797f1bdf_a35a2c82f8), (state, ))
                                                                        value_589 = _roots.keep(value_588())
                                                                        value_590 = _Cell(value_589)
                                                                        _stmt_stack[-1].append(value_590)
                                                                        value_591 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_582, value_583, value_584, value_585, value_586, value_587, value_590)
                                                                        _stmt_stack[-1].append(value_591)
                                                                        value_592 = _Cell(value_591)
                                                                        _stmt_stack[-1].append(value_592)
                                                                        value_593 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                        _stmt_stack[-1].append(value_593)
                                                                        value_594 = _Cell(value_593)
                                                                        _stmt_stack[-1].append(value_594)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_595 = local_t2p_l79_e582939d8a_3.get()
                                                                                _stmt_stack[-1].append(value_595)
                                                                                value_596 = _Cell(value_595)
                                                                                _stmt_stack[-1].append(value_596)
                                                                                value_597 = local_t2p_l131_8161343142_574
                                                                                value_598 = value_597
                                                                                value_599 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_598,))
                                                                                _stmt_stack[-1].append(value_599)
                                                                                value_600 = _Cell(value_599)
                                                                                _stmt_stack[-1].append(value_600)
                                                                                value_601 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_596, value_600)
                                                                                _stmt_stack[-1].append(value_601)
                                                                                value_602 = _Cell(value_601)
                                                                                _stmt_stack[-1].append(value_602)
                                                                                value_603 = local_t2p_l80_57d75c6e32_4.get()
                                                                                _stmt_stack[-1].append(value_603)
                                                                                value_604 = _Cell(value_603)
                                                                                _stmt_stack[-1].append(value_604)
                                                                                value_605 = _roots.keep(_Vector([value_602, value_604], 2))
                                                                                local_t2p_l133_93c8fd8dd5_605 = _roots.bind(_Cell(value_605))
                                                                            value_607 = _roots.keep(local_t2p_l133_93c8fd8dd5_605)
                                                                            value_608 = value_607
                                                                        value_609 = _Cell(value_608)
                                                                        _stmt_stack[-1].append(value_609)
                                                                        value_610 = _Cell("canonicalKey")
                                                                        _stmt_stack[-1].append(value_610)
                                                                        value_611 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_611)
                                                                        value_612 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_592, value_594, value_609, value_610, value_611)
                                                                        _stmt_stack[-1].append(value_612)
                                                                        value_613 = _Cell(value_612)
                                                                        _stmt_stack[-1].append(value_613)
                                                                        value_614 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_581, value_613)
                                                                    with _roots.heap.statement_context:
                                                                        value_615 = local_t2p_l132_5f21fb8a24_578
                                                                        value_616 = _Cell(value_615)
                                                                        _stmt_stack[-1].append(value_616)
                                                                        value_617 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_616)
                                                                        _stmt_stack[-1].append(value_617)
                                                                        value_618 = _Cell(value_617)
                                                                        _stmt_stack[-1].append(value_618)
                                                                        value_619 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                        _stmt_stack[-1].append(value_619)
                                                                        value_620 = _Cell(value_619)
                                                                        _stmt_stack[-1].append(value_620)
                                                                        value_621 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_618, value_620)
                                                                        value_622 = value_621
                                                                        value_623 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_622,))
                                                                        _stmt_stack[-1].append(value_623)
                                                                        value_624 = _Cell(value_623)
                                                                        _stmt_stack[-1].append(value_624)
                                                                        value_625 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_624)
                                                                        if value_625:
                                                                            with _roots.heap.statement_context:
                                                                                value_626 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                                _stmt_stack[-1].append(value_626)
                                                                                raise _Return(value_626)
                                                                        else:
                                                                            pass
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_627 = local_t2p_l98_fb80d8a83a_241.get()
                                                                                _stmt_stack[-1].append(value_627)
                                                                                value_628 = _Cell(value_627)
                                                                                _stmt_stack[-1].append(value_628)
                                                                                value_629 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_628)
                                                                                _stmt_stack[-1].append(value_629)
                                                                                local_t2p_l134_a802cd0be7_629 = value_629
                                                                                _roots.scopes[-1].append(local_t2p_l134_a802cd0be7_629)
                                                                            with _roots.heap.statement_context:
                                                                                value_631 = local_t2p_l134_a802cd0be7_629
                                                                                value_632 = _Cell(value_631)
                                                                                _stmt_stack[-1].append(value_632)
                                                                                value_633 = "push"
                                                                                value_634 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_633,))
                                                                                _stmt_stack[-1].append(value_634)
                                                                                value_635 = _Cell(value_634)
                                                                                _stmt_stack[-1].append(value_635)
                                                                                value_636 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_632, value_635)
                                                                                _stmt_stack[-1].append(value_636)
                                                                                local_t2p_l135_096085a258_636 = value_636
                                                                                _roots.scopes[-1].append(local_t2p_l135_096085a258_636)
                                                                            with _roots.heap.statement_context:
                                                                                value_638 = local_t2p_l134_a802cd0be7_629
                                                                                value_639 = _Cell(value_638)
                                                                                _stmt_stack[-1].append(value_639)
                                                                                value_640 = local_t2p_l135_096085a258_636
                                                                                value_641 = _Cell(value_640)
                                                                                _stmt_stack[-1].append(value_641)
                                                                                value_642 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_639, value_641)
                                                                                _stmt_stack[-1].append(value_642)
                                                                                local_t2p_l136_ae846fa7aa_642 = value_642
                                                                                _roots.scopes[-1].append(local_t2p_l136_ae846fa7aa_642)
                                                                            value_644 = local_t2p_l136_ae846fa7aa_642
                                                                            value_645 = _Cell(value_644)
                                                                            _stmt_stack[-1].append(value_645)
                                                                            value_646 = local_t2p_l134_a802cd0be7_629
                                                                            value_647 = _Cell(value_646)
                                                                            _stmt_stack[-1].append(value_647)
                                                                            value_648 = local_t2p_l135_096085a258_636
                                                                            value_649 = _Cell(value_648)
                                                                            _stmt_stack[-1].append(value_649)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_650 = ""
                                                                                    value_651 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_650,))
                                                                                    _stmt_stack[-1].append(value_651)
                                                                                    value_652 = _Cell(value_651)
                                                                                    _stmt_stack[-1].append(value_652)
                                                                                    value_653 = local_t2p_l131_8161343142_574
                                                                                    value_654 = _Cell(value_653)
                                                                                    _stmt_stack[-1].append(value_654)
                                                                                    value_655 = unit_232313f05355.fn_t2p_rt_core_ts_jsStringLength_161128____511998c175(state, value_654)
                                                                                    value_656 = value_655
                                                                                    value_657 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_656,))
                                                                                    _stmt_stack[-1].append(value_657)
                                                                                    value_658 = _Cell(value_657)
                                                                                    _stmt_stack[-1].append(value_658)
                                                                                    value_659 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_658)
                                                                                    _stmt_stack[-1].append(value_659)
                                                                                    value_660 = _Cell(value_659)
                                                                                    _stmt_stack[-1].append(value_660)
                                                                                    value_661 = ":"
                                                                                    value_662 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_661,))
                                                                                    _stmt_stack[-1].append(value_662)
                                                                                    value_663 = _Cell(value_662)
                                                                                    _stmt_stack[-1].append(value_663)
                                                                                    value_664 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_660, value_663)
                                                                                    _stmt_stack[-1].append(value_664)
                                                                                    value_665 = _Cell(value_664)
                                                                                    _stmt_stack[-1].append(value_665)
                                                                                    value_666 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_652, value_665)
                                                                                    _stmt_stack[-1].append(value_666)
                                                                                    value_667 = _Cell(value_666)
                                                                                    _stmt_stack[-1].append(value_667)
                                                                                    value_668 = local_t2p_l131_8161343142_574
                                                                                    value_669 = value_668
                                                                                    value_670 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_669,))
                                                                                    _stmt_stack[-1].append(value_670)
                                                                                    value_671 = _Cell(value_670)
                                                                                    _stmt_stack[-1].append(value_671)
                                                                                    value_672 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_671)
                                                                                    _stmt_stack[-1].append(value_672)
                                                                                    value_673 = _Cell(value_672)
                                                                                    _stmt_stack[-1].append(value_673)
                                                                                    value_674 = "="
                                                                                    value_675 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_674,))
                                                                                    _stmt_stack[-1].append(value_675)
                                                                                    value_676 = _Cell(value_675)
                                                                                    _stmt_stack[-1].append(value_676)
                                                                                    value_677 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_673, value_676)
                                                                                    _stmt_stack[-1].append(value_677)
                                                                                    value_678 = _Cell(value_677)
                                                                                    _stmt_stack[-1].append(value_678)
                                                                                    value_679 = local_t2p_l132_5f21fb8a24_578
                                                                                    value_680 = _Cell(value_679)
                                                                                    _stmt_stack[-1].append(value_680)
                                                                                    value_681 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_680)
                                                                                    _stmt_stack[-1].append(value_681)
                                                                                    value_682 = _Cell(value_681)
                                                                                    _stmt_stack[-1].append(value_682)
                                                                                    value_683 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_682)
                                                                                    _stmt_stack[-1].append(value_683)
                                                                                    value_684 = _Cell(value_683)
                                                                                    _stmt_stack[-1].append(value_684)
                                                                                    value_685 = ""
                                                                                    value_686 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_685,))
                                                                                    _stmt_stack[-1].append(value_686)
                                                                                    value_687 = _Cell(value_686)
                                                                                    _stmt_stack[-1].append(value_687)
                                                                                    value_688 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_684, value_687)
                                                                                    _stmt_stack[-1].append(value_688)
                                                                                    value_689 = _Cell(value_688)
                                                                                    _stmt_stack[-1].append(value_689)
                                                                                    value_690 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_678, value_689)
                                                                                    _stmt_stack[-1].append(value_690)
                                                                                    value_691 = _Cell(value_690)
                                                                                    _stmt_stack[-1].append(value_691)
                                                                                    value_692 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_667, value_691)
                                                                                    _stmt_stack[-1].append(value_692)
                                                                                    value_693 = _Cell(value_692)
                                                                                    _stmt_stack[-1].append(value_693)
                                                                                    value_694 = _roots.keep(_Vector([value_693], 1))
                                                                                    local_t2p_l137_81d478ef98_694 = _roots.bind(_Cell(value_694))
                                                                                value_696 = _roots.keep(local_t2p_l137_81d478ef98_694)
                                                                                value_697 = value_696
                                                                            value_698 = _Cell(value_697)
                                                                            _stmt_stack[-1].append(value_698)
                                                                            value_699 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_645, value_647, value_649, value_698)
                                                                            _stmt_stack[-1].append(value_699)
                                                                            value_700 = value_699
                                                            except _Continue:
                                                                pass
                                                            except _Break:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_701 = local_t2p_l129_56603719a4_555.get()
                                                                    _stmt_stack[-1].append(value_701)
                                                                    value_702 = _Cell(value_701)
                                                                    _stmt_stack[-1].append(value_702)
                                                                    value_703 = local_t2p_l130_57da4bd172_560
                                                                    value_704 = value_703 + 1.0
                                                                    value_705 = _Cell(value_704)
                                                                    _stmt_stack[-1].append(value_705)
                                                                    value_706 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_702, value_705)
                                                                    local_t2p_l130_57da4bd172_560 = value_706
                                                            except _Continue:
                                                                continue
                                                            except _Break:
                                                                break
                                                value_564()
                                            except _Thrown as value_563:
                                                if value_563.type_key == "_exception_e18b50ad06c684":
                                                    with _roots.heap.scope_context:
                                                        local_t2p_l138_ca7e7b6362_706 = _roots.bind(_Cell(value_563.value))
                                                        with _roots.heap.statement_context:
                                                            value_708 = None
                                                            try:
                                                                try:
                                                                    def value_710():
                                                                        nonlocal local_t2p_l130_57da4bd172_560
                                                                        with _roots.heap.statement_context:
                                                                            value_711 = local_t2p_l129_56603719a4_555.get()
                                                                            _stmt_stack[-1].append(value_711)
                                                                            value_712 = _Cell(value_711)
                                                                            _stmt_stack[-1].append(value_712)
                                                                            value_713 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_712)
                                                                    value_710()
                                                                except _Thrown as value_709:
                                                                    if value_709.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l139_5521bc3a57_713 = _roots.bind(_Cell(value_709.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_709:
                                                                value_708 = value_709
                                                            if not isinstance(value_708, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_708):
                                                                        pass
                                                                except BaseException as value_709:
                                                                    value_708 = value_709
                                                            if value_708 is not None:
                                                                raise value_708
                                                        with _roots.heap.statement_context:
                                                            value_715 = local_t2p_l138_ca7e7b6362_706.get()
                                                            _stmt_stack[-1].append(value_715)
                                                            raise _Thrown("_exception_e18b50ad06c684", value_715, True)
                                                else:
                                                    raise
                                        except BaseException as value_563:
                                            value_562 = value_563
                                        if not isinstance(value_562, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_562):
                                                    def value_716():
                                                        nonlocal local_t2p_l130_57da4bd172_560
                                                        with _roots.heap.statement_context:
                                                            value_717 = local_t2p_l129_56603719a4_555.get()
                                                            _stmt_stack[-1].append(value_717)
                                                            value_718 = _Cell(value_717)
                                                            _stmt_stack[-1].append(value_718)
                                                            value_719 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_718)
                                                    value_716()
                                            except BaseException as value_563:
                                                value_562 = value_563
                                        if value_562 is not None:
                                            raise value_562
                            _stmt_stack.append([])
                            try:
                                value_720 = "o"
                                value_721 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_720,))
                                _stmt_stack[-1].append(value_721)
                                value_722 = _Cell(value_721)
                                _stmt_stack[-1].append(value_722)
                                value_723 = local_t2p_l98_fb80d8a83a_241.get()
                                _stmt_stack[-1].append(value_723)
                                value_724 = _Cell(value_723)
                                _stmt_stack[-1].append(value_724)
                                value_725 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_724)
                                _stmt_stack[-1].append(value_725)
                                value_726 = _Cell(value_725)
                                _stmt_stack[-1].append(value_726)
                                value_727 = _Cell("length")
                                _stmt_stack[-1].append(value_727)
                                value_728 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_726, value_727)
                                _stmt_stack[-1].append(value_728)
                                value_729 = _Cell(value_728)
                                _stmt_stack[-1].append(value_729)
                                value_730 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_729)
                                _stmt_stack[-1].append(value_730)
                                value_731 = _Cell(value_730)
                                _stmt_stack[-1].append(value_731)
                                value_732 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_722, value_731)
                                _stmt_stack[-1].append(value_732)
                                value_733 = _Cell(value_732)
                                _stmt_stack[-1].append(value_733)
                                value_734 = ":{"
                                value_735 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_734,))
                                _stmt_stack[-1].append(value_735)
                                value_736 = _Cell(value_735)
                                _stmt_stack[-1].append(value_736)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_737 = local_t2p_l98_fb80d8a83a_241.get()
                                        _stmt_stack[-1].append(value_737)
                                        value_738 = _Cell(value_737)
                                        _stmt_stack[-1].append(value_738)
                                        value_739 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_738)
                                        _stmt_stack[-1].append(value_739)
                                        local_t2p_l140_e536a2cffc_739 = value_739
                                        _roots.scopes[-1].append(local_t2p_l140_e536a2cffc_739)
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
                                        value_741 = local_t2p_l140_e536a2cffc_739
                                        value_742 = _Cell(value_741)
                                        _stmt_stack[-1].append(value_742)
                                        value_743 = "join"
                                        value_744 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_743,))
                                        _stmt_stack[-1].append(value_744)
                                        value_745 = _Cell(value_744)
                                        _stmt_stack[-1].append(value_745)
                                        value_746 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_742, value_745)
                                        _stmt_stack[-1].append(value_746)
                                        local_t2p_l141_870182163f_746 = value_746
                                        _roots.scopes[-1].append(local_t2p_l141_870182163f_746)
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
                                        value_748 = local_t2p_l140_e536a2cffc_739
                                        value_749 = _Cell(value_748)
                                        _stmt_stack[-1].append(value_749)
                                        value_750 = local_t2p_l141_870182163f_746
                                        value_751 = _Cell(value_750)
                                        _stmt_stack[-1].append(value_751)
                                        value_752 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_749, value_751)
                                        _stmt_stack[-1].append(value_752)
                                        local_t2p_l142_7614050236_752 = value_752
                                        _roots.scopes[-1].append(local_t2p_l142_7614050236_752)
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
                                    value_754 = local_t2p_l142_7614050236_752
                                    value_755 = _Cell(value_754)
                                    _stmt_stack[-1].append(value_755)
                                    value_756 = local_t2p_l140_e536a2cffc_739
                                    value_757 = _Cell(value_756)
                                    _stmt_stack[-1].append(value_757)
                                    value_758 = local_t2p_l141_870182163f_746
                                    value_759 = _Cell(value_758)
                                    _stmt_stack[-1].append(value_759)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_760 = ","
                                            value_761 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_760,))
                                            value_762 = _Cell(value_761)
                                            value_763 = _Vector([value_762], 1)
                                            local_t2p_l143_6d81c35155_763 = _roots.bind(_Cell(value_763))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_765 = _roots.keep(local_t2p_l143_6d81c35155_763)
                                        value_766 = value_765
                                    value_767 = _Cell(value_766)
                                    _stmt_stack[-1].append(value_767)
                                    value_768 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_755, value_757, value_759, value_767)
                                    _stmt_stack[-1].append(value_768)
                                    value_769 = value_768
                                value_770 = _Cell(value_769)
                                _stmt_stack[-1].append(value_770)
                                value_771 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_770)
                                _stmt_stack[-1].append(value_771)
                                value_772 = _Cell(value_771)
                                _stmt_stack[-1].append(value_772)
                                value_773 = "}"
                                value_774 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_773,))
                                _stmt_stack[-1].append(value_774)
                                value_775 = _Cell(value_774)
                                _stmt_stack[-1].append(value_775)
                                value_776 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_772, value_775)
                                _stmt_stack[-1].append(value_776)
                                value_777 = _Cell(value_776)
                                _stmt_stack[-1].append(value_777)
                                value_778 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_736, value_777)
                                _stmt_stack[-1].append(value_778)
                                value_779 = _Cell(value_778)
                                _stmt_stack[-1].append(value_779)
                                value_780 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_733, value_779)
                                _stmt_stack[-1].append(value_780)
                                raise _Return(value_780)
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
                    except _Thrown as value_234:
                        raise
                except BaseException as value_234:
                    value_233 = value_234
                if not isinstance(value_233, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_233):
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_781 = local_t2p_l80_57d75c6e32_4.get()
                                        local_t2p_l144_afba9a0f90_781 = value_781
                                        _roots.scopes[-1].append(local_t2p_l144_afba9a0f90_781)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_783 = local_t2p_l144_afba9a0f90_781
                                        value_784 = _Cell(value_783)
                                        _stmt_stack[-1].append(value_784)
                                        value_785 = "delete"
                                        value_786 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_785,))
                                        _stmt_stack[-1].append(value_786)
                                        value_787 = _Cell(value_786)
                                        _stmt_stack[-1].append(value_787)
                                        value_788 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_784, value_787)
                                        _stmt_stack[-1].append(value_788)
                                        local_t2p_l145_0cd52f4c23_788 = value_788
                                        _roots.scopes[-1].append(local_t2p_l145_0cd52f4c23_788)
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
                                        value_790 = local_t2p_l144_afba9a0f90_781
                                        value_791 = _Cell(value_790)
                                        _stmt_stack[-1].append(value_791)
                                        value_792 = local_t2p_l145_0cd52f4c23_788
                                        value_793 = _Cell(value_792)
                                        _stmt_stack[-1].append(value_793)
                                        value_794 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_791, value_793)
                                        _stmt_stack[-1].append(value_794)
                                        local_t2p_l146_e0c98ecf34_794 = value_794
                                        _roots.scopes[-1].append(local_t2p_l146_e0c98ecf34_794)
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
                                    value_796 = local_t2p_l146_e0c98ecf34_794
                                    value_797 = _Cell(value_796)
                                    _stmt_stack[-1].append(value_797)
                                    value_798 = local_t2p_l144_afba9a0f90_781
                                    value_799 = _Cell(value_798)
                                    _stmt_stack[-1].append(value_799)
                                    value_800 = local_t2p_l145_0cd52f4c23_788
                                    value_801 = _Cell(value_800)
                                    _stmt_stack[-1].append(value_801)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_802 = local_t2p_l79_e582939d8a_3.get()
                                            value_803 = _Cell(value_802)
                                            value_804 = _Vector([value_803], 1)
                                            local_t2p_l147_f90dc91665_804 = _roots.bind(_Cell(value_804))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_806 = _roots.keep(local_t2p_l147_f90dc91665_804)
                                        value_807 = value_806
                                    value_808 = _Cell(value_807)
                                    _stmt_stack[-1].append(value_808)
                                    value_809 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_797, value_799, value_801, value_808)
                                    _stmt_stack[-1].append(value_809)
                                    value_810 = value_809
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
                    except BaseException as value_234:
                        value_233 = value_234
                if value_233 is not None:
                    raise value_233
            _stmt_stack.append([])
            try:
                value_811 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_811)
                raise _Return(value_811)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_726ca5da6a = False
def fn____npm_cache_packages_e149b34141797f1bdf_726ca5da6a(state, local_t2p_l1165_8bd52573a1_0, local_t2p_l1166_b1b476dc6f_1, local_t2p_l1167_fd2efa5cf4_2, local_t2p_l1168_3f78e27409_3, local_t2p_l1169_09211bbcc4_4, local_t2p_l1170_35fe6f9258_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_726ca5da6a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_726ca5da6a, unit_232313f05355, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_726ca5da6a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_726ca5da6a = True
    with state._heap.frame(state, (local_t2p_l1165_8bd52573a1_0, local_t2p_l1166_b1b476dc6f_1, local_t2p_l1167_fd2efa5cf4_2, local_t2p_l1168_3f78e27409_3, local_t2p_l1169_09211bbcc4_4, local_t2p_l1170_35fe6f9258_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1170_35fe6f9258_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1165_8bd52573a1_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("Lt")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_8, value_10, value_11)
                value_13 = value_12
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_15)
                if value_16:
                    value_18 = local_t2p_l1169_09211bbcc4_4.get()
                    _stmt_stack[-1].append(value_18)
                    value_17 = value_18
                else:
                    with _roots.heap.scope_context:
                        try:
                            value_19 = local_t2p_l1169_09211bbcc4_4.get()
                            local_t2p_l1171_ea6239606a_19 = value_19
                            _roots.scopes[-1].append(local_t2p_l1171_ea6239606a_19)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_21 = local_t2p_l1171_ea6239606a_19
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = "optional"
                            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_22, value_25)
                            _stmt_stack[-1].append(value_26)
                            local_t2p_l1172_1d2f792765_26 = value_26
                            _roots.scopes[-1].append(local_t2p_l1172_1d2f792765_26)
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
                            value_28 = local_t2p_l1171_ea6239606a_19
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = local_t2p_l1172_1d2f792765_26
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_29, value_31)
                            _stmt_stack[-1].append(value_32)
                            local_t2p_l1173_1088a66643_32 = value_32
                            _roots.scopes[-1].append(local_t2p_l1173_1088a66643_32)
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
                        value_34 = local_t2p_l1173_1088a66643_32
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l1171_ea6239606a_19
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l1172_1d2f792765_26
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        with _roots.heap.scope_context:
                            try:
                                value_40 = _Vector([], 0)
                                local_t2p_l1174_300cd6e339_40 = _roots.bind(_Cell(value_40))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_42 = _roots.keep(local_t2p_l1174_300cd6e339_40)
                            value_43 = value_42
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_35, value_37, value_39, value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = value_45
                    value_17 = value_46
                _roots.operands[0].append(value_17)
                return value_17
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2864c31520 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2864c31520(state, local_t2p_l1180_69ee3a64e9_0, local_t2p_l1181_a60fc97425_1, local_t2p_l1182_251035fd7c_2, local_t2p_l1183_8fe28f77ba_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2864c31520"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2864c31520, unit_025fc604b542, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2864c31520:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_5 as unit_025fc604b542
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2864c31520 = True
    with state._heap.frame(state, (local_t2p_l1180_69ee3a64e9_0, local_t2p_l1181_a60fc97425_1, local_t2p_l1182_251035fd7c_2, local_t2p_l1183_8fe28f77ba_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1181_a60fc97425_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1183_8fe28f77ba_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1180_69ee3a64e9_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1183_8fe28f77ba_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_025fc604b542.fn____npm_cache_packages_e149b34141797f1bdf_9941937674(state, value_6, value_8, value_10, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cfa6f2d640 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cfa6f2d640(state, local_t2p_l1453_f235627b99_0, local_t2p_l1454_ea662182fb_1, local_t2p_l1455_12aa55b642_2, local_t2p_l1456_c9ca9afa10_3, local_t2p_l1457_fed9838c88_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cfa6f2d640"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cfa6f2d640, unit_232313f05355, unit_8bbb157562b1, unit_a30dd35574e2, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cfa6f2d640:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_e as unit_a30dd35574e2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cfa6f2d640 = True
    with state._heap.frame(state, (local_t2p_l1453_f235627b99_0, local_t2p_l1454_ea662182fb_1, local_t2p_l1455_12aa55b642_2, local_t2p_l1456_c9ca9afa10_3, local_t2p_l1457_fed9838c88_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:32198")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("convertSchema")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(2.0)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("function convertSchema(schema, ctx) {\n    if (typeof schema === \"boolean\") {\n        return schema ? z.any() : z.never();\n    }\n    // Convert base schema first (ignoring composition keywords)\n    let baseSchema = convertBaseSchema(schema, ctx);\n    const hasExplicitType = schema.type || schema.enum !== undefined || schema.const !== undefined;\n    // Process composition keywords LAST (they can appear together)\n    // Handle anyOf - wrap base schema with union\n    if (schema.anyOf && Array.isArray(schema.anyOf)) {\n        const options = schema.anyOf.map((s) => convertSchema(s, ctx));\n        const anyOfUnion = z.union(options);\n        baseSchema = hasExplicitType ? z.intersection(baseSchema, anyOfUnion) : anyOfUnion;\n    }\n    // Handle oneOf - exclusive union (exactly one must match)\n    if (schema.oneOf && Array.isArray(schema.oneOf)) {\n        const options = schema.oneOf.map((s) => convertSchema(s, ctx));\n        const oneOfUnion = z.xor(options);\n        baseSchema = hasExplicitType ? z.intersection(baseSchema, oneOfUnion) : oneOfUnion;\n    }\n    // Handle allOf - wrap base schema with intersection\n    if (schema.allOf && Array.isArray(schema.allOf)) {\n        if (schema.allOf.length === 0) {\n            baseSchema = hasExplicitType ? baseSchema : z.any();\n        }\n        else {\n            let result = hasExplicitType ? baseSchema : convertSchema(schema.allOf[0], ctx);\n            const startIdx = hasExplicitType ? 0 : 1;\n            for (let i = startIdx; i < schema.allOf.length; i++) {\n                result = z.intersection(result, convertSchema(schema.allOf[i], ctx));\n            }\n            baseSchema = result;\n        }\n    }\n    // Handle nullable (OpenAPI 3.0)\n    if (schema.nullable === true && ctx.version === \"openapi-3.0\") {\n        baseSchema = z.nullable(baseSchema);\n    }\n    // Handle readOnly\n    if (schema.readOnly === true) {\n        baseSchema = z.readonly(baseSchema);\n    }\n    // Apply `default` so it wraps the fully-composed schema. This ensures `parse(undefined) -> default` works regardless of which branch of `convertBaseSchema` produced the inner schema (enum/const/not/typed/etc.).\n    if (schema.default !== undefined) {\n        baseSchema = baseSchema.default(schema.default);\n    }\n    // Collect non-description annotation metadata into the user-supplied registry. Description is handled separately below via `.describe()` to preserve the contract that `schema.description` reads from globalRegistry.\n    const extraMeta = {};\n    const coreMetadataKeys = [\"$id\", \"id\", \"$comment\", \"$anchor\", \"$vocabulary\", \"$dynamicRef\", \"$dynamicAnchor\"];\n    for (const key of coreMetadataKeys) {\n        if (key in schema) {\n            extraMeta[key] = schema[key];\n        }\n    }\n    const contentMetadataKeys = [\"contentEncoding\", \"contentMediaType\", \"contentSchema\"];\n    for (const key of contentMetadataKeys) {\n        if (key in schema) {\n            extraMeta[key] = schema[key];\n        }\n    }\n    // `propertyNames` and `contains` are enforced by a guard, which `toJSONSchema` cannot infer, so the original keyword is carried as metadata to keep the round-trip lossless. Only where it was actually applied: on any other type it is inert, and on a `$ref` the metadata would land on the target every reference shares. A carried subschema is copied verbatim while the root `$defs` stay behind, so one holding a `$ref` is dropped rather than emitted as a dangling reference.\n    if (schema.type === \"object\" && schema.$ref === undefined) {\n        if (schema.propertyNames !== undefined && !containsRef(schema.propertyNames)) {\n            extraMeta.propertyNames = schema.propertyNames;\n        }\n        for (const key of [\"minProperties\", \"maxProperties\"]) {\n            if (schema[key] !== undefined)\n                extraMeta[key] = schema[key];\n        }\n    }\n    if (schema.type === \"array\" && schema.$ref === undefined) {\n        if (schema.contains !== undefined && !containsRef(schema.contains)) {\n            extraMeta.contains = schema.contains;\n        }\n        for (const key of [\"uniqueItems\", \"minContains\", \"maxContains\"]) {\n            if (schema[key] !== undefined)\n                extraMeta[key] = schema[key];\n        }\n    }\n    for (const key of Object.keys(schema)) {\n        if (!RECOGNIZED_KEYS.has(key)) {\n            assignProp(extraMeta, key, schema[key]);\n        }\n    }\n    if (Object.keys(extraMeta).length > 0) {\n        ctx.registry.add(baseSchema, extraMeta);\n    }\n    // Apply description last. `.describe()` clones the schema and sets `_zod.parent` on the clone, so registry lookups on the returned reference still resolve `extraMeta` via parent inheritance.\n    if (schema.description) {\n        baseSchema = baseSchema.describe(schema.description);\n    }\n    return baseSchema;\n}")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_12()
                    return _Function(unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee, invoke, clone, state._function_code(unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_6, value_7, value_8, value_9, value_10, value_11, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                with _roots.heap.scope_context:
                    try:
                        value_19 = local_t2p_l1457_fed9838c88_4.get()
                        value_20 = _Cell(value_19)
                        value_21 = local_t2p_l1453_f235627b99_0.get()
                        value_22 = _Cell(value_21)
                        value_23 = _Vector([value_20, value_22], 2)
                        local_t2p_l1458_85e10000f8_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l1458_85e10000f8_23)
                    value_26 = value_25
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("convertSchema")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(True)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_16, value_18, value_27, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                _roots.operands[0].append(value_30)
                return value_30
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
