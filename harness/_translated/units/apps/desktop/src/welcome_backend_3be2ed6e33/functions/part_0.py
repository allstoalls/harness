# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_welcome_backend_operations_t2p_async_734_c2a2e06002 = False
def fn_welcome_backend_operations_t2p_async_734_c2a2e06002(state, local_t2p_l20248_e0e928fbae_0, local_t2p_l20249_39facdbfe3_1, local_t2p_l20250_1c5e3e8b9b_2) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_734_c2a2e06002"
    global _linked_fn_welcome_backend_operations_t2p_async_734_c2a2e06002, unit_45f7db106220, unit_51fda80c043a, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_welcome_backend_operations_t2p_async_734_c2a2e06002:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_8 as unit_45f7db106220
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_welcome_backend_operations_t2p_async_734_c2a2e06002 = True
    with state._heap.frame(state, (local_t2p_l20248_e0e928fbae_0, local_t2p_l20249_39facdbfe3_1, local_t2p_l20250_1c5e3e8b9b_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20250_1c5e3e8b9b_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                        _roots.operands[-1].append(value_6)
                        local_t2p_l20251_7b45a9ba44_6 = _roots.bind(_Cell(value_6))
                    with _roots.heap.statement_context:
                        value_8 = local_t2p_l20251_7b45a9ba44_6.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell("ok")
                        _roots.operands[-1].append(value_11)
                        value_12 = False
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_12,))
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_10, value_11, value_14)
                    value_16 = local_t2p_l20251_7b45a9ba44_6.get()
                    _roots.operands[-1].append(value_16)
                    value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                    _roots.operands[-1].append(value_17)
                    value_18 = _roots.keep(value_17)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_19)
            with _roots.heap.statement_context:
                value_21 = local_t2p_l20250_1c5e3e8b9b_2.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l20248_e0e928fbae_0.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l20249_39facdbfe3_1.get()
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                def value_27(capture0, capture1):
                    def invoke(argument2):
                        return unit_45f7db106220.fn_welcome_backend_operations_t2p_async_734_6159b4b483(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_28 = capture0.get()
                        value_29 = _Cell(value_28)
                        value_30 = capture1.get()
                        value_31 = _Cell(value_30)
                        return value_27(value_29, value_31)
                    return _Function(unit_45f7db106220.fn_welcome_backend_operations_t2p_async_734_6159b4b483, invoke, clone, state._function_code(unit_45f7db106220.fn_welcome_backend_operations_t2p_async_734_6159b4b483), (state, capture0, capture1,))
                value_32 = _roots.keep(value_27(value_24, value_26))
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_22, value_33)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_218_11b101f59b = False
def fn_welcome_backend_operations_t2p_async_218_11b101f59b(state, local_t2p_l20374_d63b949c47_0, local_t2p_l20375_0a65b75168_1, local_t2p_l20376_99367acf92_2, local_t2p_l20377_d865207be8_3) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_218_11b101f59b"
    global _linked_fn_welcome_backend_operations_t2p_async_218_11b101f59b, unit_a28d0c353178, unit_b25f96b6f6fa
    if not _linked_fn_welcome_backend_operations_t2p_async_218_11b101f59b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_2 as unit_b25f96b6f6fa
        _linked_fn_welcome_backend_operations_t2p_async_218_11b101f59b = True
    with state._heap.frame(state, (local_t2p_l20374_d63b949c47_0, local_t2p_l20375_0a65b75168_1, local_t2p_l20376_99367acf92_2, local_t2p_l20377_d865207be8_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20377_d865207be8_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("signal_2282")
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l20377_d865207be8_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_6, value_7, value_11)
            with _roots.heap.statement_context:
                value_13 = local_t2p_l20377_d865207be8_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l20374_d63b949c47_0.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l20375_0a65b75168_1.get()
                _roots.operands[-1].append(value_18)
                value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l20376_99367acf92_2.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                def value_23(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_b25f96b6f6fa.fn_welcome_backend_operations_t2p_async_218_abdeed1be6(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_24 = capture0.get()
                        value_25 = _storage._copy_37f69ecb266d05(value_24, True)
                        value_26 = _Cell(value_25)
                        value_27 = capture1.get()
                        value_28 = _storage._copy_37f69ecb266d05(value_27, True)
                        value_29 = _Cell(value_28)
                        value_30 = capture2.get()
                        value_31 = _Cell(value_30)
                        return value_23(value_26, value_29, value_31)
                    return _Function(unit_b25f96b6f6fa.fn_welcome_backend_operations_t2p_async_218_abdeed1be6, invoke, clone, state._function_code(unit_b25f96b6f6fa.fn_welcome_backend_operations_t2p_async_218_abdeed1be6), (state, capture0, capture1, capture2,))
                value_32 = _roots.keep(value_23(value_17, value_20, value_22))
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_14, value_33)
            return None
        except _Return as returned:
            return returned.value
