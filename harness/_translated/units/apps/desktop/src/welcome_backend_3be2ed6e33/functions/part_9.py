# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_welcome_backend_operations_t2p_async_324_75b9d8fbe9 = False
def fn_welcome_backend_operations_t2p_async_324_75b9d8fbe9(state, local_t2p_l20270_4937159edb_0, local_t2p_l20271_ef3325c7f3_1) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_324_75b9d8fbe9"
    global _linked_fn_welcome_backend_operations_t2p_async_324_75b9d8fbe9, unit_897e3c84135f, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_324_75b9d8fbe9:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_3 as unit_897e3c84135f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_324_75b9d8fbe9 = True
    with state._heap.frame(state, (local_t2p_l20270_4937159edb_0, local_t2p_l20271_ef3325c7f3_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l20271_ef3325c7f3_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l20271_ef3325c7f3_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l20270_4937159edb_0.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                def value_11(capture0):
                    def invoke(argument1):
                        return unit_897e3c84135f.fn_welcome_backend_operations_t2p_async_324_a4eafcc8ef(state, capture0, _Cell(argument1))
                    def clone():
                        value_12 = capture0.get()
                        value_13 = _Cell(value_12)
                        return value_11(value_13)
                    return _Function(unit_897e3c84135f.fn_welcome_backend_operations_t2p_async_324_a4eafcc8ef, invoke, clone, state._function_code(unit_897e3c84135f.fn_welcome_backend_operations_t2p_async_324_a4eafcc8ef), (state, capture0,))
                value_14 = _roots.keep(value_11(value_10))
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2(state, value_4, value_8, value_15)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_324_d60778ad73 = False
def fn_welcome_backend_operations_t2p_async_324_d60778ad73(state, local_t2p_l20335_0ddce3e3fc_0, local_t2p_l20336_cc8c121d1e_1) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_324_d60778ad73"
    global _linked_fn_welcome_backend_operations_t2p_async_324_d60778ad73, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_324_d60778ad73:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_324_d60778ad73 = True
    with state._heap.frame(state, (local_t2p_l20335_0ddce3e3fc_0, local_t2p_l20336_cc8c121d1e_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l20336_cc8c121d1e_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l20336_cc8c121d1e_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_9986____3ad9493402(state, value_4, value_8)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_324_b4a043f820 = False
def fn_welcome_backend_operations_t2p_async_324_b4a043f820(state, local_t2p_l20350_0c53566f95_0, local_t2p_l20351_787ce29b2f_1) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_324_b4a043f820"
    global _linked_fn_welcome_backend_operations_t2p_async_324_b4a043f820, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_324_b4a043f820:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_324_b4a043f820 = True
    with state._heap.frame(state, (local_t2p_l20350_0c53566f95_0, local_t2p_l20351_787ce29b2f_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l20351_787ce29b2f_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l20351_787ce29b2f_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_4, value_8)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_218_27434aef8f = False
def fn_welcome_backend_operations_t2p_async_218_27434aef8f(state, local_t2p_l20431_2a0eb9bf8d_0, local_t2p_l20432_bcf25ea2ec_1, local_t2p_l20433_0cd44449f4_2, local_t2p_l20434_170c6daea2_3) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_218_27434aef8f"
    global _linked_fn_welcome_backend_operations_t2p_async_218_27434aef8f, unit_232313f05355, unit_a28d0c353178, unit_b4c16337623f, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_welcome_backend_operations_t2p_async_218_27434aef8f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_7 as unit_b4c16337623f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_welcome_backend_operations_t2p_async_218_27434aef8f = True
    with state._heap.frame(state, (local_t2p_l20431_2a0eb9bf8d_0, local_t2p_l20432_bcf25ea2ec_1, local_t2p_l20433_0cd44449f4_2, local_t2p_l20434_170c6daea2_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20434_170c6daea2_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_7 = local_t2p_l20434_170c6daea2_3.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell("response_2432")
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_8, value_9)
                        _roots.operands[-1].append(value_10)
                        local_t2p_l20435_67106b9168_10 = _roots.bind(_Cell(value_10))
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l20435_67106b9168_10.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = "json"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_15,))
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_14, value_17)
                        _roots.operands[-1].append(value_18)
                        local_t2p_l20436_db08607be6_18 = _roots.bind(_Cell(value_18))
                    with _roots.heap.statement_context:
                        value_20 = local_t2p_l20435_67106b9168_10.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = local_t2p_l20436_db08607be6_18.get()
                        _roots.operands[-1].append(value_23)
                        value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_22, value_25)
                        _roots.operands[-1].append(value_26)
                        local_t2p_l20437_e0c019c89c_26 = _roots.bind(_Cell(value_26))
                    value_28 = local_t2p_l20437_e0c019c89c_26.get()
                    _roots.operands[-1].append(value_28)
                    value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                    _roots.operands[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _roots.operands[-1].append(value_30)
                    value_31 = local_t2p_l20435_67106b9168_10.get()
                    _roots.operands[-1].append(value_31)
                    value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                    _roots.operands[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _roots.operands[-1].append(value_33)
                    value_34 = local_t2p_l20436_db08607be6_18.get()
                    _roots.operands[-1].append(value_34)
                    value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                    _roots.operands[-1].append(value_35)
                    value_36 = _Cell(value_35)
                    _roots.operands[-1].append(value_36)
                    with _roots.heap.scope_context:
                        try:
                            value_37 = _Vector([], 0)
                            local_t2p_l20438_a1cf5f0a2c_37 = _roots.bind(_Cell(value_37))
                        finally:
                            _roots.heap.poll()
                        value_39 = _roots.keep(local_t2p_l20438_a1cf5f0a2c_37)
                        value_40 = _roots.keep(value_39)
                    value_41 = _Cell(value_40)
                    _roots.operands[-1].append(value_41)
                    value_42 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_30, value_33, value_36, value_41)
                    _roots.operands[-1].append(value_42)
                    value_43 = _roots.keep(value_42)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_6, value_44)
            with _roots.heap.statement_context:
                value_46 = local_t2p_l20434_170c6daea2_3.get()
                _roots.operands[-1].append(value_46)
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = local_t2p_l20431_2a0eb9bf8d_0.get()
                _roots.operands[-1].append(value_48)
                value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                value_51 = local_t2p_l20432_bcf25ea2ec_1.get()
                _roots.operands[-1].append(value_51)
                value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                _roots.operands[-1].append(value_52)
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = local_t2p_l20433_0cd44449f4_2.get()
                _roots.operands[-1].append(value_54)
                value_55 = _Cell(value_54)
                _roots.operands[-1].append(value_55)
                def value_56(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_b4c16337623f.fn_welcome_backend_operations_t2p_async_218_e11942eb58(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_57 = capture0.get()
                        value_58 = _storage._copy_37f69ecb266d05(value_57, True)
                        value_59 = _Cell(value_58)
                        value_60 = capture1.get()
                        value_61 = _storage._copy_37f69ecb266d05(value_60, True)
                        value_62 = _Cell(value_61)
                        value_63 = capture2.get()
                        value_64 = _Cell(value_63)
                        return value_56(value_59, value_62, value_64)
                    return _Function(unit_b4c16337623f.fn_welcome_backend_operations_t2p_async_218_e11942eb58, invoke, clone, state._function_code(unit_b4c16337623f.fn_welcome_backend_operations_t2p_async_218_e11942eb58), (state, capture0, capture1, capture2,))
                value_65 = _roots.keep(value_56(value_50, value_53, value_55))
                value_66 = _Cell(value_65)
                _roots.operands[-1].append(value_66)
                value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_47, value_66)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_218_b1e2415d0a = False
def fn_welcome_backend_operations_t2p_async_218_b1e2415d0a(state, local_t2p_l20457_f32d947322_0, local_t2p_l20458_8627791a5e_1, local_t2p_l20459_9671665153_2, local_t2p_l20460_f2049de901_3) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_218_b1e2415d0a"
    global _linked_fn_welcome_backend_operations_t2p_async_218_b1e2415d0a, unit_978244ecfe9e, unit_a28d0c353178, unit_b4c16337623f
    if not _linked_fn_welcome_backend_operations_t2p_async_218_b1e2415d0a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_7 as unit_b4c16337623f
        _linked_fn_welcome_backend_operations_t2p_async_218_b1e2415d0a = True
    with state._heap.frame(state, (local_t2p_l20457_f32d947322_0, local_t2p_l20458_8627791a5e_1, local_t2p_l20459_9671665153_2, local_t2p_l20460_f2049de901_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20460_f2049de901_3.get()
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
                        value_10 = local_t2p_l20460_f2049de901_3.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = local_t2p_l20457_f32d947322_0.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = local_t2p_l20458_8627791a5e_1.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l20459_9671665153_2.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        def value_20(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_b4c16337623f.fn_welcome_backend_operations_t2p_async_218_e17f5644a3(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_21 = capture0.get()
                                value_22 = _storage._copy_37f69ecb266d05(value_21, True)
                                value_23 = _Cell(value_22)
                                value_24 = capture1.get()
                                value_25 = _storage._copy_37f69ecb266d05(value_24, True)
                                value_26 = _Cell(value_25)
                                value_27 = capture2.get()
                                value_28 = _Cell(value_27)
                                return value_20(value_23, value_26, value_28)
                            return _Function(unit_b4c16337623f.fn_welcome_backend_operations_t2p_async_218_e17f5644a3, invoke, clone, state._function_code(unit_b4c16337623f.fn_welcome_backend_operations_t2p_async_218_e17f5644a3), (state, capture0, capture1, capture2,))
                        value_29 = _roots.keep(value_20(value_14, value_17, value_19))
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_30)
                else:
                    with _roots.heap.statement_context:
                        value_32 = local_t2p_l20460_f2049de901_3.get()
                        _roots.operands[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _roots.operands[-1].append(value_33)
                        value_34 = local_t2p_l20457_f32d947322_0.get()
                        _roots.operands[-1].append(value_34)
                        value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                        _roots.operands[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _roots.operands[-1].append(value_36)
                        value_37 = local_t2p_l20458_8627791a5e_1.get()
                        _roots.operands[-1].append(value_37)
                        value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                        _roots.operands[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _roots.operands[-1].append(value_39)
                        value_40 = local_t2p_l20459_9671665153_2.get()
                        _roots.operands[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _roots.operands[-1].append(value_41)
                        def value_42(capture0, capture1, capture2):
                            def invoke(argument3):
                                return fn_welcome_backend_operations_t2p_async_218_0cdc74c1ee(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_43 = capture0.get()
                                value_44 = _storage._copy_37f69ecb266d05(value_43, True)
                                value_45 = _Cell(value_44)
                                value_46 = capture1.get()
                                value_47 = _storage._copy_37f69ecb266d05(value_46, True)
                                value_48 = _Cell(value_47)
                                value_49 = capture2.get()
                                value_50 = _Cell(value_49)
                                return value_42(value_45, value_48, value_50)
                            return _Function(fn_welcome_backend_operations_t2p_async_218_0cdc74c1ee, invoke, clone, state._function_code(fn_welcome_backend_operations_t2p_async_218_0cdc74c1ee), (state, capture0, capture1, capture2,))
                        value_51 = _roots.keep(value_42(value_36, value_39, value_41))
                        value_52 = _Cell(value_51)
                        _roots.operands[-1].append(value_52)
                        value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_33, value_52)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_218_0cdc74c1ee = False
def fn_welcome_backend_operations_t2p_async_218_0cdc74c1ee(state, local_t2p_l20461_d359c57eb9_0, local_t2p_l20462_0f32748b69_1, local_t2p_l20463_4d5064642d_2, local_t2p_l20464_48a021b448_3) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_218_0cdc74c1ee"
    global _linked_fn_welcome_backend_operations_t2p_async_218_0cdc74c1ee, unit_8bbb157562b1, unit_a28d0c353178, unit_d25cff9187c9
    if not _linked_fn_welcome_backend_operations_t2p_async_218_0cdc74c1ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_e as unit_d25cff9187c9
        _linked_fn_welcome_backend_operations_t2p_async_218_0cdc74c1ee = True
    with state._heap.frame(state, (local_t2p_l20461_d359c57eb9_0, local_t2p_l20462_0f32748b69_1, local_t2p_l20463_4d5064642d_2, local_t2p_l20464_48a021b448_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20464_48a021b448_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20464_48a021b448_3.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("envelope_2843")
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("result")
                _roots.operands[-1].append(value_12)
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_11, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell("value")
                _roots.operands[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_6, value_17)
            with _roots.heap.statement_context:
                value_19 = local_t2p_l20464_48a021b448_3.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l20461_d359c57eb9_0.get()
                _roots.operands[-1].append(value_21)
                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l20462_0f32748b69_1.get()
                _roots.operands[-1].append(value_24)
                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l20463_4d5064642d_2.get()
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                def value_29(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_d25cff9187c9.fn_welcome_backend_operations_t2p_async_218_a1afe0081b(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_30 = capture0.get()
                        value_31 = _storage._copy_37f69ecb266d05(value_30, True)
                        value_32 = _Cell(value_31)
                        value_33 = capture1.get()
                        value_34 = _storage._copy_37f69ecb266d05(value_33, True)
                        value_35 = _Cell(value_34)
                        value_36 = capture2.get()
                        value_37 = _Cell(value_36)
                        return value_29(value_32, value_35, value_37)
                    return _Function(unit_d25cff9187c9.fn_welcome_backend_operations_t2p_async_218_a1afe0081b, invoke, clone, state._function_code(unit_d25cff9187c9.fn_welcome_backend_operations_t2p_async_218_a1afe0081b), (state, capture0, capture1, capture2,))
                value_38 = _roots.keep(value_29(value_23, value_26, value_28))
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_20, value_39)
            return None
        except _Return as returned:
            return returned.value
