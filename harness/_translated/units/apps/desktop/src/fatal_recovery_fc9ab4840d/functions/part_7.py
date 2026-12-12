# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_0cd8518986 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_0cd8518986(state):
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_0cd8518986"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_0cd8518986, unit_11b2ad7b2a50, unit_98dc5857e65f
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_0cd8518986:
        from harness._translated.units.apps.desktop.src import startup_error_a02ba205f5 as unit_11b2ad7b2a50
        from harness._translated.units.apps.desktop.src import locale_ecc346b0ab as unit_98dc5857e65f
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_0cd8518986 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            try:
                value_1 = state.global_t2p_main_apps_desktop_src_locale_ts_t2p__0cb662b282.get()
                value_2 = _Cell(value_1)
                value_3 = state.global_t2p_main_apps_desktop_src_startup_error__5db0a28dc0.get()
                value_4 = _Cell(value_3)
                value_5 = _Vector([value_2, value_4], 2)
                local_t2p_l21289_0b07d490ee_5 = _roots.bind(_Cell(value_5))
            finally:
                _roots.heap.poll()
            try:
                value_7 = local_t2p_l21289_0b07d490ee_5
                _roots.operands[0].append(value_7)
                return value_7
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_11c096d12e = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_11c096d12e(state):
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_11c096d12e"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_11c096d12e, unit_5f1acd6a945c, unit_b266d8be5fbd
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_11c096d12e:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_b as unit_b266d8be5fbd
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_11c096d12e = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("formatDesktopMessage")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell("./locale.ts")
                _roots.operands[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_b266d8be5fbd.fn_t2p_main_apps_desktop_src_fatal_recovery_9046bef185(state)
                    def clone():
                        return value_3()
                    return _Function(unit_b266d8be5fbd.fn_t2p_main_apps_desktop_src_fatal_recovery_9046bef185, invoke, clone, state._function_code(unit_b266d8be5fbd.fn_t2p_main_apps_desktop_src_fatal_recovery_9046bef185), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_3adc80f51a(state, value_1, value_2, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("desktopErrorState")
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("./startup-error.ts")
                _roots.operands[-1].append(value_9)
                def value_10():
                    def invoke():
                        return fn_t2p_main_apps_desktop_src_fatal_recovery_1b7c05721a(state)
                    def clone():
                        return value_10()
                    return _Function(fn_t2p_main_apps_desktop_src_fatal_recovery_1b7c05721a, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_fatal_recovery_1b7c05721a), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_3adc80f51a(state, value_8, value_9, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _roots.keep(_Vector([value_7, value_14], 2))
                local_t2p_l21291_7cd5354a2d_15 = _roots.bind(_Cell(value_15))
            try:
                value_17 = local_t2p_l21291_7cd5354a2d_15
                _roots.operands[0].append(value_17)
                return value_17
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_1b7c05721a = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_1b7c05721a(state):
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_1b7c05721a"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_1b7c05721a, unit_11b2ad7b2a50
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_1b7c05721a:
        from harness._translated.units.apps.desktop.src import startup_error_a02ba205f5 as unit_11b2ad7b2a50
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_1b7c05721a = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_main_apps_desktop_src_startup_error__5db0a28dc0.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_435756a662 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_435756a662(state, local_t2p_l21394_cff5a592f1_0, local_t2p_l21395_d76d780375_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_435756a662"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_435756a662, unit_4ee3817c82d0, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_435756a662:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_9 as unit_4ee3817c82d0
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_435756a662 = True
    with state._heap.frame(state, (local_t2p_l21394_cff5a592f1_0, local_t2p_l21395_d76d780375_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21395_d76d780375_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21394_cff5a592f1_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_4ee3817c82d0.fn_t2p_main_apps_desktop_src_fatal_recovery_b0b5c69941(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_4ee3817c82d0.fn_t2p_main_apps_desktop_src_fatal_recovery_b0b5c69941, invoke, clone, state._function_code(unit_4ee3817c82d0.fn_t2p_main_apps_desktop_src_fatal_recovery_b0b5c69941), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_4, value_11)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_2a82fe65ee = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_2a82fe65ee(state, local_t2p_l21415_6eb5642183_0, local_t2p_l21416_8afc8f2332_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_2a82fe65ee"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_2a82fe65ee, unit_3d388330bb52, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_2a82fe65ee:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_5 as unit_3d388330bb52
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_2a82fe65ee = True
    with state._heap.frame(state, (local_t2p_l21415_6eb5642183_0, local_t2p_l21416_8afc8f2332_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21416_8afc8f2332_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("failure_4983")
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l21416_8afc8f2332_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_4, value_5, value_9)
            with _roots.heap.statement_context:
                value_11 = local_t2p_l21416_8afc8f2332_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21415_6eb5642183_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_3d388330bb52.fn_t2p_main_apps_desktop_src_fatal_recovery_a7581e1f29(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_3d388330bb52.fn_t2p_main_apps_desktop_src_fatal_recovery_a7581e1f29, invoke, clone, state._function_code(unit_3d388330bb52.fn_t2p_main_apps_desktop_src_fatal_recovery_a7581e1f29), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_12, value_19)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_1cc11ae2a5 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_1cc11ae2a5(state, local_t2p_l21434_2116b44444_0, local_t2p_l21435_7c5517f0be_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_1cc11ae2a5"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_1cc11ae2a5, unit_a28d0c353178, unit_e39819493e77
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_1cc11ae2a5:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_e as unit_e39819493e77
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_1cc11ae2a5 = True
    with state._heap.frame(state, (local_t2p_l21434_2116b44444_0, local_t2p_l21435_7c5517f0be_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21435_7c5517f0be_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21434_2116b44444_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_679c3b6b0c(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_679c3b6b0c, invoke, clone, state._function_code(unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_679c3b6b0c), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_4, value_11)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_1a918ba8ac = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_1a918ba8ac(state, local_t2p_l21440_3e79f0bf20_0, local_t2p_l21441_a7fbc43339_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_1a918ba8ac"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_1a918ba8ac, unit_3e30e0bfa87c, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_1a918ba8ac:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_4 as unit_3e30e0bfa87c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_1a918ba8ac = True
    with state._heap.frame(state, (local_t2p_l21440_3e79f0bf20_0, local_t2p_l21441_a7fbc43339_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21441_a7fbc43339_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21441_a7fbc43339_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l21440_3e79f0bf20_0.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                def value_11(capture0):
                    def invoke(argument1):
                        return unit_3e30e0bfa87c.fn_t2p_main_apps_desktop_src_fatal_recovery_c26e3bfd51(state, capture0, _Cell(argument1))
                    def clone():
                        value_12 = capture0.get()
                        value_13 = _Cell(value_12)
                        return value_11(value_13)
                    return _Function(unit_3e30e0bfa87c.fn_t2p_main_apps_desktop_src_fatal_recovery_c26e3bfd51, invoke, clone, state._function_code(unit_3e30e0bfa87c.fn_t2p_main_apps_desktop_src_fatal_recovery_c26e3bfd51), (state, capture0,))
                value_14 = _roots.keep(value_11(value_10))
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2(state, value_4, value_8, value_15)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_25954aa19f = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_25954aa19f(state, local_t2p_l21556_3f96a09070_0, local_t2p_l21557_572804d849_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_25954aa19f"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_25954aa19f, unit_8374fdf7fdd7, unit_8bbb157562b1, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_25954aa19f:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_2 as unit_8374fdf7fdd7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_25954aa19f = True
    with state._heap.frame(state, (local_t2p_l21556_3f96a09070_0, local_t2p_l21557_572804d849_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21557_572804d849_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21557_572804d849_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_3799____5b67156849(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("reported")
                _roots.operands[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_8, value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_4, value_11)
            with _roots.heap.statement_context:
                value_13 = local_t2p_l21557_572804d849_1.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l21556_3f96a09070_0.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                def value_17(capture0):
                    def invoke(argument1):
                        return unit_8374fdf7fdd7.fn_t2p_main_apps_desktop_src_fatal_recovery_e5fca2789f(state, capture0, _Cell(argument1))
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _Cell(value_18)
                        return value_17(value_19)
                    return _Function(unit_8374fdf7fdd7.fn_t2p_main_apps_desktop_src_fatal_recovery_e5fca2789f, invoke, clone, state._function_code(unit_8374fdf7fdd7.fn_t2p_main_apps_desktop_src_fatal_recovery_e5fca2789f), (state, capture0,))
                value_20 = _roots.keep(value_17(value_16))
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_14, value_21)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_8d609dd440 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_8d609dd440(state, local_t2p_l21577_44f331e7e5_0, local_t2p_l21578_1abc4ebe36_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_8d609dd440"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_8d609dd440, unit_51fda80c043a, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e39819493e77, unit_f3e69b8f1871
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_8d609dd440:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_e as unit_e39819493e77
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_8d609dd440 = True
    with state._heap.frame(state, (local_t2p_l21577_44f331e7e5_0, local_t2p_l21578_1abc4ebe36_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = local_t2p_l21578_1abc4ebe36_1.get()
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_3799____5b67156849(state, value_4)
                        _roots.operands[-1].append(value_5)
                        local_t2p_l21579_84060e022f_5 = _roots.bind(_Cell(value_5))
                    try:
                        value_7 = "reportState"
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_7,))
                        local_t2p_l21580_f649f6f9c6_8 = _roots.bind(_Cell(value_8))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                    _roots.operands[-1].append(value_10)
                                    local_t2p_l21581_413eb2a12f_10 = _roots.bind(_Cell(value_10))
                                with _roots.heap.statement_context:
                                    value_12 = local_t2p_l21581_413eb2a12f_10.get()
                                    _roots.operands[-1].append(value_12)
                                    value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                                    _roots.operands[-1].append(value_13)
                                    value_14 = _Cell(value_13)
                                    _roots.operands[-1].append(value_14)
                                    value_15 = _Cell("kind")
                                    _roots.operands[-1].append(value_15)
                                    value_16 = "failed"
                                    value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_16,))
                                    _roots.operands[-1].append(value_17)
                                    value_18 = _Cell(value_17)
                                    _roots.operands[-1].append(value_18)
                                    value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_14, value_15, value_18)
                                value_20 = local_t2p_l21581_413eb2a12f_10.get()
                                _roots.operands[-1].append(value_20)
                                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                                _roots.operands[-1].append(value_21)
                                value_22 = _roots.keep(value_21)
                            local_t2p_l21582_e0ad0cb479_22 = _roots.bind(_Cell(value_22))
                        with _roots.heap.statement_context:
                            value_24 = local_t2p_l21579_84060e022f_5.get()
                            _roots.operands[-1].append(value_24)
                            value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                            _roots.operands[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _roots.operands[-1].append(value_26)
                            value_27 = local_t2p_l21580_f649f6f9c6_8.get()
                            _roots.operands[-1].append(value_27)
                            value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                            _roots.operands[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _roots.operands[-1].append(value_29)
                            value_30 = local_t2p_l21582_e0ad0cb479_22.get()
                            _roots.operands[-1].append(value_30)
                            value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                            _roots.operands[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell(True)
                            _roots.operands[-1].append(value_33)
                            value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_26, value_29, value_32, value_33)
                        value_35 = local_t2p_l21582_e0ad0cb479_22.get()
                        _roots.operands[-1].append(value_35)
                        value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                        _roots.operands[-1].append(value_36)
                        value_37 = _roots.keep(value_36)
                    value_38 = _roots.keep(value_37)
            with _roots.heap.statement_context:
                value_39 = local_t2p_l21578_1abc4ebe36_1.get()
                _roots.operands[-1].append(value_39)
                value_40 = _Cell(value_39)
                _roots.operands[-1].append(value_40)
                value_41 = local_t2p_l21577_44f331e7e5_0.get()
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                def value_43(capture0):
                    def invoke(argument1):
                        return unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_6588ff6b98(state, capture0, _Cell(argument1))
                    def clone():
                        value_44 = capture0.get()
                        value_45 = _Cell(value_44)
                        return value_43(value_45)
                    return _Function(unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_6588ff6b98, invoke, clone, state._function_code(unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_6588ff6b98), (state, capture0,))
                value_46 = _roots.keep(value_43(value_42))
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_40, value_47)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_5e60aa1f29 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_5e60aa1f29(state, local_t2p_l21633_287ec48e56_0, local_t2p_l21634_72cd2baabc_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_5e60aa1f29"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_5e60aa1f29, unit_96dfa04f272c, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_5e60aa1f29:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_8 as unit_96dfa04f272c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_5e60aa1f29 = True
    with state._heap.frame(state, (local_t2p_l21633_287ec48e56_0, local_t2p_l21634_72cd2baabc_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21634_72cd2baabc_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21633_287ec48e56_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_96dfa04f272c.fn_t2p_main_apps_desktop_src_fatal_recovery_82ab95c3f1(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_96dfa04f272c.fn_t2p_main_apps_desktop_src_fatal_recovery_82ab95c3f1, invoke, clone, state._function_code(unit_96dfa04f272c.fn_t2p_main_apps_desktop_src_fatal_recovery_82ab95c3f1), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(0.0)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_10228____cf41715a02(state, value_4, value_11, value_12)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_f9ffa97b17 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_f9ffa97b17(state, local_t2p_l21683_5a66320f75_0, local_t2p_l21684_e07f9ba81d_1, local_t2p_l21685_cd4b421750_2):
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_f9ffa97b17"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_f9ffa97b17, unit_232313f05355, unit_51fda80c043a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_f9ffa97b17:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_f9ffa97b17 = True
    with state._heap.frame(state, (local_t2p_l21683_5a66320f75_0, local_t2p_l21684_e07f9ba81d_1, local_t2p_l21685_cd4b421750_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l21684_e07f9ba81d_1.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("operations")
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l21685_cd4b421750_2.get()
                _roots.operands[-1].append(value_8)
                value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSet_38872____e4c881573f(state, value_6, value_7, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l21684_e07f9ba81d_1.get()
                _roots.operands[-1].append(value_12)
                value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell("reported")
                _roots.operands[-1].append(value_15)
                value_16 = False
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_16,))
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = unit_232313f05355.fn_t2p_rt_core_ts_jsDefineClassField_31636__7db3ac1cb4(state, value_14, value_15, value_18)
            with _roots.heap.statement_context:
                value_20 = local_t2p_l21684_e07f9ba81d_1.get()
                _roots.operands[-1].append(value_20)
                value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell("reportState")
                _roots.operands[-1].append(value_23)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                        _roots.operands[-1].append(value_24)
                        local_t2p_l21686_41a79275ee_24 = _roots.bind(_Cell(value_24))
                    with _roots.heap.statement_context:
                        value_26 = local_t2p_l21686_41a79275ee_24.get()
                        _roots.operands[-1].append(value_26)
                        value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                        _roots.operands[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _roots.operands[-1].append(value_28)
                        value_29 = _Cell("kind")
                        _roots.operands[-1].append(value_29)
                        value_30 = "pending"
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_30,))
                        _roots.operands[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _roots.operands[-1].append(value_32)
                        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_28, value_29, value_32)
                    value_34 = local_t2p_l21686_41a79275ee_24.get()
                    _roots.operands[-1].append(value_34)
                    value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                    _roots.operands[-1].append(value_35)
                    value_36 = _roots.keep(value_35)
                value_37 = _Cell(value_36)
                _roots.operands[-1].append(value_37)
                value_38 = unit_232313f05355.fn_t2p_rt_core_ts_jsDefineClassField_31636__7db3ac1cb4(state, value_22, value_23, value_37)
            try:
                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_39)
                return value_39
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_b06e272fc6 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_b06e272fc6(state):
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_b06e272fc6"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_b06e272fc6, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_b06e272fc6:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_b06e272fc6 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("DesktopFatalRecovery")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(True)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_588083a58f = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_588083a58f(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_588083a58f"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_588083a58f, unit_b457f8ac08ad
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_588083a58f:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_1 as unit_b457f8ac08ad
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_588083a58f = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_b457f8ac08ad.fn_t2p_main_apps_desktop_src_fatal_recovery_3cbec38064(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
