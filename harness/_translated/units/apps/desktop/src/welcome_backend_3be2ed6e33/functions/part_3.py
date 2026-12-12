# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_welcome_backend_operations_t2p_async_met_45a8eb099d = False
def fn_welcome_backend_operations_t2p_async_met_45a8eb099d(state, local_t2p_l20158_543dc2c872_0, local_t2p_l20159_1e4bf22bb9_1, local_t2p_l20160_f8fad162bc_2, local_t2p_l20161_38e361fc37_3):
    "Generated function: fn_welcome_backend_operations_t2p_async_met_45a8eb099d"
    global _linked_fn_welcome_backend_operations_t2p_async_met_45a8eb099d, unit_7a27ea5a360e, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_met_45a8eb099d:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_6 as unit_7a27ea5a360e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_met_45a8eb099d = True
    with state._heap.frame(state, (local_t2p_l20158_543dc2c872_0, local_t2p_l20159_1e4bf22bb9_1, local_t2p_l20160_f8fad162bc_2, local_t2p_l20161_38e361fc37_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20160_f8fad162bc_2.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l20161_38e361fc37_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_3067___a93cfee9ba(state, value_7, value_9)
                _roots.operands[-1].append(value_10)
                local_t2p_l20162_6905c4519b_10 = _roots.bind(_Cell(value_10))
            with _roots.heap.statement_context:
                value_12 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_14 = local_t2p_l20162_6905c4519b_10.get()
                            _roots.operands[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _roots.operands[-1].append(value_15)
                            value_16 = _Cell("@t2:async:7347:7353:parameterInput")
                            _roots.operands[-1].append(value_16)
                            value_17 = local_t2p_l20161_38e361fc37_3.get()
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
                            value_23 = local_t2p_l20162_6905c4519b_10.get()
                            _roots.operands[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _roots.operands[-1].append(value_24)
                            value_25 = _Cell("apiKey_7347")
                            _roots.operands[-1].append(value_25)
                            value_26 = _Cell("apiKey")
                            _roots.operands[-1].append(value_26)
                            value_27 = _Cell(True)
                            _roots.operands[-1].append(value_27)
                            value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_24, value_25, value_26, value_27)
                        with _roots.heap.statement_context:
                            value_29 = local_t2p_l20162_6905c4519b_10.get()
                            _roots.operands[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _roots.operands[-1].append(value_30)
                            value_31 = local_t2p_l20158_543dc2c872_0.get()
                            _roots.operands[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _roots.operands[-1].append(value_32)
                            value_33 = local_t2p_l20159_1e4bf22bb9_1.get()
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _roots.operands[-1].append(value_34)
                            def value_35(capture0, capture1):
                                def invoke(argument2):
                                    return unit_7a27ea5a360e.fn_welcome_backend_operations_t2p_async_734_cc10805855(state, capture0, capture1, _Cell(argument2))
                                def clone():
                                    value_36 = capture0.get()
                                    value_37 = _Cell(value_36)
                                    value_38 = capture1.get()
                                    value_39 = _Cell(value_38)
                                    return value_35(value_37, value_39)
                                return _Function(unit_7a27ea5a360e.fn_welcome_backend_operations_t2p_async_734_cc10805855, invoke, clone, state._function_code(unit_7a27ea5a360e.fn_welcome_backend_operations_t2p_async_734_cc10805855), (state, capture0, capture1,))
                            value_40 = _roots.keep(value_35(value_32, value_34))
                            value_41 = _Cell(value_40)
                            _roots.operands[-1].append(value_41)
                            value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_13793____9b9ea7ff9f(state, value_30, value_41)
                            _roots.operands[-1].append(value_42)
                            raise _Return(value_42)
                    except _Thrown as value_13:
                        if value_13.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l20163_dec6877fee_42 = _roots.bind(_Cell(value_13.value))
                                with _roots.heap.statement_context:
                                    value_44 = local_t2p_l20162_6905c4519b_10.get()
                                    _roots.operands[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _roots.operands[-1].append(value_45)
                                    value_46 = local_t2p_l20163_dec6877fee_42.get()
                                    _roots.operands[-1].append(value_46)
                                    value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                                    _roots.operands[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _roots.operands[-1].append(value_48)
                                    value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_45, value_48)
                                with _roots.heap.statement_context:
                                    value_50 = local_t2p_l20162_6905c4519b_10.get()
                                    _roots.operands[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _roots.operands[-1].append(value_51)
                                    value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_7839____f38b064867(state, value_51)
                                    _roots.operands[-1].append(value_52)
                                    raise _Return(value_52)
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

_linked_fn_welcome_backend_operations_t2p_async_734_744ea955ba = False
def fn_welcome_backend_operations_t2p_async_734_744ea955ba(state, local_t2p_l20183_86269fe920_0, local_t2p_l20184_f404f39d82_1, local_t2p_l20185_71701679e8_2) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_734_744ea955ba"
    global _linked_fn_welcome_backend_operations_t2p_async_734_744ea955ba, unit_45f7db106220, unit_7a27ea5a360e, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_734_744ea955ba:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_8 as unit_45f7db106220
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_6 as unit_7a27ea5a360e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_734_744ea955ba = True
    with state._heap.frame(state, (local_t2p_l20183_86269fe920_0, local_t2p_l20184_f404f39d82_1, local_t2p_l20185_71701679e8_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20185_71701679e8_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20183_86269fe920_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l20184_f404f39d82_1.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10(capture0, capture1):
                    def invoke(argument2):
                        return unit_45f7db106220.fn_welcome_backend_operations_t2p_async_734_f2d98ce328(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_11 = capture0.get()
                        value_12 = _Cell(value_11)
                        value_13 = capture1.get()
                        value_14 = _Cell(value_13)
                        return value_10(value_12, value_14)
                    return _Function(unit_45f7db106220.fn_welcome_backend_operations_t2p_async_734_f2d98ce328, invoke, clone, state._function_code(unit_45f7db106220.fn_welcome_backend_operations_t2p_async_734_f2d98ce328), (state, capture0, capture1,))
                value_15 = _roots.keep(value_10(value_7, value_9))
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushCatch_11335___542c7ba3f0(state, value_5, value_16)
            with _roots.heap.statement_context:
                value_18 = local_t2p_l20185_71701679e8_2.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = local_t2p_l20183_86269fe920_0.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l20184_f404f39d82_1.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                def value_24(capture0, capture1):
                    def invoke(argument2):
                        return unit_7a27ea5a360e.fn_welcome_backend_operations_t2p_async_734_1375bd6f47(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _Cell(value_25)
                        value_27 = capture1.get()
                        value_28 = _Cell(value_27)
                        return value_24(value_26, value_28)
                    return _Function(unit_7a27ea5a360e.fn_welcome_backend_operations_t2p_async_734_1375bd6f47, invoke, clone, state._function_code(unit_7a27ea5a360e.fn_welcome_backend_operations_t2p_async_734_1375bd6f47), (state, capture0, capture1,))
                value_29 = _roots.keep(value_24(value_21, value_23))
                value_30 = _Cell(value_29)
                _roots.operands[-1].append(value_30)
                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_19, value_30)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_734_ddc5404013 = False
def fn_welcome_backend_operations_t2p_async_734_ddc5404013(state, local_t2p_l20235_a79eb5b332_0, local_t2p_l20236_d1a7281528_1, local_t2p_l20237_0a3976d065_2) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_734_ddc5404013"
    global _linked_fn_welcome_backend_operations_t2p_async_734_ddc5404013, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_734_ddc5404013:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_734_ddc5404013 = True
    with state._heap.frame(state, (local_t2p_l20235_a79eb5b332_0, local_t2p_l20236_d1a7281528_1, local_t2p_l20237_0a3976d065_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20237_0a3976d065_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20237_0a3976d065_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_9986____3ad9493402(state, value_5, value_9)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_324_a4eafcc8ef = False
def fn_welcome_backend_operations_t2p_async_324_a4eafcc8ef(state, local_t2p_l20272_ac5f1ddf05_0, local_t2p_l20273_a822fe0865_1) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_324_a4eafcc8ef"
    global _linked_fn_welcome_backend_operations_t2p_async_324_a4eafcc8ef, unit_745a56857573, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_324_a4eafcc8ef:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_b as unit_745a56857573
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_324_a4eafcc8ef = True
    with state._heap.frame(state, (local_t2p_l20272_ac5f1ddf05_0, local_t2p_l20273_a822fe0865_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l20273_a822fe0865_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("settings_3265")
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20273_a822fe0865_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_4, value_5, value_9)
            with _roots.heap.statement_context:
                value_11 = local_t2p_l20273_a822fe0865_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l20272_ac5f1ddf05_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_745a56857573.fn_welcome_backend_operations_t2p_async_324_28534a0366(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_745a56857573.fn_welcome_backend_operations_t2p_async_324_28534a0366, invoke, clone, state._function_code(unit_745a56857573.fn_welcome_backend_operations_t2p_async_324_28534a0366), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_12, value_19)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_324_c3a0531f83 = False
def fn_welcome_backend_operations_t2p_async_324_c3a0531f83(state, local_t2p_l20282_886afcb7b5_0, local_t2p_l20283_15f88ce93b_1) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_324_c3a0531f83"
    global _linked_fn_welcome_backend_operations_t2p_async_324_c3a0531f83, unit_3ac9ef8ae8c9, unit_7a27ea5a360e, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_324_c3a0531f83:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_1 as unit_3ac9ef8ae8c9
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_6 as unit_7a27ea5a360e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_324_c3a0531f83 = True
    with state._heap.frame(state, (local_t2p_l20282_886afcb7b5_0, local_t2p_l20283_15f88ce93b_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l20283_15f88ce93b_1.get()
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
                        value_8 = local_t2p_l20283_15f88ce93b_1.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = local_t2p_l20282_886afcb7b5_0.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1):
                                return unit_3ac9ef8ae8c9.fn_welcome_backend_operations_t2p_async_324_2005a4bd1d(state, capture0, _Cell(argument1))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_3ac9ef8ae8c9.fn_welcome_backend_operations_t2p_async_324_2005a4bd1d, invoke, clone, state._function_code(unit_3ac9ef8ae8c9.fn_welcome_backend_operations_t2p_async_324_2005a4bd1d), (state, capture0,))
                        value_15 = _roots.keep(value_12(value_11))
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_9, value_16)
                else:
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l20283_15f88ce93b_1.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l20282_886afcb7b5_0.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        def value_22(capture0):
                            def invoke(argument1):
                                return unit_7a27ea5a360e.fn_welcome_backend_operations_t2p_async_324_e13e85474c(state, capture0, _Cell(argument1))
                            def clone():
                                value_23 = capture0.get()
                                value_24 = _Cell(value_23)
                                return value_22(value_24)
                            return _Function(unit_7a27ea5a360e.fn_welcome_backend_operations_t2p_async_324_e13e85474c, invoke, clone, state._function_code(unit_7a27ea5a360e.fn_welcome_backend_operations_t2p_async_324_e13e85474c), (state, capture0,))
                        value_25 = _roots.keep(value_22(value_21))
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_19, value_26)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_218_59e9577425 = False
def fn_welcome_backend_operations_t2p_async_218_59e9577425(state, local_t2p_l20391_7d047f2bd6_0, local_t2p_l20392_3fa8cac63d_1, local_t2p_l20393_4a8744ad10_2, local_t2p_l20394_89c0918b60_3) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_218_59e9577425"
    global _linked_fn_welcome_backend_operations_t2p_async_218_59e9577425, unit_8bbb157562b1, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_welcome_backend_operations_t2p_async_218_59e9577425:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_welcome_backend_operations_t2p_async_218_59e9577425 = True
    with state._heap.frame(state, (local_t2p_l20391_7d047f2bd6_0, local_t2p_l20392_3fa8cac63d_1, local_t2p_l20393_4a8744ad10_2, local_t2p_l20394_89c0918b60_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20394_89c0918b60_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20394_89c0918b60_3.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("request_2199")
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell("namespace")
                _roots.operands[-1].append(value_12)
                value_13 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_11, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToStringChecked_104032__d070afdfdf(state, value_14)
                value_16 = "" + value_15
                value_17 = value_16 + "/"
                value_18 = local_t2p_l20394_89c0918b60_3.get()
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell("request_2199")
                _roots.operands[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_19, value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell("method")
                _roots.operands[-1].append(value_23)
                value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_22, value_23)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToStringChecked_104032__d070afdfdf(state, value_25)
                value_27 = value_17 + value_26
                value_28 = value_27 + ""
                value_29 = value_28
                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_29,))
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_6, value_31)
            with _roots.heap.statement_context:
                value_33 = local_t2p_l20394_89c0918b60_3.get()
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = local_t2p_l20391_7d047f2bd6_0.get()
                _roots.operands[-1].append(value_35)
                value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                _roots.operands[-1].append(value_36)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = local_t2p_l20392_3fa8cac63d_1.get()
                _roots.operands[-1].append(value_38)
                value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = local_t2p_l20393_4a8744ad10_2.get()
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                def value_43(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_welcome_backend_operations_t2p_async_218_fe3dab0542(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_44 = capture0.get()
                        value_45 = _storage._copy_37f69ecb266d05(value_44, True)
                        value_46 = _Cell(value_45)
                        value_47 = capture1.get()
                        value_48 = _storage._copy_37f69ecb266d05(value_47, True)
                        value_49 = _Cell(value_48)
                        value_50 = capture2.get()
                        value_51 = _Cell(value_50)
                        return value_43(value_46, value_49, value_51)
                    return _Function(fn_welcome_backend_operations_t2p_async_218_fe3dab0542, invoke, clone, state._function_code(fn_welcome_backend_operations_t2p_async_218_fe3dab0542), (state, capture0, capture1, capture2,))
                value_52 = _roots.keep(value_43(value_37, value_40, value_42))
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_34, value_53)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_218_fe3dab0542 = False
def fn_welcome_backend_operations_t2p_async_218_fe3dab0542(state, local_t2p_l20395_aaedaa1291_0, local_t2p_l20396_f21d27796c_1, local_t2p_l20397_e0f37d59ec_2, local_t2p_l20398_42bd3d430a_3) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_218_fe3dab0542"
    global _linked_fn_welcome_backend_operations_t2p_async_218_fe3dab0542, unit_a28d0c353178, unit_e82cb14f5374
    if not _linked_fn_welcome_backend_operations_t2p_async_218_fe3dab0542:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_f as unit_e82cb14f5374
        _linked_fn_welcome_backend_operations_t2p_async_218_fe3dab0542 = True
    with state._heap.frame(state, (local_t2p_l20395_aaedaa1291_0, local_t2p_l20396_f21d27796c_1, local_t2p_l20397_e0f37d59ec_2, local_t2p_l20398_42bd3d430a_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20398_42bd3d430a_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("method_2372")
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l20398_42bd3d430a_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_6, value_7, value_11)
            with _roots.heap.statement_context:
                value_13 = local_t2p_l20398_42bd3d430a_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l20395_aaedaa1291_0.get()
                _roots.operands[-1].append(value_15)
                value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = local_t2p_l20396_f21d27796c_1.get()
                _roots.operands[-1].append(value_18)
                value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = local_t2p_l20397_e0f37d59ec_2.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                def value_23(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_e82cb14f5374.fn_welcome_backend_operations_t2p_async_218_e5fabce36a(state, capture0, capture1, capture2, _Cell(argument3))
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
                    return _Function(unit_e82cb14f5374.fn_welcome_backend_operations_t2p_async_218_e5fabce36a, invoke, clone, state._function_code(unit_e82cb14f5374.fn_welcome_backend_operations_t2p_async_218_e5fabce36a), (state, capture0, capture1, capture2,))
                value_32 = _roots.keep(value_23(value_17, value_20, value_22))
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_14, value_33)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_218_77a015ce5d = False
def fn_welcome_backend_operations_t2p_async_218_77a015ce5d(state, local_t2p_l20473_3ef39a2bd8_0, local_t2p_l20474_225905842c_1, local_t2p_l20475_f17b7d2fc3_2, local_t2p_l20476_137405f192_3) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_218_77a015ce5d"
    global _linked_fn_welcome_backend_operations_t2p_async_218_77a015ce5d, unit_0042dd30bf95, unit_a28d0c353178, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_welcome_backend_operations_t2p_async_218_77a015ce5d:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_c as unit_0042dd30bf95
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_welcome_backend_operations_t2p_async_218_77a015ce5d = True
    with state._heap.frame(state, (local_t2p_l20473_3ef39a2bd8_0, local_t2p_l20474_225905842c_1, local_t2p_l20475_f17b7d2fc3_2, local_t2p_l20476_137405f192_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20476_137405f192_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("Error")
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(True)
                _roots.operands[-1].append(value_8)
                value_9 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                with _roots.heap.scope_context:
                    try:
                        value_11 = "desktop welcome: Web RPC failed"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                        value_13 = _Cell(value_12)
                        value_14 = _Vector([value_13], 1)
                        local_t2p_l20477_4d5f6b2da2_14 = _roots.bind(_Cell(value_14))
                    finally:
                        _roots.heap.poll()
                    value_16 = _roots.keep(local_t2p_l20477_4d5f6b2da2_14)
                    value_17 = _roots.keep(value_16)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_10, value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_6, value_20)
            with _roots.heap.statement_context:
                value_22 = local_t2p_l20476_137405f192_3.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l20473_3ef39a2bd8_0.get()
                _roots.operands[-1].append(value_24)
                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l20474_225905842c_1.get()
                _roots.operands[-1].append(value_27)
                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l20475_f17b7d2fc3_2.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                def value_32(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_0042dd30bf95.fn_welcome_backend_operations_t2p_async_218_45986ad43e(state, capture0, capture1, capture2, _Cell(argument3))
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
                    return _Function(unit_0042dd30bf95.fn_welcome_backend_operations_t2p_async_218_45986ad43e, invoke, clone, state._function_code(unit_0042dd30bf95.fn_welcome_backend_operations_t2p_async_218_45986ad43e), (state, capture0, capture1, capture2,))
                value_41 = _roots.keep(value_32(value_26, value_29, value_31))
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_23, value_42)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_218_268ecf15fb = False
def fn_welcome_backend_operations_t2p_async_218_268ecf15fb(state, local_t2p_l20482_e32bcae896_0, local_t2p_l20483_83c2eb8273_1, local_t2p_l20484_03234108e0_2, local_t2p_l20485_86a1b1b7b7_3) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_218_268ecf15fb"
    global _linked_fn_welcome_backend_operations_t2p_async_218_268ecf15fb, unit_745a56857573, unit_a28d0c353178, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_welcome_backend_operations_t2p_async_218_268ecf15fb:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_b as unit_745a56857573
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_welcome_backend_operations_t2p_async_218_268ecf15fb = True
    with state._heap.frame(state, (local_t2p_l20482_e32bcae896_0, local_t2p_l20483_83c2eb8273_1, local_t2p_l20484_03234108e0_2, local_t2p_l20485_86a1b1b7b7_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20485_86a1b1b7b7_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("Error")
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(True)
                _roots.operands[-1].append(value_8)
                value_9 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                with _roots.heap.scope_context:
                    try:
                        value_11 = "desktop welcome: Web request failed"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                        value_13 = _Cell(value_12)
                        value_14 = _Vector([value_13], 1)
                        local_t2p_l20486_e9fac07d13_14 = _roots.bind(_Cell(value_14))
                    finally:
                        _roots.heap.poll()
                    value_16 = _roots.keep(local_t2p_l20486_e9fac07d13_14)
                    value_17 = _roots.keep(value_16)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_10, value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_6, value_20)
            with _roots.heap.statement_context:
                value_22 = local_t2p_l20485_86a1b1b7b7_3.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = local_t2p_l20482_e32bcae896_0.get()
                _roots.operands[-1].append(value_24)
                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l20483_83c2eb8273_1.get()
                _roots.operands[-1].append(value_27)
                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = local_t2p_l20484_03234108e0_2.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                def value_32(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_745a56857573.fn_welcome_backend_operations_t2p_async_218_fcc7049237(state, capture0, capture1, capture2, _Cell(argument3))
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
                    return _Function(unit_745a56857573.fn_welcome_backend_operations_t2p_async_218_fcc7049237, invoke, clone, state._function_code(unit_745a56857573.fn_welcome_backend_operations_t2p_async_218_fcc7049237), (state, capture0, capture1, capture2,))
                value_41 = _roots.keep(value_32(value_26, value_29, value_31))
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_23, value_42)
            return None
        except _Return as returned:
            return returned.value
