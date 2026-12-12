# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_react._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_react import _values as _storage
_linked_fn____tagcompiler_target_npm_catalog_eviden_12865b0ffc = False
def fn____tagcompiler_target_npm_catalog_eviden_12865b0ffc(state) -> None:
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_12865b0ffc"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_12865b0ffc, unit_d7801761de38, unit_fd4c3d38e002
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_12865b0ffc:
        from pcc_npm_react.units.cjs import react_production_min_75ce561e04 as unit_d7801761de38
        from pcc_node_runtime.runtime.units.runtime_source import commonjs_843e2d6de5 as unit_fd4c3d38e002
        _linked_fn____tagcompiler_target_npm_catalog_eviden_12865b0ffc = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global____tagcompiler_target_npm_catalog_eviden_dd9d5cd82a.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fd4c3d38e002.fn_t2p_rt_commonjs_ts_jsCommonJsRequire_328_3fd8fb816a(state, value_2)
                _roots.operands[-1].append(value_3)
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_71a6501ac8 = False
def fn____tagcompiler_target_npm_catalog_eviden_71a6501ac8(state, local_t2p_l43897_1ff2e00475_0, local_t2p_l43898_20ef83b7b9_1, local_t2p_l43899_0f52ae14a2_2, local_t2p_l43900_fac0e6ca86_3, local_t2p_l43901_f0e0312220_4, local_t2p_l43902_bcb5ad3b6a_5):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_71a6501ac8"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_71a6501ac8, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_71a6501ac8:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_71a6501ac8 = True
    with state._heap.frame(state, (local_t2p_l43897_1ff2e00475_0, local_t2p_l43898_20ef83b7b9_1, local_t2p_l43899_0f52ae14a2_2, local_t2p_l43900_fac0e6ca86_3, local_t2p_l43901_f0e0312220_4, local_t2p_l43902_bcb5ad3b6a_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = _Cell("a")
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(True)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l43903_64fd146d10_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = local_t2p_l43903_64fd146d10_9.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_12, value_14)
            with _roots.heap.statement_context:
                value_20 = local_t2p_l43903_64fd146d10_9.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l43902_bcb5ad3b6a_5.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_21, value_24)
            with _roots.heap.statement_context:
                value_44 = local_t2p_l43897_1ff2e00475_0.get()
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = _Cell("b")
                _roots.operands[-1].append(value_46)
                value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_45, value_46)
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = local_t2p_l43903_64fd146d10_9.get()
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = _Cell("a")
                _roots.operands[-1].append(value_51)
                value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_50, value_51)
                _roots.operands[-1].append(value_52)
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGetKey_256892____75c747c102(state, value_48, value_53)
                _roots.operands[-1].append(value_54)
                _roots.operands[0].append(value_54)
                return value_54
            try:
                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_55)
                return value_55
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_2436d7d3a2 = False
def fn____tagcompiler_target_npm_catalog_eviden_2436d7d3a2(state, local_t2p_l44463_9041dbec22_0, local_t2p_l44464_5a9b9f8d5a_1, local_t2p_l44465_c06d22258f_2, local_t2p_l44466_05c5e4bb41_3, local_t2p_l44467_f85c6e1288_4, local_t2p_l44468_5632ef74b1_5, local_t2p_l44469_2eeed505c3_6, local_t2p_l44470_aee885b212_7, local_t2p_l44471_e94072e02a_8):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_2436d7d3a2"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_2436d7d3a2, unit_33546270c355, unit_978244ecfe9e
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_2436d7d3a2:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_9 as unit_33546270c355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn____tagcompiler_target_npm_catalog_eviden_2436d7d3a2 = True
    with state._heap.frame(state, (local_t2p_l44463_9041dbec22_0, local_t2p_l44464_5a9b9f8d5a_1, local_t2p_l44465_c06d22258f_2, local_t2p_l44466_05c5e4bb41_3, local_t2p_l44467_f85c6e1288_4, local_t2p_l44468_5632ef74b1_5, local_t2p_l44469_2eeed505c3_6, local_t2p_l44470_aee885b212_7, local_t2p_l44471_e94072e02a_8,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_10 = local_t2p_l44463_9041dbec22_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l44464_5a9b9f8d5a_1.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l44465_c06d22258f_2.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l44466_05c5e4bb41_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l44467_f85c6e1288_4.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l44471_e94072e02a_8.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l44468_5632ef74b1_5.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l44469_2eeed505c3_6.get()
                _roots.operands[-1].append(value_25)
                value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l44470_aee885b212_7.get()
                _roots.operands[-1].append(value_28)
                value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = local_t2p_l44471_e94072e02a_8.get()
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(0.0)
                _roots.operands[-1].append(value_33)
                value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_32, value_33)
                _roots.operands[-1].append(value_34)
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = local_t2p_l44471_e94072e02a_8.get()
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(1.0)
                _roots.operands[-1].append(value_38)
                value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_37, value_38)
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = local_t2p_l44471_e94072e02a_8.get()
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = _Cell(2.0)
                _roots.operands[-1].append(value_43)
                value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_42, value_43)
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = unit_33546270c355.fn____tagcompiler_target_npm_catalog_eviden_ba8afee263(state, value_11, value_13, value_15, value_17, value_19, value_21, value_24, value_27, value_30, value_35, value_40, value_45)
                _roots.operands[-1].append(value_46)
                _roots.operands[0].append(value_46)
                return value_46
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_575b5d5f3a = False
def fn____tagcompiler_target_npm_catalog_eviden_575b5d5f3a(state, local_t2p_l44514_e8bf050343_0, local_t2p_l44515_2ebfa6bb53_1, local_t2p_l44516_ef26e4b476_2, local_t2p_l44517_33f44636c2_3, local_t2p_l44518_346758f2e7_4):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_575b5d5f3a"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_575b5d5f3a, unit_33546270c355, unit_978244ecfe9e
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_575b5d5f3a:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_9 as unit_33546270c355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn____tagcompiler_target_npm_catalog_eviden_575b5d5f3a = True
    with state._heap.frame(state, (local_t2p_l44514_e8bf050343_0, local_t2p_l44515_2ebfa6bb53_1, local_t2p_l44516_ef26e4b476_2, local_t2p_l44517_33f44636c2_3, local_t2p_l44518_346758f2e7_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l44514_e8bf050343_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l44518_346758f2e7_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l44515_2ebfa6bb53_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l44516_ef26e4b476_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l44517_33f44636c2_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l44518_346758f2e7_4.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(0.0)
                _roots.operands[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_20, value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_33546270c355.fn____tagcompiler_target_npm_catalog_eviden_7f6e17b2e4(state, value_7, value_9, value_12, value_15, value_18, value_23)
                _roots.operands[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_9fbb3299bc = False
def fn____tagcompiler_target_npm_catalog_eviden_9fbb3299bc(state, local_t2p_l44669_f06fe6951f_0, local_t2p_l44670_9fdc8853b3_1, local_t2p_l44671_106b326cd8_2, local_t2p_l44672_d6c5ce52c3_3, local_t2p_l44673_4575b33fa0_4, local_t2p_l44674_0e2b585199_5, local_t2p_l44675_04b50c80e6_6):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_9fbb3299bc"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_9fbb3299bc, unit_232313f05355, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_9fbb3299bc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_9fbb3299bc = True
    with state._heap.frame(state, (local_t2p_l44669_f06fe6951f_0, local_t2p_l44670_9fdc8853b3_1, local_t2p_l44671_106b326cd8_2, local_t2p_l44672_d6c5ce52c3_3, local_t2p_l44673_4575b33fa0_4, local_t2p_l44674_0e2b585199_5, local_t2p_l44675_04b50c80e6_6,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_8 = _Cell("a")
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(True)
                _roots.operands[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l44676_96bc0c330c_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = local_t2p_l44676_96bc0c330c_10.get()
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
                local_t2p_l44677_574480170d_19 = _roots.bind(_Cell(value_19))
            with _roots.heap.statement_context:
                value_21 = local_t2p_l44677_574480170d_19.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_22, value_24)
            with _roots.heap.statement_context:
                value_30 = local_t2p_l44676_96bc0c330c_10.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = local_t2p_l44674_0e2b585199_5.get()
                _roots.operands[-1].append(value_32)
                value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_31, value_34)
            with _roots.heap.statement_context:
                value_36 = local_t2p_l44677_574480170d_19.get()
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = local_t2p_l44675_04b50c80e6_6.get()
                _roots.operands[-1].append(value_38)
                value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_37, value_40)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_62 = local_t2p_l44669_f06fe6951f_0.get()
                        _roots.operands[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _roots.operands[-1].append(value_63)
                        value_64 = _Cell("U")
                        _roots.operands[-1].append(value_64)
                        value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_63, value_64)
                        _roots.operands[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _roots.operands[-1].append(value_66)
                        value_67 = _Cell("current")
                        _roots.operands[-1].append(value_67)
                        value_68 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_66, value_67)
                        _roots.operands[-1].append(value_68)
                        local_t2p_l44680_89a6b59bde_68 = _roots.bind(_Cell(value_68))
                    with _roots.heap.statement_context:
                        value_70 = local_t2p_l44680_89a6b59bde_68.get()
                        _roots.operands[-1].append(value_70)
                        value_71 = _storage._copy_37f69ecb266d05(value_70, False)
                        _roots.operands[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _roots.operands[-1].append(value_72)
                        value_73 = "useEffect"
                        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_73,))
                        _roots.operands[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _roots.operands[-1].append(value_75)
                        value_76 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_72, value_75)
                        _roots.operands[-1].append(value_76)
                        local_t2p_l44681_c61e404ee8_76 = _roots.bind(_Cell(value_76))
                    with _roots.heap.statement_context:
                        value_78 = local_t2p_l44680_89a6b59bde_68.get()
                        _roots.operands[-1].append(value_78)
                        value_79 = _storage._copy_37f69ecb266d05(value_78, False)
                        _roots.operands[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _roots.operands[-1].append(value_80)
                        value_81 = local_t2p_l44681_c61e404ee8_76.get()
                        _roots.operands[-1].append(value_81)
                        value_82 = _storage._copy_37f69ecb266d05(value_81, False)
                        _roots.operands[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _roots.operands[-1].append(value_83)
                        value_84 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_80, value_83)
                        _roots.operands[-1].append(value_84)
                        local_t2p_l44682_6a58889caa_84 = _roots.bind(_Cell(value_84))
                    value_86 = local_t2p_l44682_6a58889caa_84.get()
                    _roots.operands[-1].append(value_86)
                    value_87 = _storage._copy_37f69ecb266d05(value_86, False)
                    _roots.operands[-1].append(value_87)
                    value_88 = _Cell(value_87)
                    _roots.operands[-1].append(value_88)
                    value_89 = local_t2p_l44680_89a6b59bde_68.get()
                    _roots.operands[-1].append(value_89)
                    value_90 = _storage._copy_37f69ecb266d05(value_89, False)
                    _roots.operands[-1].append(value_90)
                    value_91 = _Cell(value_90)
                    _roots.operands[-1].append(value_91)
                    value_92 = local_t2p_l44681_c61e404ee8_76.get()
                    _roots.operands[-1].append(value_92)
                    value_93 = _storage._copy_37f69ecb266d05(value_92, False)
                    _roots.operands[-1].append(value_93)
                    value_94 = _Cell(value_93)
                    _roots.operands[-1].append(value_94)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_95 = local_t2p_l44676_96bc0c330c_10.get()
                            _roots.operands[-1].append(value_95)
                            value_96 = _Cell(value_95)
                            _roots.operands[-1].append(value_96)
                            value_97 = _Cell("a")
                            _roots.operands[-1].append(value_97)
                            value_98 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_96, value_97)
                            _roots.operands[-1].append(value_98)
                            value_99 = _Cell(value_98)
                            _roots.operands[-1].append(value_99)
                            value_100 = local_t2p_l44677_574480170d_19.get()
                            _roots.operands[-1].append(value_100)
                            value_101 = _Cell(value_100)
                            _roots.operands[-1].append(value_101)
                            value_102 = _Cell("b")
                            _roots.operands[-1].append(value_102)
                            value_103 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_101, value_102)
                            _roots.operands[-1].append(value_103)
                            value_104 = _Cell(value_103)
                            _roots.operands[-1].append(value_104)
                            value_105 = _roots.keep(_Vector([value_99, value_104], 2))
                            local_t2p_l44683_8d92e21855_105 = _roots.bind(_Cell(value_105))
                        value_107 = _roots.keep(local_t2p_l44683_8d92e21855_105)
                        value_108 = _roots.keep(value_107)
                    value_109 = _Cell(value_108)
                    _roots.operands[-1].append(value_109)
                    value_110 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_88, value_91, value_94, value_109)
                    _roots.operands[-1].append(value_110)
                    value_111 = _roots.keep(value_110)
                _roots.operands[0].append(value_111)
                return value_111
            try:
                value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_112)
                return value_112
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_0413f1a67a = False
def fn____tagcompiler_target_npm_catalog_eviden_0413f1a67a(state, local_t2p_l44689_c9501c36df_0, local_t2p_l44690_f3f7f56d7a_1, local_t2p_l44691_4363b17a0c_2, local_t2p_l44692_65195a1a48_3, local_t2p_l44693_8f96b5780c_4):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_0413f1a67a"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_0413f1a67a, unit_232313f05355, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_0413f1a67a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____tagcompiler_target_npm_catalog_eviden_0413f1a67a = True
    with state._heap.frame(state, (local_t2p_l44689_c9501c36df_0, local_t2p_l44690_f3f7f56d7a_1, local_t2p_l44691_4363b17a0c_2, local_t2p_l44692_65195a1a48_3, local_t2p_l44693_8f96b5780c_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_26 = local_t2p_l44689_c9501c36df_0.get()
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell("U")
                        _roots.operands[-1].append(value_28)
                        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_27, value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = _Cell("current")
                        _roots.operands[-1].append(value_31)
                        value_32 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_30, value_31)
                        _roots.operands[-1].append(value_32)
                        local_t2p_l44696_27972a9da2_32 = _roots.bind(_Cell(value_32))
                    with _roots.heap.statement_context:
                        value_34 = local_t2p_l44696_27972a9da2_32.get()
                        _roots.operands[-1].append(value_34)
                        value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                        _roots.operands[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _roots.operands[-1].append(value_36)
                        value_37 = "useId"
                        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_37,))
                        _roots.operands[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _roots.operands[-1].append(value_39)
                        value_40 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_36, value_39)
                        _roots.operands[-1].append(value_40)
                        local_t2p_l44697_611b3ea5d5_40 = _roots.bind(_Cell(value_40))
                    with _roots.heap.statement_context:
                        value_42 = local_t2p_l44696_27972a9da2_32.get()
                        _roots.operands[-1].append(value_42)
                        value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                        _roots.operands[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _roots.operands[-1].append(value_44)
                        value_45 = local_t2p_l44697_611b3ea5d5_40.get()
                        _roots.operands[-1].append(value_45)
                        value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                        _roots.operands[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _roots.operands[-1].append(value_47)
                        value_48 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_44, value_47)
                        _roots.operands[-1].append(value_48)
                        local_t2p_l44698_2d772c97a5_48 = _roots.bind(_Cell(value_48))
                    value_50 = local_t2p_l44698_2d772c97a5_48.get()
                    _roots.operands[-1].append(value_50)
                    value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                    _roots.operands[-1].append(value_51)
                    value_52 = _Cell(value_51)
                    _roots.operands[-1].append(value_52)
                    value_53 = local_t2p_l44696_27972a9da2_32.get()
                    _roots.operands[-1].append(value_53)
                    value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                    _roots.operands[-1].append(value_54)
                    value_55 = _Cell(value_54)
                    _roots.operands[-1].append(value_55)
                    value_56 = local_t2p_l44697_611b3ea5d5_40.get()
                    _roots.operands[-1].append(value_56)
                    value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                    _roots.operands[-1].append(value_57)
                    value_58 = _Cell(value_57)
                    _roots.operands[-1].append(value_58)
                    with _roots.heap.scope_context:
                        try:
                            value_59 = _Vector([], 0)
                            local_t2p_l44699_169edc1a6a_59 = _roots.bind(_Cell(value_59))
                        finally:
                            _roots.heap.poll()
                        value_61 = _roots.keep(local_t2p_l44699_169edc1a6a_59)
                        value_62 = _roots.keep(value_61)
                    value_63 = _Cell(value_62)
                    _roots.operands[-1].append(value_63)
                    value_64 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_52, value_55, value_58, value_63)
                    _roots.operands[-1].append(value_64)
                    value_65 = _roots.keep(value_64)
                _roots.operands[0].append(value_65)
                return value_65
            try:
                value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_66)
                return value_66
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____tagcompiler_target_npm_catalog_eviden_d3eda3b25d = False
def fn____tagcompiler_target_npm_catalog_eviden_d3eda3b25d(state, local_t2p_l44878_371e4fc9bc_0, local_t2p_l44879_86efffd557_1, local_t2p_l44880_8dfb9025cd_2, local_t2p_l44881_2ae36b9e48_3, local_t2p_l44882_e5129c9d8b_4):
    "Generated function: fn____tagcompiler_target_npm_catalog_eviden_d3eda3b25d"
    global _linked_fn____tagcompiler_target_npm_catalog_eviden_d3eda3b25d, unit_16b0b8b12fbf
    if not _linked_fn____tagcompiler_target_npm_catalog_eviden_d3eda3b25d:
        from pcc_npm_react.units.cjs.react_production_min_75ce561e04.functions import part_d as unit_16b0b8b12fbf
        _linked_fn____tagcompiler_target_npm_catalog_eviden_d3eda3b25d = True
    with state._heap.frame(state, (local_t2p_l44878_371e4fc9bc_0, local_t2p_l44879_86efffd557_1, local_t2p_l44880_8dfb9025cd_2, local_t2p_l44881_2ae36b9e48_3, local_t2p_l44882_e5129c9d8b_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l44878_371e4fc9bc_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l44882_e5129c9d8b_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l44879_86efffd557_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l44880_8dfb9025cd_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l44881_2ae36b9e48_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_16b0b8b12fbf.fn____tagcompiler_target_npm_catalog_eviden_3b73eb2645(state, value_7, value_9, value_12, value_15, value_18)
                _roots.operands[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
            return None
        except _Return as returned:
            return returned.value
