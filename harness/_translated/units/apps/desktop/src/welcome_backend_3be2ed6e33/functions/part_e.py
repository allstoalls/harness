# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_welcome_backend_operations_t2p_async_734_98771bc302 = False
def fn_welcome_backend_operations_t2p_async_734_98771bc302(state, local_t2p_l20231_87da1f2622_0, local_t2p_l20232_4015636f9c_1, local_t2p_l20233_ef620f06cc_2) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_734_98771bc302"
    global _linked_fn_welcome_backend_operations_t2p_async_734_98771bc302, unit_51fda80c043a, unit_897e3c84135f, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_welcome_backend_operations_t2p_async_734_98771bc302:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_3 as unit_897e3c84135f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_welcome_backend_operations_t2p_async_734_98771bc302 = True
    with state._heap.frame(state, (local_t2p_l20231_87da1f2622_0, local_t2p_l20232_4015636f9c_1, local_t2p_l20233_ef620f06cc_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20233_ef620f06cc_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                        _roots.operands[-1].append(value_6)
                        local_t2p_l20234_9670e83740_6 = _roots.bind(_Cell(value_6))
                    with _roots.heap.statement_context:
                        value_8 = local_t2p_l20234_9670e83740_6.get()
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
                    value_16 = local_t2p_l20234_9670e83740_6.get()
                    _roots.operands[-1].append(value_16)
                    value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                    _roots.operands[-1].append(value_17)
                    value_18 = _roots.keep(value_17)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_19)
            with _roots.heap.statement_context:
                value_21 = local_t2p_l20233_ef620f06cc_2.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l20231_87da1f2622_0.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l20232_4015636f9c_1.get()
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                def value_27(capture0, capture1):
                    def invoke(argument2):
                        return unit_897e3c84135f.fn_welcome_backend_operations_t2p_async_734_ddc5404013(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_28 = capture0.get()
                        value_29 = _Cell(value_28)
                        value_30 = capture1.get()
                        value_31 = _Cell(value_30)
                        return value_27(value_29, value_31)
                    return _Function(unit_897e3c84135f.fn_welcome_backend_operations_t2p_async_734_ddc5404013, invoke, clone, state._function_code(unit_897e3c84135f.fn_welcome_backend_operations_t2p_async_734_ddc5404013), (state, capture0, capture1,))
                value_32 = _roots.keep(value_27(value_24, value_26))
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_22, value_33)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_installOrigin_984fab8b3e = False
def fn_welcome_backend_operations_installOrigin_984fab8b3e(state, local_t2p_l20255_c89d6d7d5e_0, local_t2p_l20256_6b59162a13_1, local_t2p_l20257_5c661d4964_2) -> None:
    "Generated function: fn_welcome_backend_operations_installOrigin_984fab8b3e"
    global _linked_fn_welcome_backend_operations_installOrigin_984fab8b3e, unit_4d89f1d7a209, unit_51fda80c043a, unit_897e3c84135f
    if not _linked_fn_welcome_backend_operations_installOrigin_984fab8b3e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_3 as unit_897e3c84135f
        _linked_fn_welcome_backend_operations_installOrigin_984fab8b3e = True
    with state._heap.frame(state, (local_t2p_l20255_c89d6d7d5e_0, local_t2p_l20256_6b59162a13_1, local_t2p_l20257_5c661d4964_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20255_c89d6d7d5e_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("save")
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("save")
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(1.0)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l20256_6b59162a13_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l20257_5c661d4964_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                def value_14(capture0, capture1):
                    def invoke(argument2, argument3):
                        return unit_897e3c84135f.fn_welcome_backend_operations_t2p_async_met_45a8eb099d(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _Cell(value_15)
                        value_17 = capture1.get()
                        value_18 = _Cell(value_17)
                        return value_14(value_16, value_18)
                    return _Function(unit_897e3c84135f.fn_welcome_backend_operations_t2p_async_met_45a8eb099d, invoke, clone, state._function_code(unit_897e3c84135f.fn_welcome_backend_operations_t2p_async_met_45a8eb099d), (state, capture0, capture1,))
                value_19 = _roots.keep(value_14(value_11, value_13))
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsAsyncFunction_61617____77aeb67e16(state, value_8, value_9, value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_6, value_7, value_22)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_218_a0c9e99a41 = False
def fn_welcome_backend_operations_t2p_async_218_a0c9e99a41(state, local_t2p_l20427_2d637849fe_0, local_t2p_l20428_bb2ce7e009_1, local_t2p_l20429_e3ab5d6e80_2, local_t2p_l20430_fe48ddf1ea_3) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_218_a0c9e99a41"
    global _linked_fn_welcome_backend_operations_t2p_async_218_a0c9e99a41, unit_864ee1baa6b1, unit_897e3c84135f, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_218_a0c9e99a41:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_9 as unit_864ee1baa6b1
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_3 as unit_897e3c84135f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_218_a0c9e99a41 = True
    with state._heap.frame(state, (local_t2p_l20427_2d637849fe_0, local_t2p_l20428_bb2ce7e009_1, local_t2p_l20429_e3ab5d6e80_2, local_t2p_l20430_fe48ddf1ea_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20430_fe48ddf1ea_3.get()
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
                        value_10 = local_t2p_l20430_fe48ddf1ea_3.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = local_t2p_l20427_2d637849fe_0.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = local_t2p_l20428_bb2ce7e009_1.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l20429_e3ab5d6e80_2.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        def value_20(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_897e3c84135f.fn_welcome_backend_operations_t2p_async_218_268ecf15fb(state, capture0, capture1, capture2, _Cell(argument3))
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
                            return _Function(unit_897e3c84135f.fn_welcome_backend_operations_t2p_async_218_268ecf15fb, invoke, clone, state._function_code(unit_897e3c84135f.fn_welcome_backend_operations_t2p_async_218_268ecf15fb), (state, capture0, capture1, capture2,))
                        value_29 = _roots.keep(value_20(value_14, value_17, value_19))
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_30)
                else:
                    with _roots.heap.statement_context:
                        value_32 = local_t2p_l20430_fe48ddf1ea_3.get()
                        _roots.operands[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _roots.operands[-1].append(value_33)
                        value_34 = local_t2p_l20427_2d637849fe_0.get()
                        _roots.operands[-1].append(value_34)
                        value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                        _roots.operands[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _roots.operands[-1].append(value_36)
                        value_37 = local_t2p_l20428_bb2ce7e009_1.get()
                        _roots.operands[-1].append(value_37)
                        value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                        _roots.operands[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _roots.operands[-1].append(value_39)
                        value_40 = local_t2p_l20429_e3ab5d6e80_2.get()
                        _roots.operands[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _roots.operands[-1].append(value_41)
                        def value_42(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_864ee1baa6b1.fn_welcome_backend_operations_t2p_async_218_27434aef8f(state, capture0, capture1, capture2, _Cell(argument3))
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
                            return _Function(unit_864ee1baa6b1.fn_welcome_backend_operations_t2p_async_218_27434aef8f, invoke, clone, state._function_code(unit_864ee1baa6b1.fn_welcome_backend_operations_t2p_async_218_27434aef8f), (state, capture0, capture1, capture2,))
                        value_51 = _roots.keep(value_42(value_36, value_39, value_41))
                        value_52 = _Cell(value_51)
                        _roots.operands[-1].append(value_52)
                        value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_33, value_52)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_218_a1afe0081b = False
def fn_welcome_backend_operations_t2p_async_218_a1afe0081b(state, local_t2p_l20465_3f479ebe3c_0, local_t2p_l20466_7c2586587d_1, local_t2p_l20467_3e0566a189_2, local_t2p_l20468_0f98a11272_3) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_218_a1afe0081b"
    global _linked_fn_welcome_backend_operations_t2p_async_218_a1afe0081b, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_218_a1afe0081b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_218_a1afe0081b = True
    with state._heap.frame(state, (local_t2p_l20465_3f479ebe3c_0, local_t2p_l20466_7c2586587d_1, local_t2p_l20467_3e0566a189_2, local_t2p_l20468_0f98a11272_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20468_0f98a11272_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20468_0f98a11272_3.get()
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
