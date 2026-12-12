# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_welcome_window_84e5cc9d28 = False
def fn_t2p_main_apps_desktop_src_welcome_window_84e5cc9d28(state, local_t2p_l20537_b36a6c2c80_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_84e5cc9d28"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_84e5cc9d28, unit_232313f05355, unit_978244ecfe9e, unit_a28d0c353178, unit_a904260255fe, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_84e5cc9d28:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_b as unit_a904260255fe
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_84e5cc9d28 = True
    with state._heap.frame(state, (local_t2p_l20537_b36a6c2c80_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l20537_b36a6c2c80_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = local_t2p_l20537_b36a6c2c80_0.get()
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell("active_2509")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_5, value_6)
                        _roots.operands[-1].append(value_7)
                        local_t2p_l20538_337798f4e6_7 = _roots.bind(_Cell(value_7))
                    value_9 = local_t2p_l20538_337798f4e6_7.get()
                    _roots.operands[-1].append(value_9)
                    value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                    _roots.operands[-1].append(value_10)
                    value_11 = _Cell(value_10)
                    _roots.operands[-1].append(value_11)
                    value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_11)
                    if value_12:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_14 = local_t2p_l20537_b36a6c2c80_0.get()
                                _roots.operands[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _roots.operands[-1].append(value_15)
                                value_16 = _Cell("window_2439")
                                _roots.operands[-1].append(value_16)
                                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_15, value_16)
                                _roots.operands[-1].append(value_17)
                                local_t2p_l20539_440b35f228_17 = _roots.bind(_Cell(value_17))
                            with _roots.heap.statement_context:
                                value_19 = local_t2p_l20539_440b35f228_17.get()
                                _roots.operands[-1].append(value_19)
                                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                                _roots.operands[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _roots.operands[-1].append(value_21)
                                value_22 = "isDestroyed"
                                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_22,))
                                _roots.operands[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _roots.operands[-1].append(value_24)
                                value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_21, value_24)
                                _roots.operands[-1].append(value_25)
                                local_t2p_l20540_fbf61e5670_25 = _roots.bind(_Cell(value_25))
                            with _roots.heap.statement_context:
                                value_27 = local_t2p_l20539_440b35f228_17.get()
                                _roots.operands[-1].append(value_27)
                                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                                _roots.operands[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _roots.operands[-1].append(value_29)
                                value_30 = local_t2p_l20540_fbf61e5670_25.get()
                                _roots.operands[-1].append(value_30)
                                value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                                _roots.operands[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _roots.operands[-1].append(value_32)
                                value_33 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_29, value_32)
                                _roots.operands[-1].append(value_33)
                                local_t2p_l20541_8b66b3bbe6_33 = _roots.bind(_Cell(value_33))
                            value_35 = local_t2p_l20541_8b66b3bbe6_33.get()
                            _roots.operands[-1].append(value_35)
                            value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = local_t2p_l20539_440b35f228_17.get()
                            _roots.operands[-1].append(value_38)
                            value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _roots.operands[-1].append(value_40)
                            value_41 = local_t2p_l20540_fbf61e5670_25.get()
                            _roots.operands[-1].append(value_41)
                            value_42 = _storage._copy_37f69ecb266d05(value_41, False)
                            _roots.operands[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _roots.operands[-1].append(value_43)
                            with _roots.heap.scope_context:
                                try:
                                    value_44 = _Vector([], 0)
                                    local_t2p_l20542_24009fd86e_44 = _roots.bind(_Cell(value_44))
                                finally:
                                    _roots.heap.poll()
                                value_46 = _roots.keep(local_t2p_l20542_24009fd86e_44)
                                value_47 = _roots.keep(value_46)
                            value_48 = _Cell(value_47)
                            _roots.operands[-1].append(value_48)
                            value_49 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_37, value_40, value_43, value_48)
                            _roots.operands[-1].append(value_49)
                            value_50 = _roots.keep(value_49)
                        value_51 = _Cell(value_50)
                        _roots.operands[-1].append(value_51)
                        value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_51)
                        value_53 = _roots.keep(not (value_52))
                        value_54 = value_53
                        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_54,))
                        _roots.operands[-1].append(value_55)
                        value_13 = value_55
                    else:
                        value_56 = local_t2p_l20538_337798f4e6_7.get()
                        _roots.operands[-1].append(value_56)
                        value_57 = _storage._copy_37f69ecb266d05(value_56, False)
                        _roots.operands[-1].append(value_57)
                        value_13 = value_57
                    value_58 = _roots.keep(value_13)
                value_59 = _Cell(value_58)
                _roots.operands[-1].append(value_59)
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_59)
            with _roots.heap.statement_context:
                value_61 = local_t2p_l20537_b36a6c2c80_0.get()
                _roots.operands[-1].append(value_61)
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                def value_63():
                    def invoke(argument0):
                        return unit_a904260255fe.fn_t2p_main_apps_desktop_src_welcome_window_5e2eede0ed(state, _Cell(argument0))
                    def clone():
                        return value_63()
                    return _Function(unit_a904260255fe.fn_t2p_main_apps_desktop_src_welcome_window_5e2eede0ed, invoke, clone, state._function_code(unit_a904260255fe.fn_t2p_main_apps_desktop_src_welcome_window_5e2eede0ed), (state, ))
                value_64 = _roots.keep(value_63())
                value_65 = _Cell(value_64)
                _roots.operands[-1].append(value_65)
                value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_62, value_65)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_7ea69c7d06 = False
