# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_welcome_backend_operations_t2p_async_734_f2770de897 = False
def fn_welcome_backend_operations_t2p_async_734_f2770de897(state, local_t2p_l20221_059d3a7bd7_0, local_t2p_l20222_1f01a3cd2b_1, local_t2p_l20223_7c855dff6a_2) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_734_f2770de897"
    global _linked_fn_welcome_backend_operations_t2p_async_734_f2770de897, unit_0042dd30bf95, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_734_f2770de897:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_c as unit_0042dd30bf95
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_734_f2770de897 = True
    with state._heap.frame(state, (local_t2p_l20221_059d3a7bd7_0, local_t2p_l20222_1f01a3cd2b_1, local_t2p_l20223_7c855dff6a_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20223_7c855dff6a_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20223_7c855dff6a_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l20221_059d3a7bd7_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l20222_1f01a3cd2b_1.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                def value_14(capture0, capture1):
                    def invoke(argument2):
                        return unit_0042dd30bf95.fn_welcome_backend_operations_t2p_async_734_885ff11918(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _Cell(value_15)
                        value_17 = capture1.get()
                        value_18 = _Cell(value_17)
                        return value_14(value_16, value_18)
                    return _Function(unit_0042dd30bf95.fn_welcome_backend_operations_t2p_async_734_885ff11918, invoke, clone, state._function_code(unit_0042dd30bf95.fn_welcome_backend_operations_t2p_async_734_885ff11918), (state, capture0, capture1,))
                value_19 = _roots.keep(value_14(value_11, value_13))
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2(state, value_5, value_9, value_20)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_324_742ff8c946 = False
def fn_welcome_backend_operations_t2p_async_324_742ff8c946(state, local_t2p_l20265_04eab97cb7_0, local_t2p_l20266_0b525bb09c_1) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_324_742ff8c946"
    global _linked_fn_welcome_backend_operations_t2p_async_324_742ff8c946, unit_51fda80c043a, unit_864ee1baa6b1, unit_8bbb157562b1, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_welcome_backend_operations_t2p_async_324_742ff8c946:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_9 as unit_864ee1baa6b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_welcome_backend_operations_t2p_async_324_742ff8c946 = True
    with state._heap.frame(state, (local_t2p_l20265_04eab97cb7_0, local_t2p_l20266_0b525bb09c_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l20266_0b525bb09c_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l20265_04eab97cb7_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                _roots.operands[-1].append(value_11)
                                local_t2p_l20267_665d3ea1ae_11 = _roots.bind(_Cell(value_11))
                            with _roots.heap.statement_context:
                                value_13 = local_t2p_l20267_665d3ea1ae_11.get()
                                _roots.operands[-1].append(value_13)
                                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                                _roots.operands[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _roots.operands[-1].append(value_15)
                                value_16 = _Cell("namespace")
                                _roots.operands[-1].append(value_16)
                                value_17 = "settings"
                                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_17,))
                                _roots.operands[-1].append(value_18)
                                value_19 = _Cell(value_18)
                                _roots.operands[-1].append(value_19)
                                value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_15, value_16, value_19)
                            with _roots.heap.statement_context:
                                value_21 = local_t2p_l20267_665d3ea1ae_11.get()
                                _roots.operands[-1].append(value_21)
                                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                                _roots.operands[-1].append(value_22)
                                value_23 = _Cell(value_22)
                                _roots.operands[-1].append(value_23)
                                value_24 = _Cell("method")
                                _roots.operands[-1].append(value_24)
                                value_25 = "describe"
                                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_25,))
                                _roots.operands[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _roots.operands[-1].append(value_27)
                                value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_23, value_24, value_27)
                            with _roots.heap.statement_context:
                                value_29 = local_t2p_l20267_665d3ea1ae_11.get()
                                _roots.operands[-1].append(value_29)
                                value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                                _roots.operands[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _roots.operands[-1].append(value_31)
                                value_32 = _Cell("args")
                                _roots.operands[-1].append(value_32)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_33 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                        _roots.operands[-1].append(value_33)
                                        local_t2p_l20268_78bdf41e33_33 = _roots.bind(_Cell(value_33))
                                    value_35 = local_t2p_l20268_78bdf41e33_33.get()
                                    _roots.operands[-1].append(value_35)
                                    value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                                    _roots.operands[-1].append(value_36)
                                    value_37 = _roots.keep(value_36)
                                value_38 = _Cell(value_37)
                                _roots.operands[-1].append(value_38)
                                value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_31, value_32, value_38)
                            value_40 = local_t2p_l20267_665d3ea1ae_11.get()
                            _roots.operands[-1].append(value_40)
                            value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                            _roots.operands[-1].append(value_41)
                            value_42 = _roots.keep(value_41)
                        value_43 = _Cell(value_42)
                        _roots.operands[-1].append(value_43)
                        value_44 = _roots.keep(_Vector([value_43], 1))
                        local_t2p_l20269_fb1b09ce2e_44 = _roots.bind(_Cell(value_44))
                    value_46 = _roots.keep(local_t2p_l20269_fb1b09ce2e_44)
                    value_47 = _roots.keep(value_46)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = _Cell("invoke")
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(True)
                _roots.operands[-1].append(value_50)
                value_51 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_8, value_10, value_48, value_49, value_50)
                _roots.operands[-1].append(value_51)
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_4, value_52)
            with _roots.heap.statement_context:
                value_54 = local_t2p_l20266_0b525bb09c_1.get()
                _roots.operands[-1].append(value_54)
                value_55 = _Cell(value_54)
                _roots.operands[-1].append(value_55)
                value_56 = local_t2p_l20265_04eab97cb7_0.get()
                _roots.operands[-1].append(value_56)
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
                def value_58(capture0):
                    def invoke(argument1):
                        return unit_864ee1baa6b1.fn_welcome_backend_operations_t2p_async_324_75b9d8fbe9(state, capture0, _Cell(argument1))
                    def clone():
                        value_59 = capture0.get()
                        value_60 = _Cell(value_59)
                        return value_58(value_60)
                    return _Function(unit_864ee1baa6b1.fn_welcome_backend_operations_t2p_async_324_75b9d8fbe9, invoke, clone, state._function_code(unit_864ee1baa6b1.fn_welcome_backend_operations_t2p_async_324_75b9d8fbe9), (state, capture0,))
                value_61 = _roots.keep(value_58(value_57))
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_55, value_62)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_324_28534a0366 = False
def fn_welcome_backend_operations_t2p_async_324_28534a0366(state, local_t2p_l20274_1412f5f1a0_0, local_t2p_l20275_d3b80bff27_1) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_324_28534a0366"
    global _linked_fn_welcome_backend_operations_t2p_async_324_28534a0366, unit_0042dd30bf95, unit_232313f05355, unit_897e3c84135f, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_welcome_backend_operations_t2p_async_324_28534a0366:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_c as unit_0042dd30bf95
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_3 as unit_897e3c84135f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_welcome_backend_operations_t2p_async_324_28534a0366 = True
    with state._heap.frame(state, (local_t2p_l20274_1412f5f1a0_0, local_t2p_l20275_d3b80bff27_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l20275_d3b80bff27_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_5 = _Cell("t2p_main_apps_desktop_src_welcome_backend_ts:1394")
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell("record")
                        _roots.operands[-1].append(value_6)
                        value_7 = _Cell(1.0)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell("")
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(True)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(True)
                        _roots.operands[-1].append(value_10)
                        def value_11():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_0042dd30bf95.fn_welcome_backend_operations_t2p_call_t2p__12c55d08ee(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_11()
                            return _Function(unit_0042dd30bf95.fn_welcome_backend_operations_t2p_call_t2p__12c55d08ee, invoke, clone, state._function_code(unit_0042dd30bf95.fn_welcome_backend_operations_t2p_call_t2p__12c55d08ee), (state, ))
                        value_12 = _roots.keep(value_11())
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_5, value_6, value_7, value_8, value_9, value_10, value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_18 = local_t2p_l20275_d3b80bff27_1.get()
                                _roots.operands[-1].append(value_18)
                                value_19 = _Cell(value_18)
                                _roots.operands[-1].append(value_19)
                                value_20 = _Cell("settings_3265")
                                _roots.operands[-1].append(value_20)
                                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_19, value_20)
                                _roots.operands[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _roots.operands[-1].append(value_22)
                                value_23 = _roots.keep(_Vector([value_22], 1))
                                local_t2p_l20276_10dc851238_23 = _roots.bind(_Cell(value_23))
                            value_25 = _roots.keep(local_t2p_l20276_10dc851238_23)
                            value_26 = _roots.keep(value_25)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell("record")
                        _roots.operands[-1].append(value_28)
                        value_29 = _Cell(True)
                        _roots.operands[-1].append(value_29)
                        value_30 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_15, value_17, value_27, value_28, value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _roots.operands[-1].append(value_31)
                        value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_31)
                        value_33 = _roots.keep(not (value_32))
                        value_34 = value_33
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_34,))
                        _roots.operands[-1].append(value_35)
                        local_t2p_l20277_92c7332656_35 = _roots.bind(_Cell(value_35))
                    value_37 = local_t2p_l20277_92c7332656_35.get()
                    _roots.operands[-1].append(value_37)
                    value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                    _roots.operands[-1].append(value_38)
                    value_39 = _Cell(value_38)
                    _roots.operands[-1].append(value_39)
                    value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_39)
                    if value_40:
                        value_42 = local_t2p_l20277_92c7332656_35.get()
                        _roots.operands[-1].append(value_42)
                        value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                        _roots.operands[-1].append(value_43)
                        value_41 = value_43
                    else:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_44 = _Cell("Array")
                                _roots.operands[-1].append(value_44)
                                value_45 = _Cell(True)
                                _roots.operands[-1].append(value_45)
                                value_46 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_44, value_45)
                                _roots.operands[-1].append(value_46)
                                local_t2p_l20278_2a8f43f085_46 = _roots.bind(_Cell(value_46))
                            with _roots.heap.statement_context:
                                value_48 = local_t2p_l20278_2a8f43f085_46.get()
                                _roots.operands[-1].append(value_48)
                                value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                                _roots.operands[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _roots.operands[-1].append(value_50)
                                value_51 = "isArray"
                                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_51,))
                                _roots.operands[-1].append(value_52)
                                value_53 = _Cell(value_52)
                                _roots.operands[-1].append(value_53)
                                value_54 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_50, value_53)
                                _roots.operands[-1].append(value_54)
                                local_t2p_l20279_ac328a4dfd_54 = _roots.bind(_Cell(value_54))
                            with _roots.heap.statement_context:
                                value_56 = local_t2p_l20278_2a8f43f085_46.get()
                                _roots.operands[-1].append(value_56)
                                value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                                _roots.operands[-1].append(value_57)
                                value_58 = _Cell(value_57)
                                _roots.operands[-1].append(value_58)
                                value_59 = local_t2p_l20279_ac328a4dfd_54.get()
                                _roots.operands[-1].append(value_59)
                                value_60 = _storage._copy_37f69ecb266d05(value_59, False)
                                _roots.operands[-1].append(value_60)
                                value_61 = _Cell(value_60)
                                _roots.operands[-1].append(value_61)
                                value_62 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_58, value_61)
                                _roots.operands[-1].append(value_62)
                                local_t2p_l20280_b8320b18ca_62 = _roots.bind(_Cell(value_62))
                            value_64 = local_t2p_l20280_b8320b18ca_62.get()
                            _roots.operands[-1].append(value_64)
                            value_65 = _storage._copy_37f69ecb266d05(value_64, False)
                            _roots.operands[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _roots.operands[-1].append(value_66)
                            value_67 = local_t2p_l20278_2a8f43f085_46.get()
                            _roots.operands[-1].append(value_67)
                            value_68 = _storage._copy_37f69ecb266d05(value_67, False)
                            _roots.operands[-1].append(value_68)
                            value_69 = _Cell(value_68)
                            _roots.operands[-1].append(value_69)
                            value_70 = local_t2p_l20279_ac328a4dfd_54.get()
                            _roots.operands[-1].append(value_70)
                            value_71 = _storage._copy_37f69ecb266d05(value_70, False)
                            _roots.operands[-1].append(value_71)
                            value_72 = _Cell(value_71)
                            _roots.operands[-1].append(value_72)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_73 = local_t2p_l20275_d3b80bff27_1.get()
                                    _roots.operands[-1].append(value_73)
                                    value_74 = _Cell(value_73)
                                    _roots.operands[-1].append(value_74)
                                    value_75 = _Cell("settings_3265")
                                    _roots.operands[-1].append(value_75)
                                    value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_74, value_75)
                                    _roots.operands[-1].append(value_76)
                                    value_77 = _Cell(value_76)
                                    _roots.operands[-1].append(value_77)
                                    value_78 = _Cell("namespaces")
                                    _roots.operands[-1].append(value_78)
                                    value_79 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_77, value_78)
                                    _roots.operands[-1].append(value_79)
                                    value_80 = _Cell(value_79)
                                    _roots.operands[-1].append(value_80)
                                    value_81 = _roots.keep(_Vector([value_80], 1))
                                    local_t2p_l20281_c70bf653f9_81 = _roots.bind(_Cell(value_81))
                                value_83 = _roots.keep(local_t2p_l20281_c70bf653f9_81)
                                value_84 = _roots.keep(value_83)
                            value_85 = _Cell(value_84)
                            _roots.operands[-1].append(value_85)
                            value_86 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_66, value_69, value_72, value_85)
                            _roots.operands[-1].append(value_86)
                            value_87 = _roots.keep(value_86)
                        value_88 = _Cell(value_87)
                        _roots.operands[-1].append(value_88)
                        value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_88)
                        value_90 = _roots.keep(not (value_89))
                        value_91 = value_90
                        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_91,))
                        _roots.operands[-1].append(value_92)
                        value_41 = value_92
                    value_93 = _roots.keep(value_41)
                value_94 = _Cell(value_93)
                _roots.operands[-1].append(value_94)
                value_95 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_4, value_94)
            with _roots.heap.statement_context:
                value_96 = local_t2p_l20275_d3b80bff27_1.get()
                _roots.operands[-1].append(value_96)
                value_97 = _Cell(value_96)
                _roots.operands[-1].append(value_97)
                value_98 = local_t2p_l20274_1412f5f1a0_0.get()
                _roots.operands[-1].append(value_98)
                value_99 = _Cell(value_98)
                _roots.operands[-1].append(value_99)
                def value_100(capture0):
                    def invoke(argument1):
                        return unit_897e3c84135f.fn_welcome_backend_operations_t2p_async_324_c3a0531f83(state, capture0, _Cell(argument1))
                    def clone():
                        value_101 = capture0.get()
                        value_102 = _Cell(value_101)
                        return value_100(value_102)
                    return _Function(unit_897e3c84135f.fn_welcome_backend_operations_t2p_async_324_c3a0531f83, invoke, clone, state._function_code(unit_897e3c84135f.fn_welcome_backend_operations_t2p_async_324_c3a0531f83), (state, capture0,))
                value_103 = _roots.keep(value_100(value_99))
                value_104 = _Cell(value_103)
                _roots.operands[-1].append(value_104)
                value_105 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_97, value_104)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_324_9ef860043d = False
