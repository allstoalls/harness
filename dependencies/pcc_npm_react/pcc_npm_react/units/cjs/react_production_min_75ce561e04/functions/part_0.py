# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_react._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_react import _values as _storage
_linked_fn____tagcompiler_target_npm_catalog_eviden_e1e77f70f0 = False
def fn____tagcompiler_target_npm_catalog_eviden_e1e77f70f0(state, local_t2p_l43713_adb413b600_0, local_t2p_l43714_e3885839c7_1, local_t2p_l43715_d21a8f7e8e_2, local_t2p_l43716_5839ea056b_3, local_t2p_l43717_8388eb1199_4):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_e1e77f70f0"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_e1e77f70f0, unit_80ec6f87fd76, unit_978244ecfe9e
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_e1e77f70f0:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_5 as unit_80ec6f87fd76
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn____tagcompiler_target_npm_catalog_eviden_e1e77f70f0 = True
    with state._heap.frame(state, (local_t2p_l43713_adb413b600_0, local_t2p_l43714_e3885839c7_1, local_t2p_l43715_d21a8f7e8e_2, local_t2p_l43716_5839ea056b_3, local_t2p_l43717_8388eb1199_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l43713_adb413b600_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l43717_8388eb1199_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l43714_e3885839c7_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l43715_d21a8f7e8e_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l43716_5839ea056b_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l43717_8388eb1199_4.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(0.0)
                _roots.operands[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_20, value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_80ec6f87fd76.fn____tagcompiler_target_npm_catalog_eviden_273fd9b248(state, value_7, value_9, value_12, value_15, value_18, value_23)
                _roots.operands[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_bf79d1eb5b = False
def fn____tagcompiler_target_npm_catalog_eviden_bf79d1eb5b(state, local_t2p_l43947_39453f6887_0, local_t2p_l43948_412a5efff4_1, local_t2p_l43949_37e7c7f456_2, local_t2p_l43950_4cbc47a519_3, local_t2p_l43951_90f2fc80d7_4):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_bf79d1eb5b"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_bf79d1eb5b, unit_768e921ebb42, unit_978244ecfe9e
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_bf79d1eb5b:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_f as unit_768e921ebb42
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn____tagcompiler_target_npm_catalog_eviden_bf79d1eb5b = True
    with state._heap.frame(state, (local_t2p_l43947_39453f6887_0, local_t2p_l43948_412a5efff4_1, local_t2p_l43949_37e7c7f456_2, local_t2p_l43950_4cbc47a519_3, local_t2p_l43951_90f2fc80d7_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l43947_39453f6887_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l43951_90f2fc80d7_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l43948_412a5efff4_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l43949_37e7c7f456_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l43950_4cbc47a519_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l43951_90f2fc80d7_4.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(0.0)
                _roots.operands[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_20, value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l43951_90f2fc80d7_4.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(1.0)
                _roots.operands[-1].append(value_26)
                value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_25, value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_768e921ebb42.fn____tagcompiler_target_npm_catalog_eviden_c57be08f28(state, value_7, value_9, value_12, value_15, value_18, value_23, value_28)
                _roots.operands[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_39cff76896 = False
def fn____tagcompiler_target_npm_catalog_eviden_39cff76896(state, local_t2p_l43960_41de70068b_0, local_t2p_l43961_7d648001ba_1, local_t2p_l43962_c8a2363570_2, local_t2p_l43963_6b05152948_3):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_39cff76896"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_39cff76896, unit_768e921ebb42, unit_978244ecfe9e
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_39cff76896:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_f as unit_768e921ebb42
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn____tagcompiler_target_npm_catalog_eviden_39cff76896 = True
    with state._heap.frame(state, (local_t2p_l43960_41de70068b_0, local_t2p_l43961_7d648001ba_1, local_t2p_l43962_c8a2363570_2, local_t2p_l43963_6b05152948_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l43963_6b05152948_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l43960_41de70068b_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l43961_7d648001ba_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l43962_c8a2363570_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l43963_6b05152948_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(0.0)
                _roots.operands[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_17, value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_768e921ebb42.fn____tagcompiler_target_npm_catalog_eviden_103c48e737(state, value_6, value_9, value_12, value_15, value_20)
                _roots.operands[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_70e8463cf2 = False
def fn____tagcompiler_target_npm_catalog_eviden_70e8463cf2(state, local_t2p_l44270_08ea88e058_0, local_t2p_l44271_f3dcc3da92_1, local_t2p_l44272_991f888ac6_2, local_t2p_l44273_9041883838_3):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_70e8463cf2"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_70e8463cf2, unit_1d87337c8e7c, unit_978244ecfe9e
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_70e8463cf2:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_6 as unit_1d87337c8e7c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn____tagcompiler_target_npm_catalog_eviden_70e8463cf2 = True
    with state._heap.frame(state, (local_t2p_l44270_08ea88e058_0, local_t2p_l44271_f3dcc3da92_1, local_t2p_l44272_991f888ac6_2, local_t2p_l44273_9041883838_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l44273_9041883838_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l44270_08ea88e058_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l44271_f3dcc3da92_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l44272_991f888ac6_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l44273_9041883838_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(0.0)
                _roots.operands[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_17, value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l44273_9041883838_3.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(1.0)
                _roots.operands[-1].append(value_23)
                value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_22, value_23)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = unit_1d87337c8e7c.fn____tagcompiler_target_npm_catalog_eviden_fcdd7d9563(state, value_6, value_9, value_12, value_15, value_20, value_25)
                _roots.operands[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_f2b92d5348 = False
def fn____tagcompiler_target_npm_catalog_eviden_f2b92d5348(state, local_t2p_l44472_bcfb91e89f_0, local_t2p_l44473_0d293e1eaa_1, local_t2p_l44474_8122aa9c78_2, local_t2p_l44475_92dd6078ee_3, local_t2p_l44476_ae1081d6c6_4, local_t2p_l44477_7297ff1234_5, local_t2p_l44478_a9056e4d42_6):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_f2b92d5348"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_f2b92d5348, unit_51fda80c043a, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_f2b92d5348:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_f2b92d5348 = True
    with state._heap.frame(state, (local_t2p_l44472_bcfb91e89f_0, local_t2p_l44473_0d293e1eaa_1, local_t2p_l44474_8122aa9c78_2, local_t2p_l44475_92dd6078ee_3, local_t2p_l44476_ae1081d6c6_4, local_t2p_l44477_7297ff1234_5, local_t2p_l44478_a9056e4d42_6,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_8 = _Cell("a")
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(True)
                _roots.operands[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l44479_2e45a315e5_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l44479_2e45a315e5_10.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_13, value_15)
            with _roots.heap.statement_context:
                value_21 = local_t2p_l44479_2e45a315e5_10.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l44478_a9056e4d42_6.get()
                _roots.operands[-1].append(value_23)
                value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_22, value_25)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_45 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                    _roots.operands[-1].append(value_45)
                                    local_t2p_l44482_46d700c67e_45 = _roots.bind(_Cell(value_45))
                                with _roots.heap.statement_context:
                                    value_47 = local_t2p_l44482_46d700c67e_45.get()
                                    _roots.operands[-1].append(value_47)
                                    value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                                    _roots.operands[-1].append(value_48)
                                    value_49 = _Cell(value_48)
                                    _roots.operands[-1].append(value_49)
                                    value_50 = _Cell("$$typeof")
                                    _roots.operands[-1].append(value_50)
                                    value_51 = local_t2p_l44472_bcfb91e89f_0.get()
                                    _roots.operands[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _roots.operands[-1].append(value_52)
                                    value_53 = _Cell("u")
                                    _roots.operands[-1].append(value_53)
                                    value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_52, value_53)
                                    _roots.operands[-1].append(value_54)
                                    value_55 = _Cell(value_54)
                                    _roots.operands[-1].append(value_55)
                                    value_56 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_49, value_50, value_55)
                                with _roots.heap.statement_context:
                                    value_57 = local_t2p_l44482_46d700c67e_45.get()
                                    _roots.operands[-1].append(value_57)
                                    value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                                    _roots.operands[-1].append(value_58)
                                    value_59 = _Cell(value_58)
                                    _roots.operands[-1].append(value_59)
                                    value_60 = _Cell("_currentValue")
                                    _roots.operands[-1].append(value_60)
                                    value_61 = local_t2p_l44479_2e45a315e5_10.get()
                                    _roots.operands[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _roots.operands[-1].append(value_62)
                                    value_63 = _Cell("a")
                                    _roots.operands[-1].append(value_63)
                                    value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_62, value_63)
                                    _roots.operands[-1].append(value_64)
                                    value_65 = _Cell(value_64)
                                    _roots.operands[-1].append(value_65)
                                    value_66 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_59, value_60, value_65)
                                with _roots.heap.statement_context:
                                    value_67 = local_t2p_l44482_46d700c67e_45.get()
                                    _roots.operands[-1].append(value_67)
                                    value_68 = _storage._copy_37f69ecb266d05(value_67, False)
                                    _roots.operands[-1].append(value_68)
                                    value_69 = _Cell(value_68)
                                    _roots.operands[-1].append(value_69)
                                    value_70 = _Cell("_currentValue2")
                                    _roots.operands[-1].append(value_70)
                                    value_71 = local_t2p_l44479_2e45a315e5_10.get()
                                    _roots.operands[-1].append(value_71)
                                    value_72 = _Cell(value_71)
                                    _roots.operands[-1].append(value_72)
                                    value_73 = _Cell("a")
                                    _roots.operands[-1].append(value_73)
                                    value_74 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_72, value_73)
                                    _roots.operands[-1].append(value_74)
                                    value_75 = _Cell(value_74)
                                    _roots.operands[-1].append(value_75)
                                    value_76 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_69, value_70, value_75)
                                with _roots.heap.statement_context:
                                    value_77 = local_t2p_l44482_46d700c67e_45.get()
                                    _roots.operands[-1].append(value_77)
                                    value_78 = _storage._copy_37f69ecb266d05(value_77, False)
                                    _roots.operands[-1].append(value_78)
                                    value_79 = _Cell(value_78)
                                    _roots.operands[-1].append(value_79)
                                    value_80 = _Cell("_threadCount")
                                    _roots.operands[-1].append(value_80)
                                    value_81 = 0.0
                                    value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_81,))
                                    _roots.operands[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _roots.operands[-1].append(value_83)
                                    value_84 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_79, value_80, value_83)
                                with _roots.heap.statement_context:
                                    value_85 = local_t2p_l44482_46d700c67e_45.get()
                                    _roots.operands[-1].append(value_85)
                                    value_86 = _storage._copy_37f69ecb266d05(value_85, False)
                                    _roots.operands[-1].append(value_86)
                                    value_87 = _Cell(value_86)
                                    _roots.operands[-1].append(value_87)
                                    value_88 = _Cell("Provider")
                                    _roots.operands[-1].append(value_88)
                                    value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                                    _roots.operands[-1].append(value_89)
                                    value_90 = _Cell(value_89)
                                    _roots.operands[-1].append(value_90)
                                    value_91 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_87, value_88, value_90)
                                with _roots.heap.statement_context:
                                    value_92 = local_t2p_l44482_46d700c67e_45.get()
                                    _roots.operands[-1].append(value_92)
                                    value_93 = _storage._copy_37f69ecb266d05(value_92, False)
                                    _roots.operands[-1].append(value_93)
                                    value_94 = _Cell(value_93)
                                    _roots.operands[-1].append(value_94)
                                    value_95 = _Cell("Consumer")
                                    _roots.operands[-1].append(value_95)
                                    value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                                    _roots.operands[-1].append(value_96)
                                    value_97 = _Cell(value_96)
                                    _roots.operands[-1].append(value_97)
                                    value_98 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_94, value_95, value_97)
                                with _roots.heap.statement_context:
                                    value_99 = local_t2p_l44482_46d700c67e_45.get()
                                    _roots.operands[-1].append(value_99)
                                    value_100 = _storage._copy_37f69ecb266d05(value_99, False)
                                    _roots.operands[-1].append(value_100)
                                    value_101 = _Cell(value_100)
                                    _roots.operands[-1].append(value_101)
                                    value_102 = _Cell("_defaultValue")
                                    _roots.operands[-1].append(value_102)
                                    value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                                    _roots.operands[-1].append(value_103)
                                    value_104 = _Cell(value_103)
                                    _roots.operands[-1].append(value_104)
                                    value_105 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_101, value_102, value_104)
                                with _roots.heap.statement_context:
                                    value_106 = local_t2p_l44482_46d700c67e_45.get()
                                    _roots.operands[-1].append(value_106)
                                    value_107 = _storage._copy_37f69ecb266d05(value_106, False)
                                    _roots.operands[-1].append(value_107)
                                    value_108 = _Cell(value_107)
                                    _roots.operands[-1].append(value_108)
                                    value_109 = _Cell("_globalName")
                                    _roots.operands[-1].append(value_109)
                                    value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                                    _roots.operands[-1].append(value_110)
                                    value_111 = _Cell(value_110)
                                    _roots.operands[-1].append(value_111)
                                    value_112 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_108, value_109, value_111)
                                value_113 = local_t2p_l44482_46d700c67e_45.get()
                                _roots.operands[-1].append(value_113)
                                value_114 = _storage._copy_37f69ecb266d05(value_113, False)
                                _roots.operands[-1].append(value_114)
                                value_115 = _roots.keep(value_114)
                            local_t2p_l44483_3a39256740_115 = _roots.bind(_Cell(value_115))
                        with _roots.heap.statement_context:
                            value_117 = local_t2p_l44479_2e45a315e5_10.get()
                            _roots.operands[-1].append(value_117)
                            value_118 = _Cell(value_117)
                            _roots.operands[-1].append(value_118)
                            value_119 = local_t2p_l44483_3a39256740_115.get()
                            _roots.operands[-1].append(value_119)
                            value_120 = _storage._copy_37f69ecb266d05(value_119, False)
                            _roots.operands[-1].append(value_120)
                            value_121 = _Cell(value_120)
                            _roots.operands[-1].append(value_121)
                            value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_118, value_121)
                        value_123 = local_t2p_l44483_3a39256740_115.get()
                        _roots.operands[-1].append(value_123)
                        value_124 = _storage._copy_37f69ecb266d05(value_123, False)
                        _roots.operands[-1].append(value_124)
                        value_125 = _roots.keep(value_124)
                    value_126 = _roots.keep(value_125)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_127 = local_t2p_l44479_2e45a315e5_10.get()
                        _roots.operands[-1].append(value_127)
                        value_128 = _Cell(value_127)
                        _roots.operands[-1].append(value_128)
                        value_129 = _Cell("a")
                        _roots.operands[-1].append(value_129)
                        value_130 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_128, value_129)
                        _roots.operands[-1].append(value_130)
                        local_t2p_l44484_bcd2489584_130 = _roots.bind(_Cell(value_130))
                    try:
                        value_132 = "Provider"
                        value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_132,))
                        local_t2p_l44485_b074d8ed8b_133 = _roots.bind(_Cell(value_133))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_135 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                    _roots.operands[-1].append(value_135)
                                    local_t2p_l44486_b32dfd6c85_135 = _roots.bind(_Cell(value_135))
                                with _roots.heap.statement_context:
                                    value_137 = local_t2p_l44486_b32dfd6c85_135.get()
                                    _roots.operands[-1].append(value_137)
                                    value_138 = _storage._copy_37f69ecb266d05(value_137, False)
                                    _roots.operands[-1].append(value_138)
                                    value_139 = _Cell(value_138)
                                    _roots.operands[-1].append(value_139)
                                    value_140 = _Cell("$$typeof")
                                    _roots.operands[-1].append(value_140)
                                    value_141 = local_t2p_l44473_0d293e1eaa_1.get()
                                    _roots.operands[-1].append(value_141)
                                    value_142 = _Cell(value_141)
                                    _roots.operands[-1].append(value_142)
                                    value_143 = _Cell("t")
                                    _roots.operands[-1].append(value_143)
                                    value_144 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_142, value_143)
                                    _roots.operands[-1].append(value_144)
                                    value_145 = _Cell(value_144)
                                    _roots.operands[-1].append(value_145)
                                    value_146 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_139, value_140, value_145)
                                with _roots.heap.statement_context:
                                    value_147 = local_t2p_l44486_b32dfd6c85_135.get()
                                    _roots.operands[-1].append(value_147)
                                    value_148 = _storage._copy_37f69ecb266d05(value_147, False)
                                    _roots.operands[-1].append(value_148)
                                    value_149 = _Cell(value_148)
                                    _roots.operands[-1].append(value_149)
                                    value_150 = _Cell("_context")
                                    _roots.operands[-1].append(value_150)
                                    value_151 = local_t2p_l44479_2e45a315e5_10.get()
                                    _roots.operands[-1].append(value_151)
                                    value_152 = _Cell(value_151)
                                    _roots.operands[-1].append(value_152)
                                    value_153 = _Cell("a")
                                    _roots.operands[-1].append(value_153)
                                    value_154 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_152, value_153)
                                    _roots.operands[-1].append(value_154)
                                    value_155 = _Cell(value_154)
                                    _roots.operands[-1].append(value_155)
                                    value_156 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_149, value_150, value_155)
                                value_157 = local_t2p_l44486_b32dfd6c85_135.get()
                                _roots.operands[-1].append(value_157)
                                value_158 = _storage._copy_37f69ecb266d05(value_157, False)
                                _roots.operands[-1].append(value_158)
                                value_159 = _roots.keep(value_158)
                            local_t2p_l44487_7f006ba580_159 = _roots.bind(_Cell(value_159))
                        with _roots.heap.statement_context:
                            value_161 = local_t2p_l44484_bcd2489584_130.get()
                            _roots.operands[-1].append(value_161)
                            value_162 = _storage._copy_37f69ecb266d05(value_161, False)
                            _roots.operands[-1].append(value_162)
                            value_163 = _Cell(value_162)
                            _roots.operands[-1].append(value_163)
                            value_164 = local_t2p_l44485_b074d8ed8b_133.get()
                            _roots.operands[-1].append(value_164)
                            value_165 = _storage._copy_37f69ecb266d05(value_164, False)
                            _roots.operands[-1].append(value_165)
                            value_166 = _Cell(value_165)
                            _roots.operands[-1].append(value_166)
                            value_167 = local_t2p_l44487_7f006ba580_159.get()
                            _roots.operands[-1].append(value_167)
                            value_168 = _storage._copy_37f69ecb266d05(value_167, False)
                            _roots.operands[-1].append(value_168)
                            value_169 = _Cell(value_168)
                            _roots.operands[-1].append(value_169)
                            value_170 = _Cell(True)
                            _roots.operands[-1].append(value_170)
                            value_171 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_163, value_166, value_169, value_170)
                        value_172 = local_t2p_l44487_7f006ba580_159.get()
                        _roots.operands[-1].append(value_172)
                        value_173 = _storage._copy_37f69ecb266d05(value_172, False)
                        _roots.operands[-1].append(value_173)
                        value_174 = _roots.keep(value_173)
                    value_175 = _roots.keep(value_174)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_176 = local_t2p_l44479_2e45a315e5_10.get()
                        _roots.operands[-1].append(value_176)
                        value_177 = _Cell(value_176)
                        _roots.operands[-1].append(value_177)
                        value_178 = _Cell("a")
                        _roots.operands[-1].append(value_178)
                        value_179 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_177, value_178)
                        _roots.operands[-1].append(value_179)
                        local_t2p_l44488_354c39d022_179 = _roots.bind(_Cell(value_179))
                    try:
                        value_181 = "Consumer"
                        value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_181,))
                        local_t2p_l44489_6d16c93299_182 = _roots.bind(_Cell(value_182))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_184 = local_t2p_l44479_2e45a315e5_10.get()
                            _roots.operands[-1].append(value_184)
                            value_185 = _Cell(value_184)
                            _roots.operands[-1].append(value_185)
                            value_186 = _Cell("a")
                            _roots.operands[-1].append(value_186)
                            value_187 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_185, value_186)
                            _roots.operands[-1].append(value_187)
                            local_t2p_l44490_c12c7c2ed5_187 = _roots.bind(_Cell(value_187))
                        with _roots.heap.statement_context:
                            value_189 = local_t2p_l44488_354c39d022_179.get()
                            _roots.operands[-1].append(value_189)
                            value_190 = _storage._copy_37f69ecb266d05(value_189, False)
                            _roots.operands[-1].append(value_190)
                            value_191 = _Cell(value_190)
                            _roots.operands[-1].append(value_191)
                            value_192 = local_t2p_l44489_6d16c93299_182.get()
                            _roots.operands[-1].append(value_192)
                            value_193 = _storage._copy_37f69ecb266d05(value_192, False)
                            _roots.operands[-1].append(value_193)
                            value_194 = _Cell(value_193)
                            _roots.operands[-1].append(value_194)
                            value_195 = local_t2p_l44490_c12c7c2ed5_187.get()
                            _roots.operands[-1].append(value_195)
                            value_196 = _storage._copy_37f69ecb266d05(value_195, False)
                            _roots.operands[-1].append(value_196)
                            value_197 = _Cell(value_196)
                            _roots.operands[-1].append(value_197)
                            value_198 = _Cell(True)
                            _roots.operands[-1].append(value_198)
                            value_199 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_191, value_194, value_197, value_198)
                        value_200 = local_t2p_l44490_c12c7c2ed5_187.get()
                        _roots.operands[-1].append(value_200)
                        value_201 = _storage._copy_37f69ecb266d05(value_200, False)
                        _roots.operands[-1].append(value_201)
                        value_202 = _roots.keep(value_201)
                    value_203 = _roots.keep(value_202)
                _roots.operands[0].append(value_203)
                return value_203
            try:
                value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_204)
                return value_204
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_60879c37d7 = False
def fn____tagcompiler_target_npm_catalog_eviden_60879c37d7(state, local_t2p_l44526_d13b1b790f_0, local_t2p_l44527_32917a8901_1, local_t2p_l44528_7f187dfbe7_2, local_t2p_l44529_4d096fc569_3):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_60879c37d7"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_60879c37d7, unit_1457432df676
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_60879c37d7:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_2 as unit_1457432df676
        _linked_fn____tagcompiler_target_npm_catalog_eviden_60879c37d7 = True
    with state._heap.frame(state, (local_t2p_l44526_d13b1b790f_0, local_t2p_l44527_32917a8901_1, local_t2p_l44528_7f187dfbe7_2, local_t2p_l44529_4d096fc569_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l44529_4d096fc569_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l44526_d13b1b790f_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l44527_32917a8901_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l44528_7f187dfbe7_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_1457432df676.fn____tagcompiler_target_npm_catalog_eviden_da24bdae23(state, value_6, value_9, value_12, value_15)
                _roots.operands[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_b3093eb69f = False
def fn____tagcompiler_target_npm_catalog_eviden_b3093eb69f(state, local_t2p_l44530_598678286b_0, local_t2p_l44531_81594eeff6_1, local_t2p_l44532_9764685e36_2, local_t2p_l44533_a05681d4f7_3, local_t2p_l44534_cb3dee2ade_4, local_t2p_l44535_b2833d41b2_5):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_b3093eb69f"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_b3093eb69f, unit_51fda80c043a, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_b3093eb69f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_b3093eb69f = True
    with state._heap.frame(state, (local_t2p_l44530_598678286b_0, local_t2p_l44531_81594eeff6_1, local_t2p_l44532_9764685e36_2, local_t2p_l44533_a05681d4f7_3, local_t2p_l44534_cb3dee2ade_4, local_t2p_l44535_b2833d41b2_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = _Cell("a")
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(True)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l44536_a236977718_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = local_t2p_l44536_a236977718_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_12, value_14)
            with _roots.heap.statement_context:
                value_20 = local_t2p_l44536_a236977718_9.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l44535_b2833d41b2_5.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_21, value_24)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                        _roots.operands[-1].append(value_44)
                        local_t2p_l44539_f591f5f12b_44 = _roots.bind(_Cell(value_44))
                    with _roots.heap.statement_context:
                        value_46 = local_t2p_l44539_f591f5f12b_44.get()
                        _roots.operands[-1].append(value_46)
                        value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                        _roots.operands[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _roots.operands[-1].append(value_48)
                        value_49 = _Cell("$$typeof")
                        _roots.operands[-1].append(value_49)
                        value_50 = local_t2p_l44530_598678286b_0.get()
                        _roots.operands[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _roots.operands[-1].append(value_51)
                        value_52 = _Cell("v")
                        _roots.operands[-1].append(value_52)
                        value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_51, value_52)
                        _roots.operands[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _roots.operands[-1].append(value_54)
                        value_55 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_48, value_49, value_54)
                    with _roots.heap.statement_context:
                        value_56 = local_t2p_l44539_f591f5f12b_44.get()
                        _roots.operands[-1].append(value_56)
                        value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                        _roots.operands[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _roots.operands[-1].append(value_58)
                        value_59 = _Cell("render")
                        _roots.operands[-1].append(value_59)
                        value_60 = local_t2p_l44536_a236977718_9.get()
                        _roots.operands[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _roots.operands[-1].append(value_61)
                        value_62 = _Cell("a")
                        _roots.operands[-1].append(value_62)
                        value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_61, value_62)
                        _roots.operands[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _roots.operands[-1].append(value_64)
                        value_65 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_58, value_59, value_64)
                    value_66 = local_t2p_l44539_f591f5f12b_44.get()
                    _roots.operands[-1].append(value_66)
                    value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                    _roots.operands[-1].append(value_67)
                    value_68 = _roots.keep(value_67)
                _roots.operands[0].append(value_68)
                return value_68
            try:
                value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_69)
                return value_69
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_1db14551f8 = False
def fn____tagcompiler_target_npm_catalog_eviden_1db14551f8(state, local_t2p_l44540_b0c2cae1b5_0, local_t2p_l44541_56467a8e8a_1, local_t2p_l44542_720eff5645_2, local_t2p_l44543_25f052a329_3, local_t2p_l44544_96a425da58_4):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_1db14551f8"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_1db14551f8, unit_978244ecfe9e
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_1db14551f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn____tagcompiler_target_npm_catalog_eviden_1db14551f8 = True
    with state._heap.frame(state, (local_t2p_l44540_b0c2cae1b5_0, local_t2p_l44541_56467a8e8a_1, local_t2p_l44542_720eff5645_2, local_t2p_l44543_25f052a329_3, local_t2p_l44544_96a425da58_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l44540_b0c2cae1b5_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l44544_96a425da58_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l44541_56467a8e8a_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l44542_720eff5645_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l44543_25f052a329_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l44544_96a425da58_4.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(0.0)
                _roots.operands[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_20, value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = fn____tagcompiler_target_npm_catalog_eviden_b3093eb69f(state, value_7, value_9, value_12, value_15, value_18, value_23)
                _roots.operands[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_ef16df307d = False
def fn____tagcompiler_target_npm_catalog_eviden_ef16df307d(state, local_t2p_l44563_8f126fec2f_0, local_t2p_l44564_df67644f5d_1, local_t2p_l44565_fdafb7b6f0_2, local_t2p_l44566_c23bc4b6df_3, local_t2p_l44567_98423182cd_4, local_t2p_l44568_c786ebdc8c_5, local_t2p_l44569_131f4ae866_6):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_ef16df307d"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_ef16df307d, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_ef16df307d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_ef16df307d = True
    with state._heap.frame(state, (local_t2p_l44563_8f126fec2f_0, local_t2p_l44564_df67644f5d_1, local_t2p_l44565_fdafb7b6f0_2, local_t2p_l44566_c23bc4b6df_3, local_t2p_l44567_98423182cd_4, local_t2p_l44568_c786ebdc8c_5, local_t2p_l44569_131f4ae866_6,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_8 = _Cell("a")
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(True)
                _roots.operands[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l44570_af51d43328_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l44570_af51d43328_10.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_13, value_15)
            with _roots.heap.statement_context:
                value_17 = _Cell("b")
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(True)
                _roots.operands[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_17, value_18)
                _roots.operands[-1].append(value_19)
                local_t2p_l44571_e55a6872a7_19 = _roots.bind(_Cell(value_19))
            with _roots.heap.statement_context:
                value_21 = local_t2p_l44571_e55a6872a7_19.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_22, value_24)
            with _roots.heap.statement_context:
                value_30 = local_t2p_l44570_af51d43328_10.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l44568_c786ebdc8c_5.get()
                _roots.operands[-1].append(value_32)
                value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_31, value_34)
            with _roots.heap.statement_context:
                value_36 = local_t2p_l44571_e55a6872a7_19.get()
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = local_t2p_l44569_131f4ae866_6.get()
                _roots.operands[-1].append(value_38)
                value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_37, value_40)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_62 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                        _roots.operands[-1].append(value_62)
                        local_t2p_l44574_ee6e59c141_62 = _roots.bind(_Cell(value_62))
                    with _roots.heap.statement_context:
                        value_64 = local_t2p_l44574_ee6e59c141_62.get()
                        _roots.operands[-1].append(value_64)
                        value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                        _roots.operands[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _roots.operands[-1].append(value_66)
                        value_67 = _Cell("$$typeof")
                        _roots.operands[-1].append(value_67)
                        value_68 = local_t2p_l44563_8f126fec2f_0.get()
                        _roots.operands[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _roots.operands[-1].append(value_69)
                        value_70 = _Cell("x")
                        _roots.operands[-1].append(value_70)
                        value_71 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_69, value_70)
                        _roots.operands[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _roots.operands[-1].append(value_72)
                        value_73 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_66, value_67, value_72)
                    with _roots.heap.statement_context:
                        value_74 = local_t2p_l44574_ee6e59c141_62.get()
                        _roots.operands[-1].append(value_74)
                        value_75 = _storage._copy_37f69ecb266d05(value_74, False)
                        _roots.operands[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _roots.operands[-1].append(value_76)
                        value_77 = _Cell("type")
                        _roots.operands[-1].append(value_77)
                        value_78 = local_t2p_l44570_af51d43328_10.get()
                        _roots.operands[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _roots.operands[-1].append(value_79)
                        value_80 = _Cell("a")
                        _roots.operands[-1].append(value_80)
                        value_81 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_79, value_80)
                        _roots.operands[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _roots.operands[-1].append(value_82)
                        value_83 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_76, value_77, value_82)
                    with _roots.heap.statement_context:
                        value_84 = local_t2p_l44574_ee6e59c141_62.get()
                        _roots.operands[-1].append(value_84)
                        value_85 = _storage._copy_37f69ecb266d05(value_84, False)
                        _roots.operands[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _roots.operands[-1].append(value_86)
                        value_87 = _Cell("compare")
                        _roots.operands[-1].append(value_87)
                        with _roots.heap.scope_context:
                            try:
                                value_88 = 0.0
                                value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_88,))
                            finally:
                                _roots.heap.poll()
                            value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                            _roots.operands[-1].append(value_90)
                            value_91 = _roots.keep(value_90)
                        value_92 = _Cell(value_91)
                        _roots.operands[-1].append(value_92)
                        value_93 = local_t2p_l44571_e55a6872a7_19.get()
                        _roots.operands[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _roots.operands[-1].append(value_94)
                        value_95 = _Cell("b")
                        _roots.operands[-1].append(value_95)
                        value_96 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_94, value_95)
                        _roots.operands[-1].append(value_96)
                        value_97 = _Cell(value_96)
                        _roots.operands[-1].append(value_97)
                        value_98 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_92, value_97)
                        value_99 = value_98
                        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_99,))
                        _roots.operands[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _roots.operands[-1].append(value_101)
                        value_102 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_101)
                        if value_102:
                            value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                            _roots.operands[-1].append(value_104)
                            value_103 = value_104
                        else:
                            value_105 = local_t2p_l44571_e55a6872a7_19.get()
                            _roots.operands[-1].append(value_105)
                            value_106 = _Cell(value_105)
                            _roots.operands[-1].append(value_106)
                            value_107 = _Cell("b")
                            _roots.operands[-1].append(value_107)
                            value_108 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_106, value_107)
                            _roots.operands[-1].append(value_108)
                            value_103 = value_108
                        value_109 = _Cell(value_103)
                        _roots.operands[-1].append(value_109)
                        value_110 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_86, value_87, value_109)
                    value_111 = local_t2p_l44574_ee6e59c141_62.get()
                    _roots.operands[-1].append(value_111)
                    value_112 = _storage._copy_37f69ecb266d05(value_111, False)
                    _roots.operands[-1].append(value_112)
                    value_113 = _roots.keep(value_112)
                _roots.operands[0].append(value_113)
                return value_113
            try:
                value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_114)
                return value_114
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_689bc14a5b = False
def fn____tagcompiler_target_npm_catalog_eviden_689bc14a5b(state, local_t2p_l44651_f77c0783bd_0, local_t2p_l44652_4fc45b3922_1, local_t2p_l44653_12c50183c0_2, local_t2p_l44654_bb3bf50017_3, local_t2p_l44655_a0e6c65313_4, local_t2p_l44656_5e5ed1d849_5):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_689bc14a5b"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_689bc14a5b, unit_232313f05355, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_689bc14a5b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_689bc14a5b = True
    with state._heap.frame(state, (local_t2p_l44651_f77c0783bd_0, local_t2p_l44652_4fc45b3922_1, local_t2p_l44653_12c50183c0_2, local_t2p_l44654_bb3bf50017_3, local_t2p_l44655_a0e6c65313_4, local_t2p_l44656_5e5ed1d849_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = _Cell("a")
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(True)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l44657_4d28a3a329_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = local_t2p_l44657_4d28a3a329_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_12, value_14)
            with _roots.heap.statement_context:
                value_20 = local_t2p_l44657_4d28a3a329_9.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l44656_5e5ed1d849_5.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_21, value_24)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_44 = local_t2p_l44651_f77c0783bd_0.get()
                        _roots.operands[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        value_46 = _Cell("U")
                        _roots.operands[-1].append(value_46)
                        value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_45, value_46)
                        _roots.operands[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _roots.operands[-1].append(value_48)
                        value_49 = _Cell("current")
                        _roots.operands[-1].append(value_49)
                        value_50 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_48, value_49)
                        _roots.operands[-1].append(value_50)
                        local_t2p_l44660_fe94e16d02_50 = _roots.bind(_Cell(value_50))
                    with _roots.heap.statement_context:
                        value_52 = local_t2p_l44660_fe94e16d02_50.get()
                        _roots.operands[-1].append(value_52)
                        value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                        _roots.operands[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _roots.operands[-1].append(value_54)
                        value_55 = "useDeferredValue"
                        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_55,))
                        _roots.operands[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _roots.operands[-1].append(value_57)
                        value_58 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_54, value_57)
                        _roots.operands[-1].append(value_58)
                        local_t2p_l44661_43b1da018e_58 = _roots.bind(_Cell(value_58))
                    with _roots.heap.statement_context:
                        value_60 = local_t2p_l44660_fe94e16d02_50.get()
                        _roots.operands[-1].append(value_60)
                        value_61 = _storage._copy_37f69ecb266d05(value_60, False)
                        _roots.operands[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _roots.operands[-1].append(value_62)
                        value_63 = local_t2p_l44661_43b1da018e_58.get()
                        _roots.operands[-1].append(value_63)
                        value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                        _roots.operands[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _roots.operands[-1].append(value_65)
                        value_66 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_62, value_65)
                        _roots.operands[-1].append(value_66)
                        local_t2p_l44662_b4f79afeed_66 = _roots.bind(_Cell(value_66))
                    value_68 = local_t2p_l44662_b4f79afeed_66.get()
                    _roots.operands[-1].append(value_68)
                    value_69 = _storage._copy_37f69ecb266d05(value_68, False)
                    _roots.operands[-1].append(value_69)
                    value_70 = _Cell(value_69)
                    _roots.operands[-1].append(value_70)
                    value_71 = local_t2p_l44660_fe94e16d02_50.get()
                    _roots.operands[-1].append(value_71)
                    value_72 = _storage._copy_37f69ecb266d05(value_71, False)
                    _roots.operands[-1].append(value_72)
                    value_73 = _Cell(value_72)
                    _roots.operands[-1].append(value_73)
                    value_74 = local_t2p_l44661_43b1da018e_58.get()
                    _roots.operands[-1].append(value_74)
                    value_75 = _storage._copy_37f69ecb266d05(value_74, False)
                    _roots.operands[-1].append(value_75)
                    value_76 = _Cell(value_75)
                    _roots.operands[-1].append(value_76)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_77 = local_t2p_l44657_4d28a3a329_9.get()
                            _roots.operands[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _roots.operands[-1].append(value_78)
                            value_79 = _Cell("a")
                            _roots.operands[-1].append(value_79)
                            value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_78, value_79)
                            _roots.operands[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _roots.operands[-1].append(value_81)
                            value_82 = _roots.keep(_Vector([value_81], 1))
                            local_t2p_l44663_4d55df1c15_82 = _roots.bind(_Cell(value_82))
                        value_84 = _roots.keep(local_t2p_l44663_4d55df1c15_82)
                        value_85 = _roots.keep(value_84)
                    value_86 = _Cell(value_85)
                    _roots.operands[-1].append(value_86)
                    value_87 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_70, value_73, value_76, value_86)
                    _roots.operands[-1].append(value_87)
                    value_88 = _roots.keep(value_87)
                _roots.operands[0].append(value_88)
                return value_88
            try:
                value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_89)
                return value_89
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value