def fn_t2p_main_apps_desktop_src_welcome_window_7ea69c7d06(state, local_t2p_l20605_600da95bb3_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_7ea69c7d06"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_7ea69c7d06, unit_14f30558c94e, unit_232313f05355, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_7ea69c7d06:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_6 as unit_14f30558c94e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_7ea69c7d06 = True
    with state._heap.frame(state, (local_t2p_l20605_600da95bb3_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = local_t2p_l20605_600da95bb3_0.get()
                        _roots.operands[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell("window_2439")
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_3, value_4)
                        _roots.operands[-1].append(value_5)
                        local_t2p_l20606_7ced8c364c_5 = _roots.bind(_Cell(value_5))
                    with _roots.heap.statement_context:
                        value_7 = local_t2p_l20606_7ced8c364c_5.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = "once"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_10,))
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_9, value_12)
                        _roots.operands[-1].append(value_13)
                        local_t2p_l20607_f79116a38f_13 = _roots.bind(_Cell(value_13))
                    with _roots.heap.statement_context:
                        value_15 = local_t2p_l20606_7ced8c364c_5.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l20607_f79116a38f_13.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_17, value_20)
                        _roots.operands[-1].append(value_21)
                        local_t2p_l20608_8c76175a43_21 = _roots.bind(_Cell(value_21))
                    value_23 = local_t2p_l20608_8c76175a43_21.get()
                    _roots.operands[-1].append(value_23)
                    value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                    _roots.operands[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _roots.operands[-1].append(value_25)
                    value_26 = local_t2p_l20606_7ced8c364c_5.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                    _roots.operands[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _roots.operands[-1].append(value_28)
                    value_29 = local_t2p_l20607_f79116a38f_13.get()
                    _roots.operands[-1].append(value_29)
                    value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                    _roots.operands[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _roots.operands[-1].append(value_31)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_32 = "closed"
                            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_32,))
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _roots.operands[-1].append(value_34)
                            value_35 = local_t2p_l20605_600da95bb3_0.get()
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell("disposeHandlers_2531")
                            _roots.operands[-1].append(value_37)
                            value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_36, value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _roots.operands[-1].append(value_39)
                            value_40 = _roots.keep(_Vector([value_34, value_39], 2))
                            local_t2p_l20609_57ba4171f6_40 = _roots.bind(_Cell(value_40))
                        value_42 = _roots.keep(local_t2p_l20609_57ba4171f6_40)
                        value_43 = _roots.keep(value_42)
                    value_44 = _Cell(value_43)
                    _roots.operands[-1].append(value_44)
                    value_45 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_25, value_28, value_31, value_44)
                    _roots.operands[-1].append(value_45)
                    value_46 = _roots.keep(value_45)
            with _roots.heap.statement_context:
                value_47 = local_t2p_l20605_600da95bb3_0.get()
                _roots.operands[-1].append(value_47)
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                def value_49():
                    def invoke(argument0):
                        return unit_14f30558c94e.fn_t2p_main_apps_desktop_src_welcome_window_7b58fb023f(state, _Cell(argument0))
                    def clone():
                        return value_49()
                    return _Function(unit_14f30558c94e.fn_t2p_main_apps_desktop_src_welcome_window_7b58fb023f, invoke, clone, state._function_code(unit_14f30558c94e.fn_t2p_main_apps_desktop_src_welcome_window_7b58fb023f), (state, ))
                value_50 = _roots.keep(value_49())
                value_51 = _Cell(value_50)
                _roots.operands[-1].append(value_51)
                value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_48, value_51)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_ca8d136422 = False
