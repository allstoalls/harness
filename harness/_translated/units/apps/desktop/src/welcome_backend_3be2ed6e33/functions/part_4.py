# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_welcome_backend_operations_t2p_async_734_411d6e3c02 = False
def fn_welcome_backend_operations_t2p_async_734_411d6e3c02(state, local_t2p_l20199_1fdf42d232_0, local_t2p_l20200_fe339b3e00_1, local_t2p_l20201_2c10fec24c_2) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_734_411d6e3c02"
    global _linked_fn_welcome_backend_operations_t2p_async_734_411d6e3c02, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_e82cb14f5374
    if not _linked_fn_welcome_backend_operations_t2p_async_734_411d6e3c02:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_f as unit_e82cb14f5374
        _linked_fn_welcome_backend_operations_t2p_async_734_411d6e3c02 = True
    with state._heap.frame(state, (local_t2p_l20199_1fdf42d232_0, local_t2p_l20200_fe339b3e00_1, local_t2p_l20201_2c10fec24c_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20201_2c10fec24c_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = "ref"
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_6,))
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l20201_2c10fec24c_2.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l20199_1fdf42d232_0.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20200_fe339b3e00_1.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                def value_16(capture0, capture1):
                    def invoke(argument2):
                        return unit_e82cb14f5374.fn_welcome_backend_operations_t2p_async_734_c35bde2124(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_17 = capture0.get()
                        value_18 = _Cell(value_17)
                        value_19 = capture1.get()
                        value_20 = _Cell(value_19)
                        return value_16(value_18, value_20)
                    return _Function(unit_e82cb14f5374.fn_welcome_backend_operations_t2p_async_734_c35bde2124, invoke, clone, state._function_code(unit_e82cb14f5374.fn_welcome_backend_operations_t2p_async_734_c35bde2124), (state, capture0, capture1,))
                value_21 = _roots.keep(value_16(value_13, value_15))
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_22)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_734_ac189c2231 = False
def fn_welcome_backend_operations_t2p_async_734_ac189c2231(state, local_t2p_l20206_c20f1ecb84_0, local_t2p_l20207_1a9bdd4b46_1, local_t2p_l20208_d58c7d9228_2) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_734_ac189c2231"
    global _linked_fn_welcome_backend_operations_t2p_async_734_ac189c2231, unit_7a27ea5a360e, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_734_ac189c2231:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_6 as unit_7a27ea5a360e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_734_ac189c2231 = True
    with state._heap.frame(state, (local_t2p_l20206_c20f1ecb84_0, local_t2p_l20207_1a9bdd4b46_1, local_t2p_l20208_d58c7d9228_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20208_d58c7d9228_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("ref_7448")
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20208_d58c7d9228_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_5, value_6, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l20208_d58c7d9228_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20206_c20f1ecb84_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l20207_1a9bdd4b46_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_7a27ea5a360e.fn_welcome_backend_operations_t2p_async_734_c1b463fe73(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_7a27ea5a360e.fn_welcome_backend_operations_t2p_async_734_c1b463fe73, invoke, clone, state._function_code(unit_7a27ea5a360e.fn_welcome_backend_operations_t2p_async_734_c1b463fe73), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_13, value_24)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_324_16592f74f6 = False
def fn_welcome_backend_operations_t2p_async_324_16592f74f6(state, local_t2p_l20263_4bc949f50f_0, local_t2p_l20264_ff61572a41_1) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_324_16592f74f6"
    global _linked_fn_welcome_backend_operations_t2p_async_324_16592f74f6, unit_745a56857573, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_324_16592f74f6:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_b as unit_745a56857573
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_324_16592f74f6 = True
    with state._heap.frame(state, (local_t2p_l20263_4bc949f50f_0, local_t2p_l20264_ff61572a41_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l20264_ff61572a41_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("settings_3265")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("settings")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(False)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_4, value_5, value_6, value_7)
            with _roots.heap.statement_context:
                value_9 = local_t2p_l20264_ff61572a41_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell("official_3486")
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("official")
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(False)
                _roots.operands[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_10, value_11, value_12, value_13)
            with _roots.heap.statement_context:
                value_15 = local_t2p_l20264_ff61572a41_1.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l20263_4bc949f50f_0.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                def value_19(capture0):
                    def invoke(argument1):
                        return unit_745a56857573.fn_welcome_backend_operations_t2p_async_324_742ff8c946(state, capture0, _Cell(argument1))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _Cell(value_20)
                        return value_19(value_21)
                    return _Function(unit_745a56857573.fn_welcome_backend_operations_t2p_async_324_742ff8c946, invoke, clone, state._function_code(unit_745a56857573.fn_welcome_backend_operations_t2p_async_324_742ff8c946), (state, capture0,))
                value_22 = _roots.keep(value_19(value_18))
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_16, value_23)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_324_663e856608 = False
def fn_welcome_backend_operations_t2p_async_324_663e856608(state, local_t2p_l20302_febcec54eb_0, local_t2p_l20303_264c22a311_1) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_324_663e856608"
    global _linked_fn_welcome_backend_operations_t2p_async_324_663e856608, unit_745a56857573, unit_978244ecfe9e, unit_a28d0c353178, unit_e82cb14f5374
    if not _linked_fn_welcome_backend_operations_t2p_async_324_663e856608:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_b as unit_745a56857573
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_f as unit_e82cb14f5374
        _linked_fn_welcome_backend_operations_t2p_async_324_663e856608 = True
    with state._heap.frame(state, (local_t2p_l20302_febcec54eb_0, local_t2p_l20303_264c22a311_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l20303_264c22a311_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_6)
                if value_7:
                    with _roots.heap.statement_context:
                        value_8 = local_t2p_l20303_264c22a311_1.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = local_t2p_l20302_febcec54eb_0.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1):
                                return unit_745a56857573.fn_welcome_backend_operations_t2p_async_324_7408469ef4(state, capture0, _Cell(argument1))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_745a56857573.fn_welcome_backend_operations_t2p_async_324_7408469ef4, invoke, clone, state._function_code(unit_745a56857573.fn_welcome_backend_operations_t2p_async_324_7408469ef4), (state, capture0,))
                        value_15 = _roots.keep(value_12(value_11))
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_9, value_16)
                else:
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l20303_264c22a311_1.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l20302_febcec54eb_0.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        def value_22(capture0):
                            def invoke(argument1):
                                return unit_e82cb14f5374.fn_welcome_backend_operations_t2p_async_324_097d116e63(state, capture0, _Cell(argument1))
                            def clone():
                                value_23 = capture0.get()
                                value_24 = _Cell(value_23)
                                return value_22(value_24)
                            return _Function(unit_e82cb14f5374.fn_welcome_backend_operations_t2p_async_324_097d116e63, invoke, clone, state._function_code(unit_e82cb14f5374.fn_welcome_backend_operations_t2p_async_324_097d116e63), (state, capture0,))
                        value_25 = _roots.keep(value_22(value_21))
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_19, value_26)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_record_1394___08c46259de = False
def fn_welcome_backend_operations_record_1394___08c46259de(state, local_t2p_l20321_aa37debadc_0, local_t2p_l20322_d230cd47bf_1, local_t2p_l20323_0610dd1320_2, local_t2p_l20324_fd6fa4950e_3):
    "Generated function: fn_welcome_backend_operations_record_1394___08c46259de"
    global _linked_fn_welcome_backend_operations_record_1394___08c46259de, unit_232313f05355, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac2a4879f67a, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_welcome_backend_operations_record_1394___08c46259de:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_welcome_backend_operations_record_1394___08c46259de = True
    with state._heap.frame(state, (local_t2p_l20321_aa37debadc_0, local_t2p_l20322_d230cd47bf_1, local_t2p_l20323_0610dd1320_2, local_t2p_l20324_fd6fa4950e_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_5 = local_t2p_l20324_fd6fa4950e_3.get()
                                _roots.operands[-1].append(value_5)
                                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                                _roots.operands[-1].append(value_6)
                                value_7 = _Cell(value_6)
                                _roots.operands[-1].append(value_7)
                                value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_103290____b4d966f823(state, value_7)
                                value_9 = value_8
                                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_9,))
                                _roots.operands[-1].append(value_10)
                                value_11 = _Cell(value_10)
                                _roots.operands[-1].append(value_11)
                                value_12 = "object"
                                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_12,))
                                _roots.operands[-1].append(value_13)
                                value_14 = _Cell(value_13)
                                _roots.operands[-1].append(value_14)
                                value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_11, value_14)
                                value_16 = value_15
                                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_16,))
                                _roots.operands[-1].append(value_17)
                                local_t2p_l20325_dc82f5fa9f_17 = _roots.bind(_Cell(value_17))
                            value_19 = local_t2p_l20325_dc82f5fa9f_17.get()
                            _roots.operands[-1].append(value_19)
                            value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                            _roots.operands[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _roots.operands[-1].append(value_21)
                            value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_21)
                            if value_22:
                                value_24 = local_t2p_l20324_fd6fa4950e_3.get()
                                _roots.operands[-1].append(value_24)
                                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                                _roots.operands[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _roots.operands[-1].append(value_26)
                                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_1
                                _roots.operands[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _roots.operands[-1].append(value_28)
                                value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_26, value_28)
                                value_30 = _roots.keep(not (value_29))
                                value_31 = value_30
                                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_31,))
                                _roots.operands[-1].append(value_32)
                                value_23 = value_32
                            else:
                                value_33 = local_t2p_l20325_dc82f5fa9f_17.get()
                                _roots.operands[-1].append(value_33)
                                value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                                _roots.operands[-1].append(value_34)
                                value_23 = value_34
                            value_35 = _roots.keep(value_23)
                        local_t2p_l20326_dbfd565865_35 = _roots.bind(_Cell(value_35))
                    value_37 = local_t2p_l20326_dbfd565865_35.get()
                    _roots.operands[-1].append(value_37)
                    value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                    _roots.operands[-1].append(value_38)
                    value_39 = _Cell(value_38)
                    _roots.operands[-1].append(value_39)
                    value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_39)
                    if value_40:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_42 = _Cell("Array")
                                _roots.operands[-1].append(value_42)
                                value_43 = _Cell(True)
                                _roots.operands[-1].append(value_43)
                                value_44 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_42, value_43)
                                _roots.operands[-1].append(value_44)
                                local_t2p_l20327_a41f7a1b55_44 = _roots.bind(_Cell(value_44))
                            with _roots.heap.statement_context:
                                value_46 = local_t2p_l20327_a41f7a1b55_44.get()
                                _roots.operands[-1].append(value_46)
                                value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                                _roots.operands[-1].append(value_47)
                                value_48 = _Cell(value_47)
                                _roots.operands[-1].append(value_48)
                                value_49 = "isArray"
                                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_49,))
                                _roots.operands[-1].append(value_50)
                                value_51 = _Cell(value_50)
                                _roots.operands[-1].append(value_51)
                                value_52 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_48, value_51)
                                _roots.operands[-1].append(value_52)
                                local_t2p_l20328_58632051ba_52 = _roots.bind(_Cell(value_52))
                            with _roots.heap.statement_context:
                                value_54 = local_t2p_l20327_a41f7a1b55_44.get()
                                _roots.operands[-1].append(value_54)
                                value_55 = _storage._copy_37f69ecb266d05(value_54, False)
                                _roots.operands[-1].append(value_55)
                                value_56 = _Cell(value_55)
                                _roots.operands[-1].append(value_56)
                                value_57 = local_t2p_l20328_58632051ba_52.get()
                                _roots.operands[-1].append(value_57)
                                value_58 = _storage._copy_37f69ecb266d05(value_57, False)
                                _roots.operands[-1].append(value_58)
                                value_59 = _Cell(value_58)
                                _roots.operands[-1].append(value_59)
                                value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_56, value_59)
                                _roots.operands[-1].append(value_60)
                                local_t2p_l20329_9336ef30d5_60 = _roots.bind(_Cell(value_60))
                            value_62 = local_t2p_l20329_9336ef30d5_60.get()
                            _roots.operands[-1].append(value_62)
                            value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                            _roots.operands[-1].append(value_63)
                            value_64 = _Cell(value_63)
                            _roots.operands[-1].append(value_64)
                            value_65 = local_t2p_l20327_a41f7a1b55_44.get()
                            _roots.operands[-1].append(value_65)
                            value_66 = _storage._copy_37f69ecb266d05(value_65, False)
                            _roots.operands[-1].append(value_66)
                            value_67 = _Cell(value_66)
                            _roots.operands[-1].append(value_67)
                            value_68 = local_t2p_l20328_58632051ba_52.get()
                            _roots.operands[-1].append(value_68)
                            value_69 = _storage._copy_37f69ecb266d05(value_68, False)
                            _roots.operands[-1].append(value_69)
                            value_70 = _Cell(value_69)
                            _roots.operands[-1].append(value_70)
                            with _roots.heap.scope_context:
                                try:
                                    value_71 = local_t2p_l20324_fd6fa4950e_3.get()
                                    value_72 = _storage._copy_37f69ecb266d05(value_71, False)
                                    value_73 = _Cell(value_72)
                                    value_74 = _Vector([value_73], 1)
                                    local_t2p_l20330_f4aea453bb_74 = _roots.bind(_Cell(value_74))
                                finally:
                                    _roots.heap.poll()
                                value_76 = _roots.keep(local_t2p_l20330_f4aea453bb_74)
                                value_77 = _roots.keep(value_76)
                            value_78 = _Cell(value_77)
                            _roots.operands[-1].append(value_78)
                            value_79 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_64, value_67, value_70, value_78)
                            _roots.operands[-1].append(value_79)
                            value_80 = _roots.keep(value_79)
                        value_81 = _Cell(value_80)
                        _roots.operands[-1].append(value_81)
                        value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_81)
                        value_83 = _roots.keep(not (value_82))
                        value_84 = value_83
                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_84,))
                        _roots.operands[-1].append(value_85)
                        value_41 = value_85
                    else:
                        value_86 = local_t2p_l20326_dbfd565865_35.get()
                        _roots.operands[-1].append(value_86)
                        value_87 = _storage._copy_37f69ecb266d05(value_86, False)
                        _roots.operands[-1].append(value_87)
                        value_41 = value_87
                    value_88 = _roots.keep(value_41)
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

