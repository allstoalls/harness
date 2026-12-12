# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_3ab1f5e4d6 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_3ab1f5e4d6(state, local_t2p_l21296_5b967c2834_0, local_t2p_l21297_9300741c50_1):
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_3ab1f5e4d6"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_3ab1f5e4d6, unit_8bbb157562b1, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_3ab1f5e4d6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_3ab1f5e4d6 = True
    with state._heap.frame(state, (local_t2p_l21296_5b967c2834_0, local_t2p_l21297_9300741c50_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21297_9300741c50_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("reported")
                _roots.operands[-1].append(value_6)
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            try:
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_8)
                return value_8
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_3dee29829e = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_3dee29829e(state, local_t2p_l21358_74061dec13_0, local_t2p_l21359_d8999e3ad0_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_3dee29829e"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_3dee29829e, unit_8374fdf7fdd7, unit_a28d0c353178, unit_f5fe2feceb55
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_3dee29829e:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_2 as unit_8374fdf7fdd7
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_a as unit_f5fe2feceb55
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_3dee29829e = True
    with state._heap.frame(state, (local_t2p_l21358_74061dec13_0, local_t2p_l21359_d8999e3ad0_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21359_d8999e3ad0_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21358_74061dec13_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_8374fdf7fdd7.fn_t2p_main_apps_desktop_src_fatal_recovery_e79143cf73(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_8374fdf7fdd7.fn_t2p_main_apps_desktop_src_fatal_recovery_e79143cf73, invoke, clone, state._function_code(unit_8374fdf7fdd7.fn_t2p_main_apps_desktop_src_fatal_recovery_e79143cf73), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushCatch_11335___542c7ba3f0(state, value_4, value_11)
            with _roots.heap.statement_context:
                value_13 = local_t2p_l21359_d8999e3ad0_1.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l21358_74061dec13_0.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                def value_17(capture0):
                    def invoke(argument1):
                        return unit_f5fe2feceb55.fn_t2p_main_apps_desktop_src_fatal_recovery_2925781d05(state, capture0, _Cell(argument1))
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _Cell(value_18)
                        return value_17(value_19)
                    return _Function(unit_f5fe2feceb55.fn_t2p_main_apps_desktop_src_fatal_recovery_2925781d05, invoke, clone, state._function_code(unit_f5fe2feceb55.fn_t2p_main_apps_desktop_src_fatal_recovery_2925781d05), (state, capture0,))
                value_20 = _roots.keep(value_17(value_16))
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_14, value_21)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c1c1726cb7 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_c1c1726cb7(state, local_t2p_l21407_e3eda049bd_0, local_t2p_l21408_0333de8b45_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_c1c1726cb7"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c1c1726cb7, unit_232313f05355, unit_8374fdf7fdd7, unit_a28d0c353178, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c1c1726cb7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_2 as unit_8374fdf7fdd7
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c1c1726cb7 = True
    with state._heap.frame(state, (local_t2p_l21407_e3eda049bd_0, local_t2p_l21408_0333de8b45_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = _Cell("console")
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell(True)
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_3, value_4)
                        _roots.operands[-1].append(value_5)
                        local_t2p_l21409_6ed9f564c9_5 = _roots.bind(_Cell(value_5))
                    with _roots.heap.statement_context:
                        value_7 = local_t2p_l21409_6ed9f564c9_5.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = "error"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_10,))
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_9, value_12)
                        _roots.operands[-1].append(value_13)
                        local_t2p_l21410_268b0990fb_13 = _roots.bind(_Cell(value_13))
                    with _roots.heap.statement_context:
                        value_15 = local_t2p_l21409_6ed9f564c9_5.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l21410_268b0990fb_13.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_17, value_20)
                        _roots.operands[-1].append(value_21)
                        local_t2p_l21411_7ec8e83c68_21 = _roots.bind(_Cell(value_21))
                    value_23 = local_t2p_l21411_7ec8e83c68_21.get()
                    _roots.operands[-1].append(value_23)
                    value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                    _roots.operands[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _roots.operands[-1].append(value_25)
                    value_26 = local_t2p_l21409_6ed9f564c9_5.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                    _roots.operands[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _roots.operands[-1].append(value_28)
                    value_29 = local_t2p_l21410_268b0990fb_13.get()
                    _roots.operands[-1].append(value_29)
                    value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                    _roots.operands[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _roots.operands[-1].append(value_31)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_32 = "dsh desktop: could not reveal crash report"
                            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_32,))
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _roots.operands[-1].append(value_34)
                            value_35 = local_t2p_l21408_0333de8b45_1.get()
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell("failure_4983")
                            _roots.operands[-1].append(value_37)
                            value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_36, value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _roots.operands[-1].append(value_39)
                            value_40 = _roots.keep(_Vector([value_34, value_39], 2))
                            local_t2p_l21412_2b4a6179f9_40 = _roots.bind(_Cell(value_40))
                        value_42 = _roots.keep(local_t2p_l21412_2b4a6179f9_40)
                        value_43 = _roots.keep(value_42)
                    value_44 = _Cell(value_43)
                    _roots.operands[-1].append(value_44)
                    value_45 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_25, value_28, value_31, value_44)
                    _roots.operands[-1].append(value_45)
                    value_46 = _roots.keep(value_45)
            with _roots.heap.statement_context:
                value_47 = local_t2p_l21408_0333de8b45_1.get()
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = local_t2p_l21407_e3eda049bd_0.get()
                _roots.operands[-1].append(value_49)
                value_50 = _Cell(value_49)
                _roots.operands[-1].append(value_50)
                def value_51(capture0):
                    def invoke(argument1):
                        return unit_8374fdf7fdd7.fn_t2p_main_apps_desktop_src_fatal_recovery_c83aef54e8(state, capture0, _Cell(argument1))
                    def clone():
                        value_52 = capture0.get()
                        value_53 = _Cell(value_52)
                        return value_51(value_53)
                    return _Function(unit_8374fdf7fdd7.fn_t2p_main_apps_desktop_src_fatal_recovery_c83aef54e8, invoke, clone, state._function_code(unit_8374fdf7fdd7.fn_t2p_main_apps_desktop_src_fatal_recovery_c83aef54e8), (state, capture0,))
                value_54 = _roots.keep(value_51(value_50))
                value_55 = _Cell(value_54)
                _roots.operands[-1].append(value_55)
                value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_48, value_55)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_7a863e3d7d = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_7a863e3d7d(state, local_t2p_l21463_f4cb828c39_0, local_t2p_l21464_42da83383b_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_7a863e3d7d"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_7a863e3d7d, unit_a28d0c353178, unit_f08feb880a07
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_7a863e3d7d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_3 as unit_f08feb880a07
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_7a863e3d7d = True
    with state._heap.frame(state, (local_t2p_l21463_f4cb828c39_0, local_t2p_l21464_42da83383b_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21464_42da83383b_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21464_42da83383b_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l21463_f4cb828c39_0.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                def value_11(capture0):
                    def invoke(argument1):
                        return unit_f08feb880a07.fn_t2p_main_apps_desktop_src_fatal_recovery_6b55b23c06(state, capture0, _Cell(argument1))
                    def clone():
                        value_12 = capture0.get()
                        value_13 = _Cell(value_12)
                        return value_11(value_13)
                    return _Function(unit_f08feb880a07.fn_t2p_main_apps_desktop_src_fatal_recovery_6b55b23c06, invoke, clone, state._function_code(unit_f08feb880a07.fn_t2p_main_apps_desktop_src_fatal_recovery_6b55b23c06), (state, capture0,))
                value_14 = _roots.keep(value_11(value_10))
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2(state, value_4, value_8, value_15)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_76eaac3baf = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_76eaac3baf(state, local_t2p_l21508_61c0b474d5_0, local_t2p_l21509_0d6a08cd68_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_76eaac3baf"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_76eaac3baf, unit_27c4b0f4dc35, unit_978244ecfe9e, unit_a28d0c353178, unit_b266d8be5fbd
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_76eaac3baf:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_d as unit_27c4b0f4dc35
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_b as unit_b266d8be5fbd
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_76eaac3baf = True
    with state._heap.frame(state, (local_t2p_l21508_61c0b474d5_0, local_t2p_l21509_0d6a08cd68_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21509_0d6a08cd68_1.get()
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
                        value_8 = local_t2p_l21509_0d6a08cd68_1.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = local_t2p_l21508_61c0b474d5_0.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1):
                                return unit_27c4b0f4dc35.fn_t2p_main_apps_desktop_src_fatal_recovery_4e818ad373(state, capture0, _Cell(argument1))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_27c4b0f4dc35.fn_t2p_main_apps_desktop_src_fatal_recovery_4e818ad373, invoke, clone, state._function_code(unit_27c4b0f4dc35.fn_t2p_main_apps_desktop_src_fatal_recovery_4e818ad373), (state, capture0,))
                        value_15 = _roots.keep(value_12(value_11))
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_9, value_16)
                else:
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l21509_0d6a08cd68_1.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l21508_61c0b474d5_0.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        def value_22(capture0):
                            def invoke(argument1):
                                return unit_b266d8be5fbd.fn_t2p_main_apps_desktop_src_fatal_recovery_2903997625(state, capture0, _Cell(argument1))
                            def clone():
                                value_23 = capture0.get()
                                value_24 = _Cell(value_23)
                                return value_22(value_24)
                            return _Function(unit_b266d8be5fbd.fn_t2p_main_apps_desktop_src_fatal_recovery_2903997625, invoke, clone, state._function_code(unit_b266d8be5fbd.fn_t2p_main_apps_desktop_src_fatal_recovery_2903997625), (state, capture0,))
                        value_25 = _roots.keep(value_22(value_21))
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_19, value_26)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_1a44c133e6 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_1a44c133e6(state, local_t2p_l21510_676a3e82c4_0, local_t2p_l21511_9bd8ac7a27_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_1a44c133e6"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_1a44c133e6, unit_a28d0c353178, unit_e39819493e77
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_1a44c133e6:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_e as unit_e39819493e77
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_1a44c133e6 = True
    with state._heap.frame(state, (local_t2p_l21510_676a3e82c4_0, local_t2p_l21511_9bd8ac7a27_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21511_9bd8ac7a27_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21510_676a3e82c4_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_a4f0d0b089(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_a4f0d0b089, invoke, clone, state._function_code(unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_a4f0d0b089), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_4, value_11)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_48b1981a3c = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_48b1981a3c(state, local_t2p_l21512_4f4e61c6e7_0, local_t2p_l21513_017786e396_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_48b1981a3c"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_48b1981a3c, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_48b1981a3c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_48b1981a3c = True
    with state._heap.frame(state, (local_t2p_l21512_4f4e61c6e7_0, local_t2p_l21513_017786e396_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21513_017786e396_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21512_4f4e61c6e7_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return fn_t2p_main_apps_desktop_src_fatal_recovery_1a44c133e6(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(fn_t2p_main_apps_desktop_src_fatal_recovery_1a44c133e6, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_fatal_recovery_1a44c133e6), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_4, value_11)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_86bd6fa0e0 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_86bd6fa0e0(state, local_t2p_l21520_69ee3bc225_0, local_t2p_l21521_1d3bf315d7_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_86bd6fa0e0"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_86bd6fa0e0, unit_11b2ad7b2a50, unit_3e30e0bfa87c, unit_5f1acd6a945c, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_86bd6fa0e0:
        from harness._translated.units.apps.desktop.src import startup_error_a02ba205f5 as unit_11b2ad7b2a50
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_4 as unit_3e30e0bfa87c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_86bd6fa0e0 = True
    with state._heap.frame(state, (local_t2p_l21520_69ee3bc225_0, local_t2p_l21521_1d3bf315d7_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21521_1d3bf315d7_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = state.global_t2p_main_apps_desktop_src_startup_error__5db0a28dc0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("desktopErrorState")
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("desktopErrorState")
                _roots.operands[-1].append(value_8)
                value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_6, value_7, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_13 = local_t2p_l21521_1d3bf315d7_1.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell("error_3507")
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_14, value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = _roots.keep(_Vector([value_17], 1))
                        local_t2p_l21522_6468d05427_18 = _roots.bind(_Cell(value_18))
                    value_20 = _roots.keep(local_t2p_l21522_6468d05427_18)
                    value_21 = _roots.keep(value_20)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = _Cell("desktopErrorState")
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(True)
                _roots.operands[-1].append(value_24)
                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_10, value_12, value_22, value_23, value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell("message")
                _roots.operands[-1].append(value_27)
                value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_26, value_27)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_4, value_29)
            with _roots.heap.statement_context:
                value_31 = local_t2p_l21521_1d3bf315d7_1.get()
                _roots.operands[-1].append(value_31)
                value_32 = _Cell(value_31)
                _roots.operands[-1].append(value_32)
                value_33 = local_t2p_l21520_69ee3bc225_0.get()
                _roots.operands[-1].append(value_33)
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                def value_35(capture0):
                    def invoke(argument1):
                        return unit_3e30e0bfa87c.fn_t2p_main_apps_desktop_src_fatal_recovery_aaa9a47133(state, capture0, _Cell(argument1))
                    def clone():
                        value_36 = capture0.get()
                        value_37 = _Cell(value_36)
                        return value_35(value_37)
                    return _Function(unit_3e30e0bfa87c.fn_t2p_main_apps_desktop_src_fatal_recovery_aaa9a47133, invoke, clone, state._function_code(unit_3e30e0bfa87c.fn_t2p_main_apps_desktop_src_fatal_recovery_aaa9a47133), (state, capture0,))
                value_38 = _roots.keep(value_35(value_34))
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_32, value_39)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_ef5788e68e = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_ef5788e68e(state, local_t2p_l21560_73e5b4ecd6_0, local_t2p_l21561_f0c77628ec_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_ef5788e68e"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_ef5788e68e, unit_3d388330bb52, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_ef5788e68e:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_5 as unit_3d388330bb52
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_ef5788e68e = True
    with state._heap.frame(state, (local_t2p_l21560_73e5b4ecd6_0, local_t2p_l21561_f0c77628ec_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21561_f0c77628ec_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("source_3523")
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l21561_f0c77628ec_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_4, value_5, value_9)
            with _roots.heap.statement_context:
                value_11 = local_t2p_l21561_f0c77628ec_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21560_73e5b4ecd6_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_3d388330bb52.fn_t2p_main_apps_desktop_src_fatal_recovery_a1f1c00b0c(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_3d388330bb52.fn_t2p_main_apps_desktop_src_fatal_recovery_a1f1c00b0c, invoke, clone, state._function_code(unit_3d388330bb52.fn_t2p_main_apps_desktop_src_fatal_recovery_a1f1c00b0c), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_12, value_19)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_82ab95c3f1 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_82ab95c3f1(state, local_t2p_l21631_46a7c255bf_0, local_t2p_l21632_12d21b6ab0_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_82ab95c3f1"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_82ab95c3f1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_82ab95c3f1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_82ab95c3f1 = True
    with state._heap.frame(state, (local_t2p_l21631_46a7c255bf_0, local_t2p_l21632_12d21b6ab0_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21632_12d21b6ab0_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_9986____3ad9493402(state, value_4, value_6)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_5e81626ee5 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_5e81626ee5(state, local_t2p_l21642_ce1eba4c58_0, local_t2p_l21643_a8dd92f70f_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_5e81626ee5"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_5e81626ee5, unit_a28d0c353178, unit_bdbf9f860e48
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_5e81626ee5:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_7 as unit_bdbf9f860e48
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_5e81626ee5 = True
    with state._heap.frame(state, (local_t2p_l21642_ce1eba4c58_0, local_t2p_l21643_a8dd92f70f_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21643_a8dd92f70f_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21643_a8dd92f70f_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l21642_ce1eba4c58_0.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                def value_11(capture0):
                    def invoke(argument1):
                        return unit_bdbf9f860e48.fn_t2p_main_apps_desktop_src_fatal_recovery_5e60aa1f29(state, capture0, _Cell(argument1))
                    def clone():
                        value_12 = capture0.get()
                        value_13 = _Cell(value_12)
                        return value_11(value_13)
                    return _Function(unit_bdbf9f860e48.fn_t2p_main_apps_desktop_src_fatal_recovery_5e60aa1f29, invoke, clone, state._function_code(unit_bdbf9f860e48.fn_t2p_main_apps_desktop_src_fatal_recovery_5e60aa1f29), (state, capture0,))
                value_14 = _roots.keep(value_11(value_10))
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2(state, value_4, value_8, value_15)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_604f3c1f8e = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_604f3c1f8e(state):
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_604f3c1f8e"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_604f3c1f8e, unit_b79ceab37471
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_604f3c1f8e:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_f as unit_b79ceab37471
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_604f3c1f8e = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_b79ceab37471.fn_t2p_main_apps_desktop_src_fatal_recovery_b848c15121(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