def fn_t2p_main_apps_desktop_src_welcome_window_ca8d136422(state, local_t2p_l20613_1ad3f26ebd_0, local_t2p_l20614_a64dd5abda_1, local_t2p_l20615_008a550e85_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_ca8d136422"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_ca8d136422, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_ca8d136422:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_ca8d136422 = True
    with state._heap.frame(state, (local_t2p_l20613_1ad3f26ebd_0, local_t2p_l20614_a64dd5abda_1, local_t2p_l20615_008a550e85_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20615_008a550e85_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20615_008a550e85_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_9986____3ad9493402(state, value_5, value_9)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_18c234e81f = False
def fn_t2p_main_apps_desktop_src_welcome_window_18c234e81f(state, local_t2p_l20623_c21702d52e_0, local_t2p_l20624_a8fc28c199_1, local_t2p_l20625_903a35ba94_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_18c234e81f"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_18c234e81f, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_18c234e81f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_18c234e81f = True
    with state._heap.frame(state, (local_t2p_l20623_c21702d52e_0, local_t2p_l20624_a8fc28c199_1, local_t2p_l20625_903a35ba94_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20625_903a35ba94_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20625_903a35ba94_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_5, value_9)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_f6c0abd057 = False
def fn_t2p_main_apps_desktop_src_welcome_window_f6c0abd057(state, local_t2p_l20643_8c34846976_0, local_t2p_l20644_49af2908fb_1, local_t2p_l20645_e87010b2f9_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_f6c0abd057"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_f6c0abd057, unit_86e89513907c, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_f6c0abd057:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_0 as unit_86e89513907c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_f6c0abd057 = True
    with state._heap.frame(state, (local_t2p_l20643_8c34846976_0, local_t2p_l20644_49af2908fb_1, local_t2p_l20645_e87010b2f9_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20645_e87010b2f9_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("id_5045")
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l20645_e87010b2f9_2.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_5, value_6, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l20645_e87010b2f9_2.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l20643_8c34846976_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l20644_49af2908fb_1.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_f879f791fd(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_f879f791fd, invoke, clone, state._function_code(unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_f879f791fd), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_13, value_24)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_4dc7411ed2 = False
def fn_t2p_main_apps_desktop_src_welcome_window_4dc7411ed2(state, local_t2p_l20827_541e25afb8_0, local_t2p_l20828_cca14f7e6f_1, local_t2p_l20829_232c2dc132_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_4dc7411ed2"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_4dc7411ed2, unit_6cc3b33a9887, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_4dc7411ed2:
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_9 as unit_6cc3b33a9887
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_4dc7411ed2 = True
    with state._heap.frame(state, (local_t2p_l20827_541e25afb8_0, local_t2p_l20828_cca14f7e6f_1, local_t2p_l20829_232c2dc132_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20828_cca14f7e6f_1.get()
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
                        value_10 = local_t2p_l20829_232c2dc132_2.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell("event_4344")
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_11, value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _roots.keep(_Vector([value_14], 1))
                        local_t2p_l20830_fe3de1fb86_15 = _roots.bind(_Cell(value_15))
                    value_17 = _roots.keep(local_t2p_l20830_fe3de1fb86_15)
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
                value_23 = local_t2p_l20829_232c2dc132_2.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l20827_541e25afb8_0.get()
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l20828_cca14f7e6f_1.get()
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                def value_29(capture0, capture1):
                    def invoke(argument2):
                        return unit_6cc3b33a9887.fn_t2p_main_apps_desktop_src_welcome_window_4b0a3f868c(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_30 = capture0.get()
                        value_31 = _Cell(value_30)
                        value_32 = capture1.get()
                        value_33 = _Cell(value_32)
                        return value_29(value_31, value_33)
                    return _Function(unit_6cc3b33a9887.fn_t2p_main_apps_desktop_src_welcome_window_4b0a3f868c, invoke, clone, state._function_code(unit_6cc3b33a9887.fn_t2p_main_apps_desktop_src_welcome_window_4b0a3f868c), (state, capture0, capture1,))
                value_34 = _roots.keep(value_29(value_26, value_28))
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_24, value_35)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_0bc967ccdc = False
def fn_t2p_main_apps_desktop_src_welcome_window_0bc967ccdc(state, local_t2p_l20947_439786f7c0_0, local_t2p_l20948_b32dfd691c_1, local_t2p_l20949_e2b298c3a2_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_0bc967ccdc"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_0bc967ccdc, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_86e89513907c, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_0bc967ccdc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_0 as unit_86e89513907c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_0bc967ccdc = True
    with state._heap.frame(state, (local_t2p_l20947_439786f7c0_0, local_t2p_l20948_b32dfd691c_1, local_t2p_l20949_e2b298c3a2_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20949_e2b298c3a2_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_6 = local_t2p_l20949_e2b298c3a2_2.get()
                                        _roots.operands[-1].append(value_6)
                                        value_7 = _Cell(value_6)
                                        _roots.operands[-1].append(value_7)
                                        value_8 = _Cell("eventName_3410")
                                        _roots.operands[-1].append(value_8)
                                        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_7, value_8)
                                        _roots.operands[-1].append(value_9)
                                        value_10 = _Cell(value_9)
                                        _roots.operands[-1].append(value_10)
                                        value_11 = "auth_page_click"
                                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                                        _roots.operands[-1].append(value_12)
                                        value_13 = _Cell(value_12)
                                        _roots.operands[-1].append(value_13)
                                        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_10, value_13)
                                        value_15 = value_14
                                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_15,))
                                        _roots.operands[-1].append(value_16)
                                        local_t2p_l20950_85035828bb_16 = _roots.bind(_Cell(value_16))
                                    value_18 = local_t2p_l20950_85035828bb_16.get()
                                    _roots.operands[-1].append(value_18)
                                    value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                                    _roots.operands[-1].append(value_19)
                                    value_20 = _Cell(value_19)
                                    _roots.operands[-1].append(value_20)
                                    value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_20)
                                    if value_21:
                                        value_23 = local_t2p_l20949_e2b298c3a2_2.get()
                                        _roots.operands[-1].append(value_23)
                                        value_24 = _Cell(value_23)
                                        _roots.operands[-1].append(value_24)
                                        value_25 = _Cell("attributes_3430")
                                        _roots.operands[-1].append(value_25)
                                        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_24, value_25)
                                        _roots.operands[-1].append(value_26)
                                        value_27 = _Cell(value_26)
                                        _roots.operands[-1].append(value_27)
                                        value_28 = "button_name"
                                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_28,))
                                        _roots.operands[-1].append(value_29)
                                        value_30 = _Cell(value_29)
                                        _roots.operands[-1].append(value_30)
                                        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_283878____4634924c8b(state, value_27, value_30)
                                        value_32 = value_31
                                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_32,))
                                        _roots.operands[-1].append(value_33)
                                        value_22 = value_33
                                    else:
                                        value_34 = local_t2p_l20950_85035828bb_16.get()
                                        _roots.operands[-1].append(value_34)
                                        value_35 = _storage._copy_37f69ecb266d05(value_34, False)
                                        _roots.operands[-1].append(value_35)
                                        value_22 = value_35
                                    value_36 = _roots.keep(value_22)
                                local_t2p_l20951_f56e795143_36 = _roots.bind(_Cell(value_36))
                            value_38 = local_t2p_l20951_f56e795143_36.get()
                            _roots.operands[-1].append(value_38)
                            value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _roots.operands[-1].append(value_40)
                            value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_40)
                            if value_41:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_43 = _Cell("Object")
                                        _roots.operands[-1].append(value_43)
                                        value_44 = _Cell(True)
                                        _roots.operands[-1].append(value_44)
                                        value_45 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_43, value_44)
                                        _roots.operands[-1].append(value_45)
                                        local_t2p_l20952_0afbd823ae_45 = _roots.bind(_Cell(value_45))
                                    with _roots.heap.statement_context:
                                        value_47 = local_t2p_l20952_0afbd823ae_45.get()
                                        _roots.operands[-1].append(value_47)
                                        value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                                        _roots.operands[-1].append(value_48)
                                        value_49 = _Cell(value_48)
                                        _roots.operands[-1].append(value_49)
                                        value_50 = "keys"
                                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_50,))
                                        _roots.operands[-1].append(value_51)
                                        value_52 = _Cell(value_51)
                                        _roots.operands[-1].append(value_52)
                                        value_53 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_49, value_52)
                                        _roots.operands[-1].append(value_53)
                                        local_t2p_l20953_e497f535c4_53 = _roots.bind(_Cell(value_53))
                                    with _roots.heap.statement_context:
                                        value_55 = local_t2p_l20952_0afbd823ae_45.get()
                                        _roots.operands[-1].append(value_55)
                                        value_56 = _storage._copy_37f69ecb266d05(value_55, False)
                                        _roots.operands[-1].append(value_56)
                                        value_57 = _Cell(value_56)
                                        _roots.operands[-1].append(value_57)
                                        value_58 = local_t2p_l20953_e497f535c4_53.get()
                                        _roots.operands[-1].append(value_58)
                                        value_59 = _storage._copy_37f69ecb266d05(value_58, False)
                                        _roots.operands[-1].append(value_59)
                                        value_60 = _Cell(value_59)
                                        _roots.operands[-1].append(value_60)
                                        value_61 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_57, value_60)
                                        _roots.operands[-1].append(value_61)
                                        local_t2p_l20954_74149a429d_61 = _roots.bind(_Cell(value_61))
                                    value_63 = local_t2p_l20954_74149a429d_61.get()
                                    _roots.operands[-1].append(value_63)
                                    value_64 = _storage._copy_37f69ecb266d05(value_63, False)
                                    _roots.operands[-1].append(value_64)
                                    value_65 = _Cell(value_64)
                                    _roots.operands[-1].append(value_65)
                                    value_66 = local_t2p_l20952_0afbd823ae_45.get()
                                    _roots.operands[-1].append(value_66)
                                    value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                                    _roots.operands[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _roots.operands[-1].append(value_68)
                                    value_69 = local_t2p_l20953_e497f535c4_53.get()
                                    _roots.operands[-1].append(value_69)
                                    value_70 = _storage._copy_37f69ecb266d05(value_69, False)
                                    _roots.operands[-1].append(value_70)
                                    value_71 = _Cell(value_70)
                                    _roots.operands[-1].append(value_71)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_72 = local_t2p_l20949_e2b298c3a2_2.get()
                                            _roots.operands[-1].append(value_72)
                                            value_73 = _Cell(value_72)
                                            _roots.operands[-1].append(value_73)
                                            value_74 = _Cell("attributes_3430")
                                            _roots.operands[-1].append(value_74)
                                            value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_73, value_74)
                                            _roots.operands[-1].append(value_75)
                                            value_76 = _Cell(value_75)
                                            _roots.operands[-1].append(value_76)
                                            value_77 = _roots.keep(_Vector([value_76], 1))
                                            local_t2p_l20955_f20ebcf51d_77 = _roots.bind(_Cell(value_77))
                                        value_79 = _roots.keep(local_t2p_l20955_f20ebcf51d_77)
                                        value_80 = _roots.keep(value_79)
                                    value_81 = _Cell(value_80)
                                    _roots.operands[-1].append(value_81)
                                    value_82 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_65, value_68, value_71, value_81)
                                    _roots.operands[-1].append(value_82)
                                    value_83 = _roots.keep(value_82)
                                value_84 = _Cell(value_83)
                                _roots.operands[-1].append(value_84)
                                value_85 = _Cell("length")
                                _roots.operands[-1].append(value_85)
                                value_86 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_84, value_85)
                                _roots.operands[-1].append(value_86)
                                value_87 = _Cell(value_86)
                                _roots.operands[-1].append(value_87)
                                value_88 = 1.0
                                value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(3, (value_88,))
                                _roots.operands[-1].append(value_89)
                                value_90 = _Cell(value_89)
                                _roots.operands[-1].append(value_90)
                                value_91 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_87, value_90)
                                value_92 = value_91
                                value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_92,))
                                _roots.operands[-1].append(value_93)
                                value_42 = value_93
                            else:
                                value_94 = local_t2p_l20951_f56e795143_36.get()
                                _roots.operands[-1].append(value_94)
                                value_95 = _storage._copy_37f69ecb266d05(value_94, False)
                                _roots.operands[-1].append(value_95)
                                value_42 = value_95
                            value_96 = _roots.keep(value_42)
                        local_t2p_l20956_e2ea8e702e_96 = _roots.bind(_Cell(value_96))
                    value_98 = local_t2p_l20956_e2ea8e702e_96.get()
                    _roots.operands[-1].append(value_98)
                    value_99 = _storage._copy_37f69ecb266d05(value_98, False)
                    _roots.operands[-1].append(value_99)
                    value_100 = _Cell(value_99)
                    _roots.operands[-1].append(value_100)
                    value_101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_100)
                    if value_101:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_103 = local_t2p_l20949_e2b298c3a2_2.get()
                                _roots.operands[-1].append(value_103)
                                value_104 = _Cell(value_103)
                                _roots.operands[-1].append(value_104)
                                value_105 = _Cell("attributes_3430")
                                _roots.operands[-1].append(value_105)
                                value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_104, value_105)
                                _roots.operands[-1].append(value_106)
                                value_107 = _Cell(value_106)
                                _roots.operands[-1].append(value_107)
                                value_108 = _Cell("button_name")
                                _roots.operands[-1].append(value_108)
                                value_109 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_107, value_108)
                                _roots.operands[-1].append(value_109)
                                value_110 = _Cell(value_109)
                                _roots.operands[-1].append(value_110)
                                value_111 = "sign_in"
                                value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_111,))
                                _roots.operands[-1].append(value_112)
                                value_113 = _Cell(value_112)
                                _roots.operands[-1].append(value_113)
                                value_114 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_110, value_113)
                                value_115 = value_114
                                value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_115,))
                                _roots.operands[-1].append(value_116)
                                local_t2p_l20957_a19d81f9ff_116 = _roots.bind(_Cell(value_116))
                            value_118 = local_t2p_l20957_a19d81f9ff_116.get()
                            _roots.operands[-1].append(value_118)
                            value_119 = _storage._copy_37f69ecb266d05(value_118, False)
                            _roots.operands[-1].append(value_119)
                            value_120 = _Cell(value_119)
                            _roots.operands[-1].append(value_120)
                            value_121 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_120)
                            if value_121:
                                value_123 = local_t2p_l20957_a19d81f9ff_116.get()
                                _roots.operands[-1].append(value_123)
                                value_124 = _storage._copy_37f69ecb266d05(value_123, False)
                                _roots.operands[-1].append(value_124)
                                value_122 = value_124
                            else:
                                value_125 = local_t2p_l20949_e2b298c3a2_2.get()
                                _roots.operands[-1].append(value_125)
                                value_126 = _Cell(value_125)
                                _roots.operands[-1].append(value_126)
                                value_127 = _Cell("attributes_3430")
                                _roots.operands[-1].append(value_127)
                                value_128 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_126, value_127)
                                _roots.operands[-1].append(value_128)
                                value_129 = _Cell(value_128)
                                _roots.operands[-1].append(value_129)
                                value_130 = _Cell("button_name")
                                _roots.operands[-1].append(value_130)
                                value_131 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_129, value_130)
                                _roots.operands[-1].append(value_131)
                                value_132 = _Cell(value_131)
                                _roots.operands[-1].append(value_132)
                                value_133 = "api-key"
                                value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_133,))
                                _roots.operands[-1].append(value_134)
                                value_135 = _Cell(value_134)
                                _roots.operands[-1].append(value_135)
                                value_136 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_132, value_135)
                                value_137 = value_136
                                value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_137,))
                                _roots.operands[-1].append(value_138)
                                value_122 = value_138
                            value_139 = _roots.keep(value_122)
                        value_102 = value_139
                    else:
                        value_140 = local_t2p_l20956_e2ea8e702e_96.get()
                        _roots.operands[-1].append(value_140)
                        value_141 = _storage._copy_37f69ecb266d05(value_140, False)
                        _roots.operands[-1].append(value_141)
                        value_102 = value_141
                    value_142 = _roots.keep(value_102)
                value_143 = _Cell(value_142)
                _roots.operands[-1].append(value_143)
                value_144 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_5, value_143)
            with _roots.heap.statement_context:
                value_145 = local_t2p_l20949_e2b298c3a2_2.get()
                _roots.operands[-1].append(value_145)
                value_146 = _Cell(value_145)
                _roots.operands[-1].append(value_146)
                value_147 = local_t2p_l20947_439786f7c0_0.get()
                _roots.operands[-1].append(value_147)
                value_148 = _Cell(value_147)
                _roots.operands[-1].append(value_148)
                value_149 = local_t2p_l20948_b32dfd691c_1.get()
                _roots.operands[-1].append(value_149)
                value_150 = _Cell(value_149)
                _roots.operands[-1].append(value_150)
                def value_151(capture0, capture1):
                    def invoke(argument2):
                        return unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_4109285ad0(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_152 = capture0.get()
                        value_153 = _Cell(value_152)
                        value_154 = capture1.get()
                        value_155 = _Cell(value_154)
                        return value_151(value_153, value_155)
                    return _Function(unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_4109285ad0, invoke, clone, state._function_code(unit_86e89513907c.fn_t2p_main_apps_desktop_src_welcome_window_4109285ad0), (state, capture0, capture1,))
                value_156 = _roots.keep(value_151(value_148, value_150))
                value_157 = _Cell(value_156)
                _roots.operands[-1].append(value_157)
                value_158 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_146, value_157)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_welcome_window_b5ec6014ba = False
