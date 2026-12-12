# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_b3ed0fdbd5 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_b3ed0fdbd5(state, local_t2p_l21376_3c56d79d41_0, local_t2p_l21377_f93bea4606_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_b3ed0fdbd5"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_b3ed0fdbd5, unit_8374fdf7fdd7, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_b3ed0fdbd5:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_2 as unit_8374fdf7fdd7
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_b3ed0fdbd5 = True
    with state._heap.frame(state, (local_t2p_l21376_3c56d79d41_0, local_t2p_l21377_f93bea4606_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21377_f93bea4606_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21376_3c56d79d41_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_8374fdf7fdd7.fn_t2p_main_apps_desktop_src_fatal_recovery_c4f8be2adb(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_8374fdf7fdd7.fn_t2p_main_apps_desktop_src_fatal_recovery_c4f8be2adb, invoke, clone, state._function_code(unit_8374fdf7fdd7.fn_t2p_main_apps_desktop_src_fatal_recovery_c4f8be2adb), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_4, value_11)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c8177efb19 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_c8177efb19(state, local_t2p_l21492_90e367a703_0, local_t2p_l21493_e3a0f02372_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_c8177efb19"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c8177efb19, unit_a28d0c353178, unit_f119a8c31c2a
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c8177efb19:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_0 as unit_f119a8c31c2a
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c8177efb19 = True
    with state._heap.frame(state, (local_t2p_l21492_90e367a703_0, local_t2p_l21493_e3a0f02372_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21493_e3a0f02372_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("buttons_3936")
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l21493_e3a0f02372_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_4, value_5, value_9)
            with _roots.heap.statement_context:
                value_11 = local_t2p_l21493_e3a0f02372_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21492_90e367a703_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_f119a8c31c2a.fn_t2p_main_apps_desktop_src_fatal_recovery_9be80596ec(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_f119a8c31c2a.fn_t2p_main_apps_desktop_src_fatal_recovery_9be80596ec, invoke, clone, state._function_code(unit_f119a8c31c2a.fn_t2p_main_apps_desktop_src_fatal_recovery_9be80596ec), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_12, value_19)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c62b7e600c = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_c62b7e600c(state, local_t2p_l21514_315de74efe_0, local_t2p_l21515_9730631c82_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_c62b7e600c"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c62b7e600c, unit_96dfa04f272c, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c62b7e600c:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_8 as unit_96dfa04f272c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_c62b7e600c = True
    with state._heap.frame(state, (local_t2p_l21514_315de74efe_0, local_t2p_l21515_9730631c82_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21515_9730631c82_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("message_3812")
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l21515_9730631c82_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_4, value_5, value_9)
            with _roots.heap.statement_context:
                value_11 = local_t2p_l21515_9730631c82_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21514_315de74efe_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_96dfa04f272c.fn_t2p_main_apps_desktop_src_fatal_recovery_48b1981a3c(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_96dfa04f272c.fn_t2p_main_apps_desktop_src_fatal_recovery_48b1981a3c, invoke, clone, state._function_code(unit_96dfa04f272c.fn_t2p_main_apps_desktop_src_fatal_recovery_48b1981a3c), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_12, value_19)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6424dd7f19 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_6424dd7f19(state, local_t2p_l21573_2159da2481_0, local_t2p_l21574_a6f087d729_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_6424dd7f19"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6424dd7f19, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6424dd7f19:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6424dd7f19 = True
    with state._heap.frame(state, (local_t2p_l21573_2159da2481_0, local_t2p_l21574_a6f087d729_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21574_a6f087d729_1.get()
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

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_f86cf30758 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_f86cf30758(state, local_t2p_l21595_694f566467_0, local_t2p_l21596_6332e6008e_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_f86cf30758"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_f86cf30758, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_be1e21d1ef0d, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e39819493e77, unit_f3e69b8f1871
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_f86cf30758:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_e as unit_e39819493e77
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_f86cf30758 = True
    with state._heap.frame(state, (local_t2p_l21595_694f566467_0, local_t2p_l21596_6332e6008e_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_3 = local_t2p_l21596_6332e6008e_1.get()
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_3799____5b67156849(state, value_4)
                        _roots.operands[-1].append(value_5)
                        local_t2p_l21597_5710981553_5 = _roots.bind(_Cell(value_5))
                    try:
                        value_7 = "reportState"
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_7,))
                        local_t2p_l21598_f76740beed_8 = _roots.bind(_Cell(value_8))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_10 = local_t2p_l21596_6332e6008e_1.get()
                            _roots.operands[-1].append(value_10)
                            value_11 = _Cell(value_10)
                            _roots.operands[-1].append(value_11)
                            value_12 = _Cell("path_5792")
                            _roots.operands[-1].append(value_12)
                            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_11, value_12)
                            _roots.operands[-1].append(value_13)
                            value_14 = _Cell(value_13)
                            _roots.operands[-1].append(value_14)
                            value_15 = _Cell("undefined")
                            _roots.operands[-1].append(value_15)
                            value_16 = _Cell(True)
                            _roots.operands[-1].append(value_16)
                            value_17 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_15, value_16)
                            _roots.operands[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _roots.operands[-1].append(value_18)
                            value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_14, value_18)
                            value_20 = value_19
                            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_20,))
                            _roots.operands[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _roots.operands[-1].append(value_22)
                            value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_22)
                            if value_23:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                        _roots.operands[-1].append(value_25)
                                        local_t2p_l21599_c16070db58_25 = _roots.bind(_Cell(value_25))
                                    with _roots.heap.statement_context:
                                        value_27 = local_t2p_l21599_c16070db58_25.get()
                                        _roots.operands[-1].append(value_27)
                                        value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                                        _roots.operands[-1].append(value_28)
                                        value_29 = _Cell(value_28)
                                        _roots.operands[-1].append(value_29)
                                        value_30 = _Cell("kind")
                                        _roots.operands[-1].append(value_30)
                                        value_31 = "failed"
                                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_31,))
                                        _roots.operands[-1].append(value_32)
                                        value_33 = _Cell(value_32)
                                        _roots.operands[-1].append(value_33)
                                        value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_29, value_30, value_33)
                                    value_35 = local_t2p_l21599_c16070db58_25.get()
                                    _roots.operands[-1].append(value_35)
                                    value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                                    _roots.operands[-1].append(value_36)
                                    value_37 = _roots.keep(value_36)
                                value_24 = value_37
                            else:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_38 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                                        _roots.operands[-1].append(value_38)
                                        local_t2p_l21600_8a4fc4155b_38 = _roots.bind(_Cell(value_38))
                                    with _roots.heap.statement_context:
                                        value_40 = local_t2p_l21600_8a4fc4155b_38.get()
                                        _roots.operands[-1].append(value_40)
                                        value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                                        _roots.operands[-1].append(value_41)
                                        value_42 = _Cell(value_41)
                                        _roots.operands[-1].append(value_42)
                                        value_43 = _Cell("kind")
                                        _roots.operands[-1].append(value_43)
                                        value_44 = "ready"
                                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_44,))
                                        _roots.operands[-1].append(value_45)
                                        value_46 = _Cell(value_45)
                                        _roots.operands[-1].append(value_46)
                                        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_42, value_43, value_46)
                                    with _roots.heap.statement_context:
                                        value_48 = local_t2p_l21600_8a4fc4155b_38.get()
                                        _roots.operands[-1].append(value_48)
                                        value_49 = _storage._copy_37f69ecb266d05(value_48, False)
                                        _roots.operands[-1].append(value_49)
                                        value_50 = _Cell(value_49)
                                        _roots.operands[-1].append(value_50)
                                        value_51 = _Cell("path")
                                        _roots.operands[-1].append(value_51)
                                        value_52 = local_t2p_l21596_6332e6008e_1.get()
                                        _roots.operands[-1].append(value_52)
                                        value_53 = _Cell(value_52)
                                        _roots.operands[-1].append(value_53)
                                        value_54 = _Cell("path_5792")
                                        _roots.operands[-1].append(value_54)
                                        value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_53, value_54)
                                        _roots.operands[-1].append(value_55)
                                        value_56 = _Cell(value_55)
                                        _roots.operands[-1].append(value_56)
                                        value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_50, value_51, value_56)
                                    value_58 = local_t2p_l21600_8a4fc4155b_38.get()
                                    _roots.operands[-1].append(value_58)
                                    value_59 = _storage._copy_37f69ecb266d05(value_58, False)
                                    _roots.operands[-1].append(value_59)
                                    value_60 = _roots.keep(value_59)
                                value_24 = value_60
                            local_t2p_l21601_15aeeeaa4b_60 = _roots.bind(_Cell(value_24))
                        with _roots.heap.statement_context:
                            value_62 = local_t2p_l21597_5710981553_5.get()
                            _roots.operands[-1].append(value_62)
                            value_63 = _storage._copy_37f69ecb266d05(value_62, False)
                            _roots.operands[-1].append(value_63)
                            value_64 = _Cell(value_63)
                            _roots.operands[-1].append(value_64)
                            value_65 = local_t2p_l21598_f76740beed_8.get()
                            _roots.operands[-1].append(value_65)
                            value_66 = _storage._copy_37f69ecb266d05(value_65, False)
                            _roots.operands[-1].append(value_66)
                            value_67 = _Cell(value_66)
                            _roots.operands[-1].append(value_67)
                            value_68 = local_t2p_l21601_15aeeeaa4b_60.get()
                            _roots.operands[-1].append(value_68)
                            value_69 = _storage._copy_37f69ecb266d05(value_68, False)
                            _roots.operands[-1].append(value_69)
                            value_70 = _Cell(value_69)
                            _roots.operands[-1].append(value_70)
                            value_71 = _Cell(True)
                            _roots.operands[-1].append(value_71)
                            value_72 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSetKeyMode_255381____0edba45fbf(state, value_64, value_67, value_70, value_71)
                        value_73 = local_t2p_l21601_15aeeeaa4b_60.get()
                        _roots.operands[-1].append(value_73)
                        value_74 = _storage._copy_37f69ecb266d05(value_73, False)
                        _roots.operands[-1].append(value_74)
                        value_75 = _roots.keep(value_74)
                    value_76 = _roots.keep(value_75)
            with _roots.heap.statement_context:
                value_77 = local_t2p_l21596_6332e6008e_1.get()
                _roots.operands[-1].append(value_77)
                value_78 = _Cell(value_77)
                _roots.operands[-1].append(value_78)
                value_79 = local_t2p_l21595_694f566467_0.get()
                _roots.operands[-1].append(value_79)
                value_80 = _Cell(value_79)
                _roots.operands[-1].append(value_80)
                def value_81(capture0):
                    def invoke(argument1):
                        return unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_6588ff6b98(state, capture0, _Cell(argument1))
                    def clone():
                        value_82 = capture0.get()
                        value_83 = _Cell(value_82)
                        return value_81(value_83)
                    return _Function(unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_6588ff6b98, invoke, clone, state._function_code(unit_e39819493e77.fn_t2p_main_apps_desktop_src_fatal_recovery_6588ff6b98), (state, capture0,))
                value_84 = _roots.keep(value_81(value_80))
                value_85 = _Cell(value_84)
                _roots.operands[-1].append(value_85)
                value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_78, value_85)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_d76dcd1d98 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_d76dcd1d98(state, local_t2p_l21616_55cac2d786_0, local_t2p_l21617_1e2ebce910_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_d76dcd1d98"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_d76dcd1d98, unit_a28d0c353178, unit_f08feb880a07
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_d76dcd1d98:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_3 as unit_f08feb880a07
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_d76dcd1d98 = True
    with state._heap.frame(state, (local_t2p_l21616_55cac2d786_0, local_t2p_l21617_1e2ebce910_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21617_1e2ebce910_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21616_55cac2d786_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_f08feb880a07.fn_t2p_main_apps_desktop_src_fatal_recovery_6fd64a320e(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_f08feb880a07.fn_t2p_main_apps_desktop_src_fatal_recovery_6fd64a320e, invoke, clone, state._function_code(unit_f08feb880a07.fn_t2p_main_apps_desktop_src_fatal_recovery_6fd64a320e), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_4, value_11)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6ef342e711 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_6ef342e711(state, local_t2p_l21635_4c158952d2_0, local_t2p_l21636_6c711f1e20_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_6ef342e711"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6ef342e711, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6ef342e711:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_6ef342e711 = True
    with state._heap.frame(state, (local_t2p_l21635_4c158952d2_0, local_t2p_l21636_6c711f1e20_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21636_6c711f1e20_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncEndFinally_11607__33e36c21b3(state, value_4)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_e44ae3662c = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_e44ae3662c(state, local_t2p_l21670_21fa7251f3_0, local_t2p_l21671_bba418c3c3_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_e44ae3662c"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_e44ae3662c, unit_3e30e0bfa87c, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_e44ae3662c:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_4 as unit_3e30e0bfa87c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_e44ae3662c = True
    with state._heap.frame(state, (local_t2p_l21670_21fa7251f3_0, local_t2p_l21671_bba418c3c3_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21671_bba418c3c3_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("timer_6161")
                _roots.operands[-1].append(value_5)
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_4, value_5, value_7)
            with _roots.heap.statement_context:
                value_9 = local_t2p_l21671_bba418c3c3_1.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l21670_21fa7251f3_0.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_3e30e0bfa87c.fn_t2p_main_apps_desktop_src_fatal_recovery_eb8ea6ac00(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_3e30e0bfa87c.fn_t2p_main_apps_desktop_src_fatal_recovery_eb8ea6ac00, invoke, clone, state._function_code(unit_3e30e0bfa87c.fn_t2p_main_apps_desktop_src_fatal_recovery_eb8ea6ac00), (state, capture0,))
                value_16 = _roots.keep(value_13(value_12))
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_10, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_915e0c0fd6 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_915e0c0fd6(state, local_t2p_l21676_5535d746aa_0, local_t2p_l21677_ce57c555e1_1) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_915e0c0fd6"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_915e0c0fd6, unit_3e30e0bfa87c, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_915e0c0fd6:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_4 as unit_3e30e0bfa87c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_915e0c0fd6 = True
    with state._heap.frame(state, (local_t2p_l21676_5535d746aa_0, local_t2p_l21677_ce57c555e1_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21677_ce57c555e1_1.get()
                _roots.operands[-1].append(value_3)
                value_4 = _Cell(value_3)
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l21677_ce57c555e1_1.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell("@t2:async:6113:6134:parameterInput")
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_4, value_9)
            with _roots.heap.statement_context:
                value_11 = local_t2p_l21677_ce57c555e1_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l21676_5535d746aa_0.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_3e30e0bfa87c.fn_t2p_main_apps_desktop_src_fatal_recovery_1a617a342f(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_3e30e0bfa87c.fn_t2p_main_apps_desktop_src_fatal_recovery_1a617a342f, invoke, clone, state._function_code(unit_3e30e0bfa87c.fn_t2p_main_apps_desktop_src_fatal_recovery_1a617a342f), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_12, value_19)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_3f45897bb1 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_3f45897bb1(state, local_t2p_l21678_dae12374ce_0, local_t2p_l21679_dc493fe1c9_1, local_t2p_l21680_8ea5a0151c_2):
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_3f45897bb1"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_3f45897bb1, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_3f45897bb1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_3f45897bb1 = True
    with state._heap.frame(state, (local_t2p_l21678_dae12374ce_0, local_t2p_l21679_dc493fe1c9_1, local_t2p_l21680_8ea5a0151c_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l21679_dc493fe1c9_1.get()
                _roots.operands[-1].append(value_4)
                value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l21680_8ea5a0151c_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_3067___a93cfee9ba(state, value_6, value_8)
                _roots.operands[-1].append(value_9)
                local_t2p_l21681_148e0c4912_9 = _roots.bind(_Cell(value_9))
            with _roots.heap.statement_context:
                value_11 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_13 = local_t2p_l21681_148e0c4912_9.get()
                            _roots.operands[-1].append(value_13)
                            value_14 = _Cell(value_13)
                            _roots.operands[-1].append(value_14)
                            value_15 = _Cell("@t2:async:6113:6134:parameterInput")
                            _roots.operands[-1].append(value_15)
                            value_16 = local_t2p_l21680_8ea5a0151c_2.get()
                            _roots.operands[-1].append(value_16)
                            value_17 = _Cell(value_16)
                            _roots.operands[-1].append(value_17)
                            value_18 = _Cell(0.0)
                            _roots.operands[-1].append(value_18)
                            value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_17, value_18)
                            _roots.operands[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _roots.operands[-1].append(value_20)
                            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_6577____e193f51a31(state, value_14, value_15, value_20)
                        with _roots.heap.statement_context:
                            value_22 = local_t2p_l21681_148e0c4912_9.get()
                            _roots.operands[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _roots.operands[-1].append(value_23)
                            value_24 = _Cell("report_6113")
                            _roots.operands[-1].append(value_24)
                            value_25 = _Cell("report")
                            _roots.operands[-1].append(value_25)
                            value_26 = _Cell(True)
                            _roots.operands[-1].append(value_26)
                            value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_23, value_24, value_25, value_26)
                        with _roots.heap.statement_context:
                            value_28 = local_t2p_l21681_148e0c4912_9.get()
                            _roots.operands[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _roots.operands[-1].append(value_29)
                            value_30 = local_t2p_l21678_dae12374ce_0.get()
                            _roots.operands[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _roots.operands[-1].append(value_31)
                            def value_32(capture0):
                                def invoke(argument1):
                                    return fn_t2p_main_apps_desktop_src_fatal_recovery_915e0c0fd6(state, capture0, _Cell(argument1))
                                def clone():
                                    value_33 = capture0.get()
                                    value_34 = _Cell(value_33)
                                    return value_32(value_34)
                                return _Function(fn_t2p_main_apps_desktop_src_fatal_recovery_915e0c0fd6, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_fatal_recovery_915e0c0fd6), (state, capture0,))
                            value_35 = _roots.keep(value_32(value_31))
                            value_36 = _Cell(value_35)
                            _roots.operands[-1].append(value_36)
                            value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_13793____9b9ea7ff9f(state, value_29, value_36)
                            _roots.operands[-1].append(value_37)
                            raise _Return(value_37)
                    except _Thrown as value_12:
                        if value_12.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l21682_e626d2ae84_37 = _roots.bind(_Cell(value_12.value))
                                with _roots.heap.statement_context:
                                    value_39 = local_t2p_l21681_148e0c4912_9.get()
                                    _roots.operands[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _roots.operands[-1].append(value_40)
                                    value_41 = local_t2p_l21682_e626d2ae84_37.get()
                                    _roots.operands[-1].append(value_41)
                                    value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                                    _roots.operands[-1].append(value_42)
                                    value_43 = _Cell(value_42)
                                    _roots.operands[-1].append(value_43)
                                    value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_40, value_43)
                                with _roots.heap.statement_context:
                                    value_45 = local_t2p_l21681_148e0c4912_9.get()
                                    _roots.operands[-1].append(value_45)
                                    value_46 = _Cell(value_45)
                                    _roots.operands[-1].append(value_46)
                                    value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_7839____f38b064867(state, value_46)
                                    _roots.operands[-1].append(value_47)
                                    raise _Return(value_47)
                        else:
                            raise
                except BaseException as value_12:
                    value_11 = value_12
                if not isinstance(value_11, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_11):
                            pass
                    except BaseException as value_12:
                        value_11 = value_12
                if value_11 is not None:
                    raise value_11
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_fatal_recovery_ec26a43185 = False
def fn_t2p_main_apps_desktop_src_fatal_recovery_ec26a43185(state):
    "Generated function: fn_t2p_main_apps_desktop_src_fatal_recovery_ec26a43185"
    global _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_ec26a43185, unit_f08feb880a07
    if not _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_ec26a43185:
        from harness._translated.units.apps.desktop.src.fatal_recovery_fc9ab4840d.functions import part_3 as unit_f08feb880a07
        _linked_fn_t2p_main_apps_desktop_src_fatal_recovery_ec26a43185 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_f08feb880a07.fn_t2p_main_apps_desktop_src_fatal_recovery_fcc234efb1(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
