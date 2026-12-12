# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_ui_primitives_src_icons__ec5efadd41 = False
def fn_packages_client_ui_primitives_src_icons__ec5efadd41(state, local_t2p_l15740_0885c8a158_0, local_t2p_l15741_eee49111f2_1, local_t2p_l15742_2d0502a135_2, local_t2p_l15743_f682026481_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__ec5efadd41"
    global _linked_fn_packages_client_ui_primitives_src_icons__ec5efadd41, unit_978244ecfe9e, unit_ab99c442d229
    if not _linked_fn_packages_client_ui_primitives_src_icons__ec5efadd41:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_8 as unit_ab99c442d229
        _linked_fn_packages_client_ui_primitives_src_icons__ec5efadd41 = True
    with state._heap.frame(state, (local_t2p_l15740_0885c8a158_0, local_t2p_l15741_eee49111f2_1, local_t2p_l15742_2d0502a135_2, local_t2p_l15743_f682026481_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15743_f682026481_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l15740_0885c8a158_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l15741_eee49111f2_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l15743_f682026481_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_ab99c442d229.fn_packages_client_ui_primitives_src_icons__e538f1714e(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__dc4f8e62d3 = False
def fn_packages_client_ui_primitives_src_icons__dc4f8e62d3(state, local_t2p_l15860_081e4a38f8_0, local_t2p_l15861_1ce49c3c0b_1, local_t2p_l15862_05019facc0_2, local_t2p_l15863_597d9bb9e6_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__dc4f8e62d3"
    global _linked_fn_packages_client_ui_primitives_src_icons__dc4f8e62d3, unit_67b30e6a73f7, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_icons__dc4f8e62d3:
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_0 as unit_67b30e6a73f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_icons__dc4f8e62d3 = True
    with state._heap.frame(state, (local_t2p_l15860_081e4a38f8_0, local_t2p_l15861_1ce49c3c0b_1, local_t2p_l15862_05019facc0_2, local_t2p_l15863_597d9bb9e6_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15863_597d9bb9e6_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l15860_081e4a38f8_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l15861_1ce49c3c0b_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l15863_597d9bb9e6_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_67b30e6a73f7.fn_packages_client_ui_primitives_src_icons__e48929fb39(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__3ef59d2285 = False
def fn_packages_client_ui_primitives_src_icons__3ef59d2285(state, local_t2p_l16112_ebdc8779e7_0, local_t2p_l16113_339cbda830_1, local_t2p_l16114_81cf5f3a76_2, local_t2p_l16115_c97ffa2c37_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__3ef59d2285"
    global _linked_fn_packages_client_ui_primitives_src_icons__3ef59d2285, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__3ef59d2285:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__3ef59d2285 = True
    with state._heap.frame(state, (local_t2p_l16112_ebdc8779e7_0, local_t2p_l16113_339cbda830_1, local_t2p_l16114_81cf5f3a76_2, local_t2p_l16115_c97ffa2c37_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16115_c97ffa2c37_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M8 14.5C11.5899 14.5 14.5 11.5899 14.5 8C14.5 4.41015 11.5899 1.5 8 1.5C4.41015 1.5 1.5 4.41015 1.5 8C1.5 11.5899 4.41015 14.5 8 14.5Z\" stroke=\"currentColor\"></path><path d=\"M6.5 5V11\" stroke=\"currentColor\"></path><path d=\"M9.5 5V11\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__3b479afb01 = False
def fn_packages_client_ui_primitives_src_icons__3b479afb01(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__3b479afb01"
    global _linked_fn_packages_client_ui_primitives_src_icons__3b479afb01, unit_a995d28c97a8
    if not _linked_fn_packages_client_ui_primitives_src_icons__3b479afb01:
        from harness._translated.units.packages.client.ui_primitives.src.icons import artwork_1f21cb4266 as unit_a995d28c97a8
        _linked_fn_packages_client_ui_primitives_src_icons__3b479afb01 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__751f6d79fe.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__06b8cf236b = False
def fn_packages_client_ui_primitives_src_icons__06b8cf236b(state) -> None:
    "Generated function: fn_packages_client_ui_primitives_src_icons__06b8cf236b"
    global _linked_fn_packages_client_ui_primitives_src_icons__06b8cf236b, unit_53ece6684af7, unit_5f1acd6a945c, unit_7ad2fc376d87, unit_9ab0694149e1, unit_a995d28c97a8, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__06b8cf236b:
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_e as unit_53ece6684af7
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_7 as unit_7ad2fc376d87
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_f as unit_9ab0694149e1
        from harness._translated.units.packages.client.ui_primitives.src.icons import artwork_1f21cb4266 as unit_a995d28c97a8
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__06b8cf236b = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_packages_client_ui_primitives_src_icons__7aa78f62d5.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_7ad2fc376d87.fn_packages_client_ui_primitives_src_icons__5437318239(state)
                    def clone():
                        return value_3()
                    return _Function(unit_7ad2fc376d87.fn_packages_client_ui_primitives_src_icons__5437318239, invoke, clone, state._function_code(unit_7ad2fc376d87.fn_packages_client_ui_primitives_src_icons__5437318239), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                def value_6():
                    def invoke():
                        return unit_9ab0694149e1.fn_packages_client_ui_primitives_src_icons__3dd16217ab(state)
                    def clone():
                        return value_6()
                    return _Function(unit_9ab0694149e1.fn_packages_client_ui_primitives_src_icons__3dd16217ab, invoke, clone, state._function_code(unit_9ab0694149e1.fn_packages_client_ui_primitives_src_icons__3dd16217ab), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4344__8682efb106(state, value_2, value_5, value_8)
            with _roots.heap.statement_context:
                value_10 = state.global_packages_client_ui_primitives_src_icons__7aa78f62d5.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke():
                        return unit_53ece6684af7.fn_packages_client_ui_primitives_src_icons__c13f5af2f6(state)
                    def clone():
                        return value_12()
                    return _Function(unit_53ece6684af7.fn_packages_client_ui_primitives_src_icons__c13f5af2f6, invoke, clone, state._function_code(unit_53ece6684af7.fn_packages_client_ui_primitives_src_icons__c13f5af2f6), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15():
                    def invoke():
                        return unit_7ad2fc376d87.fn_packages_client_ui_primitives_src_icons__9ab65b2243(state)
                    def clone():
                        return value_15()
                    return _Function(unit_7ad2fc376d87.fn_packages_client_ui_primitives_src_icons__9ab65b2243, invoke, clone, state._function_code(unit_7ad2fc376d87.fn_packages_client_ui_primitives_src_icons__9ab65b2243), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_7bc7c24c4f(state, value_11, value_14, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__7f1c3a4e13 = False
def fn_packages_client_ui_primitives_src_icons__7f1c3a4e13(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__7f1c3a4e13"
    global _linked_fn_packages_client_ui_primitives_src_icons__7f1c3a4e13, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__7f1c3a4e13:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__7f1c3a4e13 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l46307_f890b2f45b_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l46307_f890b2f45b_1)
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

_linked_fn_packages_client_ui_primitives_src_icons__e038baeb72 = False
def fn_packages_client_ui_primitives_src_icons__e038baeb72(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__e038baeb72"
    global _linked_fn_packages_client_ui_primitives_src_icons__e038baeb72, unit_76bf5468b647
    if not _linked_fn_packages_client_ui_primitives_src_icons__e038baeb72:
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_3 as unit_76bf5468b647
        _linked_fn_packages_client_ui_primitives_src_icons__e038baeb72 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_76bf5468b647.fn_packages_client_ui_primitives_src_icons__a6b187c1ed(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__471cbd340b = False
def fn_packages_client_ui_primitives_src_icons__471cbd340b(state) -> None:
    "Generated function: fn_packages_client_ui_primitives_src_icons__471cbd340b"
    global _linked_fn_packages_client_ui_primitives_src_icons__471cbd340b, unit_7ad2fc376d87
    if not _linked_fn_packages_client_ui_primitives_src_icons__471cbd340b:
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_7 as unit_7ad2fc376d87
        _linked_fn_packages_client_ui_primitives_src_icons__471cbd340b = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_7ad2fc376d87.fn_packages_client_ui_primitives_src_icons__8c495cfa9d(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
