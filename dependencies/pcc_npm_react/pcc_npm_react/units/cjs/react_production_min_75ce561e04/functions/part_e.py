# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_react._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_react import _values as _storage
_linked_fn____tagcompiler_target_npm_catalog_eviden_d3adeb8bdf = False
def fn____tagcompiler_target_npm_catalog_eviden_d3adeb8bdf(state, local_t2p_l43856_28c0ea95fd_0, local_t2p_l43857_fa1c1d17b4_1, local_t2p_l43858_3e87f7669a_2, local_t2p_l43859_853f022fd4_3, local_t2p_l43860_75666382a9_4, local_t2p_l43861_c1003e366f_5, local_t2p_l43862_d207cccb43_6, local_t2p_l43863_ca17400bf5_7):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_d3adeb8bdf"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_d3adeb8bdf, unit_33546270c355, unit_978244ecfe9e
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_d3adeb8bdf:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_9 as unit_33546270c355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn____tagcompiler_target_npm_catalog_eviden_d3adeb8bdf = True
    with state._heap.frame(state, (local_t2p_l43856_28c0ea95fd_0, local_t2p_l43857_fa1c1d17b4_1, local_t2p_l43858_3e87f7669a_2, local_t2p_l43859_853f022fd4_3, local_t2p_l43860_75666382a9_4, local_t2p_l43861_c1003e366f_5, local_t2p_l43862_d207cccb43_6, local_t2p_l43863_ca17400bf5_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l43856_28c0ea95fd_0.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l43857_fa1c1d17b4_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l43858_3e87f7669a_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l43859_853f022fd4_3.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l43863_ca17400bf5_7.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l43860_75666382a9_4.get()
                _roots.operands[-1].append(value_19)
                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l43861_c1003e366f_5.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l43862_d207cccb43_6.get()
                _roots.operands[-1].append(value_25)
                value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l43863_ca17400bf5_7.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(0.0)
                _roots.operands[-1].append(value_30)
                value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_29, value_30)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = local_t2p_l43863_ca17400bf5_7.get()
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(1.0)
                _roots.operands[-1].append(value_35)
                value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_34, value_35)
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = local_t2p_l43863_ca17400bf5_7.get()
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(2.0)
                _roots.operands[-1].append(value_40)
                value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_39, value_40)
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = unit_33546270c355.fn____tagcompiler_target_npm_catalog_eviden_4dbbab3a2f(state, value_10, value_12, value_14, value_16, value_18, value_21, value_24, value_27, value_32, value_37, value_42)
                _roots.operands[-1].append(value_43)
                _roots.operands[0].append(value_43)
                return value_43
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_0f239b7818 = False
def fn____tagcompiler_target_npm_catalog_eviden_0f239b7818(state, local_t2p_l43876_26c18e6435_0, local_t2p_l43877_3e02e5c08c_1, local_t2p_l43878_f9f0b6b4e6_2, local_t2p_l43879_81ece5491b_3, local_t2p_l43880_cde615d9b2_4):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_0f239b7818"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_0f239b7818, unit_16b0b8b12fbf, unit_978244ecfe9e
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_0f239b7818:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_d as unit_16b0b8b12fbf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn____tagcompiler_target_npm_catalog_eviden_0f239b7818 = True
    with state._heap.frame(state, (local_t2p_l43876_26c18e6435_0, local_t2p_l43877_3e02e5c08c_1, local_t2p_l43878_f9f0b6b4e6_2, local_t2p_l43879_81ece5491b_3, local_t2p_l43880_cde615d9b2_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l43876_26c18e6435_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l43880_cde615d9b2_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l43877_3e02e5c08c_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l43878_f9f0b6b4e6_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l43879_81ece5491b_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l43880_cde615d9b2_4.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(0.0)
                _roots.operands[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_20, value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l43880_cde615d9b2_4.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(1.0)
                _roots.operands[-1].append(value_26)
                value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_25, value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_16b0b8b12fbf.fn____tagcompiler_target_npm_catalog_eviden_42956f85b6(state, value_7, value_9, value_12, value_15, value_18, value_23, value_28)
                _roots.operands[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_6552a4fa91 = False
def fn____tagcompiler_target_npm_catalog_eviden_6552a4fa91(state, local_t2p_l44198_f52e55faa2_0, local_t2p_l44199_a483f79ef9_1, local_t2p_l44200_54db03e0a0_2, local_t2p_l44201_0329b52f19_3):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_6552a4fa91"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_6552a4fa91, unit_978244ecfe9e, unit_b937c6a42e19
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_6552a4fa91:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_c as unit_b937c6a42e19
        _linked_fn____tagcompiler_target_npm_catalog_eviden_6552a4fa91 = True
    with state._heap.frame(state, (local_t2p_l44198_f52e55faa2_0, local_t2p_l44199_a483f79ef9_1, local_t2p_l44200_54db03e0a0_2, local_t2p_l44201_0329b52f19_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l44201_0329b52f19_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l44198_f52e55faa2_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l44199_a483f79ef9_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l44200_54db03e0a0_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l44201_0329b52f19_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(0.0)
                _roots.operands[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_17, value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_b937c6a42e19.fn____tagcompiler_target_npm_catalog_eviden_59945dcfa2(state, value_6, value_9, value_12, value_15, value_20)
                _roots.operands[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_7e603efc85 = False
def fn____tagcompiler_target_npm_catalog_eviden_7e603efc85(state, local_t2p_l44274_aba31ffdc5_0, local_t2p_l44275_60861d2524_1, local_t2p_l44276_43ab6aac3a_2, local_t2p_l44277_ac24810e78_3, local_t2p_l44278_2f6234dc0c_4):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_7e603efc85"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_7e603efc85, unit_232313f05355, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_7e603efc85:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_7e603efc85 = True
    with state._heap.frame(state, (local_t2p_l44274_aba31ffdc5_0, local_t2p_l44275_60861d2524_1, local_t2p_l44276_43ab6aac3a_2, local_t2p_l44277_ac24810e78_3, local_t2p_l44278_2f6234dc0c_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = _Cell("a")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(True)
                _roots.operands[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l44279_3ce75e35f6_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = local_t2p_l44279_3ce75e35f6_8.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_11, value_13)
            with _roots.heap.statement_context:
                value_19 = local_t2p_l44279_3ce75e35f6_8.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l44278_2f6234dc0c_4.get()
                _roots.operands[-1].append(value_21)
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_20, value_23)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_43 = local_t2p_l44277_ac24810e78_3.get()
                        _roots.operands[-1].append(value_43)
                        value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                        _roots.operands[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        value_46 = _Cell("updater")
                        _roots.operands[-1].append(value_46)
                        value_47 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_45, value_46)
                        _roots.operands[-1].append(value_47)
                        local_t2p_l44282_53fa2e9df6_47 = _roots.bind(_Cell(value_47))
                    with _roots.heap.statement_context:
                        value_49 = local_t2p_l44282_53fa2e9df6_47.get()
                        _roots.operands[-1].append(value_49)
                        value_50 = _storage._copy_37f69ecb266d05(value_49, False)
                        _roots.operands[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _roots.operands[-1].append(value_51)
                        value_52 = "enqueueForceUpdate"
                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_52,))
                        _roots.operands[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _roots.operands[-1].append(value_54)
                        value_55 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_51, value_54)
                        _roots.operands[-1].append(value_55)
                        local_t2p_l44283_97ed41b99f_55 = _roots.bind(_Cell(value_55))
                    with _roots.heap.statement_context:
                        value_57 = local_t2p_l44282_53fa2e9df6_47.get()
                        _roots.operands[-1].append(value_57)
                        value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                        _roots.operands[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _roots.operands[-1].append(value_59)
                        value_60 = local_t2p_l44283_97ed41b99f_55.get()
                        _roots.operands[-1].append(value_60)
                        value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                        _roots.operands[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _roots.operands[-1].append(value_62)
                        value_63 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_59, value_62)
                        _roots.operands[-1].append(value_63)
                        local_t2p_l44284_9bf5592523_63 = _roots.bind(_Cell(value_63))
                    value_65 = local_t2p_l44284_9bf5592523_63.get()
                    _roots.operands[-1].append(value_65)
                    value_66 = _storage._copy_37f69ecb266d05(value_65, False)
                    _roots.operands[-1].append(value_66)
                    value_67 = _Cell(value_66)
                    _roots.operands[-1].append(value_67)
                    value_68 = local_t2p_l44282_53fa2e9df6_47.get()
                    _roots.operands[-1].append(value_68)
                    value_69 = _storage._copy_37f69ecb266d05(value_68, False)
                    _roots.operands[-1].append(value_69)
                    value_70 = _Cell(value_69)
                    _roots.operands[-1].append(value_70)
                    value_71 = local_t2p_l44283_97ed41b99f_55.get()
                    _roots.operands[-1].append(value_71)
                    value_72 = _storage._copy_37f69ecb266d05(value_71, False)
                    _roots.operands[-1].append(value_72)
                    value_73 = _Cell(value_72)
                    _roots.operands[-1].append(value_73)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_74 = local_t2p_l44277_ac24810e78_3.get()
                            _roots.operands[-1].append(value_74)
                            value_75 = _storage._copy_37f69ecb266d05(value_74, False)
                            _roots.operands[-1].append(value_75)
                            value_76 = _Cell(value_75)
                            _roots.operands[-1].append(value_76)
                            value_77 = local_t2p_l44279_3ce75e35f6_8.get()
                            _roots.operands[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _roots.operands[-1].append(value_78)
                            value_79 = _Cell("a")
                            _roots.operands[-1].append(value_79)
                            value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_78, value_79)
                            _roots.operands[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _roots.operands[-1].append(value_81)
                            value_82 = "forceUpdate"
                            value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_82,))
                            _roots.operands[-1].append(value_83)
                            value_84 = _Cell(value_83)
                            _roots.operands[-1].append(value_84)
                            value_85 = _roots.keep(_Vector([value_76, value_81, value_84], 3))
                            local_t2p_l44285_4eae3e3780_85 = _roots.bind(_Cell(value_85))
                        value_87 = _roots.keep(local_t2p_l44285_4eae3e3780_85)
                        value_88 = _roots.keep(value_87)
                    value_89 = _Cell(value_88)
                    _roots.operands[-1].append(value_89)
                    value_90 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_67, value_70, value_73, value_89)
                    _roots.operands[-1].append(value_90)
                    value_91 = _roots.keep(value_90)
            try:
                value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_92)
                return value_92
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_2c9720cdd5 = False
def fn____tagcompiler_target_npm_catalog_eviden_2c9720cdd5(state, local_t2p_l44290_cb5f235532_0, local_t2p_l44291_b3f8589d73_1, local_t2p_l44292_55568c5109_2, local_t2p_l44293_9e8fe30db4_3, local_t2p_l44294_09f8c1a77e_4):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_2c9720cdd5"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_2c9720cdd5, unit_232313f05355, unit_d79bc5f7d0bd, unit_e6a74994bc62, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_2c9720cdd5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import arguments_676cb3286c as unit_e6a74994bc62
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_2c9720cdd5 = True
    with state._heap.frame(state, (local_t2p_l44290_cb5f235532_0, local_t2p_l44291_b3f8589d73_1, local_t2p_l44292_55568c5109_2, local_t2p_l44293_9e8fe30db4_3, local_t2p_l44294_09f8c1a77e_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = _Cell("arguments")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(True)
                _roots.operands[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l44295_badbfc78b0_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = local_t2p_l44295_badbfc78b0_8.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l44291_b3f8589d73_1.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                with _roots.heap.scope_context:
                    try:
                        value_14 = _Vector([], 0)
                        local_t2p_l44296_6faf778c8b_14 = _roots.bind(_Cell(value_14))
                    finally:
                        _roots.heap.poll()
                    value_16 = _roots.keep(local_t2p_l44296_6faf778c8b_14)
                    value_17 = _roots.keep(value_16)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(True)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l44292_55568c5109_2.get()
                _roots.operands[-1].append(value_20)
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_e6a74994bc62.fn_t2p_rt_arguments_ts_jsArgumentsNew_423___80573e0885(state, value_13, value_18, value_19, value_22)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_11, value_24)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_26 = local_t2p_l44290_cb5f235532_0.get()
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell("b")
                        _roots.operands[-1].append(value_28)
                        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_27, value_28)
                        _roots.operands[-1].append(value_29)
                        local_t2p_l44297_456313de8e_29 = _roots.bind(_Cell(value_29))
                    with _roots.heap.statement_context:
                        value_31 = local_t2p_l44297_456313de8e_29.get()
                        _roots.operands[-1].append(value_31)
                        value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                        _roots.operands[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _roots.operands[-1].append(value_33)
                        value_34 = "apply"
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_34,))
                        _roots.operands[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _roots.operands[-1].append(value_36)
                        value_37 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_33, value_36)
                        _roots.operands[-1].append(value_37)
                        local_t2p_l44298_e4533e02f5_37 = _roots.bind(_Cell(value_37))
                    with _roots.heap.statement_context:
                        value_39 = local_t2p_l44297_456313de8e_29.get()
                        _roots.operands[-1].append(value_39)
                        value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                        _roots.operands[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _roots.operands[-1].append(value_41)
                        value_42 = local_t2p_l44298_e4533e02f5_37.get()
                        _roots.operands[-1].append(value_42)
                        value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                        _roots.operands[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _roots.operands[-1].append(value_44)
                        value_45 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_41, value_44)
                        _roots.operands[-1].append(value_45)
                        local_t2p_l44299_dd694f1b1a_45 = _roots.bind(_Cell(value_45))
                    value_47 = local_t2p_l44299_dd694f1b1a_45.get()
                    _roots.operands[-1].append(value_47)
                    value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                    _roots.operands[-1].append(value_48)
                    value_49 = _Cell(value_48)
                    _roots.operands[-1].append(value_49)
                    value_50 = local_t2p_l44297_456313de8e_29.get()
                    _roots.operands[-1].append(value_50)
                    value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                    _roots.operands[-1].append(value_51)
                    value_52 = _Cell(value_51)
                    _roots.operands[-1].append(value_52)
                    value_53 = local_t2p_l44298_e4533e02f5_37.get()
                    _roots.operands[-1].append(value_53)
                    value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                    _roots.operands[-1].append(value_54)
                    value_55 = _Cell(value_54)
                    _roots.operands[-1].append(value_55)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_56 = local_t2p_l44294_09f8c1a77e_4.get()
                            _roots.operands[-1].append(value_56)
                            value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                            _roots.operands[-1].append(value_57)
                            value_58 = _Cell(value_57)
                            _roots.operands[-1].append(value_58)
                            value_59 = local_t2p_l44295_badbfc78b0_8.get()
                            _roots.operands[-1].append(value_59)
                            value_60 = _Cell(value_59)
                            _roots.operands[-1].append(value_60)
                            value_61 = _Cell("arguments")
                            _roots.operands[-1].append(value_61)
                            value_62 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_60, value_61)
                            _roots.operands[-1].append(value_62)
                            value_63 = _Cell(value_62)
                            _roots.operands[-1].append(value_63)
                            value_64 = _roots.keep(_Vector([value_58, value_63], 2))
                            local_t2p_l44300_fe4302f0e3_64 = _roots.bind(_Cell(value_64))
                        value_66 = _roots.keep(local_t2p_l44300_fe4302f0e3_64)
                        value_67 = _roots.keep(value_66)
                    value_68 = _Cell(value_67)
                    _roots.operands[-1].append(value_68)
                    value_69 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_49, value_52, value_55, value_68)
                    _roots.operands[-1].append(value_69)
                    value_70 = _roots.keep(value_69)
            try:
                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_71)
                return value_71
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_e38db2bf02 = False
def fn____tagcompiler_target_npm_catalog_eviden_e38db2bf02(state, local_t2p_l44491_2f9821344d_0, local_t2p_l44492_fc4b00eb05_1, local_t2p_l44493_cecaa914de_2, local_t2p_l44494_9370504cc7_3, local_t2p_l44495_1579812969_4, local_t2p_l44496_7b731299ee_5):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_e38db2bf02"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_e38db2bf02, unit_483f83436fb0, unit_978244ecfe9e
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_e38db2bf02:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_0 as unit_483f83436fb0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn____tagcompiler_target_npm_catalog_eviden_e38db2bf02 = True
    with state._heap.frame(state, (local_t2p_l44491_2f9821344d_0, local_t2p_l44492_fc4b00eb05_1, local_t2p_l44493_cecaa914de_2, local_t2p_l44494_9370504cc7_3, local_t2p_l44495_1579812969_4, local_t2p_l44496_7b731299ee_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l44491_2f9821344d_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l44492_fc4b00eb05_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l44496_7b731299ee_5.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l44493_cecaa914de_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l44494_9370504cc7_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l44495_1579812969_4.get()
                _roots.operands[-1].append(value_19)
                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l44496_7b731299ee_5.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(0.0)
                _roots.operands[-1].append(value_24)
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_23, value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = unit_483f83436fb0.fn____tagcompiler_target_npm_catalog_eviden_f2b92d5348(state, value_8, value_10, value_12, value_15, value_18, value_21, value_26)
                _roots.operands[-1].append(value_27)
                _roots.operands[0].append(value_27)
                return value_27
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_4ef5e15cc1 = False
def fn____tagcompiler_target_npm_catalog_eviden_4ef5e15cc1(state, local_t2p_l44557_49553d2732_0, local_t2p_l44558_626f5bc354_1, local_t2p_l44559_2d4ca532ed_2, local_t2p_l44560_40437db1e7_3, local_t2p_l44561_e289b44af7_4, local_t2p_l44562_c24fdaae68_5):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_4ef5e15cc1"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_4ef5e15cc1, unit_1d87337c8e7c, unit_978244ecfe9e
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_4ef5e15cc1:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_6 as unit_1d87337c8e7c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn____tagcompiler_target_npm_catalog_eviden_4ef5e15cc1 = True
    with state._heap.frame(state, (local_t2p_l44557_49553d2732_0, local_t2p_l44558_626f5bc354_1, local_t2p_l44559_2d4ca532ed_2, local_t2p_l44560_40437db1e7_3, local_t2p_l44561_e289b44af7_4, local_t2p_l44562_c24fdaae68_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l44557_49553d2732_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l44558_626f5bc354_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l44562_c24fdaae68_5.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l44559_2d4ca532ed_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l44560_40437db1e7_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l44561_e289b44af7_4.get()
                _roots.operands[-1].append(value_19)
                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l44562_c24fdaae68_5.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(0.0)
                _roots.operands[-1].append(value_24)
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_23, value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = unit_1d87337c8e7c.fn____tagcompiler_target_npm_catalog_eviden_18984e12e3(state, value_8, value_10, value_12, value_15, value_18, value_21, value_26)
                _roots.operands[-1].append(value_27)
                _roots.operands[0].append(value_27)
                return value_27
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_179ce255ba = False
def fn____tagcompiler_target_npm_catalog_eviden_179ce255ba(state, local_t2p_l44641_92094b7ffb_0, local_t2p_l44642_4a7d91d415_1, local_t2p_l44643_f103eee546_2, local_t2p_l44644_eb0b81d7af_3):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_179ce255ba"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_179ce255ba, unit_d79bc5f7d0bd
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_179ce255ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____tagcompiler_target_npm_catalog_eviden_179ce255ba = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l44641_92094b7ffb_0, local_t2p_l44642_4a7d91d415_1, local_t2p_l44643_f103eee546_2, local_t2p_l44644_eb0b81d7af_3, _leaf_result))

_linked_fn____tagcompiler_target_npm_catalog_eviden_8195fccdea = False
def fn____tagcompiler_target_npm_catalog_eviden_8195fccdea(state, local_t2p_l44782_92f4ff05aa_0, local_t2p_l44783_10f79d81ee_1, local_t2p_l44784_bd536ecb39_2, local_t2p_l44785_dd3bb70dc0_3, local_t2p_l44786_3906ae79ea_4):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_8195fccdea"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_8195fccdea, unit_978244ecfe9e, unit_b937c6a42e19
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_8195fccdea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_c as unit_b937c6a42e19
        _linked_fn____tagcompiler_target_npm_catalog_eviden_8195fccdea = True
    with state._heap.frame(state, (local_t2p_l44782_92f4ff05aa_0, local_t2p_l44783_10f79d81ee_1, local_t2p_l44784_bd536ecb39_2, local_t2p_l44785_dd3bb70dc0_3, local_t2p_l44786_3906ae79ea_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l44782_92f4ff05aa_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l44786_3906ae79ea_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l44783_10f79d81ee_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l44784_bd536ecb39_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l44785_dd3bb70dc0_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l44786_3906ae79ea_4.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(0.0)
                _roots.operands[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_20, value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l44786_3906ae79ea_4.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(1.0)
                _roots.operands[-1].append(value_26)
                value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_25, value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_b937c6a42e19.fn____tagcompiler_target_npm_catalog_eviden_0b1fe3801a(state, value_7, value_9, value_12, value_15, value_18, value_23, value_28)
                _roots.operands[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_046a6204d0 = False
def fn____tagcompiler_target_npm_catalog_eviden_046a6204d0(state, local_t2p_l44804_948b1472a2_0, local_t2p_l44805_5e2b69cacd_1, local_t2p_l44806_c518583776_2, local_t2p_l44807_1642a12a3a_3, local_t2p_l44808_3cf79a409c_4):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_046a6204d0"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_046a6204d0, unit_09eb61e0a42c, unit_978244ecfe9e
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_046a6204d0:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_b as unit_09eb61e0a42c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn____tagcompiler_target_npm_catalog_eviden_046a6204d0 = True
    with state._heap.frame(state, (local_t2p_l44804_948b1472a2_0, local_t2p_l44805_5e2b69cacd_1, local_t2p_l44806_c518583776_2, local_t2p_l44807_1642a12a3a_3, local_t2p_l44808_3cf79a409c_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l44804_948b1472a2_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l44808_3cf79a409c_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l44805_5e2b69cacd_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l44806_c518583776_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l44807_1642a12a3a_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l44808_3cf79a409c_4.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(0.0)
                _roots.operands[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_20, value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l44808_3cf79a409c_4.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(1.0)
                _roots.operands[-1].append(value_26)
                value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_25, value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l44808_3cf79a409c_4.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(2.0)
                _roots.operands[-1].append(value_31)
                value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_30, value_31)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_09eb61e0a42c.fn____tagcompiler_target_npm_catalog_eviden_1348c0862a(state, value_7, value_9, value_12, value_15, value_18, value_23, value_28, value_33)
                _roots.operands[-1].append(value_34)
                _roots.operands[0].append(value_34)
                return value_34
            return None
        except _Return as returned:
            return returned.value
