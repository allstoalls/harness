# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_5d71e443e8 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_5d71e443e8(state, local_t2p_l37205_84db524ee1_0, local_t2p_l37206_edf1827b72_1, local_t2p_l37207_d34198dd1a_2, local_t2p_l37208_0746d37d8c_3) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_5d71e443e8"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_5d71e443e8, unit_1e91cc601b85, unit_a28d0c353178
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_5d71e443e8:
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_5 as unit_1e91cc601b85
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_5d71e443e8 = True
    with state._heap.frame(state, (local_t2p_l37205_84db524ee1_0, local_t2p_l37206_edf1827b72_1, local_t2p_l37207_d34198dd1a_2, local_t2p_l37208_0746d37d8c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l37208_0746d37d8c_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l37205_84db524ee1_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l37206_edf1827b72_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l37207_d34198dd1a_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                def value_16(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_1e91cc601b85.fn_t2p_main__desktop_bindings_window_ts_t2p_38ee3efde9(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_17 = capture0.get()
                        value_18 = _storage._copy_722c8d56560652(value_17, True)
                        value_19 = _Cell(value_18)
                        value_20 = capture1.get()
                        value_21 = _storage._copy_722c8d56560652(value_20, True)
                        value_22 = _Cell(value_21)
                        value_23 = capture2.get()
                        value_24 = _storage._copy_722c8d56560652(value_23, True)
                        value_25 = _Cell(value_24)
                        return value_16(value_19, value_22, value_25)
                    return _Function(unit_1e91cc601b85.fn_t2p_main__desktop_bindings_window_ts_t2p_38ee3efde9, invoke, clone, state._function_code(unit_1e91cc601b85.fn_t2p_main__desktop_bindings_window_ts_t2p_38ee3efde9), (state, capture0, capture1, capture2,))
                value_26 = _roots.keep(value_16(value_9, value_12, value_15))
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_27)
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_0ba4653184 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_0ba4653184(state, local_t2p_l37246_dbe798bdbc_0, local_t2p_l37247_11c4e27dd7_1, local_t2p_l37248_486f6ae22a_2, local_t2p_l37249_682b2f1638_3) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_0ba4653184"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_0ba4653184, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_0ba4653184:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_0ba4653184 = True
    with state._heap.frame(state, (local_t2p_l37246_dbe798bdbc_0, local_t2p_l37247_11c4e27dd7_1, local_t2p_l37248_486f6ae22a_2, local_t2p_l37249_682b2f1638_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l37249_682b2f1638_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_6, value_8)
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_10aa74ac5a = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_10aa74ac5a(state, local_t2p_l37407_8fd013ff0b_0, local_t2p_l37408_e8dc3f03f4_1, local_t2p_l37409_4398bb7280_2, local_t2p_l37410_6401a7eeef_3, local_t2p_l37411_818e4213c6_4):
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_10aa74ac5a"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_10aa74ac5a, unit_51fda80c043a, unit_a28d0c353178, unit_cddd78860b9d
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_10aa74ac5a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_d as unit_cddd78860b9d
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_10aa74ac5a = True
    with state._heap.frame(state, (local_t2p_l37407_8fd013ff0b_0, local_t2p_l37408_e8dc3f03f4_1, local_t2p_l37409_4398bb7280_2, local_t2p_l37410_6401a7eeef_3, local_t2p_l37411_818e4213c6_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l37410_6401a7eeef_3.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l37411_818e4213c6_4.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l37412_67726521e4_11 = value_11
                _roots.scopes[-1].append(local_t2p_l37412_67726521e4_11)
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
                value_13 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_15 = local_t2p_l37412_67726521e4_11
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell("@t2:async:1869:1875:parameterInput")
                            _stmt_stack[-1].append(value_17)
                            value_18 = local_t2p_l37411_818e4213c6_4.get()
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(0.0)
                            _stmt_stack[-1].append(value_20)
                            value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_16, value_17, value_22)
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
                            value_24 = local_t2p_l37412_67726521e4_11
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell("apiKey_1869")
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell("apiKey")
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell(True)
                            _stmt_stack[-1].append(value_28)
                            value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_25, value_26, value_27, value_28)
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
                            value_30 = local_t2p_l37412_67726521e4_11
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = local_t2p_l37407_8fd013ff0b_0.get()
                            _stmt_stack[-1].append(value_32)
                            value_33 = _storage._copy_722c8d56560652(value_32, False)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l37408_e8dc3f03f4_1.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _storage._copy_722c8d56560652(value_35, False)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = local_t2p_l37409_4398bb7280_2.get()
                            _stmt_stack[-1].append(value_38)
                            value_39 = _storage._copy_722c8d56560652(value_38, False)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            def value_41(capture0, capture1, capture2):
                                def invoke(argument3):
                                    return unit_cddd78860b9d.fn_t2p_main__desktop_bindings_window_ts_t2p_8b3eb4700a(state, capture0, capture1, capture2, _Cell(argument3))
                                def clone():
                                    value_42 = capture0.get()
                                    value_43 = _storage._copy_722c8d56560652(value_42, True)
                                    value_44 = _Cell(value_43)
                                    value_45 = capture1.get()
                                    value_46 = _storage._copy_722c8d56560652(value_45, True)
                                    value_47 = _Cell(value_46)
                                    value_48 = capture2.get()
                                    value_49 = _storage._copy_722c8d56560652(value_48, True)
                                    value_50 = _Cell(value_49)
                                    return value_41(value_44, value_47, value_50)
                                return _Function(unit_cddd78860b9d.fn_t2p_main__desktop_bindings_window_ts_t2p_8b3eb4700a, invoke, clone, state._function_code(unit_cddd78860b9d.fn_t2p_main__desktop_bindings_window_ts_t2p_8b3eb4700a), (state, capture0, capture1, capture2,))
                            value_51 = _roots.keep(value_41(value_34, value_37, value_40))
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_31, value_52)
                            _stmt_stack[-1].append(value_53)
                            raise _Return(value_53)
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
                    except _Thrown as value_14:
                        if value_14.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l37413_a752b64d03_53 = _roots.bind(_Cell(value_14.value))
                                _stmt_stack.append([])
                                try:
                                    value_55 = local_t2p_l37412_67726521e4_11
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = local_t2p_l37413_a752b64d03_53.get()
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _storage._copy_722c8d56560652(value_57, False)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_56, value_59)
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
                                    value_61 = local_t2p_l37412_67726521e4_11
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_62)
                                    _stmt_stack[-1].append(value_63)
                                    raise _Return(value_63)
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
                except BaseException as value_14:
                    value_13 = value_14
                if not isinstance(value_13, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_13):
                            pass
                    except BaseException as value_14:
                        value_13 = value_14
                if value_13 is not None:
                    raise value_13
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