def fn_welcome_backend_operations_t2p_async_324_9ef860043d(state, local_t2p_l20294_d261da1891_0, local_t2p_l20295_ab5fb9f6b2_1) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_324_9ef860043d"
    global _linked_fn_welcome_backend_operations_t2p_async_324_9ef860043d, unit_0042dd30bf95, unit_978244ecfe9e, unit_a28d0c353178, unit_e82cb14f5374
    if not _linked_fn_welcome_backend_operations_t2p_async_324_9ef860043d:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_c as unit_0042dd30bf95
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_f as unit_e82cb14f5374
        _linked_fn_welcome_backend_operations_t2p_async_324_9ef860043d = True
    with state._heap.frame(state, (local_t2p_l20294_d261da1891_0, local_t2p_l20295_ab5fb9f6b2_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l20295_ab5fb9f6b2_1.get()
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
                        value_8 = local_t2p_l20295_ab5fb9f6b2_1.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = local_t2p_l20294_d261da1891_0.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1):
                                return unit_0042dd30bf95.fn_welcome_backend_operations_t2p_async_324_976f13e4a6(state, capture0, _Cell(argument1))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_0042dd30bf95.fn_welcome_backend_operations_t2p_async_324_976f13e4a6, invoke, clone, state._function_code(unit_0042dd30bf95.fn_welcome_backend_operations_t2p_async_324_976f13e4a6), (state, capture0,))
                        value_15 = _roots.keep(value_12(value_11))
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_9, value_16)
                else:
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l20295_ab5fb9f6b2_1.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l20294_d261da1891_0.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        def value_22(capture0):
                            def invoke(argument1):
                                return unit_e82cb14f5374.fn_welcome_backend_operations_t2p_async_324_7e2ad256a6(state, capture0, _Cell(argument1))
                            def clone():
                                value_23 = capture0.get()
                                value_24 = _Cell(value_23)
                                return value_22(value_24)
                            return _Function(unit_e82cb14f5374.fn_welcome_backend_operations_t2p_async_324_7e2ad256a6, invoke, clone, state._function_code(unit_e82cb14f5374.fn_welcome_backend_operations_t2p_async_324_7e2ad256a6), (state, capture0,))
                        value_25 = _roots.keep(value_22(value_21))
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_19, value_26)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_324_7408469ef4 = False
def fn_welcome_backend_operations_t2p_async_324_7408469ef4(state, local_t2p_l20310_7ebf2bc323_0, local_t2p_l20311_b59ef36713_1) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_324_7408469ef4"
    global _linked_fn_welcome_backend_operations_t2p_async_324_7408469ef4, unit_45f7db106220, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_324_7408469ef4:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_8 as unit_45f7db106220
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_324_7408469ef4 = True
    with state._heap.frame(state, (local_t2p_l20310_7ebf2bc323_0, local_t2p_l20311_b59ef36713_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l20311_b59ef36713_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l20310_7ebf2bc323_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_45f7db106220.fn_welcome_backend_operations_t2p_async_324_c34ad0f245(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_45f7db106220.fn_welcome_backend_operations_t2p_async_324_c34ad0f245, invoke, clone, state._function_code(unit_45f7db106220.fn_welcome_backend_operations_t2p_async_324_c34ad0f245), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_4, value_11)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_218_ae7248b0b2 = False
def fn_welcome_backend_operations_t2p_async_218_ae7248b0b2(state, local_t2p_l20447_93f76708fa_0, local_t2p_l20448_120970ca76_1, local_t2p_l20449_0e6372f502_2, local_t2p_l20450_9062fd4620_3) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_218_ae7248b0b2"
    global _linked_fn_welcome_backend_operations_t2p_async_218_ae7248b0b2, unit_0042dd30bf95, unit_232313f05355, unit_7b3fe7ddb961, unit_864ee1baa6b1, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_welcome_backend_operations_t2p_async_218_ae7248b0b2:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_c as unit_0042dd30bf95
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_9 as unit_864ee1baa6b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_welcome_backend_operations_t2p_async_218_ae7248b0b2 = True
    with state._heap.frame(state, (local_t2p_l20447_93f76708fa_0, local_t2p_l20448_120970ca76_1, local_t2p_l20449_0e6372f502_2, local_t2p_l20450_9062fd4620_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20450_9062fd4620_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_7():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_8 = _Cell("t2p_main_apps_desktop_src_welcome_backend_ts:1394")
                                                    _roots.operands[-1].append(value_8)
                                                    value_9 = _Cell("record")
                                                    _roots.operands[-1].append(value_9)
                                                    value_10 = _Cell(1.0)
                                                    _roots.operands[-1].append(value_10)
                                                    value_11 = _Cell("")
                                                    _roots.operands[-1].append(value_11)
                                                    value_12 = _Cell(True)
                                                    _roots.operands[-1].append(value_12)
                                                    value_13 = _Cell(True)
                                                    _roots.operands[-1].append(value_13)
                                                    def value_14():
                                                        def invoke(argument0, argument1, argument2, argument3):
                                                            return unit_0042dd30bf95.fn_welcome_backend_operations_t2p_call_t2p__12c55d08ee(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                        def clone():
                                                            return value_14()
                                                        return _Function(unit_0042dd30bf95.fn_welcome_backend_operations_t2p_call_t2p__12c55d08ee, invoke, clone, state._function_code(unit_0042dd30bf95.fn_welcome_backend_operations_t2p_call_t2p__12c55d08ee), (state, ))
                                                    value_15 = _roots.keep(value_14())
                                                    value_16 = _Cell(value_15)
                                                    _roots.operands[-1].append(value_16)
                                                    value_17 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_8, value_9, value_10, value_11, value_12, value_13, value_16)
                                                    _roots.operands[-1].append(value_17)
                                                    value_18 = _Cell(value_17)
                                                    _roots.operands[-1].append(value_18)
                                                    value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                                    _roots.operands[-1].append(value_19)
                                                    value_20 = _Cell(value_19)
                                                    _roots.operands[-1].append(value_20)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_21 = local_t2p_l20450_9062fd4620_3.get()
                                                            _roots.operands[-1].append(value_21)
                                                            value_22 = _Cell(value_21)
                                                            _roots.operands[-1].append(value_22)
                                                            value_23 = _Cell("envelope_2843")
                                                            _roots.operands[-1].append(value_23)
                                                            value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_22, value_23)
                                                            _roots.operands[-1].append(value_24)
                                                            value_25 = _Cell(value_24)
                                                            _roots.operands[-1].append(value_25)
                                                            value_26 = _roots.keep(_Vector([value_25], 1))
                                                            local_t2p_l20451_dbc4a51b83_26 = _roots.bind(_Cell(value_26))
                                                        value_28 = _roots.keep(local_t2p_l20451_dbc4a51b83_26)
                                                        value_29 = _roots.keep(value_28)
                                                    value_30 = _Cell(value_29)
                                                    _roots.operands[-1].append(value_30)
                                                    value_31 = _Cell("record")
                                                    _roots.operands[-1].append(value_31)
                                                    value_32 = _Cell(True)
                                                    _roots.operands[-1].append(value_32)
                                                    value_33 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_18, value_20, value_30, value_31, value_32)
                                                    _roots.operands[-1].append(value_33)
                                                    value_34 = _Cell(value_33)
                                                    _roots.operands[-1].append(value_34)
                                                    value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_34)
                                                    value_36 = _roots.keep(not (value_35))
                                                    value_37 = value_36
                                                    value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_37,))
                                                    _roots.operands[-1].append(value_38)
                                                    local_t2p_l20452_75eac0cf9e_38 = _roots.bind(_Cell(value_38))
                                                value_40 = local_t2p_l20452_75eac0cf9e_38.get()
                                                _roots.operands[-1].append(value_40)
                                                value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                                                _roots.operands[-1].append(value_41)
                                                value_42 = _Cell(value_41)
                                                _roots.operands[-1].append(value_42)
                                                value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_42)
                                                if value_43:
                                                    value_45 = local_t2p_l20452_75eac0cf9e_38.get()
                                                    _roots.operands[-1].append(value_45)
                                                    value_46 = _storage._copy_37f69ecb266d05(value_45, False)
                                                    _roots.operands[-1].append(value_46)
                                                    value_44 = value_46
                                                else:
                                                    value_47 = local_t2p_l20450_9062fd4620_3.get()
                                                    _roots.operands[-1].append(value_47)
                                                    value_48 = _Cell(value_47)
                                                    _roots.operands[-1].append(value_48)
                                                    value_49 = _Cell("envelope_2843")
                                                    _roots.operands[-1].append(value_49)
                                                    value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_48, value_49)
                                                    _roots.operands[-1].append(value_50)
                                                    value_51 = _Cell(value_50)
                                                    _roots.operands[-1].append(value_51)
                                                    value_52 = _Cell("type")
                                                    _roots.operands[-1].append(value_52)
                                                    value_53 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_51, value_52)
                                                    _roots.operands[-1].append(value_53)
                                                    value_54 = _Cell(value_53)
                                                    _roots.operands[-1].append(value_54)
                                                    value_55 = "server-response"
                                                    value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_55,))
                                                    _roots.operands[-1].append(value_56)
                                                    value_57 = _Cell(value_56)
                                                    _roots.operands[-1].append(value_57)
                                                    value_58 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_54, value_57)
                                                    value_59 = _roots.keep(not (value_58))
                                                    value_60 = value_59
                                                    value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_60,))
                                                    _roots.operands[-1].append(value_61)
                                                    value_44 = value_61
                                                value_62 = _roots.keep(value_44)
                                            return value_62
                                        value_63 = _roots.keep(value_7())
                                        local_t2p_l20453_3ca44e9247_63 = _roots.bind(_Cell(value_63))
                                    value_65 = local_t2p_l20453_3ca44e9247_63.get()
                                    _roots.operands[-1].append(value_65)
                                    value_66 = _storage._copy_37f69ecb266d05(value_65, False)
                                    _roots.operands[-1].append(value_66)
                                    value_67 = _Cell(value_66)
                                    _roots.operands[-1].append(value_67)
                                    value_68 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_67)
                                    if value_68:
                                        value_70 = local_t2p_l20453_3ca44e9247_63.get()
                                        _roots.operands[-1].append(value_70)
                                        value_71 = _storage._copy_37f69ecb266d05(value_70, False)
                                        _roots.operands[-1].append(value_71)
                                        value_69 = value_71
                                    else:
                                        value_72 = local_t2p_l20450_9062fd4620_3.get()
                                        _roots.operands[-1].append(value_72)
                                        value_73 = _Cell(value_72)
                                        _roots.operands[-1].append(value_73)
                                        value_74 = _Cell("envelope_2843")
                                        _roots.operands[-1].append(value_74)
                                        value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_73, value_74)
                                        _roots.operands[-1].append(value_75)
                                        value_76 = _Cell(value_75)
                                        _roots.operands[-1].append(value_76)
                                        value_77 = _Cell("rpcId")
                                        _roots.operands[-1].append(value_77)
                                        value_78 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_76, value_77)
                                        _roots.operands[-1].append(value_78)
                                        value_79 = _Cell(value_78)
                                        _roots.operands[-1].append(value_79)
                                        value_80 = local_t2p_l20450_9062fd4620_3.get()
                                        _roots.operands[-1].append(value_80)
                                        value_81 = _Cell(value_80)
                                        _roots.operands[-1].append(value_81)
                                        value_82 = _Cell("rpcId_2341")
                                        _roots.operands[-1].append(value_82)
                                        value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_81, value_82)
                                        _roots.operands[-1].append(value_83)
                                        value_84 = _Cell(value_83)
                                        _roots.operands[-1].append(value_84)
                                        value_85 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_79, value_84)
                                        value_86 = _roots.keep(not (value_85))
                                        value_87 = value_86
                                        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_87,))
                                        _roots.operands[-1].append(value_88)
                                        value_69 = value_88
                                    value_89 = _roots.keep(value_69)
                                local_t2p_l20454_2b6beda2ee_89 = _roots.bind(_Cell(value_89))
                            value_91 = local_t2p_l20454_2b6beda2ee_89.get()
                            _roots.operands[-1].append(value_91)
                            value_92 = _storage._copy_37f69ecb266d05(value_91, False)
                            _roots.operands[-1].append(value_92)
                            value_93 = _Cell(value_92)
                            _roots.operands[-1].append(value_93)
                            value_94 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_93)
                            if value_94:
                                value_96 = local_t2p_l20454_2b6beda2ee_89.get()
                                _roots.operands[-1].append(value_96)
                                value_97 = _storage._copy_37f69ecb266d05(value_96, False)
                                _roots.operands[-1].append(value_97)
                                value_95 = value_97
                            else:
                                value_98 = _Cell("t2p_main_apps_desktop_src_welcome_backend_ts:1394")
                                _roots.operands[-1].append(value_98)
                                value_99 = _Cell("record")
                                _roots.operands[-1].append(value_99)
                                value_100 = _Cell(1.0)
                                _roots.operands[-1].append(value_100)
                                value_101 = _Cell("")
                                _roots.operands[-1].append(value_101)
                                value_102 = _Cell(True)
                                _roots.operands[-1].append(value_102)
                                value_103 = _Cell(True)
                                _roots.operands[-1].append(value_103)
                                def value_104():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_0042dd30bf95.fn_welcome_backend_operations_t2p_call_t2p__12c55d08ee(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_104()
                                    return _Function(unit_0042dd30bf95.fn_welcome_backend_operations_t2p_call_t2p__12c55d08ee, invoke, clone, state._function_code(unit_0042dd30bf95.fn_welcome_backend_operations_t2p_call_t2p__12c55d08ee), (state, ))
                                value_105 = _roots.keep(value_104())
                                value_106 = _Cell(value_105)
                                _roots.operands[-1].append(value_106)
                                value_107 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleSourceCallable_59_2dfecbb083(state, value_98, value_99, value_100, value_101, value_102, value_103, value_106)
                                _roots.operands[-1].append(value_107)
                                value_108 = _Cell(value_107)
                                _roots.operands[-1].append(value_108)
                                value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                                _roots.operands[-1].append(value_109)
                                value_110 = _Cell(value_109)
                                _roots.operands[-1].append(value_110)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_111 = local_t2p_l20450_9062fd4620_3.get()
                                        _roots.operands[-1].append(value_111)
                                        value_112 = _Cell(value_111)
                                        _roots.operands[-1].append(value_112)
                                        value_113 = _Cell("envelope_2843")
                                        _roots.operands[-1].append(value_113)
                                        value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_112, value_113)
                                        _roots.operands[-1].append(value_114)
                                        value_115 = _Cell(value_114)
                                        _roots.operands[-1].append(value_115)
                                        value_116 = _Cell("result")
                                        _roots.operands[-1].append(value_116)
                                        value_117 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_115, value_116)
                                        _roots.operands[-1].append(value_117)
                                        value_118 = _Cell(value_117)
                                        _roots.operands[-1].append(value_118)
                                        value_119 = _roots.keep(_Vector([value_118], 1))
                                        local_t2p_l20455_e87d93d262_119 = _roots.bind(_Cell(value_119))
                                    value_121 = _roots.keep(local_t2p_l20455_e87d93d262_119)
                                    value_122 = _roots.keep(value_121)
                                value_123 = _Cell(value_122)
                                _roots.operands[-1].append(value_123)
                                value_124 = _Cell("record")
                                _roots.operands[-1].append(value_124)
                                value_125 = _Cell(True)
                                _roots.operands[-1].append(value_125)
                                value_126 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_108, value_110, value_123, value_124, value_125)
                                _roots.operands[-1].append(value_126)
                                value_127 = _Cell(value_126)
                                _roots.operands[-1].append(value_127)
                                value_128 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_127)
                                value_129 = _roots.keep(not (value_128))
                                value_130 = value_129
                                value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_130,))
                                _roots.operands[-1].append(value_131)
                                value_95 = value_131
                            value_132 = _roots.keep(value_95)
                        local_t2p_l20456_0327400c70_132 = _roots.bind(_Cell(value_132))
                    value_134 = local_t2p_l20456_0327400c70_132.get()
                    _roots.operands[-1].append(value_134)
                    value_135 = _storage._copy_37f69ecb266d05(value_134, False)
                    _roots.operands[-1].append(value_135)
                    value_136 = _Cell(value_135)
                    _roots.operands[-1].append(value_136)
                    value_137 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_136)
                    if value_137:
                        value_139 = local_t2p_l20456_0327400c70_132.get()
                        _roots.operands[-1].append(value_139)
                        value_140 = _storage._copy_37f69ecb266d05(value_139, False)
                        _roots.operands[-1].append(value_140)
                        value_138 = value_140
                    else:
                        value_141 = local_t2p_l20450_9062fd4620_3.get()
                        _roots.operands[-1].append(value_141)
                        value_142 = _Cell(value_141)
                        _roots.operands[-1].append(value_142)
                        value_143 = _Cell("envelope_2843")
                        _roots.operands[-1].append(value_143)
                        value_144 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_142, value_143)
                        _roots.operands[-1].append(value_144)
                        value_145 = _Cell(value_144)
                        _roots.operands[-1].append(value_145)
                        value_146 = _Cell("result")
                        _roots.operands[-1].append(value_146)
                        value_147 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_145, value_146)
                        _roots.operands[-1].append(value_147)
                        value_148 = _Cell(value_147)
                        _roots.operands[-1].append(value_148)
                        value_149 = _Cell("ok")
                        _roots.operands[-1].append(value_149)
                        value_150 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_148, value_149)
                        _roots.operands[-1].append(value_150)
                        value_151 = _Cell(value_150)
                        _roots.operands[-1].append(value_151)
                        value_152 = True
                        value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_152,))
                        _roots.operands[-1].append(value_153)
                        value_154 = _Cell(value_153)
                        _roots.operands[-1].append(value_154)
                        value_155 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_151, value_154)
                        value_156 = _roots.keep(not (value_155))
                        value_157 = value_156
                        value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_157,))
                        _roots.operands[-1].append(value_158)
                        value_138 = value_158
                    value_159 = _roots.keep(value_138)
                value_160 = _Cell(value_159)
                _roots.operands[-1].append(value_160)
                value_161 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_6, value_160)
            with _roots.heap.statement_context:
                value_162 = local_t2p_l20450_9062fd4620_3.get()
                _roots.operands[-1].append(value_162)
                value_163 = _Cell(value_162)
                _roots.operands[-1].append(value_163)
                value_164 = local_t2p_l20447_93f76708fa_0.get()
                _roots.operands[-1].append(value_164)
                value_165 = _storage._copy_37f69ecb266d05(value_164, False)
                _roots.operands[-1].append(value_165)
                value_166 = _Cell(value_165)
                _roots.operands[-1].append(value_166)
                value_167 = local_t2p_l20448_120970ca76_1.get()
                _roots.operands[-1].append(value_167)
                value_168 = _storage._copy_37f69ecb266d05(value_167, False)
                _roots.operands[-1].append(value_168)
                value_169 = _Cell(value_168)
                _roots.operands[-1].append(value_169)
                value_170 = local_t2p_l20449_0e6372f502_2.get()
                _roots.operands[-1].append(value_170)
                value_171 = _Cell(value_170)
                _roots.operands[-1].append(value_171)
                def value_172(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_864ee1baa6b1.fn_welcome_backend_operations_t2p_async_218_b1e2415d0a(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_173 = capture0.get()
                        value_174 = _storage._copy_37f69ecb266d05(value_173, True)
                        value_175 = _Cell(value_174)
                        value_176 = capture1.get()
                        value_177 = _storage._copy_37f69ecb266d05(value_176, True)
                        value_178 = _Cell(value_177)
                        value_179 = capture2.get()
                        value_180 = _Cell(value_179)
                        return value_172(value_175, value_178, value_180)
                    return _Function(unit_864ee1baa6b1.fn_welcome_backend_operations_t2p_async_218_b1e2415d0a, invoke, clone, state._function_code(unit_864ee1baa6b1.fn_welcome_backend_operations_t2p_async_218_b1e2415d0a), (state, capture0, capture1, capture2,))
                value_181 = _roots.keep(value_172(value_166, value_169, value_171))
                value_182 = _Cell(value_181)
                _roots.operands[-1].append(value_182)
                value_183 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_163, value_182)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_218_fcc7049237 = False
def fn_welcome_backend_operations_t2p_async_218_fcc7049237(state, local_t2p_l20487_f0cc997b59_0, local_t2p_l20488_9ac45b3798_1, local_t2p_l20489_b68de4553e_2, local_t2p_l20490_fb7b6755a1_3) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_218_fcc7049237"
    global _linked_fn_welcome_backend_operations_t2p_async_218_fcc7049237, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_218_fcc7049237:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_218_fcc7049237 = True
    with state._heap.frame(state, (local_t2p_l20487_f0cc997b59_0, local_t2p_l20488_9ac45b3798_1, local_t2p_l20489_b68de4553e_2, local_t2p_l20490_fb7b6755a1_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20490_fb7b6755a1_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20490_fb7b6755a1_3.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_6, value_10)
            return None
        except _Return as returned:
            return returned.value