_linked_fn_welcome_backend_operations_t2p_async_218_3cf27d7863 = False
def fn_welcome_backend_operations_t2p_async_218_3cf27d7863(state, local_t2p_l20419_58f92c0434_0, local_t2p_l20420_a7b95480d1_1, local_t2p_l20421_6cabd7a7d4_2, local_t2p_l20422_c8cc470cbe_3) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_218_3cf27d7863"
    global _linked_fn_welcome_backend_operations_t2p_async_218_3cf27d7863, unit_7a27ea5a360e, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_218_3cf27d7863:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_6 as unit_7a27ea5a360e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_218_3cf27d7863 = True
    with state._heap.frame(state, (local_t2p_l20419_58f92c0434_0, local_t2p_l20420_a7b95480d1_1, local_t2p_l20421_6cabd7a7d4_2, local_t2p_l20422_c8cc470cbe_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20422_c8cc470cbe_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("response_2432")
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l20422_c8cc470cbe_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_6, value_7, value_11)
            with _roots.heap.statement_context:
                value_13 = local_t2p_l20422_c8cc470cbe_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l20419_58f92c0434_0.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l20420_a7b95480d1_1.get()
                _roots.operands[-1].append(value_18)
                value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l20421_6cabd7a7d4_2.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                def value_23(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_7a27ea5a360e.fn_welcome_backend_operations_t2p_async_218_f9f438a462(state, capture0, capture1, capture2, _Cell(argument3))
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
                    return _Function(unit_7a27ea5a360e.fn_welcome_backend_operations_t2p_async_218_f9f438a462, invoke, clone, state._function_code(unit_7a27ea5a360e.fn_welcome_backend_operations_t2p_async_218_f9f438a462), (state, capture0, capture1, capture2,))
                value_32 = _roots.keep(value_23(value_17, value_20, value_22))
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_14, value_33)
            return None
        except _Return as returned:
            return returned.value
