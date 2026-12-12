# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_welcome_backend_operations_t2p_async_734_64b82efa3e = False
def fn_welcome_backend_operations_t2p_async_734_64b82efa3e(state, local_t2p_l20241_0f03586245_0, local_t2p_l20242_eaca0f12ab_1, local_t2p_l20243_da726db280_2) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_734_64b82efa3e"
    global _linked_fn_welcome_backend_operations_t2p_async_734_64b82efa3e, unit_51fda80c043a, unit_a28d0c353178, unit_c5fed1039dd5, unit_cfbfb135a3f7, unit_d79bc5f7d0bd
    if not _linked_fn_welcome_backend_operations_t2p_async_734_64b82efa3e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_d as unit_cfbfb135a3f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_welcome_backend_operations_t2p_async_734_64b82efa3e = True
    with state._heap.frame(state, (local_t2p_l20241_0f03586245_0, local_t2p_l20242_eaca0f12ab_1, local_t2p_l20243_da726db280_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20243_da726db280_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                        _roots.operands[-1].append(value_6)
                        local_t2p_l20244_c606c71eba_6 = _roots.bind(_Cell(value_6))
                    with _roots.heap.statement_context:
                        value_8 = local_t2p_l20244_c606c71eba_6.get()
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
                    value_16 = local_t2p_l20244_c606c71eba_6.get()
                    _roots.operands[-1].append(value_16)
                    value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                    _roots.operands[-1].append(value_17)
                    value_18 = _roots.keep(value_17)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_19)
            with _roots.heap.statement_context:
                value_21 = local_t2p_l20243_da726db280_2.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l20241_0f03586245_0.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l20242_eaca0f12ab_1.get()
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                def value_27(capture0, capture1):
                    def invoke(argument2):
                        return unit_cfbfb135a3f7.fn_welcome_backend_operations_t2p_async_734_3f899ade80(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_28 = capture0.get()
                        value_29 = _Cell(value_28)
                        value_30 = capture1.get()
                        value_31 = _Cell(value_30)
                        return value_27(value_29, value_31)
                    return _Function(unit_cfbfb135a3f7.fn_welcome_backend_operations_t2p_async_734_3f899ade80, invoke, clone, state._function_code(unit_cfbfb135a3f7.fn_welcome_backend_operations_t2p_async_734_3f899ade80), (state, capture0, capture1,))
                value_32 = _roots.keep(value_27(value_24, value_26))
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_22, value_33)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_324_527794a8d4 = False
def fn_welcome_backend_operations_t2p_async_324_527794a8d4(state, local_t2p_l20290_308e11857c_0, local_t2p_l20291_9befaee36c_1) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_324_527794a8d4"
    global _linked_fn_welcome_backend_operations_t2p_async_324_527794a8d4, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_324_527794a8d4:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_324_527794a8d4 = True
    with state._heap.frame(state, (local_t2p_l20290_308e11857c_0, local_t2p_l20291_9befaee36c_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l20291_9befaee36c_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("official_3486")
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20291_9befaee36c_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_4, value_5, value_9)
            with _roots.heap.statement_context:
                value_11 = local_t2p_l20291_9befaee36c_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l20290_308e11857c_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return fn_welcome_backend_operations_t2p_async_324_3f5c00a761(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(fn_welcome_backend_operations_t2p_async_324_3f5c00a761, invoke, clone, state._function_code(fn_welcome_backend_operations_t2p_async_324_3f5c00a761), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_12, value_19)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_324_3f5c00a761 = False
def fn_welcome_backend_operations_t2p_async_324_3f5c00a761(state, local_t2p_l20292_11395ac5f4_0, local_t2p_l20293_a57704473f_1) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_324_3f5c00a761"
    global _linked_fn_welcome_backend_operations_t2p_async_324_3f5c00a761, unit_745a56857573, unit_7b3fe7ddb961, unit_a28d0c353178, unit_be1e21d1ef0d, unit_d79bc5f7d0bd
    if not _linked_fn_welcome_backend_operations_t2p_async_324_3f5c00a761:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_b as unit_745a56857573
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_welcome_backend_operations_t2p_async_324_3f5c00a761 = True
    with state._heap.frame(state, (local_t2p_l20292_11395ac5f4_0, local_t2p_l20293_a57704473f_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l20293_a57704473f_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l20293_a57704473f_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("official_3486")
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("undefined")
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(True)
                _roots.operands[-1].append(value_11)
                value_12 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_10, value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_9, value_13)
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_15,))
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_4, value_17)
            with _roots.heap.statement_context:
                value_19 = local_t2p_l20293_a57704473f_1.get()
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l20292_11395ac5f4_0.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                def value_23(capture0):
                    def invoke(argument1):
                        return unit_745a56857573.fn_welcome_backend_operations_t2p_async_324_9ef860043d(state, capture0, _Cell(argument1))
                    def clone():
                        value_24 = capture0.get()
                        value_25 = _Cell(value_24)
                        return value_23(value_25)
                    return _Function(unit_745a56857573.fn_welcome_backend_operations_t2p_async_324_9ef860043d, invoke, clone, state._function_code(unit_745a56857573.fn_welcome_backend_operations_t2p_async_324_9ef860043d), (state, capture0,))
                value_26 = _roots.keep(value_23(value_22))
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_20, value_27)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_call_3531_4223871808 = False
def fn_welcome_backend_operations_t2p_call_3531_4223871808(state, local_t2p_l20337_57bead525a_0, local_t2p_l20338_20f56f1323_1, local_t2p_l20339_9daab41464_2, local_t2p_l20340_6c57eb371b_3):
    "Generated function: fn_welcome_backend_operations_t2p_call_3531_4223871808"
    global _linked_fn_welcome_backend_operations_t2p_call_3531_4223871808, unit_45f7db106220, unit_978244ecfe9e
    if not _linked_fn_welcome_backend_operations_t2p_call_3531_4223871808:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_8 as unit_45f7db106220
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_welcome_backend_operations_t2p_call_3531_4223871808 = True
    with state._heap.frame(state, (local_t2p_l20337_57bead525a_0, local_t2p_l20338_20f56f1323_1, local_t2p_l20339_9daab41464_2, local_t2p_l20340_6c57eb371b_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20340_6c57eb371b_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20337_57bead525a_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l20338_20f56f1323_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l20340_6c57eb371b_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_45f7db106220.fn_welcome_backend_operations_t2p_fn_3531___33a1437e8c(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_218_cce8351706 = False
def fn_welcome_backend_operations_t2p_async_218_cce8351706(state, local_t2p_l20370_e1b7bf6eb9_0, local_t2p_l20371_5b1879cd62_1, local_t2p_l20372_8d368082a2_2, local_t2p_l20373_5286e98d84_3) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_218_cce8351706"
    global _linked_fn_welcome_backend_operations_t2p_async_218_cce8351706, unit_39b93a5866bf, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_218_cce8351706:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_0 as unit_39b93a5866bf
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_218_cce8351706 = True
    with state._heap.frame(state, (local_t2p_l20370_e1b7bf6eb9_0, local_t2p_l20371_5b1879cd62_1, local_t2p_l20372_8d368082a2_2, local_t2p_l20373_5286e98d84_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20373_5286e98d84_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20373_5286e98d84_3.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("@t2:async:2282:2302:parameterInput")
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_6, value_11)
            with _roots.heap.statement_context:
                value_13 = local_t2p_l20373_5286e98d84_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l20370_e1b7bf6eb9_0.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l20371_5b1879cd62_1.get()
                _roots.operands[-1].append(value_18)
                value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l20372_8d368082a2_2.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                def value_23(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_39b93a5866bf.fn_welcome_backend_operations_t2p_async_218_11b101f59b(state, capture0, capture1, capture2, _Cell(argument3))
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
                    return _Function(unit_39b93a5866bf.fn_welcome_backend_operations_t2p_async_218_11b101f59b, invoke, clone, state._function_code(unit_39b93a5866bf.fn_welcome_backend_operations_t2p_async_218_11b101f59b), (state, capture0, capture1, capture2,))
                value_32 = _roots.keep(value_23(value_17, value_20, value_22))
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_14, value_33)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_218_abdeed1be6 = False
def fn_welcome_backend_operations_t2p_async_218_abdeed1be6(state, local_t2p_l20378_652f4057a8_0, local_t2p_l20379_c98b7527f6_1, local_t2p_l20380_a38a850709_2, local_t2p_l20381_e7983e1931_3) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_218_abdeed1be6"
    global _linked_fn_welcome_backend_operations_t2p_async_218_abdeed1be6, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_218_abdeed1be6:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_218_abdeed1be6 = True
    with state._heap.frame(state, (local_t2p_l20378_652f4057a8_0, local_t2p_l20379_c98b7527f6_1, local_t2p_l20380_a38a850709_2, local_t2p_l20381_e7983e1931_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20381_e7983e1931_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("rpcId_2341")
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("rpcId")
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(False)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_6, value_7, value_8, value_9)
            with _roots.heap.statement_context:
                value_11 = local_t2p_l20381_e7983e1931_3.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell("method_2372")
                _roots.operands[-1].append(value_13)
                value_14 = _Cell("method")
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(False)
                _roots.operands[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_12, value_13, value_14, value_15)
            with _roots.heap.statement_context:
                value_17 = local_t2p_l20381_e7983e1931_3.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell("response_2432")
                _roots.operands[-1].append(value_19)
                value_20 = _Cell("response")
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(False)
                _roots.operands[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_18, value_19, value_20, value_21)
            with _roots.heap.statement_context:
                value_23 = local_t2p_l20381_e7983e1931_3.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell("envelope_2843")
                _roots.operands[-1].append(value_25)
                value_26 = _Cell("envelope")
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(False)
                _roots.operands[-1].append(value_27)
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_24, value_25, value_26, value_27)
            with _roots.heap.statement_context:
                value_29 = local_t2p_l20381_e7983e1931_3.get()
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = local_t2p_l20378_652f4057a8_0.get()
                _roots.operands[-1].append(value_31)
                value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = local_t2p_l20379_c98b7527f6_1.get()
                _roots.operands[-1].append(value_34)
                value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(value_35)
                _roots.operands[-1].append(value_36)
                value_37 = local_t2p_l20380_a38a850709_2.get()
                _roots.operands[-1].append(value_37)
                value_38 = _Cell(value_37)
                _roots.operands[-1].append(value_38)
                def value_39(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_welcome_backend_operations_t2p_async_218_eac8298319(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_40 = capture0.get()
                        value_41 = _storage._copy_37f69ecb266d05(value_40, True)
                        value_42 = _Cell(value_41)
                        value_43 = capture1.get()
                        value_44 = _storage._copy_37f69ecb266d05(value_43, True)
                        value_45 = _Cell(value_44)
                        value_46 = capture2.get()
                        value_47 = _Cell(value_46)
                        return value_39(value_42, value_45, value_47)
                    return _Function(fn_welcome_backend_operations_t2p_async_218_eac8298319, invoke, clone, state._function_code(fn_welcome_backend_operations_t2p_async_218_eac8298319), (state, capture0, capture1, capture2,))
                value_48 = _roots.keep(value_39(value_33, value_36, value_38))
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_30, value_49)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_218_eac8298319 = False
def fn_welcome_backend_operations_t2p_async_218_eac8298319(state, local_t2p_l20382_fd4335b76e_0, local_t2p_l20383_dbd7881dd0_1, local_t2p_l20384_df06d90abf_2, local_t2p_l20385_fc126f0f79_3) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_218_eac8298319"
    global _linked_fn_welcome_backend_operations_t2p_async_218_eac8298319, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_edcfcb5b6843
    if not _linked_fn_welcome_backend_operations_t2p_async_218_eac8298319:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_electron.runtime.units.runtime_source import electron_main_43675cca29 as unit_edcfcb5b6843
        _linked_fn_welcome_backend_operations_t2p_async_218_eac8298319 = True
    with state._heap.frame(state, (local_t2p_l20382_fd4335b76e_0, local_t2p_l20383_dbd7881dd0_1, local_t2p_l20384_df06d90abf_2, local_t2p_l20385_fc126f0f79_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20385_fc126f0f79_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("randomUUID")
                _roots.operands[-1].append(value_7)
                value_8 = unit_edcfcb5b6843.fn_t2p_rt_electron_main_ts_jsElectronMainBi_7365ae9a2d(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                with _roots.heap.scope_context:
                    try:
                        value_12 = _Vector([], 0)
                        local_t2p_l20386_c50c2753fc_12 = _roots.bind(_Cell(value_12))
                    finally:
                        _roots.heap.poll()
                    value_14 = _roots.keep(local_t2p_l20386_c50c2753fc_12)
                    value_15 = _roots.keep(value_14)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell("randomUUID")
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(True)
                _roots.operands[-1].append(value_18)
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_9, value_11, value_16, value_17, value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_6, value_20)
            with _roots.heap.statement_context:
                value_22 = local_t2p_l20385_fc126f0f79_3.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l20382_fd4335b76e_0.get()
                _roots.operands[-1].append(value_24)
                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l20383_dbd7881dd0_1.get()
                _roots.operands[-1].append(value_27)
                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l20384_df06d90abf_2.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                def value_32(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_welcome_backend_operations_t2p_async_218_f8bc0fb9ce(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_33 = capture0.get()
                        value_34 = _storage._copy_37f69ecb266d05(value_33, True)
                        value_35 = _Cell(value_34)
                        value_36 = capture1.get()
                        value_37 = _storage._copy_37f69ecb266d05(value_36, True)
                        value_38 = _Cell(value_37)
                        value_39 = capture2.get()
                        value_40 = _Cell(value_39)
                        return value_32(value_35, value_38, value_40)
                    return _Function(fn_welcome_backend_operations_t2p_async_218_f8bc0fb9ce, invoke, clone, state._function_code(fn_welcome_backend_operations_t2p_async_218_f8bc0fb9ce), (state, capture0, capture1, capture2,))
                value_41 = _roots.keep(value_32(value_26, value_29, value_31))
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_23, value_42)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_218_f8bc0fb9ce = False
def fn_welcome_backend_operations_t2p_async_218_f8bc0fb9ce(state, local_t2p_l20387_81a400200d_0, local_t2p_l20388_e6af4953eb_1, local_t2p_l20389_3e6d86f544_2, local_t2p_l20390_e064a5df24_3) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_218_f8bc0fb9ce"
    global _linked_fn_welcome_backend_operations_t2p_async_218_f8bc0fb9ce, unit_897e3c84135f, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_218_f8bc0fb9ce:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_3 as unit_897e3c84135f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_218_f8bc0fb9ce = True
    with state._heap.frame(state, (local_t2p_l20387_81a400200d_0, local_t2p_l20388_e6af4953eb_1, local_t2p_l20389_3e6d86f544_2, local_t2p_l20390_e064a5df24_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20390_e064a5df24_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("rpcId_2341")
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l20390_e064a5df24_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_6, value_7, value_11)
            with _roots.heap.statement_context:
                value_13 = local_t2p_l20390_e064a5df24_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l20387_81a400200d_0.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l20388_e6af4953eb_1.get()
                _roots.operands[-1].append(value_18)
                value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l20389_3e6d86f544_2.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                def value_23(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_897e3c84135f.fn_welcome_backend_operations_t2p_async_218_59e9577425(state, capture0, capture1, capture2, _Cell(argument3))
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
                    return _Function(unit_897e3c84135f.fn_welcome_backend_operations_t2p_async_218_59e9577425, invoke, clone, state._function_code(unit_897e3c84135f.fn_welcome_backend_operations_t2p_async_218_59e9577425), (state, capture0, capture1, capture2,))
                value_32 = _roots.keep(value_23(value_17, value_20, value_22))
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_14, value_33)
            return None
        except _Return as returned:
            return returned.value
