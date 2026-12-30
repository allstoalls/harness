# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_welcome_window_e88867765a = False
def fn_t2p_main_apps_desktop_src_welcome_window_e88867765a(state, local_t2p_l36372_cabab7a94a_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_e88867765a"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_e88867765a, unit_0471400225de, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_e88867765a:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_f as unit_0471400225de
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_e88867765a = True
    with state._heap.frame(state, (local_t2p_l36372_cabab7a94a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l36372_cabab7a94a_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return unit_0471400225de.fn_t2p_main_apps_desktop_src_welcome_window_d4f35c424c(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(unit_0471400225de.fn_t2p_main_apps_desktop_src_welcome_window_d4f35c424c, invoke, clone, state._function_code(unit_0471400225de.fn_t2p_main_apps_desktop_src_welcome_window_d4f35c424c), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(0.0)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_3, value_6, value_7)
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

_linked_fn_t2p_main_apps_desktop_src_welcome_window_d727650c76 = False
def fn_t2p_main_apps_desktop_src_welcome_window_d727650c76(state, local_t2p_l36403_8909a5ac44_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_d727650c76"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_d727650c76, unit_724c510fddfa, unit_a28d0c353178, unit_b2bd8b789688
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_d727650c76:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_2 as unit_724c510fddfa
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_e as unit_b2bd8b789688
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_d727650c76 = True
    with state._heap.frame(state, (local_t2p_l36403_8909a5ac44_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l36403_8909a5ac44_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_dd2c8c04f0(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_dd2c8c04f0, invoke, clone, state._function_code(unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_dd2c8c04f0), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushCatch_20221___53d7919f0e(state, value_3, value_6)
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
                value_8 = local_t2p_l36403_8909a5ac44_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke(argument0):
                        return unit_b2bd8b789688.fn_t2p_main_apps_desktop_src_welcome_window_46d70ed841(state, _Cell(argument0))
                    def clone():
                        return value_10()
                    return _Function(unit_b2bd8b789688.fn_t2p_main_apps_desktop_src_welcome_window_46d70ed841, invoke, clone, state._function_code(unit_b2bd8b789688.fn_t2p_main_apps_desktop_src_welcome_window_46d70ed841), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_12)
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

_linked_fn_t2p_main_apps_desktop_src_welcome_window_e60c6b12e3 = False
def fn_t2p_main_apps_desktop_src_welcome_window_e60c6b12e3(state, local_t2p_l36518_6599eaedef_0, local_t2p_l36519_c3d764771d_1, local_t2p_l36520_29ea9434b3_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_e60c6b12e3"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_e60c6b12e3, unit_69df59563998, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_e60c6b12e3:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_a as unit_69df59563998
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_e60c6b12e3 = True
    with state._heap.frame(state, (local_t2p_l36518_6599eaedef_0, local_t2p_l36519_c3d764771d_1, local_t2p_l36520_29ea9434b3_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l36520_29ea9434b3_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l36520_29ea9434b3_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("id_4881")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_10)
                value_12 = value_11
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = "string"
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_14, value_17)
                value_19 = not (value_18)
                value_20 = value_19
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_22)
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
                value_24 = local_t2p_l36520_29ea9434b3_2.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l36518_6599eaedef_0.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l36519_c3d764771d_1.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                def value_30(capture0, capture1):
                    def invoke(argument2):
                        return unit_69df59563998.fn_t2p_main_apps_desktop_src_welcome_window_91eff43be4(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_31 = capture0.get()
                        value_32 = _Cell(value_31)
                        value_33 = capture1.get()
                        value_34 = _Cell(value_33)
                        return value_30(value_32, value_34)
                    return _Function(unit_69df59563998.fn_t2p_main_apps_desktop_src_welcome_window_91eff43be4, invoke, clone, state._function_code(unit_69df59563998.fn_t2p_main_apps_desktop_src_welcome_window_91eff43be4), (state, capture0, capture1,))
                value_35 = _roots.keep(value_30(value_27, value_29))
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_36)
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

_linked_fn_t2p_main_apps_desktop_src_welcome_window_cac26fcebb = False
def fn_t2p_main_apps_desktop_src_welcome_window_cac26fcebb(state, local_t2p_l36761_13c37869f0_0, local_t2p_l36762_902e03c719_1, local_t2p_l36763_fa946036b5_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_cac26fcebb"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_cac26fcebb, unit_14f30558c94e, unit_803c31a50557, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_cac26fcebb:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_6 as unit_14f30558c94e
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_3 as unit_803c31a50557
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_cac26fcebb = True
    with state._heap.frame(state, (local_t2p_l36761_13c37869f0_0, local_t2p_l36762_902e03c719_1, local_t2p_l36763_fa946036b5_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l36763_fa946036b5_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_7)
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l36763_fa946036b5_2.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l36761_13c37869f0_0.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l36762_902e03c719_1.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        def value_15(capture0, capture1):
                            def invoke(argument2):
                                return unit_14f30558c94e.fn_t2p_main_apps_desktop_src_welcome_window_15712065c7(state, capture0, capture1, _Cell(argument2))
                            def clone():
                                value_16 = capture0.get()
                                value_17 = _Cell(value_16)
                                value_18 = capture1.get()
                                value_19 = _Cell(value_18)
                                return value_15(value_17, value_19)
                            return _Function(unit_14f30558c94e.fn_t2p_main_apps_desktop_src_welcome_window_15712065c7, invoke, clone, state._function_code(unit_14f30558c94e.fn_t2p_main_apps_desktop_src_welcome_window_15712065c7), (state, capture0, capture1,))
                        value_20 = _roots.keep(value_15(value_12, value_14))
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_21)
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
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l36763_fa946036b5_2.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l36761_13c37869f0_0.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l36762_902e03c719_1.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        def value_29(capture0, capture1):
                            def invoke(argument2):
                                return unit_803c31a50557.fn_t2p_main_apps_desktop_src_welcome_window_96d966f3d0(state, capture0, capture1, _Cell(argument2))
                            def clone():
                                value_30 = capture0.get()
                                value_31 = _Cell(value_30)
                                value_32 = capture1.get()
                                value_33 = _Cell(value_32)
                                return value_29(value_31, value_33)
                            return _Function(unit_803c31a50557.fn_t2p_main_apps_desktop_src_welcome_window_96d966f3d0, invoke, clone, state._function_code(unit_803c31a50557.fn_t2p_main_apps_desktop_src_welcome_window_96d966f3d0), (state, capture0, capture1,))
                        value_34 = _roots.keep(value_29(value_26, value_28))
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_24, value_35)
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

_linked_fn_t2p_main_apps_desktop_src_welcome_window_042e48b704 = False
def fn_t2p_main_apps_desktop_src_welcome_window_042e48b704(state, local_t2p_l36861_ac4b81cfd0_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_042e48b704"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_042e48b704, unit_a28d0c353178, unit_b874a295ff45
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_042e48b704:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_1 as unit_b874a295ff45
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_042e48b704 = True
    with state._heap.frame(state, (local_t2p_l36861_ac4b81cfd0_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l36861_ac4b81cfd0_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("assertSender_3048")
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l36861_ac4b81cfd0_0.get()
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
                value_10 = local_t2p_l36861_ac4b81cfd0_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_b874a295ff45.fn_t2p_main_apps_desktop_src_welcome_window_51f9f71e49(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_b874a295ff45.fn_t2p_main_apps_desktop_src_welcome_window_51f9f71e49, invoke, clone, state._function_code(unit_b874a295ff45.fn_t2p_main_apps_desktop_src_welcome_window_51f9f71e49), (state, ))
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

_linked_fn_t2p_main_apps_desktop_src_welcome_window_4038f07d86 = False
def fn_t2p_main_apps_desktop_src_welcome_window_4038f07d86(state, local_t2p_l36877_aa2f1efe6d_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_4038f07d86"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_4038f07d86, unit_724c510fddfa, unit_a28d0c353178, unit_ca9fd11e9478, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_4038f07d86:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_2 as unit_724c510fddfa
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src import welcome_window_3bfa9fd6ed as unit_ca9fd11e9478
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_4038f07d86 = True
    with state._heap.frame(state, (local_t2p_l36877_aa2f1efe6d_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2 = local_t2p_l36877_aa2f1efe6d_0.get()
                            _stmt_stack[-1].append(value_2)
                            value_3 = _Cell(value_2)
                            _stmt_stack[-1].append(value_3)
                            value_4 = _Cell("disposeHandlers_2609")
                            _stmt_stack[-1].append(value_4)
                            value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, value_4)
                            _stmt_stack[-1].append(value_5)
                            local_t2p_l36878_ece4e031a2_5 = value_5
                            _roots.scopes[-1].append(local_t2p_l36878_ece4e031a2_5)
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
                            value_7 = state.global_t2p_main_apps_desktop_src_welcome_window_6677ea32a5.get()
                            _stmt_stack[-1].append(value_7)
                            value_8 = _Cell(value_7)
                            _stmt_stack[-1].append(value_8)
                            value_9 = local_t2p_l36878_ece4e031a2_5
                            value_10 = _storage._copy_722c8d56560652(value_9, False)
                            _stmt_stack[-1].append(value_10)
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell(False)
                            _stmt_stack[-1].append(value_12)
                            value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleAssign_8091____8a03ad5090(state, value_8, value_11, value_12)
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
                        value_14 = local_t2p_l36878_ece4e031a2_5
                        value_15 = _storage._copy_722c8d56560652(value_14, False)
                        _stmt_stack[-1].append(value_15)
                        value_16 = value_15
                    value_17 = _roots.keep(value_16)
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
                value_18 = local_t2p_l36877_aa2f1efe6d_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                def value_20():
                    def invoke(argument0):
                        return unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_59c89a192b(state, _Cell(argument0))
                    def clone():
                        return value_20()
                    return _Function(unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_59c89a192b, invoke, clone, state._function_code(unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_59c89a192b), (state, ))
                value_21 = _roots.keep(value_20())
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_22)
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
