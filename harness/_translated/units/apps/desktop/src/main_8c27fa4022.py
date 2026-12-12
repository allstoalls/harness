# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
def fn_welcome_main_operations_t2p_call_70469___93cdb3bcd5(state, local_t2p_l19968_e1e832aca3_0, local_t2p_l19969_8b09d7cb60_1, local_t2p_l19970_5cc5da8ac7_2, local_t2p_l19971_63c3562f67_3, local_t2p_l19972_f57236ca9f_4):
    "Generated function: fn_welcome_main_operations_t2p_call_70469___93cdb3bcd5"
    with state._heap.frame(state, (local_t2p_l19968_e1e832aca3_0, local_t2p_l19969_8b09d7cb60_1, local_t2p_l19970_5cc5da8ac7_2, local_t2p_l19971_63c3562f67_3, local_t2p_l19972_f57236ca9f_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l19968_e1e832aca3_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l19972_f57236ca9f_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l19969_8b09d7cb60_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l19970_5cc5da8ac7_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = fn_welcome_main_operations_t2p_fn_70469____36c248c0cc(state, value_7, value_9, value_12, value_15)
                _roots.operands[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_fn_70469____36c248c0cc = False
def fn_welcome_main_operations_t2p_fn_70469____36c248c0cc(state, local_t2p_l19973_517ab0d9ca_0, local_t2p_l19974_95ed340115_1, local_t2p_l19975_5e120f362e_2, local_t2p_l19976_8964633183_3):
    "Generated function: fn_welcome_main_operations_t2p_fn_70469____36c248c0cc"
    global _linked_fn_welcome_main_operations_t2p_fn_70469____36c248c0cc, unit_232313f05355, unit_a28d0c353178, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_welcome_main_operations_t2p_fn_70469____36c248c0cc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_welcome_main_operations_t2p_fn_70469____36c248c0cc = True
    with state._heap.frame(state, (local_t2p_l19973_517ab0d9ca_0, local_t2p_l19974_95ed340115_1, local_t2p_l19975_5e120f362e_2, local_t2p_l19976_8964633183_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = _Cell("notice")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(False)
                _roots.operands[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l19977_b5f5fcbf7e_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                value_9 = local_t2p_l19977_b5f5fcbf7e_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l19973_517ab0d9ca_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_10, value_14)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_16 = _Cell("undefined")
                            _roots.operands[-1].append(value_16)
                            value_17 = _Cell(True)
                            _roots.operands[-1].append(value_17)
                            value_18 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_16, value_17)
                            _roots.operands[-1].append(value_18)
                            local_t2p_l19978_a832d7fc81_18 = _roots.bind(_Cell(value_18))
                        with _roots.heap.statement_context:
                            value_20 = local_t2p_l19973_517ab0d9ca_0.get()
                            _roots.operands[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _roots.operands[-1].append(value_21)
                            value_22 = local_t2p_l19978_a832d7fc81_18.get()
                            _roots.operands[-1].append(value_22)
                            value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                            _roots.operands[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _roots.operands[-1].append(value_24)
                            value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_21, value_24)
                        value_26 = local_t2p_l19978_a832d7fc81_18.get()
                        _roots.operands[-1].append(value_26)
                        value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                        _roots.operands[-1].append(value_27)
                        value_28 = _roots.keep(value_27)
                    value_29 = _roots.keep(value_28)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_30 = _Cell("Promise")
                        _roots.operands[-1].append(value_30)
                        value_31 = _Cell(True)
                        _roots.operands[-1].append(value_31)
                        value_32 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_30, value_31)
                        _roots.operands[-1].append(value_32)
                        local_t2p_l19979_f19117b28d_32 = _roots.bind(_Cell(value_32))
                    with _roots.heap.statement_context:
                        value_34 = local_t2p_l19979_f19117b28d_32.get()
                        _roots.operands[-1].append(value_34)
                        value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                        _roots.operands[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _roots.operands[-1].append(value_36)
                        value_37 = "resolve"
                        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_37,))
                        _roots.operands[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _roots.operands[-1].append(value_39)
                        value_40 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_36, value_39)
                        _roots.operands[-1].append(value_40)
                        local_t2p_l19980_394edcc4cc_40 = _roots.bind(_Cell(value_40))
                    with _roots.heap.statement_context:
                        value_42 = local_t2p_l19979_f19117b28d_32.get()
                        _roots.operands[-1].append(value_42)
                        value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                        _roots.operands[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _roots.operands[-1].append(value_44)
                        value_45 = local_t2p_l19980_394edcc4cc_40.get()
                        _roots.operands[-1].append(value_45)
                        value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                        _roots.operands[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _roots.operands[-1].append(value_47)
                        value_48 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_44, value_47)
                        _roots.operands[-1].append(value_48)
                        local_t2p_l19981_75f98f1ced_48 = _roots.bind(_Cell(value_48))
                    value_50 = local_t2p_l19981_75f98f1ced_48.get()
                    _roots.operands[-1].append(value_50)
                    value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                    _roots.operands[-1].append(value_51)
                    value_52 = _Cell(value_51)
                    _roots.operands[-1].append(value_52)
                    value_53 = local_t2p_l19979_f19117b28d_32.get()
                    _roots.operands[-1].append(value_53)
                    value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                    _roots.operands[-1].append(value_54)
                    value_55 = _Cell(value_54)
                    _roots.operands[-1].append(value_55)
                    value_56 = local_t2p_l19980_394edcc4cc_40.get()
                    _roots.operands[-1].append(value_56)
                    value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                    _roots.operands[-1].append(value_57)
                    value_58 = _Cell(value_57)
                    _roots.operands[-1].append(value_58)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_59 = local_t2p_l19977_b5f5fcbf7e_7.get()
                            _roots.operands[-1].append(value_59)
                            value_60 = _Cell(value_59)
                            _roots.operands[-1].append(value_60)
                            value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_60)
                            _roots.operands[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _roots.operands[-1].append(value_62)
                            value_63 = _roots.keep(_Vector([value_62], 1))
                            local_t2p_l19982_934fbe61c9_63 = _roots.bind(_Cell(value_63))
                        value_65 = _roots.keep(local_t2p_l19982_934fbe61c9_63)
                        value_66 = _roots.keep(value_65)
                    value_67 = _Cell(value_66)
                    _roots.operands[-1].append(value_67)
                    value_68 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_52, value_55, value_58, value_67)
                    _roots.operands[-1].append(value_68)
                    value_69 = _roots.keep(value_68)
                _roots.operands[0].append(value_69)
                return value_69
            try:
                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_70)
                return value_70
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_welcome_main_operations_t2p_call_70408___f0b1ea0fa6(state, local_t2p_l19983_f951ceb3fb_0, local_t2p_l19984_bafbb19872_1, local_t2p_l19985_172c13ea38_2, local_t2p_l19986_20274ed7be_3, local_t2p_l19987_b29216fddf_4):
    "Generated function: fn_welcome_main_operations_t2p_call_70408___f0b1ea0fa6"
    with state._heap.frame(state, (local_t2p_l19983_f951ceb3fb_0, local_t2p_l19984_bafbb19872_1, local_t2p_l19985_172c13ea38_2, local_t2p_l19986_20274ed7be_3, local_t2p_l19987_b29216fddf_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l19983_f951ceb3fb_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l19987_b29216fddf_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l19984_bafbb19872_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l19985_172c13ea38_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = fn_welcome_main_operations_t2p_fn_70408____83de8d9fb3(state, value_7, value_9, value_12, value_15)
                _roots.operands[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_fn_70408____83de8d9fb3 = False
def fn_welcome_main_operations_t2p_fn_70408____83de8d9fb3(state, local_t2p_l19988_aa29deef98_0, local_t2p_l19989_4eb3c3d4b8_1, local_t2p_l19990_9b168f206e_2, local_t2p_l19991_20063ba606_3):
    "Generated function: fn_welcome_main_operations_t2p_fn_70408____83de8d9fb3"
    global _linked_fn_welcome_main_operations_t2p_fn_70408____83de8d9fb3, unit_232313f05355, unit_a28d0c353178, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_welcome_main_operations_t2p_fn_70408____83de8d9fb3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_welcome_main_operations_t2p_fn_70408____83de8d9fb3 = True
    with state._heap.frame(state, (local_t2p_l19988_aa29deef98_0, local_t2p_l19989_4eb3c3d4b8_1, local_t2p_l19990_9b168f206e_2, local_t2p_l19991_20063ba606_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_5 = _Cell("Promise")
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell(True)
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_5, value_6)
                        _roots.operands[-1].append(value_7)
                        local_t2p_l19992_26e0061904_7 = _roots.bind(_Cell(value_7))
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l19992_26e0061904_7.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = "resolve"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_12,))
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_11, value_14)
                        _roots.operands[-1].append(value_15)
                        local_t2p_l19993_56a6802768_15 = _roots.bind(_Cell(value_15))
                    with _roots.heap.statement_context:
                        value_17 = local_t2p_l19992_26e0061904_7.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l19993_56a6802768_15.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_19, value_22)
                        _roots.operands[-1].append(value_23)
                        local_t2p_l19994_6bb1cf5610_23 = _roots.bind(_Cell(value_23))
                    value_25 = local_t2p_l19994_6bb1cf5610_23.get()
                    _roots.operands[-1].append(value_25)
                    value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                    _roots.operands[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _roots.operands[-1].append(value_27)
                    value_28 = local_t2p_l19992_26e0061904_7.get()
                    _roots.operands[-1].append(value_28)
                    value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                    _roots.operands[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _roots.operands[-1].append(value_30)
                    value_31 = local_t2p_l19993_56a6802768_15.get()
                    _roots.operands[-1].append(value_31)
                    value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                    _roots.operands[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _roots.operands[-1].append(value_33)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_34 = local_t2p_l19988_aa29deef98_0.get()
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _roots.operands[-1].append(value_35)
                            value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_35)
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _roots.keep(_Vector([value_37], 1))
                            local_t2p_l19995_532f2ee6df_38 = _roots.bind(_Cell(value_38))
                        value_40 = _roots.keep(local_t2p_l19995_532f2ee6df_38)
                        value_41 = _roots.keep(value_40)
                    value_42 = _Cell(value_41)
                    _roots.operands[-1].append(value_42)
                    value_43 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_27, value_30, value_33, value_42)
                    _roots.operands[-1].append(value_43)
                    value_44 = _roots.keep(value_43)
                _roots.operands[0].append(value_44)
                return value_44
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_arrow__f61eb6fdae = False
def fn_welcome_main_operations_t2p_async_arrow__f61eb6fdae(state, local_t2p_l19996_c663506785_0, local_t2p_l19997_0ade6da0ee_1, local_t2p_l19998_b285776c3e_2, local_t2p_l19999_fcac541bfa_3):
    "Generated function: fn_welcome_main_operations_t2p_async_arrow__f61eb6fdae"
    global _linked_fn_welcome_main_operations_t2p_async_arrow__f61eb6fdae, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_welcome_main_operations_t2p_async_arrow__f61eb6fdae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_main_operations_t2p_async_arrow__f61eb6fdae = True
    with state._heap.frame(state, (local_t2p_l19996_c663506785_0, local_t2p_l19997_0ade6da0ee_1, local_t2p_l19998_b285776c3e_2, local_t2p_l19999_fcac541bfa_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l19998_b285776c3e_2.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l19999_fcac541bfa_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_3067___a93cfee9ba(state, value_7, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l20000_ccae86c4ec_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_14 = local_t2p_l20000_ccae86c4ec_10.get()
                            _roots.operands[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _roots.operands[-1].append(value_15)
                            value_16 = _Cell("@t2:async:23448:23460:parameterInput")
                            _roots.operands[-1].append(value_16)
                            value_17 = local_t2p_l19999_fcac541bfa_3.get()
                            _roots.operands[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _roots.operands[-1].append(value_18)
                            value_19 = _Cell(0.0)
                            _roots.operands[-1].append(value_19)
                            value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_18, value_19)
                            _roots.operands[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _roots.operands[-1].append(value_21)
                            value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_6577____e193f51a31(state, value_15, value_16, value_21)
                        with _roots.heap.statement_context:
                            value_23 = local_t2p_l20000_ccae86c4ec_10.get()
                            _roots.operands[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _roots.operands[-1].append(value_24)
                            value_25 = _Cell("@t2:async:23462:23492:parameterInput")
                            _roots.operands[-1].append(value_25)
                            value_26 = local_t2p_l19999_fcac541bfa_3.get()
                            _roots.operands[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _roots.operands[-1].append(value_27)
                            value_28 = _Cell(1.0)
                            _roots.operands[-1].append(value_28)
                            value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_27, value_28)
                            _roots.operands[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _roots.operands[-1].append(value_30)
                            value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_6577____e193f51a31(state, value_24, value_25, value_30)
                        with _roots.heap.statement_context:
                            value_32 = local_t2p_l20000_ccae86c4ec_10.get()
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell("eventName_23448")
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell("eventName")
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell(True)
                            _roots.operands[-1].append(value_36)
                            value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_33, value_34, value_35, value_36)
                        with _roots.heap.statement_context:
                            value_38 = local_t2p_l20000_ccae86c4ec_10.get()
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell("attributes_23462")
                            _roots.operands[-1].append(value_40)
                            value_41 = _Cell("attributes")
                            _roots.operands[-1].append(value_41)
                            value_42 = _Cell(True)
                            _roots.operands[-1].append(value_42)
                            value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_39, value_40, value_41, value_42)
                        with _roots.heap.statement_context:
                            value_44 = local_t2p_l20000_ccae86c4ec_10.get()
                            _roots.operands[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _roots.operands[-1].append(value_45)
                            value_46 = local_t2p_l19996_c663506785_0.get()
                            _roots.operands[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _roots.operands[-1].append(value_47)
                            value_48 = local_t2p_l19997_0ade6da0ee_1.get()
                            _roots.operands[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _roots.operands[-1].append(value_49)
                            def value_50(capture0, capture1):
                                def invoke(argument2):
                                    return fn_welcome_main_operations_t2p_async_23408__5a656b9f07(state, capture0, capture1, _Cell(argument2))
                                def clone():
                                    value_51 = capture0.get()
                                    value_52 = _Cell(value_51)
                                    value_53 = capture1.get()
                                    value_54 = _Cell(value_53)
                                    return value_50(value_52, value_54)
                                return _Function(fn_welcome_main_operations_t2p_async_23408__5a656b9f07, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_23408__5a656b9f07), (state, capture0, capture1,))
                            value_55 = _roots.keep(value_50(value_47, value_49))
                            value_56 = _Cell(value_55)
                            _roots.operands[-1].append(value_56)
                            value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_13793____9b9ea7ff9f(state, value_45, value_56)
                            _roots.operands[-1].append(value_57)
                            raise _Return(value_57)
                    except _Thrown as value_13:
                        if value_13.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l20001_a5e9566300_57 = _roots.bind(_Cell(value_13.value))
                                with _roots.heap.statement_context:
                                    value_59 = local_t2p_l20000_ccae86c4ec_10.get()
                                    _roots.operands[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _roots.operands[-1].append(value_60)
                                    value_61 = local_t2p_l20001_a5e9566300_57.get()
                                    _roots.operands[-1].append(value_61)
                                    value_62 = _storage._copy_37f69ecb266d05(value_61, False)
                                    _roots.operands[-1].append(value_62)
                                    value_63 = _Cell(value_62)
                                    _roots.operands[-1].append(value_63)
                                    value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_60, value_63)
                                with _roots.heap.statement_context:
                                    value_65 = local_t2p_l20000_ccae86c4ec_10.get()
                                    _roots.operands[-1].append(value_65)
                                    value_66 = _Cell(value_65)
                                    _roots.operands[-1].append(value_66)
                                    value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_7839____f38b064867(state, value_66)
                                    _roots.operands[-1].append(value_67)
                                    raise _Return(value_67)
                        else:
                            raise
                except BaseException as value_13:
                    value_12 = value_13
                if not isinstance(value_12, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_12):
                            pass
                    except BaseException as value_13:
                        value_12 = value_13
                if value_12 is not None:
                    raise value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_23408__5a656b9f07 = False
def fn_welcome_main_operations_t2p_async_23408__5a656b9f07(state, local_t2p_l20002_805f08852c_0, local_t2p_l20003_b0649d7423_1, local_t2p_l20004_61f28947af_2) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_23408__5a656b9f07"
    global _linked_fn_welcome_main_operations_t2p_async_23408__5a656b9f07, unit_a28d0c353178
    if not _linked_fn_welcome_main_operations_t2p_async_23408__5a656b9f07:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_main_operations_t2p_async_23408__5a656b9f07 = True
    with state._heap.frame(state, (local_t2p_l20002_805f08852c_0, local_t2p_l20003_b0649d7423_1, local_t2p_l20004_61f28947af_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20004_61f28947af_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20004_61f28947af_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("@t2:async:23448:23460:parameterInput")
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l20004_61f28947af_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20002_805f08852c_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l20003_b0649d7423_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return fn_welcome_main_operations_t2p_async_23408__8383569d1e(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(fn_welcome_main_operations_t2p_async_23408__8383569d1e, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_23408__8383569d1e), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_13, value_24)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_23408__8383569d1e = False
def fn_welcome_main_operations_t2p_async_23408__8383569d1e(state, local_t2p_l20005_3d663cbe5a_0, local_t2p_l20006_2e05f22eb9_1, local_t2p_l20007_3c4e8cf9c8_2) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_23408__8383569d1e"
    global _linked_fn_welcome_main_operations_t2p_async_23408__8383569d1e, unit_a28d0c353178
    if not _linked_fn_welcome_main_operations_t2p_async_23408__8383569d1e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_main_operations_t2p_async_23408__8383569d1e = True
    with state._heap.frame(state, (local_t2p_l20005_3d663cbe5a_0, local_t2p_l20006_2e05f22eb9_1, local_t2p_l20007_3c4e8cf9c8_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20007_3c4e8cf9c8_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("eventName_23448")
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20007_3c4e8cf9c8_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_5, value_6, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l20007_3c4e8cf9c8_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20005_3d663cbe5a_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l20006_2e05f22eb9_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return fn_welcome_main_operations_t2p_async_23408__51c3a7dd63(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(fn_welcome_main_operations_t2p_async_23408__51c3a7dd63, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_23408__51c3a7dd63), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_13, value_24)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_23408__51c3a7dd63 = False
def fn_welcome_main_operations_t2p_async_23408__51c3a7dd63(state, local_t2p_l20008_844a5b1c68_0, local_t2p_l20009_56aaf4a013_1, local_t2p_l20010_1ab99a3b0f_2) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_23408__51c3a7dd63"
    global _linked_fn_welcome_main_operations_t2p_async_23408__51c3a7dd63, unit_a28d0c353178
    if not _linked_fn_welcome_main_operations_t2p_async_23408__51c3a7dd63:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_main_operations_t2p_async_23408__51c3a7dd63 = True
    with state._heap.frame(state, (local_t2p_l20008_844a5b1c68_0, local_t2p_l20009_56aaf4a013_1, local_t2p_l20010_1ab99a3b0f_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20010_1ab99a3b0f_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20010_1ab99a3b0f_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("@t2:async:23462:23492:parameterInput")
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l20010_1ab99a3b0f_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20008_844a5b1c68_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l20009_56aaf4a013_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return fn_welcome_main_operations_t2p_async_23408__45ba753208(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(fn_welcome_main_operations_t2p_async_23408__45ba753208, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_23408__45ba753208), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_13, value_24)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_23408__45ba753208 = False
def fn_welcome_main_operations_t2p_async_23408__45ba753208(state, local_t2p_l20011_1e4fe149bf_0, local_t2p_l20012_02a2d14f88_1, local_t2p_l20013_23b6958a6e_2) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_23408__45ba753208"
    global _linked_fn_welcome_main_operations_t2p_async_23408__45ba753208, unit_a28d0c353178
    if not _linked_fn_welcome_main_operations_t2p_async_23408__45ba753208:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_main_operations_t2p_async_23408__45ba753208 = True
    with state._heap.frame(state, (local_t2p_l20011_1e4fe149bf_0, local_t2p_l20012_02a2d14f88_1, local_t2p_l20013_23b6958a6e_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20013_23b6958a6e_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("attributes_23462")
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20013_23b6958a6e_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_5, value_6, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l20013_23b6958a6e_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20011_1e4fe149bf_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l20012_02a2d14f88_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return fn_welcome_main_operations_t2p_async_23408__52cea95fd5(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(fn_welcome_main_operations_t2p_async_23408__52cea95fd5, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_23408__52cea95fd5), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_13, value_24)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_23408__52cea95fd5 = False
def fn_welcome_main_operations_t2p_async_23408__52cea95fd5(state, local_t2p_l20014_292240bc2c_0, local_t2p_l20015_cbcadeea5f_1, local_t2p_l20016_2ee0d29f90_2) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_23408__52cea95fd5"
    global _linked_fn_welcome_main_operations_t2p_async_23408__52cea95fd5, unit_a28d0c353178
    if not _linked_fn_welcome_main_operations_t2p_async_23408__52cea95fd5:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_main_operations_t2p_async_23408__52cea95fd5 = True
    with state._heap.frame(state, (local_t2p_l20014_292240bc2c_0, local_t2p_l20015_cbcadeea5f_1, local_t2p_l20016_2ee0d29f90_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20016_2ee0d29f90_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("event_23524")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("event")
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(False)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_5, value_6, value_7, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l20016_2ee0d29f90_2.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l20014_292240bc2c_0.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20015_cbcadeea5f_1.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                def value_16(capture0, capture1):
                    def invoke(argument2):
                        return fn_welcome_main_operations_t2p_async_23408__28c7e8de7c(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_17 = capture0.get()
                        value_18 = _Cell(value_17)
                        value_19 = capture1.get()
                        value_20 = _Cell(value_19)
                        return value_16(value_18, value_20)
                    return _Function(fn_welcome_main_operations_t2p_async_23408__28c7e8de7c, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_23408__28c7e8de7c), (state, capture0, capture1,))
                value_21 = _roots.keep(value_16(value_13, value_15))
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_22)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_23408__28c7e8de7c = False
def fn_welcome_main_operations_t2p_async_23408__28c7e8de7c(state, local_t2p_l20017_88b4218973_0, local_t2p_l20018_cd5b2b6b03_1, local_t2p_l20019_1c575ab8d9_2) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_23408__28c7e8de7c"
    global _linked_fn_welcome_main_operations_t2p_async_23408__28c7e8de7c, unit_232313f05355, unit_51fda80c043a, unit_a28d0c353178, unit_be1e21d1ef0d, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_welcome_main_operations_t2p_async_23408__28c7e8de7c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_welcome_main_operations_t2p_async_23408__28c7e8de7c = True
    with state._heap.frame(state, (local_t2p_l20017_88b4218973_0, local_t2p_l20018_cd5b2b6b03_1, local_t2p_l20019_1c575ab8d9_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20019_1c575ab8d9_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                        _roots.operands[-1].append(value_6)
                        local_t2p_l20020_c8b7d64b45_6 = _roots.bind(_Cell(value_6))
                    with _roots.heap.statement_context:
                        value_8 = local_t2p_l20020_c8b7d64b45_6.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell("eventName")
                        _roots.operands[-1].append(value_11)
                        value_12 = local_t2p_l20019_1c575ab8d9_2.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell("eventName_23448")
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_13, value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_10, value_11, value_16)
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l20020_c8b7d64b45_6.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell("attributes")
                        _roots.operands[-1].append(value_21)
                        value_22 = local_t2p_l20019_1c575ab8d9_2.get()
                        _roots.operands[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell("attributes_23462")
                        _roots.operands[-1].append(value_24)
                        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_23, value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_20, value_21, value_26)
                    with _roots.heap.statement_context:
                        value_28 = local_t2p_l20020_c8b7d64b45_6.get()
                        _roots.operands[-1].append(value_28)
                        value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = _Cell("timestamp")
                        _roots.operands[-1].append(value_31)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_32 = _Cell("Date")
                                _roots.operands[-1].append(value_32)
                                value_33 = _Cell(True)
                                _roots.operands[-1].append(value_33)
                                value_34 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_32, value_33)
                                _roots.operands[-1].append(value_34)
                                local_t2p_l20021_a8766ca3f4_34 = _roots.bind(_Cell(value_34))
                            with _roots.heap.statement_context:
                                value_36 = local_t2p_l20021_a8766ca3f4_34.get()
                                _roots.operands[-1].append(value_36)
                                value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                                _roots.operands[-1].append(value_37)
                                value_38 = _Cell(value_37)
                                _roots.operands[-1].append(value_38)
                                value_39 = "now"
                                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_39,))
                                _roots.operands[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _roots.operands[-1].append(value_41)
                                value_42 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_38, value_41)
                                _roots.operands[-1].append(value_42)
                                local_t2p_l20022_8fda649491_42 = _roots.bind(_Cell(value_42))
                            with _roots.heap.statement_context:
                                value_44 = local_t2p_l20021_a8766ca3f4_34.get()
                                _roots.operands[-1].append(value_44)
                                value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                                _roots.operands[-1].append(value_45)
                                value_46 = _Cell(value_45)
                                _roots.operands[-1].append(value_46)
                                value_47 = local_t2p_l20022_8fda649491_42.get()
                                _roots.operands[-1].append(value_47)
                                value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                                _roots.operands[-1].append(value_48)
                                value_49 = _Cell(value_48)
                                _roots.operands[-1].append(value_49)
                                value_50 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_46, value_49)
                                _roots.operands[-1].append(value_50)
                                local_t2p_l20023_6d9aba946e_50 = _roots.bind(_Cell(value_50))
                            value_52 = local_t2p_l20023_6d9aba946e_50.get()
                            _roots.operands[-1].append(value_52)
                            value_53 = _storage._copy_37f69ecb266d05(value_52, False)
                            _roots.operands[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _roots.operands[-1].append(value_54)
                            value_55 = local_t2p_l20021_a8766ca3f4_34.get()
                            _roots.operands[-1].append(value_55)
                            value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                            _roots.operands[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _roots.operands[-1].append(value_57)
                            value_58 = local_t2p_l20022_8fda649491_42.get()
                            _roots.operands[-1].append(value_58)
                            value_59 = _storage._copy_37f69ecb266d05(value_58, False)
                            _roots.operands[-1].append(value_59)
                            value_60 = _Cell(value_59)
                            _roots.operands[-1].append(value_60)
                            with _roots.heap.scope_context:
                                try:
                                    value_61 = _Vector([], 0)
                                    local_t2p_l20024_26d38fb227_61 = _roots.bind(_Cell(value_61))
                                finally:
                                    _roots.heap.poll()
                                value_63 = _roots.keep(local_t2p_l20024_26d38fb227_61)
                                value_64 = _roots.keep(value_63)
                            value_65 = _Cell(value_64)
                            _roots.operands[-1].append(value_65)
                            value_66 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_54, value_57, value_60, value_65)
                            _roots.operands[-1].append(value_66)
                            value_67 = _roots.keep(value_66)
                        value_68 = _Cell(value_67)
                        _roots.operands[-1].append(value_68)
                        value_69 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_30, value_31, value_68)
                    value_70 = local_t2p_l20020_c8b7d64b45_6.get()
                    _roots.operands[-1].append(value_70)
                    value_71 = _storage._copy_37f69ecb266d05(value_70, False)
                    _roots.operands[-1].append(value_71)
                    value_72 = _roots.keep(value_71)
                value_73 = _Cell(value_72)
                _roots.operands[-1].append(value_73)
                value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_73)
            with _roots.heap.statement_context:
                value_75 = local_t2p_l20019_1c575ab8d9_2.get()
                _roots.operands[-1].append(value_75)
                value_76 = _Cell(value_75)
                _roots.operands[-1].append(value_76)
                value_77 = local_t2p_l20017_88b4218973_0.get()
                _roots.operands[-1].append(value_77)
                value_78 = _Cell(value_77)
                _roots.operands[-1].append(value_78)
                value_79 = local_t2p_l20018_cd5b2b6b03_1.get()
                _roots.operands[-1].append(value_79)
                value_80 = _Cell(value_79)
                _roots.operands[-1].append(value_80)
                def value_81(capture0, capture1):
                    def invoke(argument2):
                        return fn_welcome_main_operations_t2p_async_23408__76c01c075b(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_82 = capture0.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture1.get()
                        value_85 = _Cell(value_84)
                        return value_81(value_83, value_85)
                    return _Function(fn_welcome_main_operations_t2p_async_23408__76c01c075b, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_23408__76c01c075b), (state, capture0, capture1,))
                value_86 = _roots.keep(value_81(value_78, value_80))
                value_87 = _Cell(value_86)
                _roots.operands[-1].append(value_87)
                value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_76, value_87)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_23408__76c01c075b = False
def fn_welcome_main_operations_t2p_async_23408__76c01c075b(state, local_t2p_l20025_91a8f467a3_0, local_t2p_l20026_51daf33193_1, local_t2p_l20027_b7aac7c4a3_2) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_23408__76c01c075b"
    global _linked_fn_welcome_main_operations_t2p_async_23408__76c01c075b, unit_a28d0c353178
    if not _linked_fn_welcome_main_operations_t2p_async_23408__76c01c075b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_main_operations_t2p_async_23408__76c01c075b = True
    with state._heap.frame(state, (local_t2p_l20025_91a8f467a3_0, local_t2p_l20026_51daf33193_1, local_t2p_l20027_b7aac7c4a3_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20027_b7aac7c4a3_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("event_23524")
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20027_b7aac7c4a3_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_5, value_6, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l20027_b7aac7c4a3_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20025_91a8f467a3_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l20026_51daf33193_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return fn_welcome_main_operations_t2p_async_23408__7e96162a0e(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(fn_welcome_main_operations_t2p_async_23408__7e96162a0e, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_23408__7e96162a0e), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_13, value_24)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_23408__7e96162a0e = False
def fn_welcome_main_operations_t2p_async_23408__7e96162a0e(state, local_t2p_l20028_5b4e411604_0, local_t2p_l20029_ffdf68a3de_1, local_t2p_l20030_8041e953aa_2) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_23408__7e96162a0e"
    global _linked_fn_welcome_main_operations_t2p_async_23408__7e96162a0e, unit_a28d0c353178
    if not _linked_fn_welcome_main_operations_t2p_async_23408__7e96162a0e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_main_operations_t2p_async_23408__7e96162a0e = True
    with state._heap.frame(state, (local_t2p_l20028_5b4e411604_0, local_t2p_l20029_ffdf68a3de_1, local_t2p_l20030_8041e953aa_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20030_8041e953aa_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20028_5b4e411604_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l20029_ffdf68a3de_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke(argument2):
                        return fn_welcome_main_operations_t2p_async_23408__50a25b4439(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _Cell(value_11)
                        value_13 = capture1.get()
                        value_14 = _Cell(value_13)
                        return value_10(value_12, value_14)
                    return _Function(fn_welcome_main_operations_t2p_async_23408__50a25b4439, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_23408__50a25b4439), (state, capture0, capture1,))
                value_15 = _roots.keep(value_10(value_7, value_9))
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushCatch_11335___542c7ba3f0(state, value_5, value_16)
            with _roots.heap.statement_context:
                value_18 = local_t2p_l20030_8041e953aa_2.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l20028_5b4e411604_0.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l20029_ffdf68a3de_1.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                def value_24(capture0, capture1):
                    def invoke(argument2):
                        return fn_welcome_main_operations_t2p_async_23408__59568b5d11(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _Cell(value_25)
                        value_27 = capture1.get()
                        value_28 = _Cell(value_27)
                        return value_24(value_26, value_28)
                    return _Function(fn_welcome_main_operations_t2p_async_23408__59568b5d11, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_23408__59568b5d11), (state, capture0, capture1,))
                value_29 = _roots.keep(value_24(value_21, value_23))
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_19, value_30)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_23408__59568b5d11 = False
def fn_welcome_main_operations_t2p_async_23408__59568b5d11(state, local_t2p_l20031_f9a231597a_0, local_t2p_l20032_c291080680_1, local_t2p_l20033_2fb7be4e34_2) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_23408__59568b5d11"
    global _linked_fn_welcome_main_operations_t2p_async_23408__59568b5d11, unit_a28d0c353178
    if not _linked_fn_welcome_main_operations_t2p_async_23408__59568b5d11:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_main_operations_t2p_async_23408__59568b5d11 = True
    with state._heap.frame(state, (local_t2p_l20031_f9a231597a_0, local_t2p_l20032_c291080680_1, local_t2p_l20033_2fb7be4e34_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20033_2fb7be4e34_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20031_f9a231597a_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l20032_c291080680_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke(argument2):
                        return fn_welcome_main_operations_t2p_async_23408__de7b8f7127(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _Cell(value_11)
                        value_13 = capture1.get()
                        value_14 = _Cell(value_13)
                        return value_10(value_12, value_14)
                    return _Function(fn_welcome_main_operations_t2p_async_23408__de7b8f7127, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_23408__de7b8f7127), (state, capture0, capture1,))
                value_15 = _roots.keep(value_10(value_7, value_9))
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_5, value_16)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_23408__de7b8f7127 = False
def fn_welcome_main_operations_t2p_async_23408__de7b8f7127(state, local_t2p_l20034_2bcceb7ff5_0, local_t2p_l20035_91665bd477_1, local_t2p_l20036_458fbdd9a0_2) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_23408__de7b8f7127"
    global _linked_fn_welcome_main_operations_t2p_async_23408__de7b8f7127, unit_a28d0c353178
    if not _linked_fn_welcome_main_operations_t2p_async_23408__de7b8f7127:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_main_operations_t2p_async_23408__de7b8f7127 = True
    with state._heap.frame(state, (local_t2p_l20034_2bcceb7ff5_0, local_t2p_l20035_91665bd477_1, local_t2p_l20036_458fbdd9a0_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20036_458fbdd9a0_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20035_91665bd477_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_9)
            with _roots.heap.statement_context:
                value_11 = local_t2p_l20036_458fbdd9a0_2.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l20034_2bcceb7ff5_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l20035_91665bd477_1.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                def value_17(capture0, capture1):
                    def invoke(argument2):
                        return fn_welcome_main_operations_t2p_async_23408__9c8eb04423(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _Cell(value_18)
                        value_20 = capture1.get()
                        value_21 = _Cell(value_20)
                        return value_17(value_19, value_21)
                    return _Function(fn_welcome_main_operations_t2p_async_23408__9c8eb04423, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_23408__9c8eb04423), (state, capture0, capture1,))
                value_22 = _roots.keep(value_17(value_14, value_16))
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_12, value_23)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_23408__9c8eb04423 = False
def fn_welcome_main_operations_t2p_async_23408__9c8eb04423(state, local_t2p_l20037_4fbc4520de_0, local_t2p_l20038_4050d576a5_1, local_t2p_l20039_bf7ddb054a_2) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_23408__9c8eb04423"
    global _linked_fn_welcome_main_operations_t2p_async_23408__9c8eb04423, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_welcome_main_operations_t2p_async_23408__9c8eb04423:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_main_operations_t2p_async_23408__9c8eb04423 = True
    with state._heap.frame(state, (local_t2p_l20037_4fbc4520de_0, local_t2p_l20038_4050d576a5_1, local_t2p_l20039_bf7ddb054a_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20039_bf7ddb054a_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_7)
                if value_8:
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l20039_bf7ddb054a_2.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = local_t2p_l20037_4fbc4520de_0.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = local_t2p_l20038_4050d576a5_1.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        def value_15(capture0, capture1):
                            def invoke(argument2):
                                return fn_welcome_main_operations_t2p_async_23408__3509228c2f(state, capture0, capture1, _Cell(argument2))
                            def clone():
                                value_16 = capture0.get()
                                value_17 = _Cell(value_16)
                                value_18 = capture1.get()
                                value_19 = _Cell(value_18)
                                return value_15(value_17, value_19)
                            return _Function(fn_welcome_main_operations_t2p_async_23408__3509228c2f, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_23408__3509228c2f), (state, capture0, capture1,))
                        value_20 = _roots.keep(value_15(value_12, value_14))
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_10, value_21)
                else:
                    with _roots.heap.statement_context:
                        value_23 = local_t2p_l20039_bf7ddb054a_2.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = local_t2p_l20037_4fbc4520de_0.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = local_t2p_l20038_4050d576a5_1.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        def value_29(capture0, capture1):
                            def invoke(argument2):
                                return fn_welcome_main_operations_t2p_async_23408__57c2a15669(state, capture0, capture1, _Cell(argument2))
                            def clone():
                                value_30 = capture0.get()
                                value_31 = _Cell(value_30)
                                value_32 = capture1.get()
                                value_33 = _Cell(value_32)
                                return value_29(value_31, value_33)
                            return _Function(fn_welcome_main_operations_t2p_async_23408__57c2a15669, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_23408__57c2a15669), (state, capture0, capture1,))
                        value_34 = _roots.keep(value_29(value_26, value_28))
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_24, value_35)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_23408__57c2a15669 = False
def fn_welcome_main_operations_t2p_async_23408__57c2a15669(state, local_t2p_l20040_6aaaa387d5_0, local_t2p_l20041_d80c36e55f_1, local_t2p_l20042_e5be253fd2_2) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_23408__57c2a15669"
    global _linked_fn_welcome_main_operations_t2p_async_23408__57c2a15669, unit_a28d0c353178
    if not _linked_fn_welcome_main_operations_t2p_async_23408__57c2a15669:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_main_operations_t2p_async_23408__57c2a15669 = True
    with state._heap.frame(state, (local_t2p_l20040_6aaaa387d5_0, local_t2p_l20041_d80c36e55f_1, local_t2p_l20042_e5be253fd2_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20042_e5be253fd2_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20040_6aaaa387d5_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l20041_d80c36e55f_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke(argument2):
                        return fn_welcome_main_operations_t2p_async_23408__c79e1b082f(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _Cell(value_11)
                        value_13 = capture1.get()
                        value_14 = _Cell(value_13)
                        return value_10(value_12, value_14)
                    return _Function(fn_welcome_main_operations_t2p_async_23408__c79e1b082f, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_23408__c79e1b082f), (state, capture0, capture1,))
                value_15 = _roots.keep(value_10(value_7, value_9))
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(0.0)
                _roots.operands[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_10228____cf41715a02(state, value_5, value_16, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_23408__c79e1b082f = False
def fn_welcome_main_operations_t2p_async_23408__c79e1b082f(state, local_t2p_l20043_7ce0c34f54_0, local_t2p_l20044_9e0965fff3_1, local_t2p_l20045_a2a6a4a9dc_2) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_23408__c79e1b082f"
    global _linked_fn_welcome_main_operations_t2p_async_23408__c79e1b082f, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_welcome_main_operations_t2p_async_23408__c79e1b082f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_welcome_main_operations_t2p_async_23408__c79e1b082f = True
    with state._heap.frame(state, (local_t2p_l20043_7ce0c34f54_0, local_t2p_l20044_9e0965fff3_1, local_t2p_l20045_a2a6a4a9dc_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20045_a2a6a4a9dc_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_9986____3ad9493402(state, value_5, value_7)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_23408__3509228c2f = False
def fn_welcome_main_operations_t2p_async_23408__3509228c2f(state, local_t2p_l20046_c3f4c437bf_0, local_t2p_l20047_5bd0f67a85_1, local_t2p_l20048_949adf4236_2) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_23408__3509228c2f"
    global _linked_fn_welcome_main_operations_t2p_async_23408__3509228c2f, unit_232313f05355, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_welcome_main_operations_t2p_async_23408__3509228c2f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_welcome_main_operations_t2p_async_23408__3509228c2f = True
    with state._heap.frame(state, (local_t2p_l20046_c3f4c437bf_0, local_t2p_l20047_5bd0f67a85_1, local_t2p_l20048_949adf4236_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20048_949adf4236_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_6 = local_t2p_l20046_c3f4c437bf_0.get()
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_7)
                        _roots.operands[-1].append(value_8)
                        local_t2p_l20049_11df2d6a7d_8 = _roots.bind(_Cell(value_8))
                    value_10 = local_t2p_l20049_11df2d6a7d_8.get()
                    _roots.operands[-1].append(value_10)
                    value_11 = _storage._read_tag_37f69ecb266d05(value_10, _roots.operands[-1])
                    value_12 = value_11 == 0
                    value_13 = value_12
                    if not value_12:
                        value_14 = local_t2p_l20049_11df2d6a7d_8.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = _storage._read_tag_37f69ecb266d05(value_14, _roots.operands[-1])
                        value_16 = value_15 == 1
                        value_13 = value_16
                    if value_13:
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_18)
                        value_17 = value_18
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_19 = local_t2p_l20049_11df2d6a7d_8.get()
                                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                                local_t2p_l20050_44157f8b29_20 = _roots.bind(_Cell(value_20))
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_22 = local_t2p_l20050_44157f8b29_20.get()
                                _roots.operands[-1].append(value_22)
                                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                                _roots.operands[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _roots.operands[-1].append(value_24)
                                value_25 = "report"
                                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_25,))
                                _roots.operands[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _roots.operands[-1].append(value_27)
                                value_28 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_24, value_27)
                                _roots.operands[-1].append(value_28)
                                local_t2p_l20051_e7f34c03f2_28 = _roots.bind(_Cell(value_28))
                            with _roots.heap.statement_context:
                                value_30 = local_t2p_l20050_44157f8b29_20.get()
                                _roots.operands[-1].append(value_30)
                                value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                                _roots.operands[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _roots.operands[-1].append(value_32)
                                value_33 = local_t2p_l20051_e7f34c03f2_28.get()
                                _roots.operands[-1].append(value_33)
                                value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                                _roots.operands[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _roots.operands[-1].append(value_35)
                                value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_32, value_35)
                                _roots.operands[-1].append(value_36)
                                local_t2p_l20052_d42993e405_36 = _roots.bind(_Cell(value_36))
                            value_38 = local_t2p_l20052_d42993e405_36.get()
                            _roots.operands[-1].append(value_38)
                            value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _roots.operands[-1].append(value_40)
                            value_41 = local_t2p_l20050_44157f8b29_20.get()
                            _roots.operands[-1].append(value_41)
                            value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                            _roots.operands[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _roots.operands[-1].append(value_43)
                            value_44 = local_t2p_l20051_e7f34c03f2_28.get()
                            _roots.operands[-1].append(value_44)
                            value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                            _roots.operands[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _roots.operands[-1].append(value_46)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_47 = local_t2p_l20048_949adf4236_2.get()
                                    _roots.operands[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _roots.operands[-1].append(value_48)
                                    value_49 = _Cell("event_23524")
                                    _roots.operands[-1].append(value_49)
                                    value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_48, value_49)
                                    _roots.operands[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _roots.operands[-1].append(value_51)
                                    value_52 = _roots.keep(_Vector([value_51], 1))
                                    local_t2p_l20053_8f89668086_52 = _roots.bind(_Cell(value_52))
                                value_54 = _roots.keep(local_t2p_l20053_8f89668086_52)
                                value_55 = _roots.keep(value_54)
                            value_56 = _Cell(value_55)
                            _roots.operands[-1].append(value_56)
                            value_57 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_40, value_43, value_46, value_56)
                            _roots.operands[-1].append(value_57)
                            value_58 = _roots.keep(value_57)
                        value_17 = value_58
                    value_59 = _roots.keep(value_17)
                value_60 = _Cell(value_59)
                _roots.operands[-1].append(value_60)
                value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_60)
            with _roots.heap.statement_context:
                value_62 = local_t2p_l20048_949adf4236_2.get()
                _roots.operands[-1].append(value_62)
                value_63 = _Cell(value_62)
                _roots.operands[-1].append(value_63)
                value_64 = local_t2p_l20046_c3f4c437bf_0.get()
                _roots.operands[-1].append(value_64)
                value_65 = _Cell(value_64)
                _roots.operands[-1].append(value_65)
                value_66 = local_t2p_l20047_5bd0f67a85_1.get()
                _roots.operands[-1].append(value_66)
                value_67 = _Cell(value_66)
                _roots.operands[-1].append(value_67)
                def value_68(capture0, capture1):
                    def invoke(argument2):
                        return fn_welcome_main_operations_t2p_async_23408__e1336db568(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_69 = capture0.get()
                        value_70 = _Cell(value_69)
                        value_71 = capture1.get()
                        value_72 = _Cell(value_71)
                        return value_68(value_70, value_72)
                    return _Function(fn_welcome_main_operations_t2p_async_23408__e1336db568, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_23408__e1336db568), (state, capture0, capture1,))
                value_73 = _roots.keep(value_68(value_65, value_67))
                value_74 = _Cell(value_73)
                _roots.operands[-1].append(value_74)
                value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_63, value_74)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_23408__e1336db568 = False
def fn_welcome_main_operations_t2p_async_23408__e1336db568(state, local_t2p_l20054_35e0bc69a2_0, local_t2p_l20055_f405e4f575_1, local_t2p_l20056_711d85a57f_2) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_23408__e1336db568"
    global _linked_fn_welcome_main_operations_t2p_async_23408__e1336db568, unit_a28d0c353178
    if not _linked_fn_welcome_main_operations_t2p_async_23408__e1336db568:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_main_operations_t2p_async_23408__e1336db568 = True
    with state._heap.frame(state, (local_t2p_l20054_35e0bc69a2_0, local_t2p_l20055_f405e4f575_1, local_t2p_l20056_711d85a57f_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20056_711d85a57f_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20056_711d85a57f_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l20054_35e0bc69a2_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l20055_f405e4f575_1.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                def value_14(capture0, capture1):
                    def invoke(argument2):
                        return fn_welcome_main_operations_t2p_async_23408__57c2a15669(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _Cell(value_15)
                        value_17 = capture1.get()
                        value_18 = _Cell(value_17)
                        return value_14(value_16, value_18)
                    return _Function(fn_welcome_main_operations_t2p_async_23408__57c2a15669, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_23408__57c2a15669), (state, capture0, capture1,))
                value_19 = _roots.keep(value_14(value_11, value_13))
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2(state, value_5, value_9, value_20)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_23408__50a25b4439 = False
def fn_welcome_main_operations_t2p_async_23408__50a25b4439(state, local_t2p_l20057_8dff72fd1f_0, local_t2p_l20058_8bec7e114f_1, local_t2p_l20059_ccd32e2883_2) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_23408__50a25b4439"
    global _linked_fn_welcome_main_operations_t2p_async_23408__50a25b4439, unit_a28d0c353178
    if not _linked_fn_welcome_main_operations_t2p_async_23408__50a25b4439:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_main_operations_t2p_async_23408__50a25b4439 = True
    with state._heap.frame(state, (local_t2p_l20057_8dff72fd1f_0, local_t2p_l20058_8bec7e114f_1, local_t2p_l20059_ccd32e2883_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20059_ccd32e2883_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("_error_23684")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("_error")
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(True)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_5, value_6, value_7, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l20059_ccd32e2883_2.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l20057_8dff72fd1f_0.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20058_8bec7e114f_1.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                def value_16(capture0, capture1):
                    def invoke(argument2):
                        return fn_welcome_main_operations_t2p_async_23408__0eb0470c12(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_17 = capture0.get()
                        value_18 = _Cell(value_17)
                        value_19 = capture1.get()
                        value_20 = _Cell(value_19)
                        return value_16(value_18, value_20)
                    return _Function(fn_welcome_main_operations_t2p_async_23408__0eb0470c12, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_23408__0eb0470c12), (state, capture0, capture1,))
                value_21 = _roots.keep(value_16(value_13, value_15))
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_22)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_23408__0eb0470c12 = False
def fn_welcome_main_operations_t2p_async_23408__0eb0470c12(state, local_t2p_l20060_3b9e5ea387_0, local_t2p_l20061_1f873b4ae6_1, local_t2p_l20062_213f515d61_2) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_23408__0eb0470c12"
    global _linked_fn_welcome_main_operations_t2p_async_23408__0eb0470c12, unit_a28d0c353178
    if not _linked_fn_welcome_main_operations_t2p_async_23408__0eb0470c12:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_main_operations_t2p_async_23408__0eb0470c12 = True
    with state._heap.frame(state, (local_t2p_l20060_3b9e5ea387_0, local_t2p_l20061_1f873b4ae6_1, local_t2p_l20062_213f515d61_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20062_213f515d61_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("_error_23684")
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20062_213f515d61_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_5, value_6, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l20062_213f515d61_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20060_3b9e5ea387_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l20061_1f873b4ae6_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return fn_welcome_main_operations_t2p_async_23408__fb453772e3(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(fn_welcome_main_operations_t2p_async_23408__fb453772e3, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_23408__fb453772e3), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_13, value_24)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_23408__fb453772e3 = False
def fn_welcome_main_operations_t2p_async_23408__fb453772e3(state, local_t2p_l20063_55d02cccda_0, local_t2p_l20064_4a44cdbf28_1, local_t2p_l20065_5040adceef_2) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_23408__fb453772e3"
    global _linked_fn_welcome_main_operations_t2p_async_23408__fb453772e3, unit_a28d0c353178
    if not _linked_fn_welcome_main_operations_t2p_async_23408__fb453772e3:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_main_operations_t2p_async_23408__fb453772e3 = True
    with state._heap.frame(state, (local_t2p_l20063_55d02cccda_0, local_t2p_l20064_4a44cdbf28_1, local_t2p_l20065_5040adceef_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20065_5040adceef_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20063_55d02cccda_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l20064_4a44cdbf28_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke(argument2):
                        return fn_welcome_main_operations_t2p_async_23408__57c2a15669(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _Cell(value_11)
                        value_13 = capture1.get()
                        value_14 = _Cell(value_13)
                        return value_10(value_12, value_14)
                    return _Function(fn_welcome_main_operations_t2p_async_23408__57c2a15669, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_23408__57c2a15669), (state, capture0, capture1,))
                value_15 = _roots.keep(value_10(value_7, value_9))
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_5, value_16)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_arrow__501042e84f = False
def fn_welcome_main_operations_t2p_async_arrow__501042e84f(state, local_t2p_l20066_f034fd5b79_0, local_t2p_l20067_e71cc4bc33_1, local_t2p_l20068_6be252867b_2, local_t2p_l20069_35839cf7c2_3, local_t2p_l20070_ed9beab3b2_4):
    "Generated function: fn_welcome_main_operations_t2p_async_arrow__501042e84f"
    global _linked_fn_welcome_main_operations_t2p_async_arrow__501042e84f, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_welcome_main_operations_t2p_async_arrow__501042e84f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_main_operations_t2p_async_arrow__501042e84f = True
    with state._heap.frame(state, (local_t2p_l20066_f034fd5b79_0, local_t2p_l20067_e71cc4bc33_1, local_t2p_l20068_6be252867b_2, local_t2p_l20069_35839cf7c2_3, local_t2p_l20070_ed9beab3b2_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l20069_35839cf7c2_3.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l20070_ed9beab3b2_4.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_3067___a93cfee9ba(state, value_8, value_10)
                _roots.operands[-1].append(value_11)
                local_t2p_l20071_096d236222_11 = _roots.bind(_Cell(value_11))
            with _roots.heap.statement_context:
                value_13 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_15 = local_t2p_l20071_096d236222_11.get()
                            _roots.operands[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _roots.operands[-1].append(value_16)
                            value_17 = _Cell("@t2:async:71484:71490:parameterInput")
                            _roots.operands[-1].append(value_17)
                            value_18 = local_t2p_l20070_ed9beab3b2_4.get()
                            _roots.operands[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _roots.operands[-1].append(value_19)
                            value_20 = _Cell(0.0)
                            _roots.operands[-1].append(value_20)
                            value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_19, value_20)
                            _roots.operands[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _roots.operands[-1].append(value_22)
                            value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_6577____e193f51a31(state, value_16, value_17, value_22)
                        with _roots.heap.statement_context:
                            value_24 = local_t2p_l20071_096d236222_11.get()
                            _roots.operands[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _roots.operands[-1].append(value_25)
                            value_26 = _Cell("apiKey_71484")
                            _roots.operands[-1].append(value_26)
                            value_27 = _Cell("apiKey")
                            _roots.operands[-1].append(value_27)
                            value_28 = _Cell(True)
                            _roots.operands[-1].append(value_28)
                            value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_25, value_26, value_27, value_28)
                        with _roots.heap.statement_context:
                            value_30 = local_t2p_l20071_096d236222_11.get()
                            _roots.operands[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _roots.operands[-1].append(value_31)
                            value_32 = local_t2p_l20066_f034fd5b79_0.get()
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _roots.operands[-1].append(value_33)
                            value_34 = local_t2p_l20067_e71cc4bc33_1.get()
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _roots.operands[-1].append(value_35)
                            value_36 = local_t2p_l20068_6be252867b_2.get()
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _roots.operands[-1].append(value_37)
                            def value_38(capture0, capture1, capture2):
                                def invoke(argument3):
                                    return fn_welcome_main_operations_t2p_async_71477__84c156e126(state, capture0, capture1, capture2, _Cell(argument3))
                                def clone():
                                    value_39 = capture0.get()
                                    value_40 = _Cell(value_39)
                                    value_41 = capture1.get()
                                    value_42 = _Cell(value_41)
                                    value_43 = capture2.get()
                                    value_44 = _Cell(value_43)
                                    return value_38(value_40, value_42, value_44)
                                return _Function(fn_welcome_main_operations_t2p_async_71477__84c156e126, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_71477__84c156e126), (state, capture0, capture1, capture2,))
                            value_45 = _roots.keep(value_38(value_33, value_35, value_37))
                            value_46 = _Cell(value_45)
                            _roots.operands[-1].append(value_46)
                            value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_13793____9b9ea7ff9f(state, value_31, value_46)
                            _roots.operands[-1].append(value_47)
                            raise _Return(value_47)
                    except _Thrown as value_14:
                        if value_14.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l20072_bd1026314d_47 = _roots.bind(_Cell(value_14.value))
                                with _roots.heap.statement_context:
                                    value_49 = local_t2p_l20071_096d236222_11.get()
                                    _roots.operands[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _roots.operands[-1].append(value_50)
                                    value_51 = local_t2p_l20072_bd1026314d_47.get()
                                    _roots.operands[-1].append(value_51)
                                    value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                                    _roots.operands[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _roots.operands[-1].append(value_53)
                                    value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_50, value_53)
                                with _roots.heap.statement_context:
                                    value_55 = local_t2p_l20071_096d236222_11.get()
                                    _roots.operands[-1].append(value_55)
                                    value_56 = _Cell(value_55)
                                    _roots.operands[-1].append(value_56)
                                    value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_7839____f38b064867(state, value_56)
                                    _roots.operands[-1].append(value_57)
                                    raise _Return(value_57)
                        else:
                            raise
                except BaseException as value_14:
                    value_13 = value_14
                if not isinstance(value_13, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_13):
                            pass
                    except BaseException as value_14:
                        value_13 = value_14
                if value_13 is not None:
                    raise value_13
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_71477__84c156e126 = False
def fn_welcome_main_operations_t2p_async_71477__84c156e126(state, local_t2p_l20073_42ed9ebd1d_0, local_t2p_l20074_ff436fba15_1, local_t2p_l20075_4827075fd4_2, local_t2p_l20076_60b3bd63d6_3) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_71477__84c156e126"
    global _linked_fn_welcome_main_operations_t2p_async_71477__84c156e126, unit_a28d0c353178
    if not _linked_fn_welcome_main_operations_t2p_async_71477__84c156e126:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_main_operations_t2p_async_71477__84c156e126 = True
    with state._heap.frame(state, (local_t2p_l20073_42ed9ebd1d_0, local_t2p_l20074_ff436fba15_1, local_t2p_l20075_4827075fd4_2, local_t2p_l20076_60b3bd63d6_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20076_60b3bd63d6_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20076_60b3bd63d6_3.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("@t2:async:71484:71490:parameterInput")
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_6, value_11)
            with _roots.heap.statement_context:
                value_13 = local_t2p_l20076_60b3bd63d6_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l20073_42ed9ebd1d_0.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l20074_ff436fba15_1.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l20075_4827075fd4_2.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_welcome_main_operations_t2p_async_71477__0e3cf4eebe(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture1.get()
                        value_25 = _Cell(value_24)
                        value_26 = capture2.get()
                        value_27 = _Cell(value_26)
                        return value_21(value_23, value_25, value_27)
                    return _Function(fn_welcome_main_operations_t2p_async_71477__0e3cf4eebe, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_71477__0e3cf4eebe), (state, capture0, capture1, capture2,))
                value_28 = _roots.keep(value_21(value_16, value_18, value_20))
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_14, value_29)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_71477__0e3cf4eebe = False
def fn_welcome_main_operations_t2p_async_71477__0e3cf4eebe(state, local_t2p_l20077_8428dbc134_0, local_t2p_l20078_ccbf70ec41_1, local_t2p_l20079_e65362a240_2, local_t2p_l20080_9ed0e8978f_3) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_71477__0e3cf4eebe"
    global _linked_fn_welcome_main_operations_t2p_async_71477__0e3cf4eebe, unit_a28d0c353178
    if not _linked_fn_welcome_main_operations_t2p_async_71477__0e3cf4eebe:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_main_operations_t2p_async_71477__0e3cf4eebe = True
    with state._heap.frame(state, (local_t2p_l20077_8428dbc134_0, local_t2p_l20078_ccbf70ec41_1, local_t2p_l20079_e65362a240_2, local_t2p_l20080_9ed0e8978f_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20080_9ed0e8978f_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("apiKey_71484")
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l20080_9ed0e8978f_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_6, value_7, value_11)
            with _roots.heap.statement_context:
                value_13 = local_t2p_l20080_9ed0e8978f_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l20077_8428dbc134_0.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l20078_ccbf70ec41_1.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l20079_e65362a240_2.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_welcome_main_operations_t2p_async_71477__24b47314d0(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture1.get()
                        value_25 = _Cell(value_24)
                        value_26 = capture2.get()
                        value_27 = _Cell(value_26)
                        return value_21(value_23, value_25, value_27)
                    return _Function(fn_welcome_main_operations_t2p_async_71477__24b47314d0, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_71477__24b47314d0), (state, capture0, capture1, capture2,))
                value_28 = _roots.keep(value_21(value_16, value_18, value_20))
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_14, value_29)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_71477__24b47314d0 = False
def fn_welcome_main_operations_t2p_async_71477__24b47314d0(state, local_t2p_l20081_297018854e_0, local_t2p_l20082_f1099c9edf_1, local_t2p_l20083_208ae1336b_2, local_t2p_l20084_9b20fda2a7_3) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_71477__24b47314d0"
    global _linked_fn_welcome_main_operations_t2p_async_71477__24b47314d0, unit_a28d0c353178
    if not _linked_fn_welcome_main_operations_t2p_async_71477__24b47314d0:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_main_operations_t2p_async_71477__24b47314d0 = True
    with state._heap.frame(state, (local_t2p_l20081_297018854e_0, local_t2p_l20082_f1099c9edf_1, local_t2p_l20083_208ae1336b_2, local_t2p_l20084_9b20fda2a7_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20084_9b20fda2a7_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("saved_71608")
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("saved")
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(False)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_6, value_7, value_8, value_9)
            with _roots.heap.statement_context:
                value_11 = local_t2p_l20084_9b20fda2a7_3.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l20081_297018854e_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l20082_f1099c9edf_1.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l20083_208ae1336b_2.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                def value_19(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_welcome_main_operations_t2p_async_71477__604f22f171(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _Cell(value_20)
                        value_22 = capture1.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture2.get()
                        value_25 = _Cell(value_24)
                        return value_19(value_21, value_23, value_25)
                    return _Function(fn_welcome_main_operations_t2p_async_71477__604f22f171, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_71477__604f22f171), (state, capture0, capture1, capture2,))
                value_26 = _roots.keep(value_19(value_14, value_16, value_18))
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_12, value_27)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_71477__604f22f171 = False
def fn_welcome_main_operations_t2p_async_71477__604f22f171(state, local_t2p_l20085_3d9a541256_0, local_t2p_l20086_c4879cd621_1, local_t2p_l20087_d6f6624f0d_2, local_t2p_l20088_bdd9054684_3) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_71477__604f22f171"
    global _linked_fn_welcome_main_operations_t2p_async_71477__604f22f171, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_be1e21d1ef0d, unit_d79bc5f7d0bd
    if not _linked_fn_welcome_main_operations_t2p_async_71477__604f22f171:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_welcome_main_operations_t2p_async_71477__604f22f171 = True
    with state._heap.frame(state, (local_t2p_l20085_3d9a541256_0, local_t2p_l20086_c4879cd621_1, local_t2p_l20087_d6f6624f0d_2, local_t2p_l20088_bdd9054684_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20088_bdd9054684_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_7 = local_t2p_l20086_c4879cd621_1.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell("host")
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_10, value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell("undefined")
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(True)
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_14, value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_13, value_17)
                        value_19 = value_18
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_19,))
                        _roots.operands[-1].append(value_20)
                        local_t2p_l20089_f18c179d12_20 = _roots.bind(_Cell(value_20))
                    value_22 = local_t2p_l20089_f18c179d12_20.get()
                    _roots.operands[-1].append(value_22)
                    value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                    _roots.operands[-1].append(value_23)
                    value_24 = _Cell(value_23)
                    _roots.operands[-1].append(value_24)
                    value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_24)
                    if value_25:
                        value_27 = local_t2p_l20089_f18c179d12_20.get()
                        _roots.operands[-1].append(value_27)
                        value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                        _roots.operands[-1].append(value_28)
                        value_26 = value_28
                    else:
                        value_29 = local_t2p_l20085_3d9a541256_0.get()
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_30)
                        _roots.operands[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _roots.operands[-1].append(value_32)
                        value_33 = _Cell("undefined")
                        _roots.operands[-1].append(value_33)
                        value_34 = _Cell(True)
                        _roots.operands[-1].append(value_34)
                        value_35 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_33, value_34)
                        _roots.operands[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _roots.operands[-1].append(value_36)
                        value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_32, value_36)
                        value_38 = value_37
                        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_38,))
                        _roots.operands[-1].append(value_39)
                        value_26 = value_39
                    value_40 = _roots.keep(value_26)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_6, value_41)
            with _roots.heap.statement_context:
                value_43 = local_t2p_l20088_bdd9054684_3.get()
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = local_t2p_l20085_3d9a541256_0.get()
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = local_t2p_l20086_c4879cd621_1.get()
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = local_t2p_l20087_d6f6624f0d_2.get()
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                def value_51(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_welcome_main_operations_t2p_async_71477__03b566673c(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_52 = capture0.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture1.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture2.get()
                        value_57 = _Cell(value_56)
                        return value_51(value_53, value_55, value_57)
                    return _Function(fn_welcome_main_operations_t2p_async_71477__03b566673c, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_71477__03b566673c), (state, capture0, capture1, capture2,))
                value_58 = _roots.keep(value_51(value_46, value_48, value_50))
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_44, value_59)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_71477__03b566673c = False
def fn_welcome_main_operations_t2p_async_71477__03b566673c(state, local_t2p_l20090_24e1f4d5b1_0, local_t2p_l20091_ae74b24fb0_1, local_t2p_l20092_18c57f6d0c_2, local_t2p_l20093_8ec9336449_3) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_71477__03b566673c"
    global _linked_fn_welcome_main_operations_t2p_async_71477__03b566673c, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_welcome_main_operations_t2p_async_71477__03b566673c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_main_operations_t2p_async_71477__03b566673c = True
    with state._heap.frame(state, (local_t2p_l20090_24e1f4d5b1_0, local_t2p_l20091_ae74b24fb0_1, local_t2p_l20092_18c57f6d0c_2, local_t2p_l20093_8ec9336449_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20093_8ec9336449_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_8)
                if value_9:
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l20093_8ec9336449_3.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = local_t2p_l20090_24e1f4d5b1_0.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = local_t2p_l20091_ae74b24fb0_1.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = local_t2p_l20092_18c57f6d0c_2.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        def value_18(capture0, capture1, capture2):
                            def invoke(argument3):
                                return fn_welcome_main_operations_t2p_async_71477__4a7584cda3(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_19 = capture0.get()
                                value_20 = _Cell(value_19)
                                value_21 = capture1.get()
                                value_22 = _Cell(value_21)
                                value_23 = capture2.get()
                                value_24 = _Cell(value_23)
                                return value_18(value_20, value_22, value_24)
                            return _Function(fn_welcome_main_operations_t2p_async_71477__4a7584cda3, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_71477__4a7584cda3), (state, capture0, capture1, capture2,))
                        value_25 = _roots.keep(value_18(value_13, value_15, value_17))
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_26)
                else:
                    with _roots.heap.statement_context:
                        value_28 = local_t2p_l20093_8ec9336449_3.get()
                        _roots.operands[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = local_t2p_l20090_24e1f4d5b1_0.get()
                        _roots.operands[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _roots.operands[-1].append(value_31)
                        value_32 = local_t2p_l20091_ae74b24fb0_1.get()
                        _roots.operands[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _roots.operands[-1].append(value_33)
                        value_34 = local_t2p_l20092_18c57f6d0c_2.get()
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        def value_36(capture0, capture1, capture2):
                            def invoke(argument3):
                                return fn_welcome_main_operations_t2p_async_71477__8d2509c3d6(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_37 = capture0.get()
                                value_38 = _Cell(value_37)
                                value_39 = capture1.get()
                                value_40 = _Cell(value_39)
                                value_41 = capture2.get()
                                value_42 = _Cell(value_41)
                                return value_36(value_38, value_40, value_42)
                            return _Function(fn_welcome_main_operations_t2p_async_71477__8d2509c3d6, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_71477__8d2509c3d6), (state, capture0, capture1, capture2,))
                        value_43 = _roots.keep(value_36(value_31, value_33, value_35))
                        value_44 = _Cell(value_43)
                        _roots.operands[-1].append(value_44)
                        value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_29, value_44)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_71477__8d2509c3d6 = False
def fn_welcome_main_operations_t2p_async_71477__8d2509c3d6(state, local_t2p_l20094_e59b2c699a_0, local_t2p_l20095_ba1b2f209e_1, local_t2p_l20096_665886dfcc_2, local_t2p_l20097_10291b38d2_3) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_71477__8d2509c3d6"
    global _linked_fn_welcome_main_operations_t2p_async_71477__8d2509c3d6, unit_232313f05355, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_welcome_main_operations_t2p_async_71477__8d2509c3d6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_welcome_main_operations_t2p_async_71477__8d2509c3d6 = True
    with state._heap.frame(state, (local_t2p_l20094_e59b2c699a_0, local_t2p_l20095_ba1b2f209e_1, local_t2p_l20096_665886dfcc_2, local_t2p_l20097_10291b38d2_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20097_10291b38d2_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_7 = local_t2p_l20094_e59b2c699a_0.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_8)
                        _roots.operands[-1].append(value_9)
                        local_t2p_l20098_26b1d87f47_9 = _roots.bind(_Cell(value_9))
                    with _roots.heap.statement_context:
                        value_11 = local_t2p_l20098_26b1d87f47_9.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = "save"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_14,))
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_13, value_16)
                        _roots.operands[-1].append(value_17)
                        local_t2p_l20099_b8c681ca25_17 = _roots.bind(_Cell(value_17))
                    with _roots.heap.statement_context:
                        value_19 = local_t2p_l20098_26b1d87f47_9.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = local_t2p_l20099_b8c681ca25_17.get()
                        _roots.operands[-1].append(value_22)
                        value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                        _roots.operands[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _roots.operands[-1].append(value_24)
                        value_25 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_21, value_24)
                        _roots.operands[-1].append(value_25)
                        local_t2p_l20100_44b1eeab27_25 = _roots.bind(_Cell(value_25))
                    value_27 = local_t2p_l20100_44b1eeab27_25.get()
                    _roots.operands[-1].append(value_27)
                    value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                    _roots.operands[-1].append(value_28)
                    value_29 = _Cell(value_28)
                    _roots.operands[-1].append(value_29)
                    value_30 = local_t2p_l20098_26b1d87f47_9.get()
                    _roots.operands[-1].append(value_30)
                    value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                    _roots.operands[-1].append(value_31)
                    value_32 = _Cell(value_31)
                    _roots.operands[-1].append(value_32)
                    value_33 = local_t2p_l20099_b8c681ca25_17.get()
                    _roots.operands[-1].append(value_33)
                    value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                    _roots.operands[-1].append(value_34)
                    value_35 = _Cell(value_34)
                    _roots.operands[-1].append(value_35)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_36 = local_t2p_l20097_10291b38d2_3.get()
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell("apiKey_71484")
                            _roots.operands[-1].append(value_38)
                            value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_37, value_38)
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _roots.operands[-1].append(value_40)
                            value_41 = _roots.keep(_Vector([value_40], 1))
                            local_t2p_l20101_72f12805b6_41 = _roots.bind(_Cell(value_41))
                        value_43 = _roots.keep(local_t2p_l20101_72f12805b6_41)
                        value_44 = _roots.keep(value_43)
                    value_45 = _Cell(value_44)
                    _roots.operands[-1].append(value_45)
                    value_46 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_29, value_32, value_35, value_45)
                    _roots.operands[-1].append(value_46)
                    value_47 = _roots.keep(value_46)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_6, value_48)
            with _roots.heap.statement_context:
                value_50 = local_t2p_l20097_10291b38d2_3.get()
                _roots.operands[-1].append(value_50)
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                value_52 = local_t2p_l20094_e59b2c699a_0.get()
                _roots.operands[-1].append(value_52)
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = local_t2p_l20095_ba1b2f209e_1.get()
                _roots.operands[-1].append(value_54)
                value_55 = _Cell(value_54)
                _roots.operands[-1].append(value_55)
                value_56 = local_t2p_l20096_665886dfcc_2.get()
                _roots.operands[-1].append(value_56)
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
                def value_58(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_welcome_main_operations_t2p_async_71477__d7cddb2308(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_59 = capture0.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture1.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture2.get()
                        value_64 = _Cell(value_63)
                        return value_58(value_60, value_62, value_64)
                    return _Function(fn_welcome_main_operations_t2p_async_71477__d7cddb2308, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_71477__d7cddb2308), (state, capture0, capture1, capture2,))
                value_65 = _roots.keep(value_58(value_53, value_55, value_57))
                value_66 = _Cell(value_65)
                _roots.operands[-1].append(value_66)
                value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_51, value_66)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_71477__d7cddb2308 = False
def fn_welcome_main_operations_t2p_async_71477__d7cddb2308(state, local_t2p_l20102_91d8bdca6c_0, local_t2p_l20103_3d88b29a26_1, local_t2p_l20104_f9d51ed97c_2, local_t2p_l20105_f74be61648_3) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_71477__d7cddb2308"
    global _linked_fn_welcome_main_operations_t2p_async_71477__d7cddb2308, unit_a28d0c353178
    if not _linked_fn_welcome_main_operations_t2p_async_71477__d7cddb2308:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_main_operations_t2p_async_71477__d7cddb2308 = True
    with state._heap.frame(state, (local_t2p_l20102_91d8bdca6c_0, local_t2p_l20103_3d88b29a26_1, local_t2p_l20104_f9d51ed97c_2, local_t2p_l20105_f74be61648_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20105_f74be61648_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20105_f74be61648_3.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l20102_91d8bdca6c_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l20103_3d88b29a26_1.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l20104_f9d51ed97c_2.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                def value_17(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_welcome_main_operations_t2p_async_71477__cb2606b647(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _Cell(value_18)
                        value_20 = capture1.get()
                        value_21 = _Cell(value_20)
                        value_22 = capture2.get()
                        value_23 = _Cell(value_22)
                        return value_17(value_19, value_21, value_23)
                    return _Function(fn_welcome_main_operations_t2p_async_71477__cb2606b647, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_71477__cb2606b647), (state, capture0, capture1, capture2,))
                value_24 = _roots.keep(value_17(value_12, value_14, value_16))
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2(state, value_6, value_10, value_25)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_71477__cb2606b647 = False
def fn_welcome_main_operations_t2p_async_71477__cb2606b647(state, local_t2p_l20106_9182040bb6_0, local_t2p_l20107_dc2b61046c_1, local_t2p_l20108_63a244d50e_2, local_t2p_l20109_85b2a5fa4a_3) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_71477__cb2606b647"
    global _linked_fn_welcome_main_operations_t2p_async_71477__cb2606b647, unit_a28d0c353178
    if not _linked_fn_welcome_main_operations_t2p_async_71477__cb2606b647:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_main_operations_t2p_async_71477__cb2606b647 = True
    with state._heap.frame(state, (local_t2p_l20106_9182040bb6_0, local_t2p_l20107_dc2b61046c_1, local_t2p_l20108_63a244d50e_2, local_t2p_l20109_85b2a5fa4a_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20109_85b2a5fa4a_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("saved_71608")
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l20109_85b2a5fa4a_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_6, value_7, value_11)
            with _roots.heap.statement_context:
                value_13 = local_t2p_l20109_85b2a5fa4a_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l20106_9182040bb6_0.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l20107_dc2b61046c_1.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l20108_63a244d50e_2.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_welcome_main_operations_t2p_async_71477__143e1fecc9(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture1.get()
                        value_25 = _Cell(value_24)
                        value_26 = capture2.get()
                        value_27 = _Cell(value_26)
                        return value_21(value_23, value_25, value_27)
                    return _Function(fn_welcome_main_operations_t2p_async_71477__143e1fecc9, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_71477__143e1fecc9), (state, capture0, capture1, capture2,))
                value_28 = _roots.keep(value_21(value_16, value_18, value_20))
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_14, value_29)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_71477__143e1fecc9 = False
def fn_welcome_main_operations_t2p_async_71477__143e1fecc9(state, local_t2p_l20110_1694c2ac79_0, local_t2p_l20111_e5bcef0738_1, local_t2p_l20112_8939c6c1dd_2, local_t2p_l20113_0c0e31a420_3) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_71477__143e1fecc9"
    global _linked_fn_welcome_main_operations_t2p_async_71477__143e1fecc9, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_welcome_main_operations_t2p_async_71477__143e1fecc9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_welcome_main_operations_t2p_async_71477__143e1fecc9 = True
    with state._heap.frame(state, (local_t2p_l20110_1694c2ac79_0, local_t2p_l20111_e5bcef0738_1, local_t2p_l20112_8939c6c1dd_2, local_t2p_l20113_0c0e31a420_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20113_0c0e31a420_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20113_0c0e31a420_3.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("saved_71608")
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("ok")
                _roots.operands[-1].append(value_12)
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_11, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_14)
                value_16 = _roots.keep(not (value_15))
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_17,))
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_6, value_19)
            with _roots.heap.statement_context:
                value_21 = local_t2p_l20113_0c0e31a420_3.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l20110_1694c2ac79_0.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l20111_e5bcef0738_1.get()
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l20112_8939c6c1dd_2.get()
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                def value_29(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_welcome_main_operations_t2p_async_71477__0c7bf76966(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_30 = capture0.get()
                        value_31 = _Cell(value_30)
                        value_32 = capture1.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture2.get()
                        value_35 = _Cell(value_34)
                        return value_29(value_31, value_33, value_35)
                    return _Function(fn_welcome_main_operations_t2p_async_71477__0c7bf76966, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_71477__0c7bf76966), (state, capture0, capture1, capture2,))
                value_36 = _roots.keep(value_29(value_24, value_26, value_28))
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_22, value_37)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_71477__0c7bf76966 = False
def fn_welcome_main_operations_t2p_async_71477__0c7bf76966(state, local_t2p_l20114_351d2b38c5_0, local_t2p_l20115_e1df7bf386_1, local_t2p_l20116_1cb48bd39f_2, local_t2p_l20117_525ee8ed46_3) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_71477__0c7bf76966"
    global _linked_fn_welcome_main_operations_t2p_async_71477__0c7bf76966, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_welcome_main_operations_t2p_async_71477__0c7bf76966:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_main_operations_t2p_async_71477__0c7bf76966 = True
    with state._heap.frame(state, (local_t2p_l20114_351d2b38c5_0, local_t2p_l20115_e1df7bf386_1, local_t2p_l20116_1cb48bd39f_2, local_t2p_l20117_525ee8ed46_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20117_525ee8ed46_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_8)
                if value_9:
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l20117_525ee8ed46_3.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = local_t2p_l20114_351d2b38c5_0.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = local_t2p_l20115_e1df7bf386_1.get()
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = local_t2p_l20116_1cb48bd39f_2.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        def value_18(capture0, capture1, capture2):
                            def invoke(argument3):
                                return fn_welcome_main_operations_t2p_async_71477__91bf91e8f4(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_19 = capture0.get()
                                value_20 = _Cell(value_19)
                                value_21 = capture1.get()
                                value_22 = _Cell(value_21)
                                value_23 = capture2.get()
                                value_24 = _Cell(value_23)
                                return value_18(value_20, value_22, value_24)
                            return _Function(fn_welcome_main_operations_t2p_async_71477__91bf91e8f4, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_71477__91bf91e8f4), (state, capture0, capture1, capture2,))
                        value_25 = _roots.keep(value_18(value_13, value_15, value_17))
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_26)
                else:
                    with _roots.heap.statement_context:
                        value_28 = local_t2p_l20117_525ee8ed46_3.get()
                        _roots.operands[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = local_t2p_l20114_351d2b38c5_0.get()
                        _roots.operands[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _roots.operands[-1].append(value_31)
                        value_32 = local_t2p_l20115_e1df7bf386_1.get()
                        _roots.operands[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _roots.operands[-1].append(value_33)
                        value_34 = local_t2p_l20116_1cb48bd39f_2.get()
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        def value_36(capture0, capture1, capture2):
                            def invoke(argument3):
                                return fn_welcome_main_operations_t2p_async_71477__5cf571ed3a(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_37 = capture0.get()
                                value_38 = _Cell(value_37)
                                value_39 = capture1.get()
                                value_40 = _Cell(value_39)
                                value_41 = capture2.get()
                                value_42 = _Cell(value_41)
                                return value_36(value_38, value_40, value_42)
                            return _Function(fn_welcome_main_operations_t2p_async_71477__5cf571ed3a, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_71477__5cf571ed3a), (state, capture0, capture1, capture2,))
                        value_43 = _roots.keep(value_36(value_31, value_33, value_35))
                        value_44 = _Cell(value_43)
                        _roots.operands[-1].append(value_44)
                        value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_29, value_44)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_71477__5cf571ed3a = False
def fn_welcome_main_operations_t2p_async_71477__5cf571ed3a(state, local_t2p_l20118_93aa6d574c_0, local_t2p_l20119_c077cb69ea_1, local_t2p_l20120_cc584e0e99_2, local_t2p_l20121_95edc19fc7_3) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_71477__5cf571ed3a"
    global _linked_fn_welcome_main_operations_t2p_async_71477__5cf571ed3a, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_welcome_main_operations_t2p_async_71477__5cf571ed3a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_welcome_main_operations_t2p_async_71477__5cf571ed3a = True
    with state._heap.frame(state, (local_t2p_l20118_93aa6d574c_0, local_t2p_l20119_c077cb69ea_1, local_t2p_l20120_cc584e0e99_2, local_t2p_l20121_95edc19fc7_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20121_95edc19fc7_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20120_cc584e0e99_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                with _roots.heap.scope_context:
                    try:
                        value_13 = _Vector([], 0)
                        local_t2p_l20122_bff11c1272_13 = _roots.bind(_Cell(value_13))
                    finally:
                        _roots.heap.poll()
                    value_15 = _roots.keep(local_t2p_l20122_bff11c1272_13)
                    value_16 = _roots.keep(value_15)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell("enterWorkspace")
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(True)
                _roots.operands[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_10, value_12, value_17, value_18, value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_6, value_21)
            with _roots.heap.statement_context:
                value_23 = local_t2p_l20121_95edc19fc7_3.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l20118_93aa6d574c_0.get()
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l20119_c077cb69ea_1.get()
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = local_t2p_l20120_cc584e0e99_2.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                def value_31(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_welcome_main_operations_t2p_async_71477__0affa5bdbe(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_32 = capture0.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture1.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture2.get()
                        value_37 = _Cell(value_36)
                        return value_31(value_33, value_35, value_37)
                    return _Function(fn_welcome_main_operations_t2p_async_71477__0affa5bdbe, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_71477__0affa5bdbe), (state, capture0, capture1, capture2,))
                value_38 = _roots.keep(value_31(value_26, value_28, value_30))
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_24, value_39)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_71477__0affa5bdbe = False
def fn_welcome_main_operations_t2p_async_71477__0affa5bdbe(state, local_t2p_l20123_4cff0fc7e2_0, local_t2p_l20124_3146ceffe8_1, local_t2p_l20125_5919a8ee34_2, local_t2p_l20126_90948e473c_3) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_71477__0affa5bdbe"
    global _linked_fn_welcome_main_operations_t2p_async_71477__0affa5bdbe, unit_a28d0c353178
    if not _linked_fn_welcome_main_operations_t2p_async_71477__0affa5bdbe:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_main_operations_t2p_async_71477__0affa5bdbe = True
    with state._heap.frame(state, (local_t2p_l20123_4cff0fc7e2_0, local_t2p_l20124_3146ceffe8_1, local_t2p_l20125_5919a8ee34_2, local_t2p_l20126_90948e473c_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20126_90948e473c_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20126_90948e473c_3.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l20123_4cff0fc7e2_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l20124_3146ceffe8_1.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l20125_5919a8ee34_2.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                def value_17(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_welcome_main_operations_t2p_async_71477__003a625230(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _Cell(value_18)
                        value_20 = capture1.get()
                        value_21 = _Cell(value_20)
                        value_22 = capture2.get()
                        value_23 = _Cell(value_22)
                        return value_17(value_19, value_21, value_23)
                    return _Function(fn_welcome_main_operations_t2p_async_71477__003a625230, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_71477__003a625230), (state, capture0, capture1, capture2,))
                value_24 = _roots.keep(value_17(value_12, value_14, value_16))
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2(state, value_6, value_10, value_25)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_71477__003a625230 = False
def fn_welcome_main_operations_t2p_async_71477__003a625230(state, local_t2p_l20127_dd2145513e_0, local_t2p_l20128_48964bf9f2_1, local_t2p_l20129_aca50d080c_2, local_t2p_l20130_ea56596ca8_3) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_71477__003a625230"
    global _linked_fn_welcome_main_operations_t2p_async_71477__003a625230, unit_51fda80c043a, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_welcome_main_operations_t2p_async_71477__003a625230:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_welcome_main_operations_t2p_async_71477__003a625230 = True
    with state._heap.frame(state, (local_t2p_l20127_dd2145513e_0, local_t2p_l20128_48964bf9f2_1, local_t2p_l20129_aca50d080c_2, local_t2p_l20130_ea56596ca8_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20130_ea56596ca8_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                        _roots.operands[-1].append(value_7)
                        local_t2p_l20131_6a58bec50c_7 = _roots.bind(_Cell(value_7))
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l20131_6a58bec50c_7.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell("ok")
                        _roots.operands[-1].append(value_12)
                        value_13 = True
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_13,))
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_11, value_12, value_15)
                    value_17 = local_t2p_l20131_6a58bec50c_7.get()
                    _roots.operands[-1].append(value_17)
                    value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                    _roots.operands[-1].append(value_18)
                    value_19 = _roots.keep(value_18)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_6, value_20)
            with _roots.heap.statement_context:
                value_22 = local_t2p_l20130_ea56596ca8_3.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l20127_dd2145513e_0.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l20128_48964bf9f2_1.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l20129_aca50d080c_2.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                def value_30(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_welcome_main_operations_t2p_async_71477__93507eec39(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_31 = capture0.get()
                        value_32 = _Cell(value_31)
                        value_33 = capture1.get()
                        value_34 = _Cell(value_33)
                        value_35 = capture2.get()
                        value_36 = _Cell(value_35)
                        return value_30(value_32, value_34, value_36)
                    return _Function(fn_welcome_main_operations_t2p_async_71477__93507eec39, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_71477__93507eec39), (state, capture0, capture1, capture2,))
                value_37 = _roots.keep(value_30(value_25, value_27, value_29))
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_23, value_38)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_71477__93507eec39 = False
def fn_welcome_main_operations_t2p_async_71477__93507eec39(state, local_t2p_l20132_9d74d04b06_0, local_t2p_l20133_64ac9bedb3_1, local_t2p_l20134_e50a664d37_2, local_t2p_l20135_d20fb87e05_3) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_71477__93507eec39"
    global _linked_fn_welcome_main_operations_t2p_async_71477__93507eec39, unit_a28d0c353178
    if not _linked_fn_welcome_main_operations_t2p_async_71477__93507eec39:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_main_operations_t2p_async_71477__93507eec39 = True
    with state._heap.frame(state, (local_t2p_l20132_9d74d04b06_0, local_t2p_l20133_64ac9bedb3_1, local_t2p_l20134_e50a664d37_2, local_t2p_l20135_d20fb87e05_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20135_d20fb87e05_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20135_d20fb87e05_3.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_9986____3ad9493402(state, value_6, value_10)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_71477__91bf91e8f4 = False
def fn_welcome_main_operations_t2p_async_71477__91bf91e8f4(state, local_t2p_l20136_bbde70caa9_0, local_t2p_l20137_789ae65309_1, local_t2p_l20138_3cd19c18a1_2, local_t2p_l20139_e2d19a4061_3) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_71477__91bf91e8f4"
    global _linked_fn_welcome_main_operations_t2p_async_71477__91bf91e8f4, unit_a28d0c353178
    if not _linked_fn_welcome_main_operations_t2p_async_71477__91bf91e8f4:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_main_operations_t2p_async_71477__91bf91e8f4 = True
    with state._heap.frame(state, (local_t2p_l20136_bbde70caa9_0, local_t2p_l20137_789ae65309_1, local_t2p_l20138_3cd19c18a1_2, local_t2p_l20139_e2d19a4061_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20139_e2d19a4061_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20139_e2d19a4061_3.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("saved_71608")
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_6, value_11)
            with _roots.heap.statement_context:
                value_13 = local_t2p_l20139_e2d19a4061_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l20136_bbde70caa9_0.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l20137_789ae65309_1.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l20138_3cd19c18a1_2.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_welcome_main_operations_t2p_async_71477__6abbc6a38b(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture1.get()
                        value_25 = _Cell(value_24)
                        value_26 = capture2.get()
                        value_27 = _Cell(value_26)
                        return value_21(value_23, value_25, value_27)
                    return _Function(fn_welcome_main_operations_t2p_async_71477__6abbc6a38b, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_71477__6abbc6a38b), (state, capture0, capture1, capture2,))
                value_28 = _roots.keep(value_21(value_16, value_18, value_20))
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_14, value_29)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_71477__6abbc6a38b = False
def fn_welcome_main_operations_t2p_async_71477__6abbc6a38b(state, local_t2p_l20140_df366ee144_0, local_t2p_l20141_d7a6c9327a_1, local_t2p_l20142_e706ec262d_2, local_t2p_l20143_a5d34d0a62_3) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_71477__6abbc6a38b"
    global _linked_fn_welcome_main_operations_t2p_async_71477__6abbc6a38b, unit_a28d0c353178
    if not _linked_fn_welcome_main_operations_t2p_async_71477__6abbc6a38b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_main_operations_t2p_async_71477__6abbc6a38b = True
    with state._heap.frame(state, (local_t2p_l20140_df366ee144_0, local_t2p_l20141_d7a6c9327a_1, local_t2p_l20142_e706ec262d_2, local_t2p_l20143_a5d34d0a62_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20143_a5d34d0a62_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20143_a5d34d0a62_3.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_9986____3ad9493402(state, value_6, value_10)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_71477__4a7584cda3 = False
def fn_welcome_main_operations_t2p_async_71477__4a7584cda3(state, local_t2p_l20144_d39568bede_0, local_t2p_l20145_a45e07c4c5_1, local_t2p_l20146_db84ac0eb5_2, local_t2p_l20147_9c47fe9a5c_3) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_71477__4a7584cda3"
    global _linked_fn_welcome_main_operations_t2p_async_71477__4a7584cda3, unit_51fda80c043a, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_welcome_main_operations_t2p_async_71477__4a7584cda3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_welcome_main_operations_t2p_async_71477__4a7584cda3 = True
    with state._heap.frame(state, (local_t2p_l20144_d39568bede_0, local_t2p_l20145_a45e07c4c5_1, local_t2p_l20146_db84ac0eb5_2, local_t2p_l20147_9c47fe9a5c_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20147_9c47fe9a5c_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                        _roots.operands[-1].append(value_7)
                        local_t2p_l20148_7aef6f807c_7 = _roots.bind(_Cell(value_7))
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l20148_7aef6f807c_7.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell("ok")
                        _roots.operands[-1].append(value_12)
                        value_13 = False
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_13,))
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_11, value_12, value_15)
                    value_17 = local_t2p_l20148_7aef6f807c_7.get()
                    _roots.operands[-1].append(value_17)
                    value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                    _roots.operands[-1].append(value_18)
                    value_19 = _roots.keep(value_18)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_6, value_20)
            with _roots.heap.statement_context:
                value_22 = local_t2p_l20147_9c47fe9a5c_3.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l20144_d39568bede_0.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = local_t2p_l20145_a45e07c4c5_1.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = local_t2p_l20146_db84ac0eb5_2.get()
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                def value_30(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_welcome_main_operations_t2p_async_71477__b65a93b545(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_31 = capture0.get()
                        value_32 = _Cell(value_31)
                        value_33 = capture1.get()
                        value_34 = _Cell(value_33)
                        value_35 = capture2.get()
                        value_36 = _Cell(value_35)
                        return value_30(value_32, value_34, value_36)
                    return _Function(fn_welcome_main_operations_t2p_async_71477__b65a93b545, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_71477__b65a93b545), (state, capture0, capture1, capture2,))
                value_37 = _roots.keep(value_30(value_25, value_27, value_29))
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_23, value_38)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_t2p_async_71477__b65a93b545 = False
def fn_welcome_main_operations_t2p_async_71477__b65a93b545(state, local_t2p_l20149_eec38f8b09_0, local_t2p_l20150_0dc51b0efd_1, local_t2p_l20151_74fccb8409_2, local_t2p_l20152_753b8d775c_3) -> None:
    "Generated function: fn_welcome_main_operations_t2p_async_71477__b65a93b545"
    global _linked_fn_welcome_main_operations_t2p_async_71477__b65a93b545, unit_a28d0c353178
    if not _linked_fn_welcome_main_operations_t2p_async_71477__b65a93b545:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_main_operations_t2p_async_71477__b65a93b545 = True
    with state._heap.frame(state, (local_t2p_l20149_eec38f8b09_0, local_t2p_l20150_0dc51b0efd_1, local_t2p_l20151_74fccb8409_2, local_t2p_l20152_753b8d775c_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20152_753b8d775c_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20152_753b8d775c_3.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_9986____3ad9493402(state, value_6, value_10)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_installOriginalS_435832ed24 = False
def fn_welcome_main_operations_installOriginalS_435832ed24(state, local_t2p_l20153_91f97c7dbd_0, local_t2p_l20154_6f9e682eab_1, local_t2p_l20155_eef43e6e9d_2, local_t2p_l20156_655d63e852_3) -> None:
    "Generated function: fn_welcome_main_operations_installOriginalS_435832ed24"
    global _linked_fn_welcome_main_operations_installOriginalS_435832ed24, unit_4d89f1d7a209, unit_51fda80c043a, unit_a28d0c353178
    if not _linked_fn_welcome_main_operations_installOriginalS_435832ed24:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_main_operations_installOriginalS_435832ed24 = True
    with state._heap.frame(state, (local_t2p_l20153_91f97c7dbd_0, local_t2p_l20154_6f9e682eab_1, local_t2p_l20155_eef43e6e9d_2, local_t2p_l20156_655d63e852_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20153_91f97c7dbd_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("saveApiKey")
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("saveApiKey")
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(1.0)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l20154_6f9e682eab_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l20155_eef43e6e9d_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l20156_655d63e852_3.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                def value_17(capture0, capture1, capture2):
                    def invoke(argument3, argument4):
                        return fn_welcome_main_operations_t2p_async_arrow__501042e84f(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _Cell(value_18)
                        value_20 = capture1.get()
                        value_21 = _Cell(value_20)
                        value_22 = capture2.get()
                        value_23 = _Cell(value_22)
                        return value_17(value_19, value_21, value_23)
                    return _Function(fn_welcome_main_operations_t2p_async_arrow__501042e84f, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_arrow__501042e84f), (state, capture0, capture1, capture2,))
                value_24 = _roots.keep(value_17(value_12, value_14, value_16))
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsAsyncFunction_61617____77aeb67e16(state, value_9, value_10, value_25)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_7, value_8, value_27)
            with _roots.heap.statement_context:
                value_29 = local_t2p_l20153_91f97c7dbd_0.get()
                _roots.operands[-1].append(value_29)
                value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = _Cell("skip")
                _roots.operands[-1].append(value_32)
                value_33 = local_t2p_l20156_655d63e852_3.get()
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_34)
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_31, value_32, value_36)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_installOriginalC_57dd62002f = False
def fn_welcome_main_operations_installOriginalC_57dd62002f(state, local_t2p_l20157_f21ab2242f_0) -> None:
    "Generated function: fn_welcome_main_operations_installOriginalC_57dd62002f"
    global _linked_fn_welcome_main_operations_installOriginalC_57dd62002f, unit_51fda80c043a, unit_8bbb157562b1, unit_a28d0c353178
    if not _linked_fn_welcome_main_operations_installOriginalC_57dd62002f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_main_operations_installOriginalC_57dd62002f = True
    with state._heap.frame(state, (local_t2p_l20157_f21ab2242f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l20157_f21ab2242f_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _storage._copy_37f69ecb266d05(value_2, False)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("takeNotice")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("takeNotice")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(0.0)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("() => {\n          const notice = pendingWelcomeNotice\n          pendingWelcomeNotice = undefined\n          return Promise.resolve(notice)\n        }")
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(True)
                _roots.operands[-1].append(value_10)
                value_11 = state.global_welcome_main_operations_pendingWelcomeNo_1452421593.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_welcome_main_operations_t2p_call_70469___93cdb3bcd5(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(fn_welcome_main_operations_t2p_call_70469___93cdb3bcd5, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_call_70469___93cdb3bcd5), (state, capture0,))
                value_16 = _roots.keep(value_13(value_12))
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_6, value_7, value_8, value_9, value_10, value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_4, value_5, value_19)
            with _roots.heap.statement_context:
                value_21 = local_t2p_l20157_f21ab2242f_0.get()
                _roots.operands[-1].append(value_21)
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell("analyticsEnabled")
                _roots.operands[-1].append(value_24)
                value_25 = _Cell("analyticsEnabled")
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(0.0)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell("() => Promise.resolve(analyticsEnabled)")
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(False)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(True)
                _roots.operands[-1].append(value_29)
                value_30 = state.global_welcome_main_operations_analyticsEnabled_5c37c2e555.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                def value_32(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_welcome_main_operations_t2p_call_70408___f0b1ea0fa6(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_33 = capture0.get()
                        value_34 = _Cell(value_33)
                        return value_32(value_34)
                    return _Function(fn_welcome_main_operations_t2p_call_70408___f0b1ea0fa6, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_call_70408___f0b1ea0fa6), (state, capture0,))
                value_35 = _roots.keep(value_32(value_31))
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_25, value_26, value_27, value_28, value_29, value_36)
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_23, value_24, value_38)
            with _roots.heap.statement_context:
                value_40 = local_t2p_l20157_f21ab2242f_0.get()
                _roots.operands[-1].append(value_40)
                value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = _Cell("analytics")
                _roots.operands[-1].append(value_43)
                value_44 = state.global_welcome_main_operations_track_23400____0daa460925.get()
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_45)
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_42, value_43, value_47)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations__initialization__27cf516e04 = False
def fn_welcome_main_operations__initialization__27cf516e04(state) -> None:
    "Generated function: fn_welcome_main_operations__initialization__27cf516e04"
    global _linked_fn_welcome_main_operations__initialization__27cf516e04, unit_83262983a516
    if not _linked_fn_welcome_main_operations__initialization__27cf516e04:
        from pcc_electron.runtime.units.runtime_source import browser_replay_beb69462c3 as unit_83262983a516
        _linked_fn_welcome_main_operations__initialization__27cf516e04 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("takeNotice")
                _roots.operands[-1].append(value_1)
                value_2 = unit_83262983a516.fn_t2p_rt_browser_replay_ts_jsBrowserReplay_7934883542(state, value_1)
            with _roots.heap.statement_context:
                value_3 = _Cell("analyticsEnabled")
                _roots.operands[-1].append(value_3)
                value_4 = unit_83262983a516.fn_t2p_rt_browser_replay_ts_jsBrowserReplay_7934883542(state, value_3)
            with _roots.heap.statement_context:
                value_5 = _Cell("analytics")
                _roots.operands[-1].append(value_5)
                value_6 = unit_83262983a516.fn_t2p_rt_browser_replay_ts_jsBrowserReplay_7934883542(state, value_5)
            with _roots.heap.statement_context:
                value_7 = _Cell("saveApiKey")
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("dsh-welcome:save-api-key")
                _roots.operands[-1].append(value_8)
                value_9 = unit_83262983a516.fn_t2p_rt_browser_replay_ts_jsBrowserReplay_1204ff97e4(state, value_7, value_8)
            with _roots.heap.statement_context:
                value_10 = _Cell("skip")
                _roots.operands[-1].append(value_10)
                value_11 = _Cell("dsh-welcome:skip")
                _roots.operands[-1].append(value_11)
                value_12 = unit_83262983a516.fn_t2p_rt_browser_replay_ts_jsBrowserReplay_1204ff97e4(state, value_10, value_11)
            with _roots.heap.statement_context:
                def value_13():
                    def invoke(argument0):
                        return fn_welcome_main_operations_installOriginalC_57dd62002f(state, _Cell(argument0))
                    def clone():
                        return value_13()
                    return _Function(fn_welcome_main_operations_installOriginalC_57dd62002f, invoke, clone, state._function_code(fn_welcome_main_operations_installOriginalC_57dd62002f), (state, ))
                value_14 = _roots.keep(value_13())
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_83262983a516.fn_t2p_rt_browser_replay_ts_jsBrowserReplay_8a3ee23c8c(state, value_15)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_pendingWelcomeNo_99b87d2375 = False
def fn_welcome_main_operations_pendingWelcomeNo_99b87d2375(state):
    "Generated function: fn_welcome_main_operations_pendingWelcomeNo_99b87d2375"
    global _linked_fn_welcome_main_operations_pendingWelcomeNo_99b87d2375, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_welcome_main_operations_pendingWelcomeNo_99b87d2375:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_welcome_main_operations_pendingWelcomeNo_99b87d2375 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_1 = _Cell("pendingWelcomeNotice")
                        _roots.operands[-1].append(value_1)
                        value_2 = _Cell(True)
                        _roots.operands[-1].append(value_2)
                        value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                        _roots.operands[-1].append(value_3)
                        local_t2p_l46328_f969d85851_3 = _roots.bind(_Cell(value_3))
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l46328_f969d85851_3.get()
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_6, value_8)
                    value_10 = local_t2p_l46328_f969d85851_3.get()
                    _roots.operands[-1].append(value_10)
                    value_11 = _roots.keep(value_10)
                _roots.operands[0].append(value_11)
                return value_11
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_analyticsEnabled_ff882f5fe4 = False
def fn_welcome_main_operations_analyticsEnabled_ff882f5fe4(state):
    "Generated function: fn_welcome_main_operations_analyticsEnabled_ff882f5fe4"
    global _linked_fn_welcome_main_operations_analyticsEnabled_ff882f5fe4, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_welcome_main_operations_analyticsEnabled_ff882f5fe4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_welcome_main_operations_analyticsEnabled_ff882f5fe4 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_1 = _Cell("analyticsEnabled")
                        _roots.operands[-1].append(value_1)
                        value_2 = _Cell(True)
                        _roots.operands[-1].append(value_2)
                        value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                        _roots.operands[-1].append(value_3)
                        local_t2p_l46329_4e23310165_3 = _roots.bind(_Cell(value_3))
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l46329_4e23310165_3.get()
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = False
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_7,))
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_6, value_9)
                    value_11 = local_t2p_l46329_4e23310165_3.get()
                    _roots.operands[-1].append(value_11)
                    value_12 = _roots.keep(value_11)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_welcomeBackend_2_57063d766a = False
def fn_welcome_main_operations_welcomeBackend_2_57063d766a(state):
    "Generated function: fn_welcome_main_operations_welcomeBackend_2_57063d766a"
    global _linked_fn_welcome_main_operations_welcomeBackend_2_57063d766a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_welcome_main_operations_welcomeBackend_2_57063d766a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_welcome_main_operations_welcomeBackend_2_57063d766a = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_1 = _Cell("welcomeBackend")
                        _roots.operands[-1].append(value_1)
                        value_2 = _Cell(True)
                        _roots.operands[-1].append(value_2)
                        value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                        _roots.operands[-1].append(value_3)
                        local_t2p_l46330_378002c4e8_3 = _roots.bind(_Cell(value_3))
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l46330_378002c4e8_3.get()
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_6, value_8)
                    value_10 = local_t2p_l46330_378002c4e8_3.get()
                    _roots.operands[-1].append(value_10)
                    value_11 = _roots.keep(value_10)
                _roots.operands[0].append(value_11)
                return value_11
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_main_operations_track_23400___in_492e80c8ae = False
def fn_welcome_main_operations_track_23400___in_492e80c8ae(state):
    "Generated function: fn_welcome_main_operations_track_23400___in_492e80c8ae"
    global _linked_fn_welcome_main_operations_track_23400___in_492e80c8ae, unit_4d89f1d7a209, unit_fa6768f26563
    if not _linked_fn_welcome_main_operations_track_23400___in_492e80c8ae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_welcome_main_operations_track_23400___in_492e80c8ae = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_1 = _Cell("track")
                        _roots.operands[-1].append(value_1)
                        value_2 = _Cell(False)
                        _roots.operands[-1].append(value_2)
                        value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                        _roots.operands[-1].append(value_3)
                        local_t2p_l46331_5a6d263898_3 = _roots.bind(_Cell(value_3))
                    with _roots.heap.statement_context:
                        value_5 = local_t2p_l46331_5a6d263898_3.get()
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell("")
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(2.0)
                        _roots.operands[-1].append(value_8)
                        value_9 = state.global_welcome_main_operations_welcomeBackend_2_b02b9ec457.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = state.global_welcome_main_operations_analyticsEnabled_5c37c2e555.get()
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        def value_13(capture0, capture1):
                            def invoke(argument2, argument3):
                                return fn_welcome_main_operations_t2p_async_arrow__f61eb6fdae(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_14 = capture0.get()
                                value_15 = _Cell(value_14)
                                value_16 = capture1.get()
                                value_17 = _Cell(value_16)
                                return value_13(value_15, value_17)
                            return _Function(fn_welcome_main_operations_t2p_async_arrow__f61eb6fdae, invoke, clone, state._function_code(fn_welcome_main_operations_t2p_async_arrow__f61eb6fdae), (state, capture0, capture1,))
                        value_18 = _roots.keep(value_13(value_10, value_12))
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsAsyncFunction_61617____77aeb67e16(state, value_7, value_8, value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_6, value_21)
                    value_23 = local_t2p_l46331_5a6d263898_3.get()
                    _roots.operands[-1].append(value_23)
                    value_24 = _roots.keep(value_23)
                _roots.operands[0].append(value_24)
                return value_24
            return None
        except _Return as returned:
            return returned.value

def fn_welcome_main_operations__initialization__539b4e5b18(state) -> None:
    "Generated function: fn_welcome_main_operations__initialization__539b4e5b18"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_welcome_main_operations__initialization__27cf516e04(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_welcome_main_operations_t2p_u77656c636f6_e1e643dc66(state):
    "Generated function: fn_welcome_main_operations_t2p_u77656c636f6_e1e643dc66"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_welcome_main_operations_pendingWelcomeNo_99b87d2375(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_welcome_main_operations_t2p_u77656c636f6_b128ea1f4e(state):
    "Generated function: fn_welcome_main_operations_t2p_u77656c636f6_b128ea1f4e"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_welcome_main_operations_analyticsEnabled_ff882f5fe4(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_welcome_main_operations_t2p_u77656c636f6_2ecc55ef89(state):
    "Generated function: fn_welcome_main_operations_t2p_u77656c636f6_2ecc55ef89"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_welcome_main_operations_welcomeBackend_2_57063d766a(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_welcome_main_operations_t2p_u77656c636f6_92f690ece8(state):
    "Generated function: fn_welcome_main_operations_t2p_u77656c636f6_92f690ece8"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_welcome_main_operations_track_23400___in_492e80c8ae(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_welcome_main_operations_t2p_init_cell_77_4fa2e07dfc(state) -> None:
    "Generated function: fn_welcome_main_operations_t2p_init_cell_77_4fa2e07dfc"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_welcome_main_operations__initialization__539b4e5b18(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
