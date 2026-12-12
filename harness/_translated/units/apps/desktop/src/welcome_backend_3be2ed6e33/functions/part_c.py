# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_welcome_backend_operations_t2p_async_734_885ff11918 = False
def fn_welcome_backend_operations_t2p_async_734_885ff11918(state, local_t2p_l20224_81288524a9_0, local_t2p_l20225_c71e3c5bdf_1, local_t2p_l20226_074195660b_2) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_734_885ff11918"
    global _linked_fn_welcome_backend_operations_t2p_async_734_885ff11918, unit_51fda80c043a, unit_a28d0c353178, unit_c5fed1039dd5, unit_cfbfb135a3f7, unit_d79bc5f7d0bd
    if not _linked_fn_welcome_backend_operations_t2p_async_734_885ff11918:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_d as unit_cfbfb135a3f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_welcome_backend_operations_t2p_async_734_885ff11918 = True
    with state._heap.frame(state, (local_t2p_l20224_81288524a9_0, local_t2p_l20225_c71e3c5bdf_1, local_t2p_l20226_074195660b_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20226_074195660b_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_6 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                        _roots.operands[-1].append(value_6)
                        local_t2p_l20227_e3c157c67f_6 = _roots.bind(_Cell(value_6))
                    with _roots.heap.statement_context:
                        value_8 = local_t2p_l20227_e3c157c67f_6.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell("ok")
                        _roots.operands[-1].append(value_11)
                        value_12 = True
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_12,))
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_10, value_11, value_14)
                    value_16 = local_t2p_l20227_e3c157c67f_6.get()
                    _roots.operands[-1].append(value_16)
                    value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                    _roots.operands[-1].append(value_17)
                    value_18 = _roots.keep(value_17)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_19)
            with _roots.heap.statement_context:
                value_21 = local_t2p_l20226_074195660b_2.get()
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = local_t2p_l20224_81288524a9_0.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l20225_c71e3c5bdf_1.get()
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                def value_27(capture0, capture1):
                    def invoke(argument2):
                        return unit_cfbfb135a3f7.fn_welcome_backend_operations_t2p_async_734_5dd54d01d2(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_28 = capture0.get()
                        value_29 = _Cell(value_28)
                        value_30 = capture1.get()
                        value_31 = _Cell(value_30)
                        return value_27(value_29, value_31)
                    return _Function(unit_cfbfb135a3f7.fn_welcome_backend_operations_t2p_async_734_5dd54d01d2, invoke, clone, state._function_code(unit_cfbfb135a3f7.fn_welcome_backend_operations_t2p_async_734_5dd54d01d2), (state, capture0, capture1,))
                value_32 = _roots.keep(value_27(value_24, value_26))
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_22, value_33)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_call_t2p__12c55d08ee = False
def fn_welcome_backend_operations_t2p_call_t2p__12c55d08ee(state, local_t2p_l20317_db76a8660a_0, local_t2p_l20318_f7beef29be_1, local_t2p_l20319_4742f18ec5_2, local_t2p_l20320_fea8ddd6c7_3):
    "Generated function: fn_welcome_backend_operations_t2p_call_t2p__12c55d08ee"
    global _linked_fn_welcome_backend_operations_t2p_call_t2p__12c55d08ee, unit_0dbb823a3b2b, unit_978244ecfe9e
    if not _linked_fn_welcome_backend_operations_t2p_call_t2p__12c55d08ee:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_4 as unit_0dbb823a3b2b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_welcome_backend_operations_t2p_call_t2p__12c55d08ee = True
    with state._heap.frame(state, (local_t2p_l20317_db76a8660a_0, local_t2p_l20318_f7beef29be_1, local_t2p_l20319_4742f18ec5_2, local_t2p_l20320_fea8ddd6c7_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20318_f7beef29be_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l20320_fea8ddd6c7_3.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l20317_db76a8660a_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l20320_fea8ddd6c7_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_0dbb823a3b2b.fn_welcome_backend_operations_record_1394___08c46259de(state, value_7, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_324_976f13e4a6 = False
def fn_welcome_backend_operations_t2p_async_324_976f13e4a6(state, local_t2p_l20331_89b8213e23_0, local_t2p_l20332_74099dbe48_1) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_324_976f13e4a6"
    global _linked_fn_welcome_backend_operations_t2p_async_324_976f13e4a6, unit_51fda80c043a, unit_864ee1baa6b1, unit_8bbb157562b1, unit_a28d0c353178, unit_be1e21d1ef0d, unit_c5fed1039dd5
    if not _linked_fn_welcome_backend_operations_t2p_async_324_976f13e4a6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_9 as unit_864ee1baa6b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_welcome_backend_operations_t2p_async_324_976f13e4a6 = True
    with state._heap.frame(state, (local_t2p_l20331_89b8213e23_0, local_t2p_l20332_74099dbe48_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l20332_74099dbe48_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_5 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                        _roots.operands[-1].append(value_5)
                        local_t2p_l20333_83cb206a11_5 = _roots.bind(_Cell(value_5))
                    with _roots.heap.statement_context:
                        value_7 = local_t2p_l20333_83cb206a11_5.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell("settings")
                        _roots.operands[-1].append(value_10)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                _roots.operands[-1].append(value_11)
                                local_t2p_l20334_a416276bed_11 = _roots.bind(_Cell(value_11))
                            with _roots.heap.statement_context:
                                value_13 = local_t2p_l20334_a416276bed_11.get()
                                _roots.operands[-1].append(value_13)
                                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                                _roots.operands[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _roots.operands[-1].append(value_15)
                                value_16 = _Cell("namespaces")
                                _roots.operands[-1].append(value_16)
                                value_17 = local_t2p_l20332_74099dbe48_1.get()
                                _roots.operands[-1].append(value_17)
                                value_18 = _Cell(value_17)
                                _roots.operands[-1].append(value_18)
                                value_19 = _Cell("settings_3265")
                                _roots.operands[-1].append(value_19)
                                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_18, value_19)
                                _roots.operands[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _roots.operands[-1].append(value_21)
                                value_22 = _Cell("namespaces")
                                _roots.operands[-1].append(value_22)
                                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_21, value_22)
                                _roots.operands[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _roots.operands[-1].append(value_24)
                                value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_15, value_16, value_24)
                            value_26 = local_t2p_l20334_a416276bed_11.get()
                            _roots.operands[-1].append(value_26)
                            value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                            _roots.operands[-1].append(value_27)
                            value_28 = _roots.keep(value_27)
                        value_29 = _Cell(value_28)
                        _roots.operands[-1].append(value_29)
                        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_9, value_10, value_29)
                    with _roots.heap.statement_context:
                        value_31 = local_t2p_l20333_83cb206a11_5.get()
                        _roots.operands[-1].append(value_31)
                        value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                        _roots.operands[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _roots.operands[-1].append(value_33)
                        value_34 = _Cell("ref")
                        _roots.operands[-1].append(value_34)
                        value_35 = _Cell("undefined")
                        _roots.operands[-1].append(value_35)
                        value_36 = _Cell(True)
                        _roots.operands[-1].append(value_36)
                        value_37 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_35, value_36)
                        _roots.operands[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _roots.operands[-1].append(value_38)
                        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_33, value_34, value_38)
                    value_40 = local_t2p_l20333_83cb206a11_5.get()
                    _roots.operands[-1].append(value_40)
                    value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                    _roots.operands[-1].append(value_41)
                    value_42 = _roots.keep(value_41)
                value_43 = _Cell(value_42)
                _roots.operands[-1].append(value_43)
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_4, value_43)
            with _roots.heap.statement_context:
                value_45 = local_t2p_l20332_74099dbe48_1.get()
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = local_t2p_l20331_89b8213e23_0.get()
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                def value_49(capture0):
                    def invoke(argument1):
                        return unit_864ee1baa6b1.fn_welcome_backend_operations_t2p_async_324_d60778ad73(state, capture0, _Cell(argument1))
                    def clone():
                        value_50 = capture0.get()
                        value_51 = _Cell(value_50)
                        return value_49(value_51)
                    return _Function(unit_864ee1baa6b1.fn_welcome_backend_operations_t2p_async_324_d60778ad73, invoke, clone, state._function_code(unit_864ee1baa6b1.fn_welcome_backend_operations_t2p_async_324_d60778ad73), (state, capture0,))
                value_52 = _roots.keep(value_49(value_48))
                value_53 = _Cell(value_52)
                _roots.operands[-1].append(value_53)
                value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_46, value_53)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_218_45986ad43e = False
def fn_welcome_backend_operations_t2p_async_218_45986ad43e(state, local_t2p_l20478_017da56e64_0, local_t2p_l20479_614160a177_1, local_t2p_l20480_195bc611d6_2, local_t2p_l20481_967dfb7adb_3) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_218_45986ad43e"
    global _linked_fn_welcome_backend_operations_t2p_async_218_45986ad43e, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_218_45986ad43e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_218_45986ad43e = True
    with state._heap.frame(state, (local_t2p_l20478_017da56e64_0, local_t2p_l20479_614160a177_1, local_t2p_l20480_195bc611d6_2, local_t2p_l20481_967dfb7adb_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l20481_967dfb7adb_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20481_967dfb7adb_3.get()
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