def fn_t2p_main_apps_desktop_src_welcome_window_b5ec6014ba(state, local_t2p_l20977_c708443fba_0, local_t2p_l20978_2b84f769b2_1, local_t2p_l20979_2878b656cb_2) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_welcome_window_b5ec6014ba"
    global _linked_fn_t2p_main_apps_desktop_src_welcome_window_b5ec6014ba, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_e67739e3bc52
    if not _linked_fn_t2p_main_apps_desktop_src_welcome_window_b5ec6014ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.desktop.src.welcome_window_3bfa9fd6ed.functions import part_c as unit_e67739e3bc52
        _linked_fn_t2p_main_apps_desktop_src_welcome_window_b5ec6014ba = True
    with state._heap.frame(state, (local_t2p_l20977_c708443fba_0, local_t2p_l20978_2b84f769b2_1, local_t2p_l20979_2878b656cb_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20978_2b84f769b2_1.get()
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
                        value_10 = local_t2p_l20979_2878b656cb_2.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell("event_3403")
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_11, value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _roots.keep(_Vector([value_14], 1))
                        local_t2p_l20980_c9c92c6949_15 = _roots.bind(_Cell(value_15))
                    value_17 = _roots.keep(local_t2p_l20980_c9c92c6949_15)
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
                value_23 = local_t2p_l20979_2878b656cb_2.get()
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l20977_c708443fba_0.get()
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = local_t2p_l20978_2b84f769b2_1.get()
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                def value_29(capture0, capture1):
                    def invoke(argument2):
                        return unit_e67739e3bc52.fn_t2p_main_apps_desktop_src_welcome_window_1d5c3e8527(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_30 = capture0.get()
                        value_31 = _Cell(value_30)
                        value_32 = capture1.get()
                        value_33 = _Cell(value_32)
                        return value_29(value_31, value_33)
                    return _Function(unit_e67739e3bc52.fn_t2p_main_apps_desktop_src_welcome_window_1d5c3e8527, invoke, clone, state._function_code(unit_e67739e3bc52.fn_t2p_main_apps_desktop_src_welcome_window_1d5c3e8527), (state, capture0, capture1,))
                value_34 = _roots.keep(value_29(value_26, value_28))
                value_35 = _Cell(value_34)
                _roots.operands[-1].append(value_35)
                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_24, value_35)
            return None
        except _Return as returned:
            return returned.value
