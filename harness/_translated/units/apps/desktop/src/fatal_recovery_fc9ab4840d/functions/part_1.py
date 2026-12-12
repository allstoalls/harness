# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_dd06ee9bb7 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_dd06ee9bb7(state, local_t2p_l21309_d1ca077247_0, local_t2p_l21310_a9308b41fe_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_dd06ee9bb7"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_dd06ee9bb7, unit_11b2ad7b2a50, unit_4ee3817c82d0, unit_5f1acd6a945c, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_dd06ee9bb7:
        from harness._translated.units.apps.desktop.src import startup_error_a02ba205f5 as unit_11b2ad7b2a50
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_9 as unit_4ee3817c82d0
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_dd06ee9bb7 = True
    with state._heap.frame(state, (local_t2p_l21309_d1ca077247_0, local_t2p_l21310_a9308b41fe_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_3 = state.global_t2p_main_apps_desktop_src_startup_error__5db0a28dc0.get()
                            _roots.operands[-1].append(value_3)
                            value_4 = _Cell(value_3)
                            _roots.operands[-1].append(value_4)
                            value_5 = _Cell("desktopErrorState")
                            _roots.operands[-1].append(value_5)
                            value_6 = _Cell("desktopErrorState")
                            _roots.operands[-1].append(value_6)
                            value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_4, value_5, value_6)
                            _roots.operands[-1].append(value_7)
                            value_8 = _Cell(value_7)
                            _roots.operands[-1].append(value_8)
                            value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                            _roots.operands[-1].append(value_9)
                            value_10 = _Cell(value_9)
                            _roots.operands[-1].append(value_10)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_11 = local_t2p_l21310_a9308b41fe_1.get()
                                    _roots.operands[-1].append(value_11)
                                    value_12 = _Cell(value_11)
                                    _roots.operands[-1].append(value_12)
                                    value_13 = _Cell("failure_5522")
                                    _roots.operands[-1].append(value_13)
                                    value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_12, value_13)
                                    _roots.operands[-1].append(value_14)
                                    value_15 = _Cell(value_14)
                                    _roots.operands[-1].append(value_15)
                                    value_16 = _roots.keep(_Vector([value_15], 1))
                                    local_t2p_l21311_41df6932ca_16 = _roots.bind(_Cell(value_16))
                                value_18 = _roots.keep(local_t2p_l21311_41df6932ca_16)
                                value_19 = _roots.keep(value_18)
                            value_20 = _Cell(value_19)
                            _roots.operands[-1].append(value_20)
                            value_21 = _Cell("desktopErrorState")
                            _roots.operands[-1].append(value_21)
                            value_22 = _Cell(True)
                            _roots.operands[-1].append(value_22)
                            value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_8, value_10, value_20, value_21, value_22)
                            _roots.operands[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _roots.operands[-1].append(value_24)
                            value_25 = _Cell("message")
                            _roots.operands[-1].append(value_25)
                            value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_24, value_25)
                            _roots.operands[-1].append(value_26)
                            local_t2p_l21312_1fd012f656_26 = _roots.bind(_Cell(value_26))
                        with _roots.heap.statement_context:
                            value_28 = local_t2p_l21310_a9308b41fe_1.get()
                            _roots.operands[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _roots.operands[-1].append(value_29)
                            value_30 = _Cell("detail_3762")
                            _roots.operands[-1].append(value_30)
                            value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_3890____640a1c3648(state, value_29, value_30)
                            _roots.operands[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _roots.operands[-1].append(value_32)
                            value_33 = local_t2p_l21312_1fd012f656_26.get()
                            _roots.operands[-1].append(value_33)
                            value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _roots.operands[-1].append(value_35)
                            value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_32, value_35)
                        value_37 = local_t2p_l21312_1fd012f656_26.get()
                        _roots.operands[-1].append(value_37)
                        value_38 = _storage._copy_37f69ecb266d05(value_37, False)
                        _roots.operands[-1].append(value_38)
                        value_39 = _roots.keep(value_38)
                    value_40 = _roots.keep(value_39)
            with _roots.heap.statement_context:
                value_41 = local_t2p_l21310_a9308b41fe_1.get()
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(value_41)
                _roots.operands[-1].append(value_42)
                value_43 = local_t2p_l21309_d1ca077247_0.get()
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                def value_45(capture0):
                    def invoke(argument1):
                        return unit_4ee3817c82d0.fn_t2p_main_apps_desktop_src_fatal_recovery_d278864c9e(state, capture0, _Cell(argument1))
                    def clone():
                        value_46 = capture0.get()
                        value_47 = _Cell(value_46)
                        return value_45(value_47)
                    return _Function(unit_4ee3817c82d0.fn_t2p_main_apps_desktop_src_fatal_recovery_d278864c9e, invoke, clone, state._function_code(unit_4ee3817c82d0.fn_t2p_main_apps_desktop_src_fatal_recovery_d278864c9e), (state, capture0,))
                value_48 = _roots.keep(value_45(value_44))
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_42, value_49)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_7fbf796609 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_7fbf796609(state, local_t2p_l21368_ee13c2fc3e_0, local_t2p_l21369_ddc87840fa_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_7fbf796609"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_7fbf796609, unit_3e30e0bfa87c, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_7fbf796609:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_4 as unit_3e30e0bfa87c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_7fbf796609 = True
    with state._heap.frame(state, (local_t2p_l21368_ee13c2fc3e_0, local_t2p_l21369_ddc87840fa_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21369_ddc87840fa_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21368_ee13c2fc3e_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_3e30e0bfa87c.fn_t2p_main_apps_desktop_src_fatal_recovery_5a01e47cbf(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_3e30e0bfa87c.fn_t2p_main_apps_desktop_src_fatal_recovery_5a01e47cbf, invoke, clone, state._function_code(unit_3e30e0bfa87c.fn_t2p_main_apps_desktop_src_fatal_recovery_5a01e47cbf), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(0.0)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_10228____cf41715a02(state, value_4, value_11, value_12)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_02758c9682 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_02758c9682(state, local_t2p_l21436_f12b69e88d_0, local_t2p_l21437_6c6c09cae7_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_02758c9682"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_02758c9682, unit_3d388330bb52, unit_978244ecfe9e, unit_a28d0c353178, unit_bdbf9f860e48
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_02758c9682:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_5 as unit_3d388330bb52
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_7 as unit_bdbf9f860e48
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_02758c9682 = True
    with state._heap.frame(state, (local_t2p_l21436_f12b69e88d_0, local_t2p_l21437_6c6c09cae7_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21437_6c6c09cae7_1.get()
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
                        value_8 = local_t2p_l21437_6c6c09cae7_1.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = local_t2p_l21436_f12b69e88d_0.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1):
                                return unit_bdbf9f860e48.fn_t2p_main_apps_desktop_src_fatal_recovery_1cc11ae2a5(state, capture0, _Cell(argument1))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_bdbf9f860e48.fn_t2p_main_apps_desktop_src_fatal_recovery_1cc11ae2a5, invoke, clone, state._function_code(unit_bdbf9f860e48.fn_t2p_main_apps_desktop_src_fatal_recovery_1cc11ae2a5), (state, capture0,))
                        value_15 = _roots.keep(value_12(value_11))
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_9, value_16)
                else:
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l21437_6c6c09cae7_1.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l21436_f12b69e88d_0.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        def value_22(capture0):
                            def invoke(argument1):
                                return unit_3d388330bb52.fn_t2p_main_apps_desktop_src_fatal_recovery_75e6311aa7(state, capture0, _Cell(argument1))
                            def clone():
                                value_23 = capture0.get()
                                value_24 = _Cell(value_23)
                                return value_22(value_24)
                            return _Function(unit_3d388330bb52.fn_t2p_main_apps_desktop_src_fatal_recovery_75e6311aa7, invoke, clone, state._function_code(unit_3d388330bb52.fn_t2p_main_apps_desktop_src_fatal_recovery_75e6311aa7), (state, capture0,))
                        value_25 = _roots.keep(value_22(value_21))
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_19, value_26)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_08a5d01aec = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_08a5d01aec(state, local_t2p_l21484_be6349dc97_0, local_t2p_l21485_8b52db64c6_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_08a5d01aec"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_08a5d01aec, unit_4ee3817c82d0, unit_978244ecfe9e, unit_a28d0c353178, unit_fd4515f40dc6
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_08a5d01aec:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_9 as unit_4ee3817c82d0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_6 as unit_fd4515f40dc6
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_08a5d01aec = True
    with state._heap.frame(state, (local_t2p_l21484_be6349dc97_0, local_t2p_l21485_8b52db64c6_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21485_8b52db64c6_1.get()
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
                        value_8 = local_t2p_l21485_8b52db64c6_1.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = local_t2p_l21484_be6349dc97_0.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1):
                                return unit_fd4515f40dc6.fn_t2p_main_apps_desktop_src_fatal_recovery_2207a81ec9(state, capture0, _Cell(argument1))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_fd4515f40dc6.fn_t2p_main_apps_desktop_src_fatal_recovery_2207a81ec9, invoke, clone, state._function_code(unit_fd4515f40dc6.fn_t2p_main_apps_desktop_src_fatal_recovery_2207a81ec9), (state, capture0,))
                        value_15 = _roots.keep(value_12(value_11))
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_9, value_16)
                else:
                    with _roots.heap.statement_context:
                        value_18 = local_t2p_l21485_8b52db64c6_1.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l21484_be6349dc97_0.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        def value_22(capture0):
                            def invoke(argument1):
                                return unit_4ee3817c82d0.fn_t2p_main_apps_desktop_src_fatal_recovery_faf0da468d(state, capture0, _Cell(argument1))
                            def clone():
                                value_23 = capture0.get()
                                value_24 = _Cell(value_23)
                                return value_22(value_24)
                            return _Function(unit_4ee3817c82d0.fn_t2p_main_apps_desktop_src_fatal_recovery_faf0da468d, invoke, clone, state._function_code(unit_4ee3817c82d0.fn_t2p_main_apps_desktop_src_fatal_recovery_faf0da468d), (state, capture0,))
                        value_25 = _roots.keep(value_22(value_21))
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_19, value_26)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_61e9c2b864 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_61e9c2b864(state, local_t2p_l21566_4e8ce14f89_0, local_t2p_l21567_9af6fed8cd_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_61e9c2b864"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_61e9c2b864, unit_a28d0c353178, unit_b79ceab37471
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_61e9c2b864:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_f as unit_b79ceab37471
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_61e9c2b864 = True
    with state._heap.frame(state, (local_t2p_l21566_4e8ce14f89_0, local_t2p_l21567_9af6fed8cd_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21567_9af6fed8cd_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21567_9af6fed8cd_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("@t2:async:3507:3521:parameterInput")
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_4, value_9)
            with _roots.heap.statement_context:
                value_11 = local_t2p_l21567_9af6fed8cd_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21566_4e8ce14f89_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_b79ceab37471.fn_t2p_main_apps_desktop_src_fatal_recovery_a1e62393b9(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_b79ceab37471.fn_t2p_main_apps_desktop_src_fatal_recovery_a1e62393b9, invoke, clone, state._function_code(unit_b79ceab37471.fn_t2p_main_apps_desktop_src_fatal_recovery_a1e62393b9), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_12, value_19)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c06772450a = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_c06772450a(state, local_t2p_l21672_3a2ed13325_0, local_t2p_l21673_17dcc253d1_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_c06772450a"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c06772450a, unit_7abfbabf4551, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c06772450a:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_c as unit_7abfbabf4551
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c06772450a = True
    with state._heap.frame(state, (local_t2p_l21672_3a2ed13325_0, local_t2p_l21673_17dcc253d1_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21673_17dcc253d1_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("timer_6161")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("timer")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(True)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_4, value_5, value_6, value_7)
            with _roots.heap.statement_context:
                value_9 = local_t2p_l21673_17dcc253d1_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l21672_3a2ed13325_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_7abfbabf4551.fn_t2p_main_apps_desktop_src_fatal_recovery_e44ae3662c(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_7abfbabf4551.fn_t2p_main_apps_desktop_src_fatal_recovery_e44ae3662c, invoke, clone, state._function_code(unit_7abfbabf4551.fn_t2p_main_apps_desktop_src_fatal_recovery_e44ae3662c), (state, capture0,))
                value_16 = _roots.keep(value_13(value_12))
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_10, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_b444633f32 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_b444633f32(state, local_t2p_l21687_12040b4daa_0, local_t2p_l21688_33ce0d67d2_1, local_t2p_l21689_6991456172_2):
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_b444633f32"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_b444633f32, unit_978244ecfe9e, unit_bdbf9f860e48
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_b444633f32:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_7 as unit_bdbf9f860e48
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_b444633f32 = True
    with state._heap.frame(state, (local_t2p_l21687_12040b4daa_0, local_t2p_l21688_33ce0d67d2_1, local_t2p_l21689_6991456172_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l21687_12040b4daa_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l21688_33ce0d67d2_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l21689_6991456172_2.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(0.0)
                _roots.operands[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_10, value_11)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_bdbf9f860e48.fn_t2p_main_apps_desktop_src_fatal_recovery_f9ffa97b17(state, value_5, value_8, value_13)
                _roots.operands[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_ec98a4c8cc = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_ec98a4c8cc(state):
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_ec98a4c8cc"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_ec98a4c8cc, unit_afd21d0d0bfb
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_ec98a4c8cc:
        from harness._translated.units.apps.desktop.src import fatal_recovery_fc9ab4840d as unit_afd21d0d0bfb
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_ec98a4c8cc = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_main_apps_desktop_src_fatal_recovery_acb98c098a.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_90bae5dfb2 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_90bae5dfb2(state):
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_90bae5dfb2"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_90bae5dfb2, unit_afd21d0d0bfb
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_90bae5dfb2:
        from harness._translated.units.apps.desktop.src import fatal_recovery_fc9ab4840d as unit_afd21d0d0bfb
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_90bae5dfb2 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_main_apps_desktop_src_fatal_recovery_12fe1926ed.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_3cbec38064 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_3cbec38064(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_3cbec38064"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_3cbec38064, unit_5f1acd6a945c, unit_afd21d0d0bfb, unit_b79ceab37471, unit_bdbf9f860e48, unit_e39819493e77, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_3cbec38064:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.apps.desktop.src import fatal_recovery_fc9ab4840d as unit_afd21d0d0bfb
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_f as unit_b79ceab37471
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_7 as unit_bdbf9f860e48
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_e as unit_e39819493e77
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_3cbec38064 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_main_apps_desktop_src_fatal_recovery_8328e50288.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_bdbf9f860e48.fn_t2p_main_apps_desktop_src_fatal_recovery_0cd8518986(state)
                    def clone():
                        return value_3()
                    return _Function(unit_bdbf9f860e48.fn_t2p_main_apps_desktop_src_fatal_recovery_0cd8518986, invoke, clone, state._function_code(unit_bdbf9f860e48.fn_t2p_main_apps_desktop_src_fatal_recovery_0cd8518986), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                def value_6():
                    def invoke():
                        return unit_b79ceab37471.fn_t2p_main_apps_desktop_src_fatal_recovery_288ab88435(state)
                    def clone():
                        return value_6()
                    return _Function(unit_b79ceab37471.fn_t2p_main_apps_desktop_src_fatal_recovery_288ab88435, invoke, clone, state._function_code(unit_b79ceab37471.fn_t2p_main_apps_desktop_src_fatal_recovery_288ab88435), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4344__8682efb106(state, value_2, value_5, value_8)
            with _roots.heap.statement_context:
                value_10 = state.global_t2p_main_apps_desktop_src_fatal_recovery_8328e50288.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke():
                        return unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_9234e43d0f(state)
                    def clone():
                        return value_12()
                    return _Function(unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_9234e43d0f, invoke, clone, state._function_code(unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_9234e43d0f), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15():
                    def invoke():
                        return unit_bdbf9f860e48.fn_t2p_main_apps_desktop_src_fatal_recovery_11c096d12e(state)
                    def clone():
                        return value_15()
                    return _Function(unit_bdbf9f860e48.fn_t2p_main_apps_desktop_src_fatal_recovery_11c096d12e, invoke, clone, state._function_code(unit_bdbf9f860e48.fn_t2p_main_apps_desktop_src_fatal_recovery_11c096d12e), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_7bc7c24c4f(state, value_11, value_14, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_0d2fe25aa3 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_0d2fe25aa3(state):
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_0d2fe25aa3"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_0d2fe25aa3, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_0d2fe25aa3:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_0d2fe25aa3 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l46335_c23828cf6f_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l46335_c23828cf6f_1)
                    value_4 = _roots.keep(value_3)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_1953____34eac2a8bd(state, value_5)
                _roots.operands[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c9cb9fca0c = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_c9cb9fca0c(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_c9cb9fca0c"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c9cb9fca0c, unit_bdbf9f860e48
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c9cb9fca0c:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_7 as unit_bdbf9f860e48
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c9cb9fca0c = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_bdbf9f860e48.fn_t2p_main_apps_desktop_src_fatal_recovery_588083a58f(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
