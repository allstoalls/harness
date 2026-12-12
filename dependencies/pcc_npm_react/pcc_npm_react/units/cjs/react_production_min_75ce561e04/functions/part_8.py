# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_react._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_react import _values as _storage
_linked_fn____tagcompiler_target_npm_catalog_eviden_5bfaabe985 = False
def fn____tagcompiler_target_npm_catalog_eviden_5bfaabe985(state, local_t2p_l43745_8a574ba29d_0, local_t2p_l43746_20468b48e7_1, local_t2p_l43747_014eab11ac_2, local_t2p_l43748_5fba26d6d7_3, local_t2p_l43749_2979069c18_4, local_t2p_l43750_d0d9044252_5):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_5bfaabe985"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_5bfaabe985, unit_16b0b8b12fbf, unit_978244ecfe9e
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_5bfaabe985:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_d as unit_16b0b8b12fbf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn____tagcompiler_target_npm_catalog_eviden_5bfaabe985 = True
    with state._heap.frame(state, (local_t2p_l43745_8a574ba29d_0, local_t2p_l43746_20468b48e7_1, local_t2p_l43747_014eab11ac_2, local_t2p_l43748_5fba26d6d7_3, local_t2p_l43749_2979069c18_4, local_t2p_l43750_d0d9044252_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l43745_8a574ba29d_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l43746_20468b48e7_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l43750_d0d9044252_5.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l43747_014eab11ac_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l43748_5fba26d6d7_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l43749_2979069c18_4.get()
                _roots.operands[-1].append(value_19)
                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l43750_d0d9044252_5.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(0.0)
                _roots.operands[-1].append(value_24)
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_23, value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l43750_d0d9044252_5.get()
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(1.0)
                _roots.operands[-1].append(value_29)
                value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_28, value_29)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l43750_d0d9044252_5.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(2.0)
                _roots.operands[-1].append(value_34)
                value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_33, value_34)
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = unit_16b0b8b12fbf.fn____tagcompiler_target_npm_catalog_eviden_67943c12d4(state, value_8, value_10, value_12, value_15, value_18, value_21, value_26, value_31, value_36)
                _roots.operands[-1].append(value_37)
                _roots.operands[0].append(value_37)
                return value_37
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_80415e5487 = False
def fn____tagcompiler_target_npm_catalog_eviden_80415e5487(state, local_t2p_l44105_890a803c7c_0, local_t2p_l44106_db7044afc8_1, local_t2p_l44107_d5f6ddac24_2, local_t2p_l44108_c5f02a8a9c_3, local_t2p_l44109_97f5391855_4, local_t2p_l44110_c698ddfc01_5, local_t2p_l44111_4f8945d632_6):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_80415e5487"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_80415e5487, unit_768e921ebb42, unit_978244ecfe9e
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_80415e5487:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_f as unit_768e921ebb42
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn____tagcompiler_target_npm_catalog_eviden_80415e5487 = True
    with state._heap.frame(state, (local_t2p_l44105_890a803c7c_0, local_t2p_l44106_db7044afc8_1, local_t2p_l44107_d5f6ddac24_2, local_t2p_l44108_c5f02a8a9c_3, local_t2p_l44109_97f5391855_4, local_t2p_l44110_c698ddfc01_5, local_t2p_l44111_4f8945d632_6,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_8 = local_t2p_l44105_890a803c7c_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l44106_db7044afc8_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l44107_d5f6ddac24_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l44111_4f8945d632_6.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l44108_c5f02a8a9c_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l44109_97f5391855_4.get()
                _roots.operands[-1].append(value_19)
                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l44110_c698ddfc01_5.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l44111_4f8945d632_6.get()
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(0.0)
                _roots.operands[-1].append(value_27)
                value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_26, value_27)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = unit_768e921ebb42.fn____tagcompiler_target_npm_catalog_eviden_3c38f32d47(state, value_9, value_11, value_13, value_15, value_18, value_21, value_24, value_29)
                _roots.operands[-1].append(value_30)
                _roots.operands[0].append(value_30)
                return value_30
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_b7f79b36b9 = False
def fn____tagcompiler_target_npm_catalog_eviden_b7f79b36b9(state, local_t2p_l44363_76f5fca4c2_0, local_t2p_l44364_22caae5d28_1, local_t2p_l44365_e57ea46abf_2, local_t2p_l44366_8ce1c21ab2_3):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_b7f79b36b9"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_b7f79b36b9, unit_423c4fb4930d, unit_978244ecfe9e
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_b7f79b36b9:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_1 as unit_423c4fb4930d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn____tagcompiler_target_npm_catalog_eviden_b7f79b36b9 = True
    with state._heap.frame(state, (local_t2p_l44363_76f5fca4c2_0, local_t2p_l44364_22caae5d28_1, local_t2p_l44365_e57ea46abf_2, local_t2p_l44366_8ce1c21ab2_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l44366_8ce1c21ab2_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l44363_76f5fca4c2_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l44364_22caae5d28_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l44365_e57ea46abf_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l44366_8ce1c21ab2_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(0.0)
                _roots.operands[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_17, value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_423c4fb4930d.fn____tagcompiler_target_npm_catalog_eviden_a112eca89d(state, value_6, value_9, value_12, value_15, value_20)
                _roots.operands[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_a225f2ae0b = False
def fn____tagcompiler_target_npm_catalog_eviden_a225f2ae0b(state, local_t2p_l44618_aded7aed36_0, local_t2p_l44619_33e83acac0_1, local_t2p_l44620_704191128e_2, local_t2p_l44621_fdc9e97707_3, local_t2p_l44622_30a74c6ca0_4):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_a225f2ae0b"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_a225f2ae0b, unit_768e921ebb42, unit_978244ecfe9e
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_a225f2ae0b:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_f as unit_768e921ebb42
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn____tagcompiler_target_npm_catalog_eviden_a225f2ae0b = True
    with state._heap.frame(state, (local_t2p_l44618_aded7aed36_0, local_t2p_l44619_33e83acac0_1, local_t2p_l44620_704191128e_2, local_t2p_l44621_fdc9e97707_3, local_t2p_l44622_30a74c6ca0_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l44618_aded7aed36_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l44622_30a74c6ca0_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l44619_33e83acac0_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l44620_704191128e_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l44621_fdc9e97707_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l44622_30a74c6ca0_4.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(0.0)
                _roots.operands[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_20, value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l44622_30a74c6ca0_4.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(1.0)
                _roots.operands[-1].append(value_26)
                value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_25, value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_768e921ebb42.fn____tagcompiler_target_npm_catalog_eviden_f57f214eaa(state, value_7, value_9, value_12, value_15, value_18, value_23, value_28)
                _roots.operands[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
            return None
        except _Return as returned:
            return returned.value
