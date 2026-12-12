# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_welcome_window_7996835c78 = False
def fn_t2p_main_apps_desktop_src_welcome_window_7996835c78(state, local_t2p_l20552_39ad8a9dc3_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_7996835c78"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_7996835c78, unit_232313f05355, unit_724c510fddfa, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_7996835c78:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_2 as unit_724c510fddfa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_7996835c78 = True
    with state._heap.frame(state, (local_t2p_l20552_39ad8a9dc3_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l20552_39ad8a9dc3_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = local_t2p_l20552_39ad8a9dc3_0.get()
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell("window_2439")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_5, value_6)
                        _roots.operands[-1].append(value_7)
                        local_t2p_l20553_5ac71790da_7 = _roots.bind(_Cell(value_7))
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l20553_5ac71790da_7.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = "isDestroyed"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_12,))
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_11, value_14)
                        _roots.operands[-1].append(value_15)
                        local_t2p_l20554_a74b12765d_15 = _roots.bind(_Cell(value_15))
                    with _roots.heap.statement_context:
                        value_17 = local_t2p_l20553_5ac71790da_7.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l20554_a74b12765d_15.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_19, value_22)
                        _roots.operands[-1].append(value_23)
                        local_t2p_l20555_0d96e1dc88_23 = _roots.bind(_Cell(value_23))
                    value_25 = local_t2p_l20555_0d96e1dc88_23.get()
                    _roots.operands[-1].append(value_25)
                    value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                    _roots.operands[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _roots.operands[-1].append(value_27)
                    value_28 = local_t2p_l20553_5ac71790da_7.get()
                    _roots.operands[-1].append(value_28)
                    value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                    _roots.operands[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _roots.operands[-1].append(value_30)
                    value_31 = local_t2p_l20554_a74b12765d_15.get()
                    _roots.operands[-1].append(value_31)
                    value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                    _roots.operands[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _roots.operands[-1].append(value_33)
                    with _roots.heap.scope_context:
                        try:
                            value_34 = _Vector([], 0)
                            local_t2p_l20556_6dfd992ddd_34 = _roots.bind(_Cell(value_34))
                        finally:
                            _roots.heap.poll()
                        value_36 = _roots.keep(local_t2p_l20556_6dfd992ddd_34)
                        value_37 = _roots.keep(value_36)
                    value_38 = _Cell(value_37)
                    _roots.operands[-1].append(value_38)
                    value_39 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_27, value_30, value_33, value_38)
                    _roots.operands[-1].append(value_39)
                    value_40 = _roots.keep(value_39)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_41)
                value_43 = _roots.keep(not (value_42))
                value_44 = value_43
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_44,))
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_46)
            with _roots.heap.statement_context:
                value_48 = local_t2p_l20552_39ad8a9dc3_0.get()
                _roots.operands[-1].append(value_48)
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                def value_50():
                    def invoke(argument0):
                        return unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_18753a1255(state, _Cell(argument0))
                    def clone():
                        return value_50()
                    return _Function(unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_18753a1255, invoke, clone, state._function_code(unit_724c510fddfa.fn_t2p_main_apps_desktop_src_welcome_window_18753a1255), (state, ))
                value_51 = _roots.keep(value_50())
                value_52 = _Cell(value_51)
                _roots.operands[-1].append(value_52)
                value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_49, value_52)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_642fb624d1 = False
