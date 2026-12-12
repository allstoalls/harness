# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_welcome_backend_operations_t2p_async_arr_744e274501 = False
def fn_welcome_backend_operations_t2p_async_arr_744e274501(state, local_t2p_l20258_9a643b11d7_0, local_t2p_l20259_c0957a4876_1, local_t2p_l20260_e0155f6208_2):
    "Generated function: fn_welcome_backend_operations_t2p_async_arr_744e274501"
    global _linked_fn_welcome_backend_operations_t2p_async_arr_744e274501, unit_0dbb823a3b2b, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_arr_744e274501:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_4 as unit_0dbb823a3b2b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_arr_744e274501 = True
    with state._heap.frame(state, (local_t2p_l20258_9a643b11d7_0, local_t2p_l20259_c0957a4876_1, local_t2p_l20260_e0155f6208_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20259_c0957a4876_1.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20260_e0155f6208_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_3067___a93cfee9ba(state, value_6, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l20261_ced3937377_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_13 = local_t2p_l20261_ced3937377_9.get()
                            _roots.operands[-1].append(value_13)
                            value_14 = _Cell(value_13)
                            _roots.operands[-1].append(value_14)
                            value_15 = local_t2p_l20258_9a643b11d7_0.get()
                            _roots.operands[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _roots.operands[-1].append(value_16)
                            def value_17(capture0):
                                def invoke(argument1):
                                    return unit_0dbb823a3b2b.fn_welcome_backend_operations_t2p_async_324_16592f74f6(state, capture0, _Cell(argument1))
                                def clone():
                                    value_18 = capture0.get()
                                    value_19 = _Cell(value_18)
                                    return value_17(value_19)
                                return _Function(unit_0dbb823a3b2b.fn_welcome_backend_operations_t2p_async_324_16592f74f6, invoke, clone, state._function_code(unit_0dbb823a3b2b.fn_welcome_backend_operations_t2p_async_324_16592f74f6), (state, capture0,))
                            value_20 = _roots.keep(value_17(value_16))
                            value_21 = _Cell(value_20)
                            _roots.operands[-1].append(value_21)
                            value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_13793____9b9ea7ff9f(state, value_14, value_21)
                            _roots.operands[-1].append(value_22)
                            raise _Return(value_22)
                    except _Thrown as value_12:
                        if value_12.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l20262_4b00f9ceb3_22 = _roots.bind(_Cell(value_12.value))
                                with _roots.heap.statement_context:
                                    value_24 = local_t2p_l20261_ced3937377_9.get()
                                    _roots.operands[-1].append(value_24)
                                    value_25 = _Cell(value_24)
                                    _roots.operands[-1].append(value_25)
                                    value_26 = local_t2p_l20262_4b00f9ceb3_22.get()
                                    _roots.operands[-1].append(value_26)
                                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                                    _roots.operands[-1].append(value_27)
                                    value_28 = _Cell(value_27)
                                    _roots.operands[-1].append(value_28)
                                    value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_25, value_28)
                                with _roots.heap.statement_context:
                                    value_30 = local_t2p_l20261_ced3937377_9.get()
                                    _roots.operands[-1].append(value_30)
                                    value_31 = _Cell(value_30)
                                    _roots.operands[-1].append(value_31)
                                    value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_7839____f38b064867(state, value_31)
                                    _roots.operands[-1].append(value_32)
                                    raise _Return(value_32)
                        else:
                            raise
                except BaseException as value_12:
                    value_11 = value_12
                if not isinstance(value_11, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_11):
                            pass
                    except BaseException as value_12:
                        value_11 = value_12
                if value_11 is not None:
                    raise value_11
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_324_0f05d1d7e6 = False
def fn_welcome_backend_operations_t2p_async_324_0f05d1d7e6(state, local_t2p_l20308_333d02946a_0, local_t2p_l20309_a18f34fe96_1) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_324_0f05d1d7e6"
    global _linked_fn_welcome_backend_operations_t2p_async_324_0f05d1d7e6, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_324_0f05d1d7e6:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_324_0f05d1d7e6 = True
    with state._heap.frame(state, (local_t2p_l20308_333d02946a_0, local_t2p_l20309_a18f34fe96_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l20309_a18f34fe96_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l20309_a18f34fe96_1.get()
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

_linked_fn_welcome_backend_operations_t2p_async_218_e11942eb58 = False
def fn_welcome_backend_operations_t2p_async_218_e11942eb58(state, local_t2p_l20439_c9bb81ee22_0, local_t2p_l20440_49b029c3e0_1, local_t2p_l20441_9c0a09aa39_2, local_t2p_l20442_edfcd9fd51_3) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_218_e11942eb58"
    global _linked_fn_welcome_backend_operations_t2p_async_218_e11942eb58, unit_45f7db106220, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_218_e11942eb58:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_8 as unit_45f7db106220
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_218_e11942eb58 = True
    with state._heap.frame(state, (local_t2p_l20439_c9bb81ee22_0, local_t2p_l20440_49b029c3e0_1, local_t2p_l20441_9c0a09aa39_2, local_t2p_l20442_edfcd9fd51_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20442_edfcd9fd51_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20442_edfcd9fd51_3.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l20439_c9bb81ee22_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20440_49b029c3e0_1.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l20441_9c0a09aa39_2.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                def value_19(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_45f7db106220.fn_welcome_backend_operations_t2p_async_218_0a22b25195(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _storage._copy_37f69ecb266d05(value_20, True)
                        value_22 = _Cell(value_21)
                        value_23 = capture1.get()
                        value_24 = _storage._copy_37f69ecb266d05(value_23, True)
                        value_25 = _Cell(value_24)
                        value_26 = capture2.get()
                        value_27 = _Cell(value_26)
                        return value_19(value_22, value_25, value_27)
                    return _Function(unit_45f7db106220.fn_welcome_backend_operations_t2p_async_218_0a22b25195, invoke, clone, state._function_code(unit_45f7db106220.fn_welcome_backend_operations_t2p_async_218_0a22b25195), (state, capture0, capture1, capture2,))
                value_28 = _roots.keep(value_19(value_13, value_16, value_18))
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2(state, value_6, value_10, value_29)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_218_e17f5644a3 = False
def fn_welcome_backend_operations_t2p_async_218_e17f5644a3(state, local_t2p_l20469_adae4331c1_0, local_t2p_l20470_4c09025a24_1, local_t2p_l20471_40487b0226_2, local_t2p_l20472_f20dad28cc_3) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_218_e17f5644a3"
    global _linked_fn_welcome_backend_operations_t2p_async_218_e17f5644a3, unit_897e3c84135f, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_218_e17f5644a3:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_3 as unit_897e3c84135f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_218_e17f5644a3 = True
    with state._heap.frame(state, (local_t2p_l20469_adae4331c1_0, local_t2p_l20470_4c09025a24_1, local_t2p_l20471_40487b0226_2, local_t2p_l20472_f20dad28cc_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20472_f20dad28cc_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20469_adae4331c1_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l20470_4c09025a24_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l20471_40487b0226_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_897e3c84135f.fn_welcome_backend_operations_t2p_async_218_77a015ce5d(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _storage._copy_37f69ecb266d05(value_16, True)
                        value_18 = _Cell(value_17)
                        value_19 = capture1.get()
                        value_20 = _storage._copy_37f69ecb266d05(value_19, True)
                        value_21 = _Cell(value_20)
                        value_22 = capture2.get()
                        value_23 = _Cell(value_22)
                        return value_15(value_18, value_21, value_23)
                    return _Function(unit_897e3c84135f.fn_welcome_backend_operations_t2p_async_218_77a015ce5d, invoke, clone, state._function_code(unit_897e3c84135f.fn_welcome_backend_operations_t2p_async_218_77a015ce5d), (state, capture0, capture1, capture2,))
                value_24 = _roots.keep(value_15(value_9, value_12, value_14))
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_6, value_25)
            return None
        except _Return as returned:
            return returned.value
