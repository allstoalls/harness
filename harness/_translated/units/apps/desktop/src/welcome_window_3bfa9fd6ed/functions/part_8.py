# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_welcome_window_8c15ccf334 = False
def fn_t2p_main_apps_desktop_src_welcome_window_8c15ccf334(state, local_t2p_l36343_477de0a9f5_0, local_t2p_l36344_2769497bc1_1):
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_8c15ccf334"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_8c15ccf334, unit_0df8c66bf139, unit_51fda80c043a, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_8c15ccf334:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_4 as unit_0df8c66bf139
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_8c15ccf334 = True
    with state._heap.frame(state, (local_t2p_l36343_477de0a9f5_0, local_t2p_l36344_2769497bc1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l36343_477de0a9f5_0.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _storage._copy_722c8d56560652(value_3, False)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l36344_2769497bc1_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l36345_0d4d90221c_8 = value_8
                _roots.scopes[-1].append(local_t2p_l36345_0d4d90221c_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l36345_0d4d90221c_8
                            value_13 = _Cell(value_12)
                            _stmt_stack[-1].append(value_13)
                            value_14 = _Cell("@t2:async:2364:2385:parameterInput")
                            _stmt_stack[-1].append(value_14)
                            value_15 = local_t2p_l36344_2769497bc1_1.get()
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(0.0)
                            _stmt_stack[-1].append(value_17)
                            value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_13, value_14, value_19)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_21 = local_t2p_l36345_0d4d90221c_8
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell("@t2:async:2387:2416:parameterInput")
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l36344_2769497bc1_1.get()
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(1.0)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_25, value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_22, value_23, value_28)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_30 = local_t2p_l36345_0d4d90221c_8
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell("locale_2364")
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell("locale")
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(True)
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_31, value_32, value_33, value_34)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_36 = local_t2p_l36345_0d4d90221c_8
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell("operations_2387")
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell("operations")
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(True)
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_37, value_38, value_39, value_40)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_42 = local_t2p_l36345_0d4d90221c_8
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            def value_44():
                                def invoke(argument0):
                                    return unit_0df8c66bf139.fn_t2p_main_apps_desktop_src_welcome_window_99490809c2(state, _Cell(argument0))
                                def clone():
                                    return value_44()
                                return _Function(unit_0df8c66bf139.fn_t2p_main_apps_desktop_src_welcome_window_99490809c2, invoke, clone, state._function_code(unit_0df8c66bf139.fn_t2p_main_apps_desktop_src_welcome_window_99490809c2), (state, ))
                            value_45 = _roots.keep(value_44())
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_43, value_46)
                            _stmt_stack[-1].append(value_47)
                            raise _Return(value_47)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_11:
                        if value_11.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l36346_7b0568d260_47 = _roots.bind(_Cell(value_11.value))
                                _stmt_stack.append([])
                                try:
                                    value_49 = local_t2p_l36345_0d4d90221c_8
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = local_t2p_l36346_7b0568d260_47.get()
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _storage._copy_722c8d56560652(value_51, False)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_50, value_53)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_55 = local_t2p_l36345_0d4d90221c_8
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_56)
                                    _stmt_stack[-1].append(value_57)
                                    raise _Return(value_57)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                        else:
                            raise
                except BaseException as value_11:
                    value_10 = value_11
                if not isinstance(value_10, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_10):
                            pass
                    except BaseException as value_11:
                        value_10 = value_11
                if value_10 is not None:
                    raise value_10
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_cfef57b622 = False
def fn_t2p_main_apps_desktop_src_welcome_window_cfef57b622(state, local_t2p_l36455_2824d57192_0, local_t2p_l36456_d7114003f7_1, local_t2p_l36457_5a1595f1b6_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_cfef57b622"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_cfef57b622, unit_724c510fddfa, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_e99ee3ce0b9d
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_cfef57b622:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_2 as unit_724c510fddfa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_electron.runtime.units.runtime_source import electron_main_globals_fbd14a3b50 as unit_e99ee3ce0b9d
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_cfef57b622 = True
    with state._heap.frame(state, (local_t2p_l36455_2824d57192_0, local_t2p_l36456_d7114003f7_1, local_t2p_l36457_5a1595f1b6_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l36457_5a1595f1b6_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("Error")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_e99ee3ce0b9d.fn_t2p_rt_electron_main_globals_ts_jsElectr_cd6b28a843(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    try:
                        value_10 = "desktop welcome: invalid attempt"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        value_12 = _Cell(value_11)
                        value_13 = _Vector([value_12], 1)
                        local_t2p_l36458_beaad2d744_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l36458_beaad2d744_13)
                    value_16 = value_15
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_9, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l36457_5a1595f1b6_2.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l36455_2824d57192_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l36456_d7114003f7_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                def value_27(capture0, capture1):
                    def invoke(argument2):
                        return unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_64a84f2e76(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_28 = capture0.get()
                        value_29 = _Cell(value_28)
                        value_30 = capture1.get()
                        value_31 = _Cell(value_30)
                        return value_27(value_29, value_31)
                    return _Function(unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_64a84f2e76, invoke, clone, state._function_code(unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_64a84f2e76), (state, capture0, capture1,))
                value_32 = _roots.keep(value_27(value_24, value_26))
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_22, value_33)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_1c806763e9 = False
def fn_t2p_main_apps_desktop_src_welcome_window_1c806763e9(state, local_t2p_l36594_547d488615_0, local_t2p_l36595_9ee967afc3_1, local_t2p_l36596_7fcb0c49fd_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_1c806763e9"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_1c806763e9, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_b874a295ff45, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_1c806763e9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_1 as unit_b874a295ff45
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_1c806763e9 = True
    with state._heap.frame(state, (local_t2p_l36594_547d488615_0, local_t2p_l36595_9ee967afc3_1, local_t2p_l36596_7fcb0c49fd_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l36596_7fcb0c49fd_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l36594_547d488615_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l36597_eab731612b_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l36597_eab731612b_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l36597_eab731612b_8
                        value_11 = _storage._copy_722c8d56560652(value_10, False)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "skip"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l36598_b0db3ff0e4_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l36598_b0db3ff0e4_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l36597_eab731612b_8
                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l36598_b0db3ff0e4_16
                        value_22 = _storage._copy_722c8d56560652(value_21, False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_20, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l36599_0af92d536c_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l36599_0af92d536c_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l36599_0af92d536c_24
                    value_27 = _storage._copy_722c8d56560652(value_26, False)
                    _stmt_stack[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l36597_eab731612b_8
                    value_30 = _storage._copy_722c8d56560652(value_29, False)
                    _stmt_stack[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l36598_b0db3ff0e4_16
                    value_33 = _storage._copy_722c8d56560652(value_32, False)
                    _stmt_stack[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    with _roots.heap.scope_context:
                        try:
                            value_35 = _Vector([], 0)
                            local_t2p_l36600_2b9d4bb50c_35 = _roots.bind(_Cell(value_35))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_37 = _roots.keep(local_t2p_l36600_2b9d4bb50c_35)
                        value_38 = value_37
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_28, value_31, value_34, value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = value_40
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_42)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_44 = local_t2p_l36596_7fcb0c49fd_2.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l36594_547d488615_0.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l36595_9ee967afc3_1.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                def value_50(capture0, capture1):
                    def invoke(argument2):
                        return unit_b874a295ff45.fn_t2p_main_apps_desktop_src_welcome_window_9c2016dfa4(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_51 = capture0.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture1.get()
                        value_54 = _Cell(value_53)
                        return value_50(value_52, value_54)
                    return _Function(unit_b874a295ff45.fn_t2p_main_apps_desktop_src_welcome_window_9c2016dfa4, invoke, clone, state._function_code(unit_b874a295ff45.fn_t2p_main_apps_desktop_src_welcome_window_9c2016dfa4), (state, capture0, capture1,))
                value_55 = _roots.keep(value_50(value_47, value_49))
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_45, value_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_e6b2d3ac30 = False
def fn_t2p_main_apps_desktop_src_welcome_window_e6b2d3ac30(state, local_t2p_l36611_5e7282e3fc_0, local_t2p_l36612_51f1ec129a_1, local_t2p_l36613_a5ee4b947f_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_e6b2d3ac30"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_e6b2d3ac30, unit_69df59563998, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_e6b2d3ac30:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_a as unit_69df59563998
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_e6b2d3ac30 = True
    with state._heap.frame(state, (local_t2p_l36611_5e7282e3fc_0, local_t2p_l36612_51f1ec129a_1, local_t2p_l36613_a5ee4b947f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l36613_a5ee4b947f_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l36613_a5ee4b947f_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("@t2:async:4650:4655:parameterInput")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l36613_a5ee4b947f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l36611_5e7282e3fc_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l36612_51f1ec129a_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_69df59563998.fn_t2p_main_apps_desktop_src_welcome_window_d193fce988(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_69df59563998.fn_t2p_main_apps_desktop_src_welcome_window_d193fce988, invoke, clone, state._function_code(unit_69df59563998.fn_t2p_main_apps_desktop_src_welcome_window_d193fce988), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_db44ae56f4 = False
def fn_t2p_main_apps_desktop_src_welcome_window_db44ae56f4(state, local_t2p_l36712_25f1f9a1bd_0, local_t2p_l36713_da70160a5f_1, local_t2p_l36714_08ccead321_2, local_t2p_l36715_01c3e606ca_3):
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_db44ae56f4"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_db44ae56f4, unit_51fda80c043a, unit_a28d0c353178, unit_e67739e3bc52
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_db44ae56f4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_c as unit_e67739e3bc52
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_db44ae56f4 = True
    with state._heap.frame(state, (local_t2p_l36712_25f1f9a1bd_0, local_t2p_l36713_da70160a5f_1, local_t2p_l36714_08ccead321_2, local_t2p_l36715_01c3e606ca_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l36714_08ccead321_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l36715_01c3e606ca_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_7, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l36716_d6504e36e8_10 = value_10
                _roots.scopes[-1].append(local_t2p_l36716_d6504e36e8_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l36716_d6504e36e8_10
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = _Cell("@t2:async:4307:4312:parameterInput")
                            _stmt_stack[-1].append(value_16)
                            value_17 = local_t2p_l36715_01c3e606ca_3.get()
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(0.0)
                            _stmt_stack[-1].append(value_19)
                            value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_15, value_16, value_21)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_23 = local_t2p_l36716_d6504e36e8_10
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell("event_4307")
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell("event")
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(True)
                            _stmt_stack[-1].append(value_27)
                            value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_24, value_25, value_26, value_27)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_29 = local_t2p_l36716_d6504e36e8_10
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l36712_25f1f9a1bd_0.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l36713_da70160a5f_1.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            def value_35(capture0, capture1):
                                def invoke(argument2):
                                    return unit_e67739e3bc52.fn_t2p_main_apps_desktop_src_welcome_window_dbe55b9532(state, capture0, capture1, _Cell(argument2))
                                def clone():
                                    value_36 = capture0.get()
                                    value_37 = _Cell(value_36)
                                    value_38 = capture1.get()
                                    value_39 = _Cell(value_38)
                                    return value_35(value_37, value_39)
                                return _Function(unit_e67739e3bc52.fn_t2p_main_apps_desktop_src_welcome_window_dbe55b9532, invoke, clone, state._function_code(unit_e67739e3bc52.fn_t2p_main_apps_desktop_src_welcome_window_dbe55b9532), (state, capture0, capture1,))
                            value_40 = _roots.keep(value_35(value_32, value_34))
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_30, value_41)
                            _stmt_stack[-1].append(value_42)
                            raise _Return(value_42)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_13:
                        if value_13.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l36717_e205ec952f_42 = _roots.bind(_Cell(value_13.value))
                                _stmt_stack.append([])
                                try:
                                    value_44 = local_t2p_l36716_d6504e36e8_10
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = local_t2p_l36717_e205ec952f_42.get()
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _storage._copy_722c8d56560652(value_46, False)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_45, value_48)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_50 = local_t2p_l36716_d6504e36e8_10
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_51)
                                    _stmt_stack[-1].append(value_52)
                                    raise _Return(value_52)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_c2e2ba05d1 = False
def fn_t2p_main_apps_desktop_src_welcome_window_c2e2ba05d1(state, local_t2p_l36901_e6f1212cbf_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_c2e2ba05d1"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_c2e2ba05d1, unit_0e7b8e6c438b, unit_803c31a50557, unit_a28d0c353178, unit_ac2a4879f67a
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_c2e2ba05d1:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_7 as unit_0e7b8e6c438b
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_3 as unit_803c31a50557
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_c2e2ba05d1 = True
    with state._heap.frame(state, (local_t2p_l36901_e6f1212cbf_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l36901_e6f1212cbf_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("disposeHandlers")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l36901_e6f1212cbf_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("active_2587")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                def value_14(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_803c31a50557.fn_t2p_main_apps_desktop_src_welcome_window_4347d5d156(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _Cell(value_15)
                        return value_14(value_16)
                    return _Function(unit_803c31a50557.fn_t2p_main_apps_desktop_src_welcome_window_4347d5d156, invoke, clone, state._function_code(unit_803c31a50557.fn_t2p_main_apps_desktop_src_welcome_window_4347d5d156), (state, capture0,))
                value_17 = _roots.keep(value_14(value_13))
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_4, value_5, value_6, value_7, value_8, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l36901_e6f1212cbf_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                def value_24():
                    def invoke(argument0):
                        return unit_0e7b8e6c438b.fn_t2p_main_apps_desktop_src_welcome_window_4993c8e01d(state, _Cell(argument0))
                    def clone():
                        return value_24()
                    return _Function(unit_0e7b8e6c438b.fn_t2p_main_apps_desktop_src_welcome_window_4993c8e01d, invoke, clone, state._function_code(unit_0e7b8e6c438b.fn_t2p_main_apps_desktop_src_welcome_window_4993c8e01d), (state, ))
                value_25 = _roots.keep(value_24())
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_23, value_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_b1da6410c9 = False
def fn_t2p_main_apps_desktop_src_welcome_window_b1da6410c9(state, local_t2p_l36920_aa83cebddc_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_b1da6410c9"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_b1da6410c9, unit_a28d0c353178, unit_b874a295ff45
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_b1da6410c9:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_1 as unit_b874a295ff45
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_b1da6410c9 = True
    with state._heap.frame(state, (local_t2p_l36920_aa83cebddc_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l36920_aa83cebddc_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("locale_2364")
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l36920_aa83cebddc_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, value_4, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l36920_aa83cebddc_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_b874a295ff45.fn_t2p_main_apps_desktop_src_welcome_window_3be19fd22d(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_b874a295ff45.fn_t2p_main_apps_desktop_src_welcome_window_3be19fd22d, invoke, clone, state._function_code(unit_b874a295ff45.fn_t2p_main_apps_desktop_src_welcome_window_3be19fd22d), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