def fn_t2p_main_apps_desktop_src_welcome_window_642fb624d1(state, local_t2p_l20592_61380fbaa4_0, local_t2p_l20593_51e7975073_1, local_t2p_l20594_9d6c6fac8b_2):
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_642fb624d1"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_642fb624d1, unit_51fda80c043a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_642fb624d1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_642fb624d1 = True
    with state._heap.frame(state, (local_t2p_l20592_61380fbaa4_0, local_t2p_l20593_51e7975073_1, local_t2p_l20594_9d6c6fac8b_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                        _roots.operands[-1].append(value_4)
                        local_t2p_l20595_691025397f_4 = _roots.bind(_Cell(value_4))
                    with _roots.heap.statement_context:
                        value_6 = local_t2p_l20595_691025397f_4.get()
                        _roots.operands[-1].append(value_6)
                        value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell("action")
                        _roots.operands[-1].append(value_9)
                        value_10 = "deny"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_10,))
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_8, value_9, value_12)
                    value_14 = local_t2p_l20595_691025397f_4.get()
                    _roots.operands[-1].append(value_14)
                    value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                    _roots.operands[-1].append(value_15)
                    value_16 = _roots.keep(value_15)
                _roots.operands[0].append(value_16)
                return value_16
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_0be0ed6768 = False
def fn_t2p_main_apps_desktop_src_welcome_window_0be0ed6768(state, local_t2p_l20649_7cce317d3a_0, local_t2p_l20650_cb3158a515_1, local_t2p_l20651_95944b561a_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_0be0ed6768"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_0be0ed6768, unit_86e89513907c, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_0be0ed6768:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_0 as unit_86e89513907c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_0be0ed6768 = True
    with state._heap.frame(state, (local_t2p_l20649_7cce317d3a_0, local_t2p_l20650_cb3158a515_1, local_t2p_l20651_95944b561a_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20651_95944b561a_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("event_5038")
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20651_95944b561a_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_5, value_6, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l20651_95944b561a_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20649_7cce317d3a_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l20650_cb3158a515_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_ad500b8166(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_ad500b8166, invoke, clone, state._function_code(unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_ad500b8166), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_13, value_24)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_dab178fa99 = False
def fn_t2p_main_apps_desktop_src_welcome_window_dab178fa99(state, local_t2p_l20772_b70e26a23a_0, local_t2p_l20773_cbf19103b2_1, local_t2p_l20774_8501ea19b1_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_dab178fa99"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_dab178fa99, unit_8bbb157562b1, unit_a28d0c353178, unit_b874a295ff45, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_dab178fa99:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_1 as unit_b874a295ff45
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_dab178fa99 = True
    with state._heap.frame(state, (local_t2p_l20772_b70e26a23a_0, local_t2p_l20773_cbf19103b2_1, local_t2p_l20774_8501ea19b1_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20773_cbf19103b2_1.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l20774_8501ea19b1_2.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell("event_4572")
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_11, value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _roots.keep(_Vector([value_14], 1))
                        local_t2p_l20775_f8f4933bb0_15 = _roots.bind(_Cell(value_15))
                    value_17 = _roots.keep(local_t2p_l20775_f8f4933bb0_15)
                    value_18 = _roots.keep(value_17)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell("assertSender")
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(True)
                _roots.operands[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_7, value_9, value_19, value_20, value_21)
                _roots.operands[-1].append(value_22)
            with _roots.heap.statement_context:
                value_23 = local_t2p_l20774_8501ea19b1_2.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l20772_b70e26a23a_0.get()
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l20773_cbf19103b2_1.get()
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                def value_29(capture0, capture1):
                    def invoke(argument2):
                        return unit_b874a295ff45.fn_t2p_main_apps_desktop_src_welcome_window_8670bff0b0(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_30 = capture0.get()
                        value_31 = _Cell(value_30)
                        value_32 = capture1.get()
                        value_33 = _Cell(value_32)
                        return value_29(value_31, value_33)
                    return _Function(unit_b874a295ff45.fn_t2p_main_apps_desktop_src_welcome_window_8670bff0b0, invoke, clone, state._function_code(unit_b874a295ff45.fn_t2p_main_apps_desktop_src_welcome_window_8670bff0b0), (state, capture0, capture1,))
                value_34 = _roots.keep(value_29(value_26, value_28))
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_24, value_35)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_88a2aa1986 = False
def fn_t2p_main_apps_desktop_src_welcome_window_88a2aa1986(state, local_t2p_l20987_1b2c5989a6_0, local_t2p_l20988_be2b08b9fe_1, local_t2p_l20989_2a6a3d38a9_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_88a2aa1986"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_88a2aa1986, unit_14f30558c94e, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_88a2aa1986:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_6 as unit_14f30558c94e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_88a2aa1986 = True
    with state._heap.frame(state, (local_t2p_l20987_1b2c5989a6_0, local_t2p_l20988_be2b08b9fe_1, local_t2p_l20989_2a6a3d38a9_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20989_2a6a3d38a9_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20989_2a6a3d38a9_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("@t2:async:3430:3449:parameterInput")
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_7, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l20989_2a6a3d38a9_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20987_1b2c5989a6_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l20988_be2b08b9fe_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_14f30558c94e.fn_t2p_main_apps_desktop_src_welcome_window_a20e421618(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_14f30558c94e.fn_t2p_main_apps_desktop_src_welcome_window_a20e421618, invoke, clone, state._function_code(unit_14f30558c94e.fn_t2p_main_apps_desktop_src_welcome_window_a20e421618), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_13, value_24)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_191ea9ab83 = False
def fn_t2p_main_apps_desktop_src_welcome_window_191ea9ab83(state, local_t2p_l21013_0f6f4a89d2_0, local_t2p_l21014_9b343f266a_1, local_t2p_l21015_6986616885_2, local_t2p_l21016_dbd1dbb5a2_3, local_t2p_l21017_582947c870_4, local_t2p_l21018_3fe7baf329_5):
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_191ea9ab83"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_191ea9ab83, unit_232313f05355, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_191ea9ab83:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_191ea9ab83 = True
    with state._heap.frame(state, (local_t2p_l21013_0f6f4a89d2_0, local_t2p_l21014_9b343f266a_1, local_t2p_l21015_6986616885_2, local_t2p_l21016_dbd1dbb5a2_3, local_t2p_l21017_582947c870_4, local_t2p_l21018_3fe7baf329_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l21014_9b343f266a_1.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                with _roots.heap.scope_context:
                    try:
                        value_13 = local_t2p_l21018_3fe7baf329_5.get()
                        value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                        value_15 = _Cell(value_14)
                        value_16 = _Vector([value_15], 1)
                        local_t2p_l21019_132d480770_16 = _roots.bind(_Cell(value_16))
                    finally:
                        _roots.heap.poll()
                    value_18 = _roots.keep(local_t2p_l21019_132d480770_16)
                    value_19 = _roots.keep(value_18)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell("assertSender")
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(True)
                _roots.operands[-1].append(value_22)
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_10, value_12, value_20, value_21, value_22)
                _roots.operands[-1].append(value_23)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_24 = local_t2p_l21013_0f6f4a89d2_0.get()
                        _roots.operands[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_25)
                        _roots.operands[-1].append(value_26)
                        local_t2p_l21020_317a2260d1_26 = _roots.bind(_Cell(value_26))
                    with _roots.heap.statement_context:
                        value_28 = local_t2p_l21020_317a2260d1_26.get()
                        _roots.operands[-1].append(value_28)
                        value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = "analyticsEnabled"
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_31,))
                        _roots.operands[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _roots.operands[-1].append(value_33)
                        value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_30, value_33)
                        _roots.operands[-1].append(value_34)
                        local_t2p_l21021_7930a5b00a_34 = _roots.bind(_Cell(value_34))
                    with _roots.heap.statement_context:
                        value_36 = local_t2p_l21020_317a2260d1_26.get()
                        _roots.operands[-1].append(value_36)
                        value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                        _roots.operands[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _roots.operands[-1].append(value_38)
                        value_39 = local_t2p_l21021_7930a5b00a_34.get()
                        _roots.operands[-1].append(value_39)
                        value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                        _roots.operands[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _roots.operands[-1].append(value_41)
                        value_42 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_38, value_41)
                        _roots.operands[-1].append(value_42)
                        local_t2p_l21022_090ff176a8_42 = _roots.bind(_Cell(value_42))
                    value_44 = local_t2p_l21022_090ff176a8_42.get()
                    _roots.operands[-1].append(value_44)
                    value_45 = _storage._copy_37f69ecb266d05(value_44, False)
                    _roots.operands[-1].append(value_45)
                    value_46 = _Cell(value_45)
                    _roots.operands[-1].append(value_46)
                    value_47 = local_t2p_l21020_317a2260d1_26.get()
                    _roots.operands[-1].append(value_47)
                    value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                    _roots.operands[-1].append(value_48)
                    value_49 = _Cell(value_48)
                    _roots.operands[-1].append(value_49)
                    value_50 = local_t2p_l21021_7930a5b00a_34.get()
                    _roots.operands[-1].append(value_50)
                    value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                    _roots.operands[-1].append(value_51)
                    value_52 = _Cell(value_51)
                    _roots.operands[-1].append(value_52)
                    with _roots.heap.scope_context:
                        try:
                            value_53 = _Vector([], 0)
                            local_t2p_l21023_3a31f422a5_53 = _roots.bind(_Cell(value_53))
                        finally:
                            _roots.heap.poll()
                        value_55 = _roots.keep(local_t2p_l21023_3a31f422a5_53)
                        value_56 = _roots.keep(value_55)
                    value_57 = _Cell(value_56)
                    _roots.operands[-1].append(value_57)
                    value_58 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_46, value_49, value_52, value_57)
                    _roots.operands[-1].append(value_58)
                    value_59 = _roots.keep(value_58)
                _roots.operands[0].append(value_59)
                return value_59
            try:
                value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_60)
                return value_60
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value
